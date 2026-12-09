# notnaurw/Qwen3.8-27B-oQ5e-SAGE-ARCS-mtp

## Resumen

Qwen3.8-27B-oQ5e-SAGE-ARCS-mtp es una cuantizacion de 5 bits en formato MLX del modelo Qwen/Qwen3.8-27B, publicada por el usuario notnaurw. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado que preserva la arquitectura original de vision-lenguaje y el modulo MTP (multi-token prediction) del modelo base, pensado para su despliegue en Apple Silicon mediante la libreria MLX y el runtime oMLX. El peso total del checkpoint es de 27.781.427.952 parametros, con un repositorio de 21,1 GB en safetensors.

La innovacion principal declarada por el autor es SAGE-ARCS (Activation-guided Reranked Calibration Scale), una variante del pipeline de cuantizacion SAGE que modifica la distribucion de calibracion para orientarla hacia cargas de trabajo agenticas: uso de herramientas, trayectorias de ejecucion extendidas e interacciones multi-turno. La idea es que la sensibilidad a la cuantizacion depende del corpus con el que se mide, de modo que el presupuesto de precision se reasigna hacia las tensores que mas afectan a la fidelidad respecto al modelo bf16 en ese tipo de tareas.

Es relevante para desarrolladores que quieran ejecutar un modelo de 27B con capacidades de vision y tool calling en hardware de Apple, aceptando un compromiso explicito: el checkpoint se aproxima mejor al original en la distribucion agentica que la variante SAGE, pero cede algo de fidelidad en la distribucion generalista. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen3.8-27B (familia qwen3_5), con vision y MTP preservados; cuantizacion MLX de 5 bits mixta |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se declara que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits mixta (oQ5e), con calibracion SAGE-ARCS; pesos en bf16 para componentes preservados |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 21,1 GB |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base Qwen/Qwen3.8-27B, un transformer con torre de vision integrada y modulo de multi-token prediction (MTP) que el autor declara preservado en la cuantizacion. No se ha reentrenado el modelo: el proceso consiste en una cuantizacion post-entrenamiento de 5 bits con precision mixta, en la que distintas tensores reciben distinto numero de bits segun su sensibilidad medida.

El elemento diferencial es el metodo de calibracion. SAGE mide donde la cuantizacion degrada mas la salida respecto al modelo bf16 y asigna el presupuesto de precision en consecuencia. SAGE-ARCS mantiene el mismo objetivo y el mismo presupuesto, pero sustituye la distribucion de calibracion por una orientada a cargas agenticas: llamadas a herramientas, razonamiento multi-paso y trayectorias largas. El resultado es una reasignacion del presupuesto, no un aumento de este. La model card no proporciona el numero de tokens de calibracion, la composicion exacta del corpus ni detalles sobre si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con la torre de vision preservada segun el autor.
- Razonamiento multi-paso y ejecucion de trayectorias agenticas, que es la distribucion para la que se optimizo la calibracion.
- Soporte de tool calling y function calling, presumiblemente heredado del modelo base; la model card no detalla el esquema exacto.
- Prediccion multi-token (MTP) preservada, util para decodificacion especulativa en oMLX.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de automatizacion en local sobre Apple Silicon: el checkpoint esta pensado para servirse con oMLX y MTP activado, lo que permite ejecutar bucles de tool calling en un Mac Studio o MacBook Pro sin depender de la nube.
- Asistentes de escritorio con entrada visual: al conservar la torre de vision, puede procesar capturas de pantalla o documentos escaneados junto con instrucciones textuales en un flujo conversacional.
- Prototipado de pipelines agenticos: la calibracion orientada a trayectorias largas lo hace adecuado para experimentar con planificacion multi-paso y uso de herramientas antes de migrar a infraestructura GPU.
- Analisis de documentos con imagen y texto: extraccion de informacion de PDFs renderizados o formularios, combinando comprension visual y generacion de texto estructurado.
- Desarrollo y depuracion offline: al caber en 21,1 GB de pesos, permite trabajar sin conexion en entornos con requisitos de privacidad, manteniendo conversaciones de codigo y explicaciones tecnicas.
- Evaluacion comparativa de metodos de cuantizacion: sirve como referencia practica para medir la diferencia entre SAGE y SAGE-ARCS en tareas agenticas frente a tareas generalistas.
- Generacion de codigo asistida en editor local: integrable mediante MLX en herramientas de completion, aunque el autor no publica metricas de calidad especificas para codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el objetivo del metodo de calibracion y afirma que el checkpoint sigue mas de cerca al modelo bf16 en la distribucion agentica que la variante SAGE, pero no incluye tablas numericas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 21,1 GB en safetensors, por lo que se necesita al menos esa cantidad de memoria unificada mas el espacio para el contexto y las activaciones; en la practica, se recomienda disponer de 32 GB o mas.
- Hardware objetivo: Apple Silicon con MLX. Un Mac con 32 GB de memoria unificada es el minimo razonable; 64 GB o mas ofrece margen para contextos largos y vision.
- GPU NVIDIA: el formato es MLX, no GGUF ni safetensors estandar de PyTorch, por lo que no es directamente desplegable en A100, H100 o RTX 4090 sin conversion.
- Opciones de despliegue: oMLX (runtime recomendado por el autor, con MTP activado) y el ecosistema MLX de Apple. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-oQ5e-SAGE-ARCS-mtp | 27,78B | no disponible | MLX safetensors 5 bits | Apache 2.0 | Calibracion orientada a agentes, vision y MTP preservados |
| Qwen/Qwen3.8-27B (base) | no disponible | no disponible | safetensors bf16 | Apache 2.0 | Referencia de fidelidad; requiere mas memoria |
| Variante SAGE del mismo autor | no disponible | no disponible | MLX safetensors | Apache 2.0 | Calibracion generalista; mejor fidelidad fuera de cargas agenticas |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La calibracion SAGE-ARCS prioriza la distribucion agentica a costa de cierta fidelidad en la distribucion generalista; el propio autor lo describe como un cambio de enfasis, no una mejora universal.
- Al ser una cuantizacion de 5 bits, existe degradacion acumulativa respecto al modelo bf16, especialmente en tareas de razonamiento largo o matematicas precisas.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas para este checkpoint.
- Idiomas soportados no declarados; no se puede garantizar un comportamiento multilingue concreto.
- Longitud de contexto no disponible; conviene verificar la configuracion del modelo base antes de usarlo en produccion con ventanas largas.
- Dependencia del runtime MLX y de Apple Silicon: no es portable a GPUs NVIDIA sin conversion previa.
- El repositorio tiene un volumen de descargas muy bajo (21) y un solo like, por lo que no cuenta con validacion comunitaria amplia.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad de validacion recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/notnaurw/Qwen3.8-27B-oQ5e-SAGE-ARCS-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime oMLX: https://github.com/jundot/omlx
