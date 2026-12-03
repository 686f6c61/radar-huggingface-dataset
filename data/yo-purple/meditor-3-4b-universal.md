# Yo-Purple/Meditor-3-4B-Universal

## Resumen

Meditor-3-4B-Universal es una compilación en formato GGUF del sistema Meditor-3-4B-MoE, desarrollado por el autor independiente Yo-Purple. El modelo parte del backbone denso Qwen3-4B (4.164.938.240 parámetros) y le superpone una arquitectura de mezcla de expertos (MoE) propietaria denominada `k2-horizon`, pensada para ejecutarse sin dependencias externas en `llama.cpp`, LM Studio, KoboldCpp y Ollama. El objetivo declarado es trasladar el comportamiento del MoE nativo a un checkpoint portable de un solo archivo que funcione en cualquier runtime local compatible con GGUF.

La innovación principal reside en conservar el FFN denso de Qwen3-4B como experto compartido (`d_ff=9728`) y añadir ocho expertos especialistas enrutados de pequeño tamaño (`d_ff=64`) con enrutamiento softmax normalizado top-2 por token. Los pesos de estos expertos se destilan a partir de los LoRA nativos y del `PromptRouter` del modelo original. El resultado es un MoE de 4.16B parámetros totales con un subconjunto activo por token cercano al del modelo denso base (4.04B–4.07B en el MoE nativo).

Su relevancia actual radica en que ofrece un artefacto autónomo y cuantizable para despliegue local, con licencia Apache 2.0 y compatibilidad con las herramientas estándar de inferencia. No obstante, conviene señalar que las métricas publicadas (7.31/10 en UniBench-100, 69 % de pass rate) corresponden al modelo nativo Meditor-3-4B-MoE, no a esta compilación GGUF, que es una aproximación top-2 del mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`k2-horizon`): FFN denso Qwen3-4B como experto compartido + 8 expertos enrutados (`d_ff=64`), top-2 softmax normalizado por token |
| Parametros totales | 4.164.938.240 (4,16B) |
| Parametros activos | No disponible (el MoE nativo reporta 4,04B–4,07B activos; no se especifica para esta compilación GGUF) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (según la tabla de la model card) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, LM Studio, KoboldCpp, Ollama); el repo incluye también safetensors según metadatos |
| Modelo base | Qwen/Qwen3-4B, Yo-Purple/Meditor-3-4B-MoE |
| Tamaño del repositorio | 110,6 GB |
| Descargas | 17.049 |
| Likes | 1 |

## Arquitectura y entrenamiento

La arquitectura `k2-horizon` es una variante de mezcla de expertos construida sobre el transformer de Qwen3-4B. Cada capa conserva intacto el FFN denso original de Qwen3-4B como experto compartido, con dimensión intermedia `d_ff=9728`, y añade ocho expertos especialistas enrutados de dimensión reducida `d_ff=64`. El enrutamiento se realiza mediante softmax normalizado con selección top-2 por token. Los pesos de los expertos enrutados se obtienen por destilación a partir de los LoRA nativos y del `PromptRouter` del modelo Meditor-3-4B-MoE original.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la documentación proporcionada. La model card tampoco detalla innovaciones adicionales como decodificación especulativa o atención lineal. El proceso de compilación a GGUF se presenta como una aproximación top-2 del sistema MoE nativo, orientada a portabilidad y ejecución local sin dependencias.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del backbone Qwen3-4B.
- Razonamiento de múltiples pasos y síntesis abierta, evaluado en el suite UniBench-100 (100 preguntas abiertas en 10 dominios cognitivos).
- Enrutamiento dinámico de prompts mediante el mecanismo de expertos (en el modelo nativo, vía `PromptRouter`; en esta compilación, aproximado por enrutamiento top-2 por token).
- Ejecución local en runtimes GGUF estándar (llama.cpp, LM Studio, KoboldCpp, Ollama) sin dependencias externas.
- Soporte de cuantización a Q8_0 y Q4_K_M para reducir huella de VRAM.
- Capacidad multilingüe: limitada al inglés según los metadatos del modelo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- **Prototipado local de asistentes conversacionales**: el modelo puede desplegarse en LM Studio u Ollama para iterar sobre prompts y flujos conversacionales sin depender de APIs externas, gracias a su formato GGUF autónomo y a la licencia Apache 2.0.
- **Evaluación de arquitecturas MoE en entornos de investigación**: sirve como banco de pruebas para estudiar el efecto de la destilación de expertos y del enrutamiento top-2 sobre un backbone denso conocido (Qwen3-4B), comparando el comportamiento del MoE compilado frente al denso original.
- **Generación de texto en estaciones de trabajo con GPU de consumo**: las cuantizaciones Q4_K_M y Q8_0 permiten ejecutar el modelo en GPUs consumer, lo que facilita tareas de generación de borradores, resúmenes y reescritura en local.
- **Síntesis abierta en dominios cognitivos diversos**: el suite UniBench-100 cubre 10 dominios, por lo que el modelo puede emplearse en tareas de respuesta abierta y generación de contenido exploratorio donde no se requiera precisión verificada.
- **Integración en pipelines de CI/CD para pruebas de regresión de LLM**: al ser un GGUF reproducible y ejecutable con llama.cpp, puede incorporarse a suites automatizadas que verifiquen el comportamiento del modelo ante cambios de prompt o de cuantización.
- **Despliegue en entornos sin conectividad**: su naturaleza standalone y la ausencia de dependencias externas lo hacen adecuado para escenarios air-gapped donde se necesite generación de texto en inglés con recursos limitados.
- **Educación y divulgación sobre MoE**: la estructura de experto compartido más ocho expertos enrutados de pequeño tamaño es un caso didáctico útil para explicar el enrutamiento top-2 y la destilación de expertos en un modelo de 4B.

