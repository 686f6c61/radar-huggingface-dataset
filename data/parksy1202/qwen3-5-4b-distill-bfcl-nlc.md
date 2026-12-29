# parksy1202/Qwen3.5-4B-distill-BFCL-NLC

## Resumen
Qwen3.5-4B-distill-BFCL-NLC es un repositorio de checkpoints experimentales publicados por el usuario parksy1202 sobre el modelo base Qwen/Qwen3.5-4B de Alibaba (Qwen). Consiste en distintos ajustes de destilación (distillation) orientados a la tarea BFCL-NLC, es decir, la evaluación multi-turno de function calling (BFCL) en el escenario "no-long-context" (NLC). El proposito no es un modelo generalista, sino un conjunto de checkpoints de investigacion para estudiar el rendimiento en llamadas a funciones con esquemas de herramientas proporcionados por el usuario y herramientas simuladas (mock tools).

La relevancia es acotada: el repositorio agrupa multiples checkpoints por carpeta (por ejemplo "m02/G-s2026/epoch-04"), cada uno de aproximadamente 9,10 GB, lo que permite comparar configuraciones de destilacion y epocas bajo un mismo protocolo de evaluacion. El tamano total del repositorio es de 263,3 GB, indicando que contiene decenas de variantes almacenadas.

El modelo base Qwen3.5-4B aporta la arquitectura transformer, el soporte de transformers y los formatos safetensors, pero la model card no documenta parametros, contexto, cuantizaciones ni idiomas propios de esta variante ajustada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B; detalles no disponibles en el repo) |
| Parametros totales | 4B (segun el nombre del modelo base; no verificado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (escenario de evaluacion: no-long-context / NLC) |
| Tipos de cuantizacion | no disponible (se distribuyen checkpoints en safetensors, sin indicar cuantizacion) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible en la ficha de HF; la model card remite a un archivo LICENSE y a ATTRIBUTION.md del upstream |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
La arquitectura subyacente es la del modelo base Qwen/Qwen3.5-4B, un transformer de aproximadamente 4B de parametros. El autor no documenta en la model card detalles de la arquitectura interna (numero de capas, cabezas, tipo de atencion, activaciones), por lo que no se puede confirmar si incorpora innovaciones especificas como atencion lineal o decodificacion especulativa.

El entrenamiento aplicado es destilacion (tag "distillation") orientada a la tarea BFCL-NLC. La model card indica que se trata de checkpoints experimentales de investigacion, con multiple directorios (por ejemplo "m02/G-s2026/epoch-04") que sugieren distintas configuraciones y epocas. No se especifica el numero de tokens, la composicion del dataset de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se aclara el peso de la perdida de destilacion ni el profesor empleado. Los datos de benchmark y los arneses de evaluacion no estan incluidos en el repositorio.

## Capacidades
- Generacion de texto en funcion del modelo base (no detalladas en la model card de la variante).
- Llamadas a funciones multi-turno (function calling) en el escenario BFCL-NLC, usando herramientas simuladas y esquemas de herramientas proporcionados por el usuario.
- Uso de esquemas de herramientas (tool schemas) como entrada para la generacion de llamadas.
- Soporte de evaluacion con arnes BFCL, necesario para reproducir los resultados (no incluido en el repo).
- Capacidades multilingues: no documentadas para esta variante.
- Modo thinking: no documentado para esta variante.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso
- Evaluacion reproducible de function calling multi-turno: el repositorio permite descargar checkpoints individuales (por ejemplo una carpeta de ~9,10 GB) y ejecutarlos con un arnes BFCL propio para comparar configuraciones y epocas.
- Investigacion sobre destilacion para agentes: investigadores que estudian como la destilacion afecta al comportamiento de llamadas a funciones en modelos de 4B pueden reutilizar estos checkpoints como linea base experimental.
- Prototipos de asistentes con herramientas simuladas: en entornos de desarrollo con mock tools, el modelo puede servir para probar flujos de agentes con llamadas encadenadas antes de integrar APIs reales.
- Validacion de esquemas de herramientas: util para comprobar como el modelo interpreta tool schemas concretos y errores frecuentes en la generacion de argumentos, siempre que se proporcione el esquema al prompt.
- Analisis de robustez antelargo contexto limitado: al tratarse de una evaluacion NLC, sirve para comparar el comportamiento del modelo en ventanas cortas frente a versiones con contexto extendido (si existieran).
- Pipeline de investigacion en transformers: al publicarse en safetensors y con libreria transformers, se integra en flujos de evaluacion automatica en Python y en entornos de CI para regresiones de calidad en function calling.
- Estudio de planeamiento multi-turno: los checkpoints permiten medir la consistencia entre turnos cuando el modelo debe recordar el estado de herramientas ya invocadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los datos de benchmark y los arneses de evaluacion no estan incluidos y que los resultados dependen del formato de prompt y del entorno de evaluacion.

## Requisitos de hardware
- VRAM estimada: no disponible en la model card. Por el tamano del modelo base (4B) y el hecho de que cada checkpoint ocupa ~9,10 GB en safetensors (probablemente precisión alta o FP32/FP16 con copias), la inferencia en bf16 requeriria del orden de 8-10 GB de VRAM, y en cuantizacion 4-8 bits se reduciria sustancialmente; estos calculos no estan confirmados en el repositorio.
- GPU recomendadas: no indicadas por el autor. Por tamano de modelo base, encajaria en GPUs de consumo como RTX 3090/4090 (24 GB) en bf16 y en GPUs de datacenter (A100, H100) para multiples copias o mayor throughput; esto es una inferencia tecnica, no un dato del repositorio.
- Encaje en consumer GPU: probable segun el tamano del base, pero no hay confirmacion oficial ni requisitos publicados.
- Opciones de despliegue: libreria transformers (confirmada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-distill-BFCL-NLC (parksy1202) | 4B (base) | no disponible | Destilacion para BFCL-NLC | no disponible | Hugging Face (repo experimental) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible en la info | Modelo generalista Qwen | no disponible en la info | Hugging Face |
| Alternativas BFCL similares | no disponibles | no disponible | Function calling | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables en la informacion proporcionada; la unica referencia directa es el propio modelo base Qwen/Qwen3.5-4B.

## Limitaciones y advertencias
- Checkpoints de investigacion orientados a una tarea especifica (BFCL-NLC); no estan pensados como modelo generalista.
- Los resultados dependen criticamente del formato de prompt y del entorno de evaluacion; el arnes BFCL no esta incluido.
- Es necesario proporcionar esquemas de herramientas y usar herramientas simuladas para reproducir el escenario NLC.
- No se documenta la arquitectura, el contexto, los idiomas ni las cuantizaciones de esta variante.
- Alucinaciones: la model card advierte que las salidas pueden ser incorrectas; el riesgo de argumentos invalidos en llamadas a funciones es relevante en produccion.
- Sesgos: no documentados; al derivar de un modelo base de terceros, las advertencias del upstream aplicarian.
- Licencia: la ficha de Hugging Face no indica licencia y la model card remite a un LICENSE upstream; es imprescindible revisar ATTRIBUTION.md y la licencia de Qwen antes de cualquier uso comercial.
- Descargas y likes a cero en la fecha de consulta (2026-12-29), lo que sugiere un modelo reciente y sin validacion comunitaria.
- El repositorio es grande (263,3 GB) y contiene multiples checkpoints; descargar el repo completo puede no ser necesario, conviene seleccionar carpetas concretas.
- Reposicionamiento y uso de marca "Qwen": al ser un ajuste no oficial, conviene no presentarlo como un modelo Qwen oficial.

## Enlaces
- Hugging Face: https://huggingface.co/parksy1202/Qwen3.5-4B-distill-BFCL-NLC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Archivos de atribucion y licencia mencionados en la model card (relativos al repo): ATTRIBUTION.md, LICENSE
