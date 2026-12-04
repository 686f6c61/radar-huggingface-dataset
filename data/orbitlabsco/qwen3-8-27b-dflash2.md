# OrbitLabsCo/Qwen3.8-27B-DFlash2

## Resumen

Qwen3.8-27B-DFlash2 es un modelo borrador (draft model) para decodificación especulativa, desarrollado por OrbitLabsCo y publicado también en el espejo z-lab. No es un modelo de lenguaje autónomo: se ejecuta dentro de un servidor de decodificación especulativa (SGLang o vLLM) y propone tokens que el modelo objetivo Qwen/Qwen3.8-27B verifica. Su función es acelerar la inferencia del modelo grande sin alterar la distribución de salida.

Técnicamente implementa DFlash 2, un esquema de block-diffusion drafting: predice un bloque completo de tokens en una sola pasada y conserva los mejores candidatos en cada posición, tras lo cual un selector ligero traza una ruta coherente entre ellos. Dos convoluciones dinámicas de dos tomas en el backbone evitan la degradación de la calidad del borrador hacia el final del bloque. La decodificación es sin pérdida (lossless): la salida greedy coincide exactamente con la del modelo objetivo y el muestreo preserva su distribución.

El checkpoint pesa 3,8 GB y contiene 1.924.404.480 parámetros reales según safetensors, muy por debajo de los 27B del modelo objetivo, lo que lo hace adecuado para acompañar a Qwen3.8-27B en despliegues de producción. Está publicado bajo licencia Apache 2.0 y su relevancia actual radica en que ofrece aceleraciones de hasta 3,43× en decodificación autoregresiva con concurrencia 1 sobre una NVIDIA H200.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Block-diffusion drafter con selector de ruta de candidatos y convoluciones dinámicas de dos tomas |
| Parámetros totales | 1.924.404.480 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo objetivo | Qwen/Qwen3.8-27B |
| Tamaño del repo | 3,8 GB |
| Librería | transformers |
| Motores compatibles | SGLang, vLLM |
| Algoritmo especulativo | DFLASH |

## Arquitectura y entrenamiento

DFlash 2 es un borrador basado en block diffusion: en lugar de generar tokens de uno en uno, predice un bloque entero de tokens en una única pasada y mantiene los mejores candidatos en cada posición del bloque. Un selector ligero recorre después esos candidatos para trazar una única ruta coherente. La innovación clave son las convoluciones dinámicas de dos tomas en el backbone, que evitan que la calidad del borrador decaiga hacia el final del bloque, un problema habitual en los drafters paralelos.

El modelo se entrena específicamente para el modelo objetivo Qwen3.8-27B, del que hereda la distribución que debe imitar. La decodificación resultante es sin pérdida: la salida greedy coincide exactamente con la del modelo objetivo y el muestreo preserva su distribución, de modo que la aceleración no introduce degradación de calidad. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa sobre Qwen3.8-27B.
- Predicción paralela de bloques completos de tokens en una sola pasada.
- Selección de ruta coherente entre candidatos por posición mediante un selector ligero.
- Decodificación sin pérdida: salida greedy idéntica al modelo objetivo y muestreo con la misma distribución.
- Integración con SGLang mediante `--speculative-algorithm DFLASH` y con vLLM mediante `method: dflash`.
- Soporte de bloques de especulación configurables (por defecto 8 tokens, 7 borradores por paso de verificación).
- No soporta tool calling, agentes, visión ni audio por sí mismo: esas capacidades dependen del modelo objetivo Qwen3.8-27B.
- Capacidades multilingües: no disponibles como dato propio; dependen del modelo objetivo.

## Casos de uso