## Benchmarks y rendimiento

Los únicos datos publicados en el model-index corresponden al modelo nativo Meditor-3-4B-MoE, no a esta compilación GGUF. Se presentan tal cual, con la advertencia de que el autor los declara como referencia del modelo fuente y no están verificados.

| Benchmark | Métrica | Valor | Verificado |
|---|---|---|---|
| UniBench-100 (Meditor-3-4B-MoE nativo) | Mean score (/10) | 7,31 | No |
| UniBench-100 (Meditor-3-4B-MoE nativo) | Pass rate (≥6,0) | 69 % | No |

La model card incluye además una comparativa entre generaciones del propio proyecto Meditor evaluadas con UniBench-100 (100 preguntas abiertas, 10 dominios, umbral de aprobado ≥6,0, juez `gemini-3.8-flash`):

| Rank (de 36) | Modelo | Media (/10) | Pass rate | Unique solve rate | Velocidad eval. |
|---|---|---|---|---|---|
| #1 | Meditor-3-4B-MoE (nativo) | 7,31 | 69,0 % | 7,0 % | 35,7 tok/s |
| #2 | Meditor-3 prior uncontested (BF16) | 4,62 | 30,0 % | 1,0 % | 35,7 tok/s |
| #11 | Meditor-2 Universal (BF16) | 4,12 | 22,0 % | 0,0 % | 27,5 tok/s |
| #18 | Meditor-2 Universal (Q4_K_M) | 4,00 | 18,0 % | 0,0 % | 141,2 tok/s |
| #30 | Meditor-1 Universal (BF16) | 2,42 | 1,0 % | 0,0 % | 163,4 tok/s |

No se han publicado resultados de benchmarks específicos para esta compilación GGUF (Meditor-3-4B-Universal) en la información disponible. Tampoco hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- **VRAM estimada**: entre 4,37 y 5,95 GiB según la cuantización (Q4_K_M en el extremo inferior, Q8_0/BF16 en el superior), según la tabla de la model card. El MoE nativo reporta un pico de 5,43 GiB en configuración `bf16_low_vram`.
- **GPU recomendadas**: no se especifican modelos concretos en la documentación. Por huella de VRAM, el modelo es apto para GPUs consumer con 6–8 GB o más (por ejemplo, RTX 3060, RTX 4060, RTX 4070) en cuantizaciones Q4_K_M y Q8_0.
- **Cabe en GPU consumer**: sí, en cuantizaciones Q4_K_M y Q8_0, dado el rango de 4,37–5,95 GiB.
- **Opciones de despliegue**: llama.cpp, LM Studio, KoboldCpp y Ollama, según la model card. No se mencionan vLLM ni TGI.
- **Latencia y throughput**: no se publican cifras para esta compilación GGUF. La model card reporta 35,7 tok/s para el MoE nativo en la evaluación UniBench-100, pero no es trasladable directamente a este artefacto.

