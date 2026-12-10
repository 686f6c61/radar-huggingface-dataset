# unigilby/GLM-5.3-Flash-SiOQ-4.5bpw-nax

## Resumen

GLM-5.3-Flash-SiOQ-4.5bpw-nax es una cuantizacion de precision mixta del modelo multimodal zai-org/GLM-5.3-Flash, publicada por el usuario unigilby. No se trata de un modelo entrenado desde cero, sino de un empaquetado de pesos en el formato propietario SIOQ (Silicon-Optimized Quantization) v0.8.0, disenado especificamente para maximizar el ancho de banda de memoria y la fidelidad numerica en Apple Silicon, concretamente en el Apple M5 Ultra con 256 GB de memoria unificada y Metal 4.1 NAX.

El modelo base es un transformer de tipo MoE (mixture of experts) con capacidades de vision (pipeline image-text-to-text) y un total de 321.323B parametros segun la model card. La cuantizacion alcanza una precision efectiva de 4.505 bits por peso (bpw), empaquetada en 12 shards SIOQ0001 de 16 KiB de alineacion, con un total de 168.52 GiB de pesos y cero ficheros .safetensors. La receta combina HINT4 (Hadamard direct-to-INT8) en 288 tensores de expertos MoE enrutados, HINT8 en 529 tensores densos/KDA/shared-expert/lm_head, INT8 sin rotar en embed_tokens y kv_proj, y pesos de vision en BF16 sin perdida.

Su relevancia radica en que demuestra un flujo de inferencia de un modelo de gran escala (contexto de hasta 1M tokens, decodificacion especulativa, cache de prefijo en NVMe) sobre hardware de consumo profesional Apple, con metricas verificadas de rendimiento (hasta 126.5 tok/s en tareas aritmeticas con drafter especulativo) y una suite de calidad de 206/228. Es un artefacto altamente especializado: util unicamente con el runtime gilby/TensorFold y en el hardware objetivo declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base GLM-5.3-Flash), con vision (image-text-to-text) |
| Parametros totales | 321.323B |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M, configurado con --context 1048576) |
| Tipos de cuantizacion | SIOQ v0.8.0 mixed-precision: HINT4 (288 tensores MoE), HINT8 (529 tensores densos/KDA/shared-expert/lm_head), INT8 sin rotar (embed_tokens, kv_proj), BF16 (vision); 4.505 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | SIOQ0001 v0.8.0 (12 shards .sioq, 16 KiB page-aligned; 0 ficheros .safetensors) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es un transformer con mezcla de expertos (MoE), tal como indican las etiquetas y la receta de cuantizacion, que distingue 288 tensores de expertos enrutados frente a 529 tensores densos, KDA, shared-expert y lm_head. Incorpora atencion MLA (multi-head latent attention), evidenciada por el tensor kv_proj tratado de forma diferenciada, y un cabezal de vision en BF16. El checkpoint cuantizado conserva 1.747 tensores en 12 shards y un total de 168.52 GiB de pesos.

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la informacion proporcionada. La cuantizacion se realizo mediante stream-quantization directamente desde BF16 sin cuantizar del modelo original, evitando la doble cuantizacion que se produciria partiendo de pesos FP8. La innovacion tecnica principal es el formato SIOQ: mmap de copia cero, empaquetado de precision mixta y kernels optimizados por generacion de ISA, con decodificacion especulativa mediante un drafter externo (incoai/GLM-5.3-Flash-DFlash2) y muestreo Gumbel correlacionado con clave.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento y matematicas: la suite de calidad reporta 96/100 en gsm8k.
- Conocimiento general: 82/100 en mmlu segun la suite del autor.
- Seguimiento de instrucciones: 20/20 en la categoria instructions de la suite.
- Contexto largo: 8/8 en la categoria long_context.
- Vision e imagen-texto: pipeline image-text-to-text con pesos de vision en BF16 sin perdida.
- Decodificacion especulativa: compatible con el drafter DFlash2 y con MTP (multi-token prediction).
- Cache de prefijo asincrono en NVMe (.sioq-kv) para reutilizacion de contexto entre peticiones.
- Concurrencia: servido con --parallel 3 con paridad exacta de 0 bytes entre modos.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: la suite de calidad se ejecuta con thinking=off; no se detalla el comportamiento con thinking activado.

## Casos de uso

- Inferencia local de gran escala en Apple Silicon: el modelo esta disenado para servirse en un M5 Ultra de 256 GB con 191.8 GiB de RAM cableada; adecuado para equipos de investigacion que quieran ejecutar un MoE de 321B sin infraestructura de centro de datos.
- Asistentes conversacionales con contexto largo: la ventana de 1M tokens y la cache de prefijo NVMe (49.29 ms de recarga en frio para 4K, 13.7x de mejora en TTFT) permiten mantener conversaciones o documentos extensos entre sesiones.
- Analisis de documentos e imagenes: el pipeline image-text-to-text con vision en BF16 permite tareas de descripcion, extraccion y respuesta sobre imagenes combinadas con texto.
- Generacion de codigo interactiva: con 90.48 tok/s en decodificacion T=1.0 para codigo y 97.65 tok/s en greedy con drafter, es viable para autocompletado y asistencia en editor sobre hardware local.
- Razonamiento matematico asistido: la puntuacion de 96/100 en gsm8k y los 126.5 tok/s en tareas aritmeticas con drafter lo hacen apto para resolver problemas paso a paso en local.
- Servicio multi-usuario ligero: con --parallel 3 y 108.71 tok/s agregados en greedy, puede atender a un pequeno equipo de desarrolladores con paridad exacta de salida entre modos.
- Evaluacion y benchmarking de tecnicas de cuantizacion: al incluir una suite de calidad reproducible (quality_suite.py, digest cb6d38c977a7) y metricas de paridad, sirve como referencia para comparar recetas de cuantizacion en Metal.