- Aceleración de inferencia en producción: desplegar Qwen3.8-27B con DFlash 2 en SGLang o vLLM para reducir la latencia de decodificación hasta 3,43× con concurrencia 1, manteniendo exactamente la misma salida que el modelo objetivo.
- Servicio de razonamiento matemático: en tareas tipo GSM8K y MATH-500 el borrador alcanza longitudes de aceptación de 5,46 y 5,28 tokens respectivamente, lo que se traduce en 236,1 y 230,7 tok/s con concurrencia 1 en una H200.
- Generación de código en pipelines de CI/CD: con HumanEval y MBPP mostrando 214,6 y 226,9 tok/s a concurrencia 1, el modelo acelera la generación de parches y tests sin alterar el contenido producido por Qwen3.8-27B.
- Chat multi-turno de alta concurrencia: a concurrencia 32 mantiene 1.090,2 tok/s en MT-Bench (2,27× sobre autoregresivo), adecuado para servicios de atención al cliente con muchas sesiones simultáneas.
- Sustitución de MTP integrado: reemplazar el mecanismo MTP de siete tokens de Qwen3.8 por DFlash 2 para obtener mayores longitudes de aceptación en todas las tareas evaluadas (por ejemplo, 5,46 frente a 5,02 en GSM8K).
- Evaluación comparativa de drafters: usar el checkpoint como referencia para medir la eficacia de esquemas de decodificación especulativa frente a DSpark y MTP en un mismo hardware.
- Despliegue en clústeres con H200: el borrador de 1,9B parámetros añade una huella de memoria reducida (3,8 GB en safetensors) frente a los 27B del objetivo, permitiendo mantener alta concurrencia sin agotar VRAM.

## Benchmarks y rendimiento

Longitud de aceptación (media de tokens de completion dividida por pasos de verificación; mayor es mejor):

| Tarea | MTP | DSpark | DFlash 2 |
|---|---:|---:|---:|
| GSM8K | 5,02 | 4,36 | **5,46** |
| MATH-500 | 4,72 | 3,92 | **5,28** |
| HumanEval | 3,91 | 3,30 | **4,39** |
| MBPP | 3,99 | 3,51 | **4,79** |
| MT-Bench | 3,74 | 3,01 | **4,10** |

Throughput con concurrencia 1 (tok/s de salida y speedup frente a autoregresivo):

| Tarea | Autoregresivo | MTP | DSpark | DFlash 2 |
|---|---:|---:|---:|---:|
| GSM8K | 68,9 | 178,5 (2,59×) | 185,3 (2,69×) | **236,1 (3,43×)** |
| MATH-500 | 69,0 | 172,8 (2,51×) | 174,5 (2,53×) | **230,7 (3,34×)** |
| HumanEval | 69,0 | 151,9 (2,20×) | 159,9 (2,32×) | **214,6 (3,11×)** |
| MBPP | 69,0 | 153,1 (2,22×) | 163,3 (2,37×) | **226,9 (3,29×)** |
| MT-Bench | 68,9 | 134,9 (1,96×) | 137,6 (2,00×) | **184,0 (2,67×)** |

Throughput con concurrencia 8:

| Tarea | Autoregresivo | MTP | DSpark | DFlash 2 |
|---|---:|---:|---:|---:|
| GSM8K | 467,2 | 1.022,1 (2,19×) | 1.040,8 (2,23×) | **1.328,7 (2,84×)** |
| MATH-500 | 480,0 | 1.023,5 (2,13×) | 1.025,8 (2,14×) | **1.368,3 (2,85×)** |
| HumanEval | 483,4 | 934,2 (1,93×) | 956,5 (1,98×) | **1.291,5 (2,67×)** |
| MBPP | 478,0 | 938,1 (1,96×) | 974,1 (2,04×) | **1.328,0 (2,78×)** |
| MT-Bench | 480,5 | 835,2 (1,74×) | 802,3 (1,67×) | **1.090,2 (2,27×)** |

Throughput con concurrencia 32:

| Tarea | Autoregresivo | MTP | DSpark | DFlash 2 |
|---|---:|---:|---:|---:|
| GSM8K | 1.329,8 | 1.381,1 (1,04×) | 1.506,5 (1,13×) | **1.922,5 (1,45×)** |
| MATH-500 | 1.505,8 | 1.415,6 (0,94×) | 1.429,0 (0,95×) | **1.951,8 (1,30×)** |
| HumanEval | 1.546,5 | 1.296,8 (0,84×) | 1.330,1 (0,86×) | **1.799,0 (1,16×)** |
| MBPP | 1.507,7 | 1.314,9 (0,87×) | 1.361,3 (0,90×) | **1.886,8 (1,25×)** |
| MT-Bench | 1.507,4 | 1.159,7 (0,77×) | 1.115,5 (0,74×) | **1.525,3 (1,01×)** |

