# yours-research/Pragma-1-4B-WGSL

## Resumen

Pragma-1-4B-WGSL es la cuantización WebGPU de 4 bits, optimizada para navegador, del modelo Pragma-1-4B de Yours Research. Se distribuye como un paquete de pesos preempaquetados en formato WGSL Q4 (2,37 GB repartidos en shards de como maximo 128 MiB) disenado para que cada tensor encaje en los limites de `maxStorageBufferBindingSize` de WebGPU sin necesidad de reempaquetado en tiempo de ejecucion. El objetivo es habilitar inferencia completamente en cliente, sin servidor, dentro de navegadores de escritorio y moviles.

El modelo subyacente tiene 3.780 millones de parametros, un vocabulario compactado de 81.920 tokens y una arquitectura hibrida Gated DeltaNet + GQA. Esta release anade, ademas, una cabeza de borrador especulativa opcional (`draft_head.bin`, 35,4 MB en Q4, con `k=5`) que acelera la decodificacion multi-token. Segun el autor, la cuantizacion retiene el 98,71% de la calidad del modelo en BF16 y reduce la huella de VRAM a 2,26 GiB.

Es relevante ahora porque demuestra que un modelo de casi 4B puede ejecutarse en un navegador con WebGPU a velocidades de decodificacion cercanas a 63 tok/s y un TTFT medio de 101,8 ms, con una ventana de cache KV int8 de hasta 33.280 tokens. Todo ello bajo licencia Apache 2.0, lo que facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Gated DeltaNet + GQA (derivado de qwen3_5_text) |
| Parametros totales | 3,78B (3.780 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens (usado en la evaluacion YBI-100); cache KV int8 de 33.280 tokens |
| Tipos de cuantizacion | WGSL Q4 (pesos); variante Q3 movil en repo separado (1,48 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bin` preempaquetados en layout WGSL Q4 (slabs + `aux_params.bin`), con `manifest.json` y checksums SHA-256 |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido que combina capas Gated DeltaNet (una variante de atencion lineal con estado recurrente y decaimiento) con atencion GQA convencional, segun los tags del modelo base (`qwen3_5_text`) y la descripcion del autor. El vocabulario esta compactado a 81.920 tokens y la tabla de embeddings esta atada (tied) a la cabeza de salida, lo que reduce el tamano del artefacto. Los pesos se organizan en tres slabs: dos de 1,12 GB para el cuerpo del transformer y uno de 131,07 MB para los embeddings, mas `aux_params.bin` (3,85 MB) con parametros de normalizacion, decaimiento/estado de DeltaNet y sesgos.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La innovacion tecnica destacable de esta release es el empaquetado para WebGPU: shards de hasta 128 MiB con hashes por chunk de 16 MiB para descargas HTTP Range en paralelo hacia OPFS mediante `FileSystemSyncAccessHandle`, y streaming sin copia hacia buffers de almacenamiento de WebGPU. Incluye ademas una cabeza de decodificacion especulativa (`k=5`, 35,4 MB) que alcanza una longitud media de aceptacion τ = 2,61 tokens por paso.

## Capacidades

- Generacion de texto en ingles y razonamiento de varios pasos.
- Razonamiento matematico y resolucion de problemas (GSM8K, MATH-500).
- Codigo y tool calling (la cabeza especulativa muestra τ = 3,64 en tool calling, la mejor de sus cargas).
- Seguimiento de instrucciones estrictas (IFEval).
- Recuperacion de informacion en contexto largo (NIAH 4K y 32K al 100%).
- Decodificacion especulativa multi-token opcional mediante draft head.
- Inferencia en navegador con WebGPU (escritorio y movil), sin servidor.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Vision y audio: no disponibles.

## Casos de uso

- Asistentes web sin servidor: el modelo se ejecuta integramente en el navegador del usuario, lo que elimina costes de backend y mantiene los datos en el dispositivo; encaja por su huella de 2,26 GiB y su decodificacion a 63 tok/s.
- Herramientas de productividad offline-first: aplicaciones web progresivas que siguen funcionando sin conexion gracias al cache en OPFS y a los pesos descargados por chunks.
- Atencion al cliente en cliente: conversaciones multi-turno con contexto de hasta 33.280 tokens en cache KV int8, sin enviar datos a un servidor.
- Asistencia de codigo en el navegador: con tool calling y τ = 3,64 en esa carga, puede integrarse en editores web o playgrounds para autocompletado y explicacion de fragmentos.
- Educacion y tutoria interactiva: resolucion de problemas matematicos paso a paso (89,0% en GSM8K) en portales educativos que no pueden costear inferencia en servidor.
- Procesamiento de documentos largos en cliente: analisis de contratos o articulos de hasta 40.960 tokens con recuperacion fiable (NIAH 100% a 32K).
- Prototipado rapido de demos: el paquete WGSL permite publicar una demo funcional en una pagina estatica sin infraestructura de GPU.

## Benchmarks y rendimiento

Evaluacion con el mismo harness zero-shot de una sola pasada (`gsm8k_100`, `math500_50`, `mmlu_pro_100`, `ifeval_100` con 78 prompts estrictos, NIAH 4K/32K):

| Modelo | Precision | GSM8K | MATH-500 | MMLU-Pro | IFEval (strict) | NIAH 4K / 32K |
|---|---|---|---|---|---|---|
| Pragma-1-4B-WGSL | WGSL Q4 | 89,0% | 60,0% | 36,0% | 61,5% | 100% / 100% |
| Pragma-1-4B | BF16 | 86,0% | 62,0% | 34,0% | 57,7% | 100% / 100% |
| microsoft/Phi-4-mini-instruct | BF16 | 90,0% | 52,0% | 15,0% | 57,7% | no disponible |
| Qwen/Qwen3-4B | BF16 | 36,0% | 16,0% | 17,0% | 60,3% | no disponible |
| Qwen/Qwen3.5-4B | BF16 | 19,0% | 2,0% | 31,0% | 66,7% | 100% / 100% |
| HuggingFaceTB/SmolLM3-3B | BF16 | 66,0% | 16,0% | 11,0% | 59,0% | no disponible |

Indice YBI-100 (2.128 casos, contexto 40.960):

| Modelo | BF16 | WGSL Q4 | Retencion Q4 |
|---|---|---|---|
| Pragma-1-4B | 75,36 | 74,11 | 98,71% |
| Qwen/Qwen3-4B | 59,38 | 64,46 | 100,00% |
| Qwen/Qwen3.5-4B | 61,07 | 60,49 | 99,45% |
| google/gemma-4-E4B-it | 60,18 | 46,07 | 86,17% |
| microsoft/Phi-4-mini-instruct | 52,71 | 45,80 | 92,13% |
| HuggingFaceTB/SmolLM3-3B | 38,37 | 32,47 | 94,08% |

Telemetria de runtime en Chrome de escritorio (`tier1-f16-subgroups`): decodificacion media de 63,25 tok/s (pico de 70,77 tok/s), TTFT medio de 101,8 ms, VRAM estimada de 2.313,47 MiB (2,26 GiB), cache KV int8 de 33.280 tokens y cabeza especulativa con τ = 2,61 (2,75 en matematicas, 3,64 en tool calling; 61,2% de acierto top-1 a profundidad 1).

## Requisitos de hardware

- VRAM estimada: 2,26 GiB (2.313,47 MiB) segun telemetria del autor.
- GPU recomendadas: cualquier GPU con soporte WebGPU y `maxStorageBufferBindingSize` de al menos 128 MiB; el autor no especifica modelos concretos.
- Cabe en GPU de consumo: si, siempre que el navegador exponga WebGPU con los limites requeridos; no se detallan modelos concretos de RTX o similares.
- Opciones de despliegue: runtime propio basado en WebGPU y WGSL; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: 63,25 tok/s de decodificacion media y 101,8 ms de TTFT en Chrome de escritorio; variante movil Q3 (1,48 GB) disponible en repo aparte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | YBI-100 Q4 | Licencia | Formato navegador |
|---|---|---|---|---|---|
| Pragma-1-4B-WGSL | 3,78B | 40.960 (eval) | 74,11 | Apache 2.0 | WGSL Q4 nativo |
| Qwen/Qwen3-4B | no disponible | no disponible | 64,46 | no disponible | no disponible |
| Qwen/Qwen3.5-4B | no disponible | no disponible | 60,49 | no disponible | no disponible |
| microsoft/Phi-4-mini-instruct | no disponible | no disponible | 45,80 | no disponible | no disponible |
| HuggingFaceTB/SmolLM3-3B | 3B | no disponible | 32,47 | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de calidad multilingue.
- El paquete esta atado a WebGPU y a los limites de tamano de buffer del navegador; no es un checkpoint `transformers` estandar (para eso existe Pragma-1-4B en BF16).
- La cuantizacion Q4 pierde un 1,29% de calidad frente a BF16 en YBI-100 y muestra variaciones por benchmark (sube en GSM8K, baja en MATH-500 e IFEval).
- Riesgo de alucinacion inherente a modelos de este tamano; los benchmarks son de conjuntos pequenos (100 o 50 casos) y pueden no ser representativos.
- El benchmark YBI-100 es propiedad del propio autor, lo que introduce un posible sesgo de evaluacion.
- No se documentan sesgos conocidos, datos de entrenamiento ni procesos de alineacion (RLHF/DPO) en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia del modelo base y de los datos de entrenamiento.
- La telemetria de rendimiento procede de un unico entorno (Chrome de escritorio, `tier1-f16-subgroups`); el rendimiento en otros navegadores o GPUs puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/yours-research/Pragma-1-4B-WGSL
- Modelo base BF16: https://huggingface.co/yours-research/Pragma-1-4B
- Variante movil Q3: https://huggingface.co/yours-research/Pragma-1-4B-Mobile-Q3-WGSL
- Demo en navegador: https://pragma-demo-production.up.railway.app
- Benchmarks YBI-100: https://pragma-demo-production.up.railway.app/benchmarks
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
