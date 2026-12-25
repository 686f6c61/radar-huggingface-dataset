# yunjae-won/CRISP-Qwen3-4B-OPD

## Resumen

CRISP-Qwen3-4B-OPD es un fine-tune de Qwen/Qwen3-4B entrenado por el autor yunjae-won mediante destilación on-policy (OPD, on-policy distillation) orientada a razonamiento matemático. El modelo estudiantes de 4.022 millones de parámetros minimiza la divergencia KL inversa respecto a un profesor Qwen3-14B sobre prefijos muestreados de su propia política, siguiendo la formulación de Lu y Thinking Machines Lab (2025) implementada en el artículo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (ICLR 2027).

El entrenamiento se realizó sobre el split matemático de OpenThoughts (`yunjae-won/openthoughts_math_30k_opsd_split`) durante 100 pasos con coeficiente KL β = 1. El checkpoint por defecto es `step-90`, con tags disponibles cada 10 pasos entre `step-10` y `step-100`.

Es relevante porque propone una receta concreta de destilación on-policy para transferir capacidades matemáticas de un profesor de 14B a un estudiante de 4B sin supervisión de trayectorias completas, y publica el resultado (Accuracy@12 medio del 26,64 % en el paso 90 sobre cinco benchmarks de competición) junto con los checkpoints intermedios para reproducibilidad. El modelo está orientado a generación de texto y razonamiento matemático, no a visión ni audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, base Qwen/Qwen3-4B); detalles internos no disponibles |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; la evaluacion usa hasta 16.384 tokens nuevos de generacion |
| Tipos de cuantizacion | No disponible en la model card; los pesos se publican en safetensors |
| Idiomas soportados | No disponibles (no declarados en el Hub) |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer decoder-only de 4.022 millones de parámetros, y se afina por destilación on-policy (OPD). En cada paso, el estudiante genera prefijos desde su propia política y minimiza la divergencia KL inversa hacia las predicciones del profesor Qwen3-14B en esos prefijos. Las políticas de recompensa declaradas son Qwen3-14B (numerador) y Qwen3-4B (denominador), con β = 1, 100 pasos de entrenamiento y el dataset `yunjae-won/openthoughts_math_30k_opsd_split` (split matemático de OpenThoughts).

El artículo asociado (Won, Hwang, Seo y Oh, arXiv:2612.15491) propone una variante de destilación contrastiva con profesores peores fiables ("reliable worse teachers"), aplicada aquí como receta OPD. El checkpoint por defecto es `step-90`; la evaluación se realizó con el modo de pensamiento desactivado y 12 muestras por problema a temperatura 1,0 y top-p 1,0, sin cutoff de top-k y con límite de 16.384 tokens nuevos.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento matematico orientado a problemas de competicion (AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre).
- Destilacion de trazas de razonamiento del profesor Qwen3-14B, incluyendo el modo de pensamiento de la familia Qwen3 (la evaluacion se hizo con thinking desactivado, pero el modelo deriva de Qwen3-4B).
- Compatibilidad con text-generation-inference y endpoints compatibles (tags `text-generation-inference` y `endpoints_compatible`).
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Resolucion de problemas de matematicas de competicion: el modelo esta entrenado y evaluado especificamente en AMC23, AIME y HMMT, por lo que puede usarse como generador de soluciones candidatas con muestreo multiple (por ejemplo, 12 muestras por problema y seleccion por mayoria o verificador).
- Generacion de datos sinteticos de razonamiento matematico: al ser un estudiante de 4B destilado de Qwen3-14B, sirve para producir trazas de solucion a bajo coste computacional en pipelines de aumento de datos.
- Linea base de investigacion en destilacion: los checkpoints intermedios (`step-10` a `step-100`) permiten estudiar la evolucion de la Accuracy@12 durante el entrenamiento OPD y comparar con otras recetas.
- Tutoria matematica en entornos educativos: el modelo puede descomponer problemas en pasos y explicar soluciones en formato conversacional, aprovechando la ventana de generacion de hasta 16.384 tokens.
- Evaluacion y benchmarking en entornos de investigacion: puede integrarse con text-generation-inference para reproducir la evaluacion Accuracy@12 descrita en la model card.
- Inferencia en hardware de gama media: con 4B parametros, es viable desplegarlo en GPUs de consumo para tareas de matematicas y razonamiento en produccion ligera, aunque las cuantizaciones concretas no estan publicadas.

