# nivvis/Mica-QFN-1.0

## Resumen

Mica-QFN-1.0 es un modelo derivado por post-entrenamiento de `nvidia/Qwen3.8-Flash-Next-NVFP4`, publicado por el usuario nivvis en Hugging Face. Parte de un modelo de arquitectura MoE de aproximadamente 180.000 millones de parámetros totales y unos 6.000 millones activos, cuantizado en NVFP4, y aplica cambios arquitectónicos posteriores junto con RLVR (refuerzo con recompensa verificable) centrado en dominios técnicos poco cubiertos: matemáticas de frontera, criptografía, ciberseguridad defensiva y programación de sistemas ML/GPU.

Las modificaciones principales son una atención lineal de rango 2 (Gated DeltaProduct con H=2) injertada sobre las 27 capas Gated DeltaNet superiores (capas 12-46) sin memoria extra de estado conv1d, y una cabeza especulativa MTP=3 destilada que recupera un 13,8 % de velocidad de decodificación frente a H=2 con MTP=2. El modelo está pensado para inferencia local en estaciones de trabajo con vLLM en formato NVFP4, donde el autor reporta unos 171 tokens/s en un solo flujo sobre 2x RTX PRO 6000 Blackwell.

El repositorio ocupa 134,1 GB y se distribuye bajo licencia Qwen Community License 1.0. La model card indica que las ideas de razonamiento latente LaTER y Soft Thinking están anunciadas para la versión 1.1 y no se incluyen en los pesos de la versión 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con atencion lineal Gated DeltaNet (Gated DeltaProduct H=2 en capas 12-46) y cabeza especulativa MTP=3 |
| Parametros totales | ~180B (segun la model card) |
| Parametros activos | ~6B (segun la model card) |
| Longitud de contexto | Hasta 262k (mencionado en la evaluacion de RULER 64k/128k y un desbordamiento a 262k en Stock) |
| Tipos de cuantizacion | NVFP4 (modelo base), con componente 8-bit y modelopt; etiqueta `8-bit` en los tags |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (campo `license: other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/Qwen3.8-Flash-Next-NVFP4`, un MoE híbrido con capas Gated DeltaNet (atención lineal recurrente) y capas de atención estándar, cuantizado en NVFP4. Sobre esa base, Mica-QFN aplica un injerto post-hoc de una segunda "pluma" delta (rango 2, H=2) en las 27 capas Gated DeltaNet superiores (12-46), inspirado en la actualización de estado mediante matrices de Householder de híbridos linear-RNN más recientes. Según el autor, activar o desactivar la segunda pluma sobre 1,04 millones de tokens reservados produce una mejora directa de NLL de -0,0054 nats (-0,010 dentro de etiquetas think). Además, se destiló una cabeza MTP (multi-token prediction) recursiva de 3 tokens para compensar la sobrecarga de alrededor del 15 % por paso que introduce pasar de H=1 a H=2 con LoRA auxiliares.

El post-entrenamiento se realizó mediante RLVR con entornos verificables propios para cada dominio objetivo: repositorios de código multi-turno, verificación de kernels ML/GPU, criptografía, parcheo defensivo de CVE y matemáticas difíciles. La model card sitúa las ideas de LaTER (razonamiento latente y luego explícito) y Soft Thinking (razonamiento blando) como trabajo en curso para la versión 1.1, con un puente drop-in de 10,7 MB usado solo en los números de vista previa; los pesos 1.0 no los incluyen.

## Capacidades

- Generación de texto y razonamiento paso a paso en cadenas de pensamiento (etiquetas think).
- Razonamiento matemático de competición y problemas tipo frontera (APEX Shortlist, BeyondAIME, HMMT/ArXiv recientes).
- Programación competitiva y generación de código de sistemas ML/GPU.
- Agente multi-turno para tareas de desarrollo en repositorios y shell en contenedores (Terminal-Bench 2.0, suite privada devbench de coding agéntico).
- Ciberseguridad defensiva: análisis y parcheo de CVE.
- Criptografía: problemas y verificación de protocolos.
- Instrucciones estrictas (IFBench) y seguimiento de restricciones.
- Capacidad de contexto largo: rastreo de aguja y variables en 64k y 128k tokens.
- Decodificación especulativa MTP=3 integrada para acelerar la inferencia.
- Compatibilidad con vLLM en NVFP4.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de parcheo de seguridad: el modelo se integra en un flujo que, dado un CVE y el código afectado, propone y verifica el parche en un contenedor; su RLVR específico de ciberseguridad defensiva y su ventana de contexto de hasta 262k permiten manejar repositorios grandes.
- Agente de programación multi-turno en CI/CD: usando tool calling y ejecución en shells, el modelo resuelve tareas de reflexión, edición y verificación en repositorios; el autor reporta una mejora de +21,4 pp sobre el modelo base en su suite privada de coding agéntico.
- Generación y revisión de kernels ML/GPU: el post-entrenamiento específico en sistemas ML/GPU y su capacidad de razonar sobre código de bajo nivel lo hacen adecuado para tareas de optimización y depuración de kernels en pipelines internos.
- Resolución de problemas matemáticos de competición: con un 42,2 % en MathArena APEX Shortlist (frente al 24,4 % del modelo base) y un 73 % en BeyondAIME, sirve para tutores o validadores de soluciones olímpicas en entornos educativos o de investigación.
- Análisis y verificación criptográfica: problemas de protocolos y primitivas con cadenas de razonamiento verificables por el evaluador; útil en auditorías técnicas y formación de equipos de seguridad.
- Procesamiento de documentos largos con instrucciones estrictas: su ventana de hasta 262k y su rendimiento en RULER 64k/128k permiten tareas de extracción y seguimiento de variables en contratos, informes o logs extensos con restricciones de formato.
- Servicio de inferencia local de alta velocidad en estación de trabajo: el autor reporta ~171 tokens/s por flujo en 2x RTX PRO 6000 Blackwell, lo que permite atender a un desarrollador o a un pequeño equipo con baja latencia.

## Benchmarks y rendimiento

| Benchmark | Descripcion | Stock NVFP4 | Mica-QFN-1.0 | Mica-QFN-1.1 preview |
|---|---|---:|---:|---:|
| MathArena APEX Shortlist (45) | Matematicas de frontera, lista de olimpiadas | 24,4 % | 42,2 % | 55,6 % |
| BeyondAIME (100) | Matematicas enteras de competicion | 69,0 % | 73,0 % | 75,0 % |
| Fresh2026 (131) | HMMT y ArXiv de finales de 2026 | 45,0 % | 46,6 % | 49,6 % |
| GPQA Diamond (198) | Ciencia nivel posgrado | 88,4 % | 85,9 % | 87,4 % |
| LiveCodeBench v6 (175) | Programacion competitiva reciente | 48,0 % | 44,0 % | 48,0 % |
| IFBench (300) | Seguimiento estricto de instrucciones | 70,7 % | 60,3 % | 59,3 % |
| Media macro de 6 benchmarks (949) | Promedio sin ponderar de los 6 anteriores | 57,6 % | 58,7 % | 62,5 % |
| RULER 64k/128k (12 subset) | Contexto largo, aguja y variables | 70,8 % | 68,3 % | — |
| Terminal-Bench 2.0 (19 tareas) | Tareas de shell y desarrollo en contenedor | 73,7 % | 68,4 % | — |

Suite privada devbench (326 intentos):

| Dominio | Stock NVFP4 | Mica-QFN-1.0 | Delta frente a Stock |
|---|---:|---:|---:|
| Total (326 intentos) | 53,5 % (mediana 30,7k tok) | 57,4 % (mediana 27,3k tok) | +3,9 pp (-11,1 % tok mediana) |
| Agentic Coding (28) | 60,7 % | 82,1 % | +21,4 pp |
| Cyber & Security (118) | 36,8 % | 42,4 % | +5,6 pp |
| Math & Reasoning (124) | 70,2 % | 70,2 % | 0,0 pp (-22 % tok mediana) |
| Cryptography (32) | 53,1 % | 53,1 % | 0,0 pp (-18,2 % tok) |
| ML / GPU Systems (24) | 41,7 % | 41,7 % | 0,0 pp (-7,9 % tok) |

El autor indica además los siguientes datos de rendimiento de inferencia: en 2x RTX PRO 6000 Blackwell con vLLM (NVFP4), aproximadamente 171 tokens/s en un solo flujo, entre 780 y 1.300 tokens/s en modo batch y unos 80 tokens/s por flujo bajo concurrencia intensa de contexto largo. Frente al modelo base, Mica-QFN-1.0 completa los 6 benchmarks públicos un 5,2 % más rápido de extremo a extremo con +1,1 pp de media macro.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repositorio ocupa 134,1 GB en safetensors y el formato es NVFP4, por lo que el despliegue requiere memoria suficiente para el reparto de pesos de un MoE de ~180B; el dato concreto de VRAM no se ha publicado.
- GPU recomendadas: el autor evalúa sobre 2x NVIDIA RTX PRO 6000 Blackwell con vLLM en NVFP4. No se han publicado pruebas en otras GPU.
- ¿Cabe en GPU de consumo? No disponible. No hay confirmación en la información proporcionada sobre RTX 4090, 5090 u otras.
- Opciones de despliegue: vLLM con NVFP4 es el backend reportado por el autor (tags `vllm`, `nvfp4`, `modelopt`). No se documentan otras opciones (llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput estimados: ~171 tok/s single-stream y 780-1.300 tok/s batched en 2x RTX PRO 6000 Blackwell con vLLM (NVFP4). Bajo concurrencia intensa de contexto largo, ~80 tok/s por flujo. El autor afirma una velocidad por flujo entre 1,5 y 2 veces superior a NemoChonk Nano (~36-55 tok/s) en condiciones similares.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento observado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mica-QFN-1.0 | ~180B totales, ~6B activos (MoE) | Hasta 262k | 58,7 % macro 6 benchmarks; 57,4 % devbench | qwen-community-license-1.0 | Hugging Face (nivvis) |
| Qwen3.8-Flash-Next-NVFP4 (Stock) | ~180B totales, ~6B activos (MoE) | Hasta 262k | 57,6 % macro 6 benchmarks; 53,5 % devbench | no disponible | Hugging Face (nvidia) |
| NemoChonk Nano | no disponible | no disponible | ~36-55 tok/s por flujo bajo concurrencia (referencia del autor) | no disponible | no disponible |
| Mistral 5 | no disponible | no disponible | no disponible; se cita su idea de actualización de estado de rango 2 | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se ha caracterizado en la model card; como todo modelo generativo, puede producir contenido incorrecto, especialmente en dominios fuera de su foco RLVR.
- Rendimiento inferior al base en algunas tareas: IFBench cae de 70,7 % a 60,3 %, LiveCodeBench v6 de 48,0 % a 44,0 %, GPQA Diamond de 88,4 % a 85,9 %, Terminal-Bench 2.0 de 73,7 % a 68,4 % y RULER 64k/128k de 70,8 % a 68,3 %. Son regresiones explícitas de la versión 1.0 frente a Stock.
- La versión 1.0 no incluye el puente LaTER; las cifras de la columna 1.1 preview provienen de un componente de 10,7 MB no incluido en los pesos actuales.
- Restricciones de licencia: la licencia es Qwen Community License 1.0 (`license: other`); conviene revisar los términos del uso comercial antes de desplegar. No hay confirmación en la información disponible de que permita uso comercial sin condiciones.
- Contexto: se cita desbordamiento a 262k en Stock en la suite Cyber & Security, lo que indica que las tareas muy largas pueden fallar si superan la ventana efectiva.
- Hardware: no hay datos de despliegue fuera de 2x RTX PRO 6000 Blackwell con vLLM en NVFP4; el resto de configuraciones no está probado.
- Idiomas soportados: no disponibles, no se puede asumir cobertura multilingüe fuera de inglés sin verificación.
- Alineación: el autor no reporta datos de RLHF/DPO generales, solo RLVR específico de dominios, por lo que la alineación general de instrucciones y seguridad no está garantizada.
- Repositorio: 104 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo nuevo y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nivvis/Mica-QFN-1.0
- Modelo base: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Paper Gated DeltaProduct: https://arxiv.org/abs/2502.10297
- Paper LaTER: https://arxiv.org/abs/2605.07315
- Paper Soft Thinking: https://arxiv.org/abs/2505.15778