## Comparativa con modelos similares

No se dispone de comparativas con modelos externos al proyecto Meditor en la información proporcionada. La model card solo compara entre generaciones del propio proyecto (Meditor 1, 2 y 3). Se indica a continuación esa comparación interna como referencia, ya que no hay datos de alternativas de la misma categoría (MoE de ~4B sobre Qwen3-4B).

| Modelo | Backbone | Params (total / activo) | UniBench-100 (/10) | Pass rate | VRAM | Licencia |
|---|---|---|---|---|---|---|
| Meditor-3-4B-Universal (este) | Qwen3-4B (`k2-horizon`) | 4,16B / no disponible | 7,31 (nativo, no verificado) | 69 % (nativo) | 4,37–5,95 GiB | Apache 2.0 |
| Meditor-3-4B-MoE (nativo) | Qwen3-4B (`meditor3`) | 4,16B / 4,04B–4,07B | 7,31 | 69,0 % | 5,43 GiB pico | Apache 2.0 (según repo base) |
| Meditor-2-3.4B-Universal | SmolLM2-1.7B | 3,41B / 1,83B | 4,12 | 22,0 % | 6,38 GB | No disponible |
| Meditor-1-500M-Universal | Qwen2.5-0.5B | 0,49B / 0,49B | 2,42 | 1,0 % | 0,93 GB | No disponible |

Comparativa con alternativas externas (Qwen3-4B denso, otros MoE de ~4B): no disponible en la información proporcionada.

## Limitaciones y advertencias

- **Benchmarks no verificados y no aplicables directamente**: los 7,31/10 y el 69 % de pass rate se midieron sobre el modelo nativo Meditor-3-4B-MoE, no sobre esta compilación GGUF. El autor la describe explícitamente como una aproximación top-2 del sistema nativo, por lo que el rendimiento real de este artefacto puede diferir.
- **Riesgo de alucinación**: no se documentan evaluaciones de factualidad. Al ser un modelo de 4B orientado a síntesis abierta, es esperable un riesgo de alucinación en tareas de precisión, aunque no se cuantifica.
- **Limitación de idioma**: los metadatos declaran únicamente inglés (`en`). No hay evidencia de soporte multilingüe, incluido el castellano.
- **Contexto no especificado**: no se publica la longitud de contexto soportada, lo que impide planificar casos de uso con ventanas largas.
- **Sesgos**: no se documentan análisis de sesgos. El modelo hereda los sesgos del backbone Qwen3-4B y del dataset de destilación, no descrito.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-4B y de los pesos destilados, ya que la model card no detalla la procedencia completa del dataset de entrenamiento de los expertos.
- **Madurez del proyecto**: el modelo tiene 1 like y 17.049 descargas, con una model card que incluye peticiones explícitas de interacción por parte del autor. Es un proyecto individual sin validación independiente.
- **Compatibilidad de runtime**: la arquitectura `k2-horizon` es propietaria; la portabilidad depende de que el runtime GGUF soporte esta variante MoE concreta (experto compartido más expertos enrutados top-2), lo que puede limitar el soporte en herramientas distintas de las mencionadas.
- **Tamaño del repositorio**: 110,6 GB, lo que implica un coste de almacenamiento y descarga considerable para un modelo de 4B, probablemente por incluir múltiples cuantizaciones y pesos en safetensors.

## Enlaces

- [Hugging Face: Yo-Purple/Meditor-3-4B-Universal](https://huggingface.co/Yo-Purple/Meditor-3-4B-Universal)
- [Modelo base MoE nativo: Yo-Purple/Meditor-3-4B-MoE](https://huggingface.co/Yo-Purple/Meditor-3-4B-MoE)
- [Backbone: Qwen/Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B)
- [Meditor-1-2.2B-A500M-MoE](https://huggingface.co/Yo-Purple/Meditor-1-2.2B-A500M-MoE)
- [Meditor-1-500M-Universal](https://huggingface.co/Yo-Purple/Meditor-1-500M-Universal)
- [Meditor-2-3.4B-A1.8B-HMoE](https://huggingface.co/Yo-Purple/Meditor-2-3.4B-A1.8B-HMoE)
- [Meditor-2-3.4B-Universal](https://huggingface.co/Yo-Purple/Meditor-2-3.4B-Universal)

No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