## Benchmarks y rendimiento

La model card solo publica la metrica agregada de evaluacion: Accuracy@12 medio del 26,64 % en el paso 90 sobre AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre (thinking desactivado, temperatura 1,0, top-p 1,0, sin top-k, limite de 16.384 tokens nuevos). No se desglosan resultados por benchmark ni se publican comparaciones con modelos similares en la informacion disponible.

| Metrica | Valor |
|---|---|
| Accuracy@12 medio (paso 90) | 26,64 % |
| Benchmarks incluidos | AMC23, AIME24, AIME25, HMMT25 febrero, HMMT25 noviembre |
| Modo de evaluacion | Thinking desactivado, temp 1,0, top-p 1,0, sin top-k, 16.384 tokens nuevos |
| Desglose por benchmark | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por tamano de pesos (4.022 millones de parametros), en precisión completa (bf16) el modelo ocupa aproximadamente 8 GB de pesos, de modo que cabe en GPUs de consumo con al menos 12-16 GB de VRAM (estimacion derivada del numero de parametros, no publicada por el autor).
- GPU recomendadas: no disponible en la model card; el tamano de 4B es compatible con GPUs de consumo como RTX 4090 (estimacion derivada, no confirmada por el autor).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles (tag `endpoints_compatible`). No se declaran conversiones a GGUF, llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.
- Nota: el tamano del repositorio en el Hub es de 80,5 GB, coherente con multiples checkpoints publicados (`step-10` a `step-100`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-OPD | 4.022 millones | No disponible | Accuracy@12 medio 26,64 % (paso 90) | No disponible | Hugging Face (yunjae-won) |
| Qwen3-4B (modelo base) | No disponible en la informacion | No disponible | No disponible | No disponible | Hugging Face (Qwen) |
| Qwen3-14B (profesor) | No disponible en la informacion | No disponible | No disponible | No disponible | Hugging Face (Qwen) |

No se dispone de resultados de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa directa.

## Limitaciones y advertencias

- La licencia no esta declarada en el Hub ni en la model card: antes de uso comercial es imprescindible verificar los terminos del modelo base Qwen/Qwen3-4B y contactar con el autor.
- No se declaran idiomas soportados; el entrenamiento se realizo sobre un dataset matematico en ingles (OpenThoughts), por lo que el rendimiento en castellano no esta garantizado.
- La evaluacion se realizo con el modo de pensamiento desactivado; el comportamiento con thinking activado no esta documentado.
- La metrica publicada es Accuracy@12 medio con 12 muestras por problema, no accuracy top-1; no debe interpretarse como precision de una sola pasada.
- El modelo esta especializado en matematicas: no hay evidencia de rendimiento en codigo, tool calling, agentes ni tareas generales.
- Riesgo de alucinacion inherente a modelos de 4B destilados; se recomienda verificacion de soluciones en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El checkpoint por defecto es `step-90` y `main` apunta a el; si se necesita otro paso, debe referenciarse el tag correspondiente.
- El tag `arxiv:2612.15491` y la referencia a ICLR 2027 deben tratarse como informacion del autor; no se ha verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-OPD
- Checkpoint step-90: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-OPD/tree/step-90
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Articulo: https://arxiv.org/abs/2612.15491
- Blog de on-policy distillation (Thinking Machines Lab): https://thinkingmachines.ai/blog/on-policy-distillation/
- DOI Lu y Thinking Machines Lab (2025): https://doi.org/10.64434/tml.20251026
- OpenThoughts: https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k
