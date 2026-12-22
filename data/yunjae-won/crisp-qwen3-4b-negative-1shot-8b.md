# yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-8B

## Resumen

CRISP-Qwen3-4B-Negative-1Shot-8B es un modelo de generacion de texto obtenido mediante ajuste fino por destilacion de conocimiento sobre Qwen3-4B, el modelo denso de 4.022 millones de parametros de la familia Qwen3 desarrollada por Alibaba. El modelo forma parte de la coleccion CRISP (Contrastive Rewards from Instruction-Steered Policies) del autor yunjae-won, asociada al articulo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (ICLR 2027, arXiv:2612.15491).

El problema que aborda es el ajuste de modelos pequenos de razonamiento matematico mediante recompensas contrastivas: en lugar de usar una unica politica de referencia, compara Qwen3-14B bajo un prompt matematico estandar (numerador) frente a Qwen3-8B con un prompt negativamente sesgado que incluye un ejemplo resuelto con un enfoque invalido (denominador). El estudiante es Qwen3-4B y el entrenamiento se realizo sobre el split de matematicas de OpenThoughts (30.000 problemas), con coeficiente KL beta = 1 y 50 pasos de entrenamiento.

Su relevancia radica en que demuestra que un profesor "peor" pero fiable puede mejorar la senal de destilacion contrastiva en modelos pequenos, alcanzando un Accuracy@12 medio del 30,67% en el checkpoint step-50 sobre un conjunto de evaluacion de competicion (AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion GGUF/AWQ no publicada) |
| Idiomas soportados | No disponibles (heredados de Qwen3-4B) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 24,1 GB |
| Modelo base | Qwen/Qwen3-4B |
| Metodo de entrenamiento | Destilacion contrastiva Negative-1Shot (8B) |
| Checkpoints | main = step-50; tags step-10 a step-50 cada 10 pasos |
| Dataset de entrenamiento | yunjae-won/openthoughts_math_30k_opsd_split |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 4.022 millones de parametros de la familia Qwen3. Sobre esa base se aplica un ajuste fino por destilacion de conocimiento guiada por recompensa contrastiva, sin cambios estructurales en la arquitectura. El articulo asociado (arXiv:2612.15491) propone el metodo CRISP: la recompensa se define como una razon entre dos politicas de referencia, donde el numerador es Qwen3-14B evaluado con el prompt matematico estandar y el denominador es Qwen3-8B evaluado con un prompt negativamente sesgado que incluye un ejemplo resuelto que comienza con un enfoque invalido. La variante "Negative-1Shot (8B)" indica que el profesor negativo es Qwen3-8B y que se usa un unico ejemplo negativo en el prompt de referencia.

El entrenamiento se realizo sobre el split de matematicas de OpenThoughts (30.000 problemas) con un coeficiente de regularizacion KL beta = 1 durante 50 pasos. Se publican checkpoints intermedios cada 10 pasos (step-10 a step-50), y `main` apunta a step-50. La evaluacion se realizo con el modo de pensamiento desactivado, muestreando 12 completaciones por problema con temperatura 1,0 y top-p 1,0, sin corte top-k y con un limite de 16.384 tokens nuevos por generacion. No se documenta en la informacion disponible el uso de RLHF, DPO ni otras tecnicas adicionales.

## Capacidades

- Generacion de texto en modo conversacional (pipeline text-generation, tags conversational).
- Razonamiento matematico orientado a problemas de competicion (AMC, AIME, HMMT).
- Resolucion de problemas paso a paso, con el modo de pensamiento desactivado en la evaluacion reportada.
- Destilacion de conocimiento desde modelos mayores (Qwen3-14B como profesor positivo y Qwen3-8B como profesor negativo).
- Compatibilidad con text-generation-inference y endpoints compatibles (tags endpoints_compatible).
- Capacidades multilingues: no disponibles en la informacion proporcionada (heredadas de Qwen3-4B, pero no documentadas aqui).
- Tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente; el modelo esta orientado a matematicas.

## Casos de uso

