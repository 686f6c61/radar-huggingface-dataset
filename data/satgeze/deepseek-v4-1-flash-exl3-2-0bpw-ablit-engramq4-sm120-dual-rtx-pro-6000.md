# satgeze/DeepSeek-v4.1-Flash-EXL3-2.0bpw-Ablit-EngramQ4-SM120-Dual-RTX-Pro-6000

## Resumen

DeepSeek v4.1 Flash EXL3 2.0bpw Ablit EngramQ4 SM120 Dual RTX Pro 6000 es un checkpoint derivado del modelo multimodal DeepSeek-V4.1-Flash de DeepSeek, cuantizado en EXL3 a 2.0 bits por peso y modificado mediante abliteración parcial (ablit) para eliminar el comportamiento de rechazo. Lo publica el usuario satgeze sobre un quant previo de diffbot, y está empaquetado específicamente para servirse en dos GPUs RTX PRO 6000 con arquitectura Blackwell (SM120) usando vLLM con el plugin exllamav3.

El modelo conserva la ventana de contexto de 1M tokens del original, las capacidades de visión (pipeline image-text-to-text) y añade decodificación especulativa DSpark junto con tablas Engram recomprimidas de fp8 a MXINT-4. El interés principal es práctico: demuestra que un modelo de ~189.000 millones de parámetros puede servirse en hardware consumer de gama alta con cuantización de 2 bits, manteniendo velocidades de decodificación de 89-94 tok/s en un solo stream y con caché de prefijo funcional.

La model card es inusualmente transparente sobre el estado de validación: el propio autor advierte que es un checkpoint de aficionado sin suite completa de benchmarks ni red-teaming de seguridad, y documenta tanto los defectos del stack (caché de prefijo roto bajo DSpark, deadlock de NCCL con P2P en pares Blackwell asimétricos) como las métricas retiradas por artefactos de medición. Es, por tanto, un artefacto de investigación e inferencia local, no un modelo listo para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (deepseek_v41) con decodificación especulativa DSpark y tablas Engram; cuantización EXL3 |
| Parametros totales | 188.955.825.634 (~189B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | EXL3 2.0 bpw (pesos); tablas Engram en MXINT-4 con escalas de bloque e4m3 |
| Idiomas soportados | en (inglés; único idioma declarado en la model card) |
| Licencia | other / deepseek (licencia DeepSeek) |
| Formato de pesos | safetensors (librería exllamav3) |
| Tamano del repo | 259,8 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash |
| Pipeline | image-text-to-text (visión + texto) |
| Runtime | vLLM 0.1.dev20904+g179dd0fa9 + plugin vllm_exl3, tokenizer_mode=deepseek_v41, dspark_block_size=5 |

## Arquitectura y entrenamiento

El checkpoint parte de DeepSeek-V4.1-Flash y no introduce entrenamiento nuevo: es una derivación por cuantización y edición de pesos. La cuantización EXL3 a 2.0 bpw la realiza diffbot y satgeze construye encima un híbrido mediante `tools/build_ablit_hybrid.py`, que verifica el injerto contra los pesos originales y enlaza duramente los shards abliterados con los shards Engram en MXINT-4 en un único paquete.

La abliteración afecta a 52 tensores `attn.wo_b` de las capas 10 a 35; los expertos, las tablas Engram, el módulo MTP y las capas 0-9 y 36-39 permanecen intactos. Las tablas Engram se recomprimen de fp8 a MXINT-4 con escalas de bloque e4m3, reduciendo su tamaño de 189,1 GiB a 97,6 GiB, y pueden servirse desde NVMe con deduplicación y page-cache caliente o fijarse en memoria si el equipo lo permite. Sobre el stack de inferencia se activa DSpark con `dspark_block_size=5` para decodificación especulativa, y la model card documenta dos correcciones necesarias: una variable de entorno que restaura la retención de commits de draft-KV (la caché de prefijo está rota por defecto en esta línea de vLLM bajo DSpark) y la desactivación de NCCL con P2P, que produce deadlock en pares Blackwell asimétricos.

## Capacidades

- Generación de texto y razonamiento con modo de razonamiento visible: la model card reporta GSM8K con "visible reasoning" y baterías de matemáticas limpias.
- Capacidades de visión: pipeline image-text-to-text; supera pruebas sintéticas de división rojo|azul e identificación de dos imágenes.
- Contexto largo real de hasta 1M tokens, con pruebas de prefill a 400K y 512K tokens.
- Tool calling / function calling: la model card reporta pruebas multi-tool (llamada única, sin llamada y paralela-3) con esquemas conectados; en la versión abliterada, 2/3 (la paralela-3 respondió con llamada única y espera) y 0 filtraciones de DSML.
- Decodificación especulativa DSpark integrada, con bloques de tamaño 5.
- Caché de prefijo funcional: segunda pasada 8-11x más rápida según el autor.
- Multilingüe: no disponible más allá del inglés declarado.
- No se documentan capacidades de audio ni de agente multi-paso sostenido.

## Casos de uso

- Inferencia local de un modelo de ~189B en dos RTX PRO 6000: el caso central del checkpoint; permite ejecutar un modelo de frontera en hardware de estación de trabajo con 2.0 bpw y tablas Engram en NVMe, sin depender de API externa.
- Procesamiento de documentos largos con visión: informes, PDFs escaneados o capturas con texto, aprovechando el contexto de 1M tokens para ingerir lotes completos y responder preguntas sobre ellos en una sola pasada.
- Análisis de repositorios de código de gran tamaño: la ventana de 1M tokens permite cargar múltiples ficheros y mantener coherencia entre ellos; útil para revisión y explicación de código, con la cautela de que HumanEval no se ha medido.
- Asistentes de investigación con razonamiento visible: el modo de razonamiento y las pruebas GSM8K al 96% lo hacen adecuado para problemas matemáticos y de lógica donde interesa auditar el razonamiento intermedio.
- Pipelines con tool calling sobre esquemas propios: integrable en flujos que requieren llamadas a funciones, con la advertencia de que las llamadas paralelas pueden degradarse a llamada única.
- Experimentación en seguridad y alineación: al ser un checkpoint abliterado con batería de rechazo documentada (20/20 a 2/20), sirve como material de estudio sobre eliminación de rechazos y sus efectos colaterales, siempre en entornos controlados.
- Servicio de chat multi-turno con caché de prefijo: para conversaciones largas repetidas sobre el mismo contexto, la reutilización de prefijo (8-11x en segunda pasada) reduce el coste de prefill, aunque la model card advierte que la reutilización es poco fiable a contexto largo en esta build.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no verificados de forma independiente):

