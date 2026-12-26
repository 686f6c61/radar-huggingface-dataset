# Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix es una exportacion cuantizada y empaquetada en tiles del modelo vision-lenguaje Qwen3-VL-4B-Instruct de Qwen (Alibaba), preparada por Xylolabs para ejecutarse en aceleradores NPU Tenstorrent Tensix (arquitectura Blackhole, entre otras). El modelo base es un transformer denso de 4.000 millones de parametros con capacidades multimodales (image-text-to-text), contexto nativo de 256.000 tokens ampliable a 1M y soporte de agentes visuales, OCR en 32 idiomas y comprension de video.

La relevancia de esta ficha radica en que no es un checkpoint convencional: los pesos estan en formatos propietarios de Tenstorrent (`bfloat4_b` para las capas MLP, `bfloat8_b` para la atencion y `bf16` para el resto), empaquetados en tiles de Tensix, y requieren el runtime `tensix-runner` (v0.2.0 o superior) para su ejecucion. El repo ocupa 4,1 GB y la cuantizacion introduce una divergencia media de KL de 0,0284 frente al modelo en BF16.

Se trata de un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc., distribuido bajo licencia Apache 2.0. Su interes practico es acercar un VLM de 4B a hardware de inferencia no-GPU con bajo consumo energetico (75,3 W en una sola chip Blackhole p300c a 98 tokens/s en generacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-lenguaje) con Interleaved-MRoPE, DeepStack y alineacion texto-timestamp; exportado en tiles Tensix |
| Parametros totales | 4B (modelo base Qwen3-VL-4B-Instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens nativo, ampliable a 1M (segun model card upstream) |
| Tipos de cuantizacion | MLP en `bfloat4_b`; atencion en `bfloat8_b`; resto en `bf16` (formato tile-packed Tensix, carpeta `bfp4-packed/`) |
| Idiomas soportados | Ingles y coreano declarados en el repo; OCR en 32 idiomas segun la model card upstream |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-packed/`), no compatibles con llama.cpp/vLLM sin conversion |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un transformer denso multimodal de 4B parametros que combina un codificador de vision (ViT) con un decodificador de lenguaje. Introduce tres innovaciones arquitectonicas descritas en la model card upstream: Interleaved-MRoPE (asignacion de frecuencias completas en tiempo, anchura y altura para razonamiento de video de largo horizonte), DeepStack (fusion de caracteristicas ViT multinivel para alinear imagen y texto con detalle fino) y alineacion texto-timestamp (localizacion precisa de eventos en video, mas alla de T-RoPE).

La exportacion de Xylolabs no reentrena el modelo: aplica un pipeline de cuantizacion BFP-GPTQ (`tensix-bfp-gptq`) que reduce las capas MLP a `bfloat4_b` y la atencion a `bfloat8_b`, manteniendo el resto en `bf16`, y empaqueta los tensores en el layout de tiles requerido por `ttnn` y `tensix-runner`. El impacto medido de esta cuantizacion es una KL media de 0,0284 frente al original en BF16. No se dispone de informacion sobre el dataset de entrenamiento del modelo base en la documentacion proporcionada (numero de tokens, composicion, RLHF/DPO).

## Capacidades

- Generacion de texto e imagen-a-texto (pipeline `image-text-to-text`) con comprension visual y razonamiento multimodal.
- Agente visual: reconoce elementos de interfaz en GUIs de PC y movil, comprende su funcion e invoca herramientas para completar tareas.
- Codificacion visual: generacion de Draw.io, HTML/CSS/JS a partir de imagenes o videos.
- Percepcion espacial avanzada: posiciones de objetos, puntos de vista, oclusiones, grounding 2D y 3D para IA encarnada.
- Contexto largo nativo de 256K tokens ampliable a 1M, con comprension de libros y videos de varias horas con indexacion a nivel de segundo.
- OCR en 32 idiomas, robusto ante baja luz, desenfoque y rotacion, con soporte de caracteres raros y jerga.
- Razonamiento STEM y matematico con analisis causal.
- Reconocimiento visual amplio (personajes, productos, monumentos, flora y fauna).
- Soporte declarado de interactividad de agente multi-paso (segun model card upstream).
- Multilingue limitado en este repo a ingles y coreano.

## Casos de uso

- Inspeccion visual de documentos en entornos con restricciones energeticas: el modelo puede ejecutar OCR y extraccion de estructura en NPU Blackhole con 75,3 W de consumo por chip, util en despliegues en borde o centros de datos con presupuesto termico limitado.
- Automatizacion de tareas GUI: con su capacidad de agente visual, puede identificar botones y menus en capturas de pantalla e invocar acciones para completar flujos de trabajo sobre escritorio o movil.
- Analisis de video de vigilancia o industrial: el contexto de 256K y la alineacion texto-timestamp permiten localizar eventos concretos en grabaciones de horas con indexacion a nivel de segundo.
- Generacion de codigo front-end desde mockups: produce HTML/CSS/JS y archivos Draw.io a partir de imagenes de diseno, util para prototipado rapido.
- Asistencia a personas con discapacidad visual: descripcion de imagenes y lectura de texto en escena mediante la salida multimodal, ejecutandose en hardware de bajo consumo embarcado.
- Analisis de documentos tecnicos largos con imagenes y tablas: el modelo fusiona texto y vision en una ventana extensa, adecuado para manuales o informes con figuras.
- Procesamiento periferico en quioscos o dispositivos industriales: al no requerir GPU, puede integrarse en cajas Tenstorrent TT-QuietBox 2 (hasta 4 chips) para inferencia local con 145,88 tokens/s en configuracion de 4 chips.

## Benchmarks y rendimiento

Se han publicado mediciones de rendimiento en hardware Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, reloj de fabrica, batch 1, decodificacion trazada simple, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.264,75 | 98,00 | 81,92 | 98,45 | 75,3 | 0,765 |
| `bfp4-packed/` | 2 | 4.980,52 | 109,39 | 95,80 | 123,67 | 118,7 | 0,960 |
| `bfp4-packed/` | 4 | 5.789,30 | 125,93 | 113,82 | 145,88 | 204,7 | 1,403 |

Precision frente al modelo en BF16: KL media de 0,0284. Coincidencia greedy en 32 de 32 casos. Los datos corresponden unicamente al camino de texto.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la model card upstream incluye imagenes de rendimiento multimodal y de texto puro cuyo contenido numerico no se puede extraer de la fuente textual.

## Requisitos de hardware

- VRAM estimada: no aplica GPU; requiere NPU Tenstorrent con soporte Tensix (Blackhole p300c verificado; TT-QuietBox 2 con 1, 2 o 4 chips medido).
- Repo de pesos: 4,1 GB (`bfp4-packed/` 4,136 GB).
- GPU recomendadas: no es un modelo para GPU; su despliegue depende de Tenstorrent. No hay datos de ejecucion en A100, H100 o RTX 4090.
- Cabida en GPU de consumo: no disponible (el formato tile-packed no es compatible con runtimes CUDA convencionales).
- Opciones de despliegue: `tensix-runner` v0.2.0 o superior, `ttnn 0.83.0`. Con `python -m tensix_bfp.packed unpack` se puede desempaquetar a `bf16` con `tensix-bfp-gptq` para otros entornos, pero no se documenta soporte con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: en 1 chip Blackhole p300c, 98 tokens/s de generacion (tg128, d0), 81,92 tokens/s a 4096 de contexto, 5.264,75 tokens/s de prefill (pp512). En 4 chips, 145,88 tokens/s en regimen estable. Consumo: 75,3 W con 1 chip (0,765 J/token) y 204,7 W con 4 chips (1,403 J/token).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix | 4B (cuantizado bf4/bf8) | 256K (hasta 1M) | Tenstorrent Tensix | Apache 2.0 | HF, 3 descargas |
| Qwen/Qwen3-VL-4B-Instruct | 4B | 256K (hasta 1M) | GPU/NPU convencionales | Apache 2.0 | HF, modelo oficial |
| Qwen3-VL-8B-Instruct | 8B | 256K (hasta 1M) | GPU/NPU | Apache 2.0 | HF, modelo oficial |
| Qwen2.5-VL-3B-Instruct (generacion previa) | 3B | 32K | GPU | Apache 2.0 | HF, modelo oficial |

La comparativa estricta respecto a alternativas fuera del ecosistema Tenstorrent no esta disponible en la informacion proporcionada. La unica diferencia sustantiva frente al Qwen3-VL-4B-Instruct oficial es el formato de pesos y el runtime: esta exportacion solo es directamente ejecutable en NPU Tensix y sufre una degradacion medida de KL 0,0284 por la cuantizacion bf4/bf8.

## Limitaciones y advertencias

- Dependencia critica del runtime: solo ejecuta en `tensix-runner` >= v0.2.0 con `ttnn 0.83.0`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Licencia Apache 2.0 del modelo base, pero el proyecto es comunitario e independiente: no afiliado, patrocinado ni respaldado por Tenstorrent Inc.
- Idiomas declarados en este repo: solo ingles y coreano; el OCR en 32 idiomas lo indica la model card upstream, no la del repo.
- Cuantizacion bf4 en MLP puede degradar tareas sensibles a precision numerica (matematicas, razonamiento complejo) respecto a BF16; la KL medida de 0,0284 no garantiza paridad en todos los dominios.
- Alucinacion esperable en tareas de reconocimiento visual abierto (personajes, productos, monumentos), donde el modelo puede "reconocer" elementos inexistentes con alta confianza.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; no se puede comparar numericamente con otros VLMs sin ejecutar pruebas propias.
- Los resultados de rendimiento son de batch 1, MTP desactivado y decodificacion trazada simple; con batching o decodificacion especulativa las cifras serian distintas.
- El proyecto muestra 3 descargas y 0 likes en Hugging Face, con ultima actualizacion en diciembre de 2026; validar mantenimiento y compatibilidad en produccion.
- Repo de 4,1 GB; verificar el espacio y los permisos del entorno Tenstorrent antes de descargar.
- Requiere hardware Tenstorrent, lo que limita portabilidad frente a checkpoints GGUF o safetensors estandar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwenlm.ai/
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Paper de referencia (arXiv:2502.13923): https://arxiv.org/abs/2502.13923
- Paper de referencia (arXiv:2409.12191): https://arxiv.org/abs/2409.12191
- Paper de referencia (arXiv:2308.12966): https://arxiv.org/abs/2308.12966
