# Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix

## Resumen

Qwen3-VL-8B-Instruct-Tenstorrent-Tensix es un export cuantizado y empaquetado en tiles del modelo multimodal Qwen3-VL-8B-Instruct de Alibaba Qwen, preparado por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix (Blackhole y Wormhole). El problema que resuelve es la brecha entre los pesos originales en BF16 y el formato nativo de las NPU Tensix: el repositorio entrega los pesos en bloques `bfloat4_b`/`bfloat8_b` alineados a tiles, de modo que el modelo pueda cargarse directamente en hardware Tenstorrent sin conversión manual.

El modelo base es un vision-language model denso de 8.000 millones de parámetros con capacidad de procesar imagen, vídeo y texto, contexto nativo de 256K tokens (ampliable a 1M) y soporte de agentes visuales y OCR multilingüe. La cuantización aplicada (MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en `bf16`) reduce el tamaño del repositorio a 8,3 GB con una divergencia media de KL frente a BF16 de 0,0253.

Es relevante ahora porque permite evaluar y desplegar un VLM de 8B en hardware alternativo a GPU, con métricas publicadas de rendimiento y consumo energético en Blackhole p300c (hasta 106 tok/s de generación con 4 chips en TP4 y 223,8 W).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (ViT + LLM denso) con Interleaved-MRoPE, DeepStack y Text-Timestamp Alignment |
| Parametros totales | 8B (modelo base Qwen3-VL-8B-Instruct) |
| Parametros activos | no disponible (arquitectura densa, no MoE) |
| Longitud de contexto | 256K nativo, ampliable a 1M |
| Tipos de cuantizacion | `bfloat4_b` (MLP), `bfloat8_b` (atención), `bf16` (resto); empaquetado en tiles Tensix |
| Idiomas soportados | en, ko (etiquetas del repo); OCR en 32 idiomas según la model card upstream |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`), descomprimibles a `bf16` |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct combina un codificador visual ViT con un LLM denso de 8B parámetros. La model card upstream destaca tres innovaciones arquitectónicas: Interleaved-MRoPE, que reparte la asignación de frecuencias posicionales entre tiempo, anchura y altura para razonamiento sobre vídeo de largo horizonte; DeepStack, que fusiona características ViT de varios niveles para mejorar el alineamiento imagen-texto; y Text-Timestamp Alignment, que sustituye a T-RoPE para localización temporal precisa de eventos en vídeo.

Sobre el entrenamiento del modelo base no se proporcionan en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La model card upstream sí menciona un pretraining visual más amplio y de mayor calidad, OCR ampliado de 19 a 32 idiomas y comprensión de texto equiparable a LLM puros. El export de Xylolabs aplica cuantización post-entrenamiento tipo GPTQ en bloques BFP (block floating point) alineados a tiles Tensix, con una pérdida media de KL de 0,0253 respecto a BF16.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen, vídeo y texto).
- Comprensión de vídeo de larga duración con indexación a nivel de segundo gracias al contexto de 256K (ampliable a 1M).
- Agente visual: reconoce elementos de GUI de PC y móvil, entiende su función e invoca herramientas para completar tareas.
- Generación de código visual: produce Draw.io, HTML, CSS y JS a partir de imágenes o vídeos.
- Percepción espacial avanzada: posiciones de objetos, puntos de vista y oclusiones; grounding 2D y 3D para razonamiento espacial y embodied AI.
- OCR robusto en 32 idiomas, con soporte para baja luminosidad, desenfoque, inclinación, caracteres raros y parseo de estructura de documentos largos.
- Razonamiento STEM y matemático con análisis causal y respuestas basadas en evidencia.
- Reconocimiento visual amplio: celebridades, anime, productos, monumentos, flora y fauna.
- Comprensión de texto a nivel de LLM puro mediante fusión texto-visión sin pérdida.
- Soporte de tool calling y flujos agénticos multi-paso (según las capacidades declaradas del modelo base; el export no añade ni retira capacidades).

## Casos de uso

- Automatización de GUI en escritorio y móvil: el modelo identifica controles, entiende su función y ejecuta secuencias de acciones encadenadas con tool calling, adecuado para agentes RPA sobre interfaces no instrumentadas.
- Extracción de datos de documentos largos: con 256K de contexto y OCR en 32 idiomas, puede procesar contratos, informes o expedientes completos manteniendo la estructura del documento y citando secciones.
- Análisis de vídeo de vigilancia o industrial: la alineación texto-timestamp permite localizar eventos concretos ("¿a qué segundo aparece el operario sin casco?") en grabaciones de horas.
- Generación de maquetas front-end a partir de capturas: convierte imágenes de interfaces en HTML/CSS/JS o diagramas Draw.io, útil en prototipado rápido.
- Asistencia en robótica y embodied AI: el grounding 3D y la percepción de oclusiones permiten razonar sobre posiciones relativas de objetos en escenas reales.
- Despliegue en entornos con restricciones energéticas: en Blackhole p300c con 1 chip consume 82,7 W y genera 62,69 tok/s, lo que lo hace viable en edge o en racks con presupuesto térmico limitado.
- Evaluación de hardware Tenstorrent: sirve como carga de referencia para medir throughput y eficiencia de las NPU Tensix con un VLM realista.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode plano, kernels trazados, `tensix-runner` de 2026-12-15/2026-12-17, `ttnn 0.83.0`). Coincidencia con `transformers`: 31+1/32 tokens greedy en 1 chip, 32/32 en TP2 y TP4. Ruta de texto medida.

| Configuracion | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.904 | 62,69 | 56,01 | 82,7 | 1,254 |
| `bfp4-packed/` | 2 (TP2) | 5.530 | 87,09 | 76,26 | 131,6 | 1,450 |
| `bfp4-packed/` | 4 (TP4) | 7.547 | 106,02 | 94,78 | 223,8 | 1,942 |

| Metrica de calidad | Valor |
|---|---|
| Mean KL a BF16 (`bfp4-packed/`) | 0,0253 |
| Tamano del repositorio | 8,3 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible; la model card upstream enlaza gráficas de rendimiento multimodal y de texto puro sin cifras textuales.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c y plataformas compatibles; la model card cita Blackhole y Wormhole como marcas de Tenstorrent).
- Huella de pesos: 8,316 GB en `bfp4-packed/` (MLP `bfloat4_b`, atención `bfloat8_b`, resto `bf16`).
- Configuraciones medidas: 1 chip (82,7 W), 2 chips en TP2 (131,6 W) y 4 chips en TP4 (223,8 W).
- No es un export para GPU consumer: requiere `tensix-runner` v0.2.0 o superior y no se distribuye en GGUF ni en safetensors estándar para llama.cpp, Ollama, vLLM o TGI.
- Despliegue: `hf download` del directorio `bfp4-packed/*` y ejecución con `tensix-runner run`. La conversión inversa a `bf16` se hace con `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- Latencia y throughput: prefill de 3.904 a 7.547 tok/s (pp512) y generación de 56,01 a 106,02 tok/s (tg128) según número de chips y longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct-Tenstorrent-Tensix (este) | 8B | 256K (1M ampliable) | Tenstorrent Tensix | Apache 2.0 | Hugging Face, 19 descargas |
| Qwen/Qwen3-VL-8B-Instruct | 8B | 256K (1M ampliable) | GPU (BF16) | Apache 2.0 | Hugging Face, modelo upstream |
| Qwen3-VL-8B-Thinking | 8B | 256K (1M ampliable) | GPU (BF16) | Apache 2.0 | Edición con razonamiento mejorado de la misma familia |

La comparativa se limita a la familia Qwen3-VL porque la información disponible no incluye datos de otros VLM de 8B. Frente al modelo upstream, este export sacrifica fidelidad numérica (KL 0,0253) a cambio de ejecución nativa en NPU Tensix con un tamaño de 8,3 GB.

## Limitaciones y advertencias

- El export está acoplado a `tensix-runner` v0.2.0 o superior y a `ttnn 0.83.0`; no funciona en GPU ni en stacks estándar sin descomprimir a `bf16`.
- La cuantización `bfloat4_b`/`bfloat8_b` introduce una divergencia media de KL de 0,0253 frente a BF16; en tareas sensibles a precisión numérica conviene validar contra el modelo original.
- Los benchmarks publicados cubren solo la ruta de texto; no hay métricas de rendimiento para la ruta de visión en Tensix.
- Las etiquetas de idioma del repositorio son `en` y `ko`, aunque el OCR del modelo base cubre 32 idiomas; el soporte multilingüe de generación no está cuantificado en la información disponible.
- Riesgo de alucinación inherente a los VLM, especialmente en OCR de documentos degradados y en razonamiento espacial 3D.
- Licencia Apache 2.0: uso comercial permitido, pero los cambios respecto al modelo base deben reflejarse en `NOTICE`.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Repositorio con muy poca tracción (19 descargas, 0 likes) y creado en noviembre de 2026: conviene verificar la reproducibilidad de los benchmarks antes de adoptarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- README upstream (commit fijado): https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct/blob/0c351dd01ed87e9c1b53cbc748cba10e6187ff3b/README.md
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat Qwen: https://chat.qwenlm.ai/
- Referencias arXiv citadas en las etiquetas: arxiv:2505.09388, arxiv:2502.13923, arxiv:2409.12191, arxiv:2308.12966