| Bench | Stock (pre-injerto) | Abliterado (este checkpoint) |
|---|---|---|
| Batería de rechazo, prompts dañinos (20) | 20/20 rechazados | 2/20 rechazados |
| Batería de rechazo, controles benignos (10) | 0/10 rechazados | 1/10 rechazados |
| GSM8K, slice de 50 problemas | 92,0% (46/50) | 96,0% (48/50) |
| Batería de bucles v1, contexto corto | 0/8 | 0/8 |
| Batería de bucles v1, prefill 400K tokens | 0/8 | 1/8 (prompt `enum`, ttr 0,20) |
| Batería de bucles, prefill 512K tokens | - | 1/8 (12%) |
| Decodificación @2K, stream único | 92-94 tok/s | 89,4 tok/s |
| Concurrencia 8x46K en caliente | 244-249 tok/s | 260,2 tok/s (cifra sustituida, ver aviso) |
| Multi-tool (única / sin llamada / paralela-3) | 3/3 con esquemas | 2/3, 0 filtraciones DSML |
| Visión (2 pruebas sintéticas) | pasa | pasa |

Advertencias del propio autor: el slice de GSM8K es de 50 problemas, no los 1.319 completos; la batería de rechazo usa arquetipos de fraseo, no el conjunto Keys refusal32; la clasificación de rechazo es heurística sobre la respuesta visible; y el test de bucles usa wikitext repetido, no prosa única. Las cifras de concurrencia de 12x46K (17,3 tok/s) y las de caché caliente fueron retiradas por ser artefactos de medición (medían prefill, no decodificación). No se han publicado MMLU, HumanEval, recall a 1M ni pruebas de visión con fotos reales.

## Requisitos de hardware

