# SLM-Records/facebook__opt-350m

## Resumen

OPT-350M es un modelo de lenguaje autoregresivo de tipo decoder-only, parte de la familia OPT (Open Pre-trained Transformer) publicada por Meta AI en mayo de 2022. Este repositorio concreto (`SLM-Records/facebook__opt-350m`) es una réplica o espejo de terceros del checkpoint original `facebook/opt-350m`, con 0 descargas y 0 likes en el momento de la consulta. Resuelve el problema de disponer de un modelo preentrenado abierto de tamano medio, entrenado con objetivos de lenguaje causal (CLM), pensado para investigacion reproducible y ajuste fino en tareas posteriores.

Con aproximadamente 350 millones de parametros y una arquitectura transformer densa, el modelo se situa en la gama baja de la familia OPT (que cubre de 125M a 175B). Su relevancia actual es principalmente historica y de investigacion: sirve como linea base ligera, permite ejecucion en hardware de consumo y facilita estudiar sesgos y comportamiento de modelos preentrenados sin depender de API cerradas. El contexto y demas datos tecnicos se detallan mas abajo, indicando explicitamente cuando no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal language modeling) |
| Parametros totales | ~350M (segun el identificador del modelo; no figure desglose en la informacion disponible) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (soportado via frameworks como transformers, pero no documentado en la ficha) |
| Idiomas soportados | Ingles (`en`); presencia residual de otros idiomas via CommonCrawl |
| Licencia | `other` (la model card indica `commercial: false`) |
| Formato de pesos | No disponible / no detallado (repo de 2.0 GB; frameworks indicados en tags: pytorch, tf, jax) |

## Arquitectura y entrenamiento

OPT-350M sigue la arquitectura de los transformers decoder-only, igual que la familia GPT-3, y fue preentrenado con un objetivo de modelado de lenguaje causal (CLM) de forma autocontrolada. El modelo fue entrenado predominantemente con texto en ingles, aunque el corpus incluye una pequena proporcion de contenido no ingles procedente de CommonCrawl. La evaluacion se realizo siguiendo los prompts y el montaje experimental de GPT-3, segun se indica en la model card.

La iniciativa OPT se diseno para entrenar modelos que igualasen aproximadamente en rendimiento y tamano a la clase GPT-3, aplicando buenas practicas de recogida de datos y entrenamiento eficiente, con el objetivo de liberar los modelos de forma responsable para investigacion reproducible. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Tampoco se documentan innovaciones tecnicas concretas adicionales (como decodificacion especulativa o atencion lineal) en la ficha proporcionada.

## Capacidades

- Generacion de texto autoregresiva mediante prompting directo, tal como muestra el ejemplo de `pipeline('text-generation')`.
- Evaluacion de tareas posteriores mediante prompts zero-shot o few-shot, siguiendo el esquema experimental de GPT-3.
- Ajuste fino (fine-tuning) para tareas posteriores usando el ejemplo de CLM de la libreria `transformers`.
- Generacion determinista por defecto y soporte de muestreo top-k activando `do_sample=True`.
- Soporte multilingue limitado: el entrenamiento es predominantemente en ingles, con trazas de otros idiomas.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, razonamiento multi-paso para agentes, vision, audio, ni modo de pensamiento (etiquetas think).

## Casos de uso

- Investigacion academica sobre sesgos y seguridad: el modelo puede utilizarse para reproducir experimentos de generacion de texto y analizar sesgos de genero, como los ejemplos de la model card, sin depender de APIs cerradas.
- Linea base para comparativas de models pequenos: sirve como referencia ligera en estudios que evalúan modelos de 125M a 1B parametros con el mismo esquema de evaluacion de GPT-3.
- Fine-tuning para clasificacion o generacion especifica en ingles: con 350M de parametros, es viable ajustarlo en tareas de dominio con recursos moderados usando el ejemplo de CLM de transformers.
- Prototipado rapido en entornos de desarrollo: al ser un modelo pequeno, permite validar tuberias de generacion en local antes de escalar a modelos mayores.
- Docencia y formacion en NLP: su tamano permite explicar el comportamiento de un transformer decoder-only y el efecto del prompt y el muestreo en un entorno controlado.
- Generacion de texto exploratoria en ingles: util para experimentos de complementado de frases o generacion creativa de bajo coste, siempre con revision humana por el riesgo de sesgo y alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se especifica en la informacion proporcionada. Por el tamano del repo (2,0 GB) y los ~350M de parametros, la inferencia en precision completa cabe holgadamente en GPUs de consumo, aunque no se confirma el cálculo exacto en la ficha.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: previsiblemente viable en tarjetas de consumo de gama media y alta por el tamano del modelo, aunque este dato no se declara explicitamente en la informacion disponible.
- Opciones de despliegue: se documenta el uso con `transformers` (pipeline de `text-generation`); no se mencionan en la ficha vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OPT-350M (este repo) | ~350M | no disponible | `other` (commercial: false) | repo de terceros `SLM-Records/facebook__opt-350m` |
| GPT-3 (referencia de la familia) | familia de modelos cerrada | no disponible | propietaria | API de pago |
| Otros modelos de la familia OPT | 125M a 175B | no disponible | `other` | model hub de Hugging Face (filtro `opt`) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad declarados.

## Limitaciones y advertencias

- Sesgo fuerte derivado de datos de entrenamiento obtenidos de internet sin filtrar; la model card muestra ejemplos de asignacion de profesiones por genero (mujer como "maid" o "receptionist" frente a hombre como "security guard").
- Riesgo de alucinacion y de baja diversidad en la generacion, senalado explicitamente para la familia OPT en la model card.
- El entrenamiento es predominantemente en ingles; el soporte multilingue es limitado y no se garantiza calidad fuera del ingles.
- La licencia es `other` y la model card indica `commercial: false`; conviene revisar los terminos completos antes de cualquier uso comercial.
- El repositorio consultado es un espejo de terceros (`SLM-Records/facebook__opt-350m`) con 0 descargas y 0 likes; no es el repositorio oficial de Meta AI.
- No se dispone de informacion sobre longitud de contexto, cuantizaciones soportadas ni formato de pesos en la ficha consultada.
- Al ser un modelo preentrenado solo (pretrained-only), no incluye ajuste de instrucciones ni alineacion; el comportamiento ante instrucciones puede ser limitado.

## Enlaces

- Hugging Face (repo consultado): https://huggingface.co/SLM-Records/facebook__opt-350m
- Paper OPT: https://arxiv.org/abs/2205.01068
- Paper GPT-3 (referencia): https://arxiv.org/abs/2005.14165
- Repositorio metaseq: https://github.com/facebookresearch/metaseq
- PDF oficial del paper con model card en apendice D: https://arxiv.org/pdf/2205.01068.pdf
- Ejemplo de CLM en transformers: https://github.com/huggingface/transformers/tree/main/examples/pytorch/language-modeling
- Model hub OPT en Hugging Face: https://huggingface.co/models?filter=opt
