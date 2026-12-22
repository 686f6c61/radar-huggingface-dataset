# yunjae-won/CRISP-Qwen3-4B-Self-Contrast-Solution

## Resumen

CRISP-Qwen3-4B-Self-Contrast-Solution es un ajuste fino (fine-tuning) del modelo Qwen3-4B de Alibaba, publicado por el usuario yunjae-won en Hugging Face. Se trata de un modelo de generacion de texto orientado a matematicas, entrenado mediante destilacion de conocimiento contrastiva con un esquema denominado Self-Contrast (solution), descrito en el articulo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491, ICLR 2027).

El metodo utiliza el propio Qwen3-4B como profesor y alumno: el modelo puntua cada finalizacion del estudiante con y sin la solucion de referencia, y la recompensa mide el incremento en la probabilidad logaritmica de los tokens cuando la pista esta disponible. El ajuste se realizo sobre el split de matematicas de OpenThoughts (30.000 ejemplos) durante 100 pasos con un coeficiente KL de 5, y el checkpoint publicado (step-50) reporta una precision media Accuracy@12 del 25,24 % en un conjunto de problemas de competicion.

Su relevancia radica en que demuestra un esquema de destilacion auto-contrastiva que no requiere un profesor de mayor tamano, lo que reduce costes de entrenamiento y permite mejorar el razonamiento matematico de un modelo de 4.000 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B |
| Metodo de entrenamiento | Self-Contrast (solution), destilacion contrastiva |
| Coeficiente KL (beta) | 5 |
| Pasos de entrenamiento | 100 |
| Checkpoint publicado | step-50 (rama main) |
| Dataset | yunjae-won/openthoughts_math_30k_opsd_split |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura transformer de Qwen3-4B, con 4.022.468.096 parametros, y se obtiene mediante un ajuste fino supervisado por recompensa contrastiva. El profesor y el alumno son el mismo modelo (Qwen3-4B): para cada finalizacion generada por el estudiante, se calcula la probabilidad logaritmica de los tokens con la solucion de referencia disponible y sin ella, y la diferencia se emplea como senal de recompensa. Este esquema, denominado Self-Contrast (solution), evita depender de un profesor de mayor capacidad.

El entrenamiento se llevo a cabo sobre el split de matematicas de OpenThoughts (30.000 ejemplos) durante 100 pasos, con un coeficiente de regularizacion KL (beta) de 5. Se publican checkpoints cada 10 pasos (step-10 a step-100), y la rama main apunta a step-50, que es el checkpoint reportado en la Tabla 3 del articulo. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, compatible con text-generation-inference y endpoints).
- Razonamiento matematico y resolucion de problemas de competicion (AMC23, AIME24, AIME25, HMMT25).
- Razonamiento paso a paso, con soporte de modo de pensamiento (etiquetas think) heredado de Qwen3, aunque en la evaluacion se desactivo el pensamiento.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Qwen3-4B).
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada (heredado potencialmente de Qwen3-4B).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo esta ajustado especificamente para problemas tipo AMC, AIME y HMMT, por lo que es adecuado para generar soluciones paso a paso en entornos educativos o de evaluacion automatizada.
- Tutoria matematica interactiva: al ser un modelo conversacional de 4 B, puede gestionar dialogos multi-turno explicando razonamientos, aunque la longitud de contexto no esta documentada.
- Generacion de datos sinteticos de matematicas: puede utilizarse para producir trazas de razonamiento que sirvan como datos de entrenamiento para modelos mayores o para destilacion.
- Evaluacion de tecnicas de destilacion: el checkpoint y sus variantes cada 10 pasos permiten reproducir y comparar el metodo Self-Contrast en investigacion.
- Prototipado en entornos con recursos limitados: con ~4 B de parametros, es viable en GPU de consumo para experimentos de razonamiento matematico.
- Integracion en pipelines de text-generation-inference: al ser compatible con endpoints, puede desplegarse como servicio de generacion de texto para aplicaciones de resolucion de problemas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy@12 media (AMC23, AIME24, AIME25, HMMT25 feb, HMMT25 nov) | 25,24 % (step-50) |
| Configuracion de evaluacion | Pensamiento desactivado, 12 muestras por problema, temperatura 1,0, top-p 1,0, sin top-k, limite de 16.384 tokens nuevos |

No se han publicado resultados desglosados por benchmark ni comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 4,02 B en fp16 se requieren aproximadamente 8 GB de VRAM, y en cuantizacion de 4 bits alrededor de 2,5-3 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: previsiblemente si en GPUs con 8 GB o mas de VRAM en fp16 y en GPUs de 4-6 GB con cuantizacion (no confirmado).
- Opciones de despliegue: transformers, text-generation-inference y endpoints compatibles (segun los tags del Hub); no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Self-Contrast-Solution | 4,02 B | no disponible | Accuracy@12 media 25,24 % | no disponible | Hugging Face (yunjae-won) |
| Qwen3-4B (base) | 4,02 B | no disponible | no disponible en la informacion | no disponible | Hugging Face (Qwen) |
| Alternativas de ~4 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar de Qwen3-4B, pueden existir sesgos del modelo base no documentados.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; en matematicas puede producir razonamientos plausibles pero incorrectos.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial; es necesario consultar la licencia del modelo base Qwen3-4B y del repositorio.
- Caveat de evaluacion: los resultados se obtuvieron con el pensamiento desactivado y 12 muestras por problema; el rendimiento en otros regimenes (pensamiento activado, una sola muestra) no esta documentado.
- Checkpoint: la rama main apunta a step-50, no al checkpoint final (step-100); debe verificarse cual se usa en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Self-Contrast-Solution
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Self-Contrast-Solution/tree/step-50
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Articulo: https://arxiv.org/abs/2612.15491
- Dataset: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