## Benchmarks y rendimiento

Resultados verificados por el autor en Apple M5 Ultra (256 GB, Metal 4.1 NAX), con --parallel 3 --context 1048576 y drafter DFlash2 cuantizado a 4 bits:

| Metrica | Resultado |
|---|---|
| Decode T=1.0 c=1 (codigo / chat) | 90.48 / 79.25 tok/s |
| Decode greedy T=0 c=1 con DFlash2 (codigo / chat) | 97.65 / 80.39 tok/s |
| Decode greedy T=0 c=1, ARITH | 126.5 tok/s (+11.5%) |
| Decode greedy T=0 c=1, MTP | 88.81 / 78.49 tok/s |
| Decode greedy T=0 c=1, sin drafter | 58.78 / 58.75 tok/s |
| Decode greedy T=0 concurrente c=3 | 108.71 tok/s |
| Prefill en frio (pp4.5K) | 2.180,0 tok/s (+7,0% sobre pack affine previo) |
| Carga en frio / RAM cableada | 31,5 s (28,0 s mmap) / 191,8 GiB |
| Recarga de prefijo NVMe 4K | 49,29 ms (13,7x de mejora en TTFT) |
| Suite de calidad (228 items) | 206/228 (90,4%) |
| gsm8k / mmlu / instructions / long_context | 96/100 / 82/100 / 20/20 / 8/8 |
| Paridad | 0 bytes de diferencia (plain == MTP == DFlash2 == c=3) |

No se han publicado comparaciones con otros modelos en la informacion disponible; los datos anteriores son mediciones del propio autor sobre su runtime.

## Requisitos de hardware

- VRAM/RAM: 191,8 GiB de memoria GPU cableada en el hardware objetivo; el repo ocupa 181,0 GB en disco (168,52 GiB de pesos .sioq).
- Hardware objetivo: Apple M5 Ultra con 256 GB de memoria unificada y Metal 4.1 NAX. No hay soporte declarado para otras GPU.
- GPU de consumo: no cabe en ninguna GPU de consumo convencional (RTX 4090, etc.) por el tamano del checkpoint y la dependencia de Metal NAX; el unico hardware validado es el M5 Ultra.
- Despliegue: exclusivamente mediante el runtime gilby/TensorFold (rama sioq), compilado con Zig 0.17.0 y zig build native -Doptimize=ReleaseFast. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Drafter: requiere descargar incoai/GLM-5.3-Flash-DFlash2 (2,182 GiB BF16, Apache-2.0) y cuantizarlo en runtime con --drafter-bits 4.
- Latencia y throughput: ver tabla de benchmarks; TTFT en frio de 2.177 ms reducido a 159 ms con cache de prefijo NVMe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| GLM-5.3-Flash-SiOQ-4.5bpw-nax (esta ficha) | 321.323B (MoE) | 1M | SIOQ v0.8.0 | MIT | Apple M5 Ultra 256 GB |
| zai-org/GLM-5.3-Flash (base) | 321.323B (MoE) | no disponible | safetensors BF16 | no disponible | Multi-GPU |
| incoai/GLM-5.3-Flash-DFlash2 | no disponible (drafter) | no disponible | BF16 | Apache-2.0 | Complementario (drafter) |

No se dispone de datos de rendimiento del modelo base ni de alternativas cuantizadas comparables en la informacion proporcionada; la comparativa se limita a parametros, formato, licencia y hardware objetivo.

## Limitaciones y advertencias

- Altamente especializado: solo funciona con el runtime TensorFold y en Apple M5 Ultra con Metal 4.1 NAX; no es portable a otras plataformas ni runtimes estandar.
- Formato propietario: los pesos SIOQ0001 no son safetensors ni GGUF, lo que impide su uso con herramientas convencionales del ecosistema.
- Sin datos de entrenamiento ni de sesgos: la model card no documenta composicion del dataset, sesgos conocidos ni comportamiento multilingue; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinacion: inherente al modelo base; la suite de calidad reporta 82/100 en mmlu y 90,4% global, lo que implica errores en una de cada diez pruebas.
- Dependencia de un drafter externo para el rendimiento maximo: sin drafter, el throughput cae a 58,78 tok/s frente a 97,65 tok/s.
- Requiere hardware de gama muy alta (256 GB unificados) y 191,8 GiB de RAM cableada, lo que deja poco margen para otras cargas en el mismo equipo.
- La licencia MIT se aplica al empaquetado, pero el modelo base y el drafter tienen sus propias condiciones; verificar la licencia del modelo base antes de uso comercial.
- Repositorio sin descargas ni likes y con fecha de creacion reciente: no hay validacion independiente de las metricas reportadas por el autor.
- El modo thinking esta desactivado en las pruebas de calidad; el comportamiento con razonamiento extendido no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unigilby/GLM-5.3-Flash-SiOQ-4.5bpw-nax
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Drafter especulativo: https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
- Runtime TensorFold: https://github.com/gilby/TensorFold