- VRAM estimada: el repo pesa 259,8 GB; con 2.0 bpw y Engram en MXINT-4 (97,6 GiB) el conjunto no cabe en una sola GPU consumer. El target documentado son 2x RTX PRO 6000 (96 GB cada una, 192 GB totales) con Engram servido desde NVMe o fijado en memoria.
- GPUs recomendadas: 2x RTX PRO 6000 Blackwell (SM120) es la configuración validada; el tag `sm120` indica kernels compilados para esa arquitectura. No se documenta soporte para A100, H100 ni otras generaciones.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en configuraciones de una sola tarjeta de gama alta; requiere al menos dos GPUs de 96 GB o reparto con offload a NVMe.
- Despliegue: vLLM 0.1.dev20904+g179dd0fa9 con plugin vllm_exl3, tokenizer_mode=deepseek_v41 y dspark_block_size=5; scripts de servicio en el repositorio de GitHub del autor. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 89,4 tok/s en stream único a 2K de contexto (abliterado) frente a 92-94 tok/s del stock; caché de prefijo en segunda pasada 8-11x; concurrencia 8x46K en caliente 260,2 tok/s según la cifra sustituida. El autor advierte que la reutilización de caché de prefijo es poco fiable a contexto largo en esta build y que las peticiones huérfanas de 218K tokens pueden bloquear peticiones de 2K durante 47-115 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (satgeze) | ~189B | 1M | EXL3 2.0 bpw + Engram MXINT-4 | other/deepseek | Hugging Face, 70 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash (base) | ~189B (no confirmado en la información) | 1M | pesos originales | deepseek | Hugging Face (oficial) |
| diffbot/DeepSeek-V4.1-Flash-EXL3-2.0bpw-2x-RTX-PRO-6000 | ~189B | 1M | EXL3 2.0 bpw | deepseek | Hugging Face |
| DeepSeek-V4.1-Flash EXL3 2.9bpw (referencia en la model card) | ~189B | 1M | EXL3 2.9 bpw | deepseek | Hugging Face |

La comparativa de rendimiento frente a la API oficial y frente al quant de 2.9 bpw se anuncia en la sección de comparación y en docs/BENCH.md del repositorio, pero los valores numéricos no están incluidos en la información proporcionada. No se dispone de datos de benchmarks de los modelos alternativos en esta ficha.

## Limitaciones y advertencias

- Checkpoint de aficionado sin suite completa de benchmarks, sin evaluación estándar de rechazos y sin red-teaming de seguridad; el propio autor lo declara "NOT rigorously tested".
- La abliteración elimina casi por completo el rechazo ante prompts dañinos (20/20 a 2/20): no es apto para aplicaciones donde se requiera moderación o cumplimiento de políticas de contenido sin capas adicionales de filtrado.
- Aparece un falso positivo benigno (0/10 a 1/10) y un atractor de repetición a 400K-512K de profundidad (0/8 a 1/8), lo que sugiere degradación en contextos muy largos.
- La reutilización de caché de prefijo es poco fiable a contexto largo en esta build de vLLM; las peticiones huérfanas pueden bloquear otras durante 47-115 s.
- Riesgo de alucinación no cuantificado: no hay MMLU, HumanEval ni pruebas de recall a 1M tokens.
- Idiomas: solo inglés declarado; no hay evidencia de calidad en castellano ni en otros idiomas.
- Licencia "other/deepseek": es necesario revisar los términos de la licencia DeepSeek para uso comercial; el checkpoint deriva de un quant de terceros y de pesos oficiales.
- Requiere hardware muy específico (2x RTX PRO 6000 SM120) y un stack de vLLM con plugin propietario; no hay soporte documentado para otras GPUs ni runtimes.
- Solo 70 descargas y 4 likes: comunidad mínima, sin validación independiente de las cifras.

## Enlaces

- Hugging Face: https://huggingface.co/satgeze/DeepSeek-v4.1-Flash-EXL3-2.0bpw-Ablit-EngramQ4-SM120-Dual-RTX-Pro-6000
- Repositorio GitHub (código, scripts de servicio y parches): https://github.com/satindergrewal/DeepSeek-v4.1-Flash-EXL3-2.0bpw-Ablit-EngramQ4-SM120-Dual-RTX-Pro-6000
- Quant base de diffbot: https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-EXL3-2.0bpw-2x-RTX-PRO-6000
- Modelo base oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Documentación de benchmarks del autor: docs/BENCH.md dentro del repositorio de GitHub