- Evaluacion de investigacion en destilacion contrastiva: el modelo sirve como referencia reproducible para comparar el metodo Negative-1Shot (8B) frente a otras variantes de CRISP, dado que se publican checkpoints cada 10 pasos y una metrica agregada (Accuracy@12 medio del 30,67% en step-50).
- Resolucion de problemas matematicos de competicion en entornos educativos: el modelo esta especializado en problemas estilo AMC/AIME/HMMT y puede usarse para generar soluciones paso a paso en plataformas de practica, aunque su tamano de 4B limita la fiabilidad en problemas muy largos.
- Generacion de datos sinteticos de matematicas: al estar ajustado sobre OpenThoughts math (30.000 problemas), puede emplearse para producir trazas de razonamiento que alimenten pipelines de entrenamiento de modelos mayores o de destilacion inversa.
- Prototipado rapido de asistentes matematicos en local: con 4B parametros y pesos safetensors, es viable ejecutarlo en GPUs de consumo (por ejemplo RTX 4090) para iterar sobre prompts y evaluar el efecto del modo de pensamiento sin depender de APIs.
- Investigacion sobre profesores negativos: el modelo permite reproducir el efecto de usar un profesor negativamente sesgado (Qwen3-8B con ejemplo invalido) frente a un profesor positivo (Qwen3-14B), util para estudiar senales de recompensa en destilacion.
- Benchmarking de tecnicas de ajuste fino: al publicar checkpoints intermedios (step-10 a step-50) y una receta concreta (beta = 1, 50 pasos), sirve como linea base para comparar metodos de destilacion en modelos de 4B.
- Integracion en pipelines de text-generation-inference: los tags indican compatibilidad con TGI y endpoints, lo que permite desplegarlo detras de una API compatible con OpenAI para pruebas internas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy@12 medio (step-50) | 30,67% |
| Conjuntos de evaluacion | AMC23, AIME24, AIME25, HMMT25 febrero, HMMT25 noviembre |
| Configuracion de evaluacion | Modo de pensamiento desactivado, 12 muestras por problema, temperatura 1,0, top-p 1,0, sin top-k, limite de 16.384 tokens nuevos |

No se han publicado resultados desagregados por conjunto de evaluacion ni comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8-9 GB en precision bf16/fp16 para los 4.022 millones de parametros mas overhead de activaciones y cache KV; aproximadamente 3-5 GB con cuantizacion de 4 bits (no publicada oficialmente, pero aplicable con herramientas estandar sobre safetensors).
- GPU recomendadas: A100 40GB, H100 80GB o L40S para despliegue en produccion con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y, con cuantizacion de 4 bits, en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag text-generation-inference y endpoints_compatible); llama.cpp, Ollama o vLLM no estan documentados en la informacion disponible, aunque al ser un Qwen3-4B estandar son compatibles en la practica.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Negative-1Shot-8B | 4B (denso) | No disponible | Accuracy@12 medio 30,67% (step-50) | No disponible | Hugging Face (yunjae-won) |
| Qwen/Qwen3-4B | 4B (denso) | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (Qwen) |
| Otras variantes CRISP sobre Qwen3-4B | 4B (denso) | No disponible | No disponible | No disponible | Coleccion CRISP en Hugging Face |

La comparacion cuantitativa con Qwen3-4B base u otras variantes CRISP no esta disponible en la informacion proporcionada; solo se reporta el Accuracy@12 medio del 30,67% para el checkpoint step-50 de este modelo.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse en el repositorio antes de desplegar en produccion.
- Idiomas no documentados: aunque hereda el soporte multilingue de Qwen3-4B, la model card no lo especifica y el ajuste se realizo exclusivamente sobre datos de matematicas en el split de OpenThoughts.
- Especializacion estrecha: el ajuste se limita a 30.000 problemas de matematicas y 50 pasos de entrenamiento; el rendimiento fuera de dominios matematicos puede degradarse respecto al modelo base.
- Riesgo de alucinacion: como todo modelo de 4B orientado a razonamiento, puede producir cadenas de razonamiento plausibles pero incorrectas, especialmente con el modo de pensamiento desactivado.
- Evaluacion con modo de pensamiento desactivado: el 30,67% de Accuracy@12 se obtuvo sin modo de pensamiento; el rendimiento con modo de pensamiento activado no esta reportado.
- Sin datos de sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Repositorio de 24,1 GB: incluye multiples checkpoints (step-10 a step-50), lo que incrementa el coste de descarga y almacenamiento.
- Cero descargas y cero likes en el momento de la consulta: modelo muy reciente (creado el 22 de diciembre de 2026) sin validacion comunitaria.
- Articulo asociado con fecha ICLR 2027 y arXiv:2612.15491: conviene verificar la disponibilidad y revision del articulo antes de citarlo como referencia estable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-8B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-8B/tree/step-50
- Articulo: https://arxiv.org/abs/2612.15491
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