Condiciones de evaluación: SGLang sobre una NVIDIA H200, FlashAttention 3 para atención del objetivo y del borrador, tamaño de bloque 8 (7 tokens borrador por paso de verificación), parámetros de muestreo recomendados por Qwen3.8 (temperatura 1,0, top-p 0,95, top-k 20), esfuerzo de razonamiento `xhigh` y máximo de 4096 tokens nuevos.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 3,8 GB en safetensors (1,92B parámetros), adicionales a la memoria requerida por Qwen3.8-27B.
- GPU de referencia en la evaluación: NVIDIA H200, con FlashAttention 3 para atención del objetivo y del borrador.
- GPU recomendadas: H200 para el rendimiento publicado; H100 y A100 como alternativas previsibles para el modelo objetivo, aunque no se han publicado cifras en esas GPUs.
- Viabilidad en GPU de consumo: no confirmada en la información disponible; el borrador en sí es pequeño, pero el modelo objetivo de 27B condiciona el requisito total de VRAM.
- Opciones de despliegue: SGLang (`--speculative-algorithm DFLASH --speculative-draft-model-path`) y vLLM (`--speculative-config` con `method: dflash`).
- Configuración por defecto: 8 tokens de bloque especulativo en SGLang, 7 tokens especulativos en vLLM.
- Throughput y latencia: 236,1 tok/s en GSM8K a concurrencia 1 y 1.922,5 tok/s a concurrencia 32 sobre H200 (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Longitud de aceptación (GSM8K) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen3.8-27B-DFlash2 | Block-diffusion drafter | 1,92B | 5,46 | Apache 2.0 | Hugging Face (OrbitLabsCo y z-lab) |
| MTP integrado de Qwen3.8 | Predicción multi-token | No disponible | 5,02 | La del modelo objetivo | Integrado en Qwen3.8-27B |
| RadixArk/Qwen3.8-27B-DSpark | Drafter comunitario | No disponible | 4,36 | No disponible | Hugging Face |
| Decodificación autoregresiva | Sin especulación | 27B (objetivo) | 1,00 (referencia) | La del modelo objetivo | Cualquier motor estándar |

DFlash 2 supera a MTP y DSpark en longitud de aceptación en las cinco tareas evaluadas y mantiene la ventaja de throughput en concurrencias 1, 8 y 32, siendo el único de los tres que no cae por debajo del autoregresivo en MT-Bench a concurrencia 32 (1,01× frente a 0,77× y 0,74×).

## Limitaciones y advertencias

- No es un modelo autónomo: requiere Qwen/Qwen3.8-27B y un servidor de decodificación especulativa (SGLang o vLLM); la inferencia directa con transformers está marcada como no soportada (`inference: false`).
- Solo es válido para el modelo objetivo Qwen3.8-27B; no puede reutilizarse con otros modelos sin reentrenamiento.
- El rendimiento publicado se midió exclusivamente en una NVIDIA H200 con FlashAttention 3; no hay datos para otras GPUs ni para cuantizaciones.
- A concurrencia 32 el speedup se reduce drásticamente (1,01×–1,45×) y en MT-Bench queda prácticamente en paridad con el autoregresivo.
- No se dispone de información sobre sesgos, tasas de alucinación ni cobertura idiomática propia; estos aspectos dependen del modelo objetivo.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue está condicionado por la licencia y los términos de Qwen3.8-27B.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados.
- La versión de vLLM necesaria se instala desde un PR concreto (`refs/pull/52816/head`), lo que implica riesgo de inestabilidad en producción.

## Enlaces

- Hugging Face (OrbitLabsCo): https://huggingface.co/OrbitLabsCo/Qwen3.8-27B-DFlash2
- Hugging Face (espejo z-lab): https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.8-27B
- Blog de DFlash 2: https://inco.ai/blog/dflash2/
- GitHub de DFlash: https://github.com/z-lab/dflash
- Drafter DSpark comparado: https://huggingface.co/RadixArk/Qwen3.8-27B-DSpark
- SGLang: https://github.com/sgl-project/sglang
- vLLM (PR de soporte): https://github.com/vllm-project/vllm/pull/52816
