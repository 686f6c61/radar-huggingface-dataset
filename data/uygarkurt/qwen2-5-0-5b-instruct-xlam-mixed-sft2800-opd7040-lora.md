# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-opd7040-lora

## Resumen

El modelo `uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-opd7040-lora` es un adaptador LoRA sobre el modelo base Qwen2.5-0.5B-Instruct, desarrollado por Uygar Kurt y publicado en Hugging Face. Su proposito es especializar un modelo pequeno (0,5 mil millones de parametros) en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes. Se entrenó en dos fases: primero con 2.800 actualizaciones de supervised fine-tuning (SFT) y despues con 7.040 actualizaciones de on-policy distillation (OPD), usando como profesor congelado Qwen2.5-3B-Instruct.

El modelo emplea la arquitectura transformer decoder-only del base Qwen2.5-0.5B-Instruct, con una ventana de contexto heredada de 32.768 tokens (dato del modelo base, no especificado en la model card del adaptador). La innovacion principal es el uso de OPD para que el estudiante aprenda de las probabilidades token a token del profesor sobre sus propias respuestas generadas, lo que permite mejorar la precision de tool calling sin aumentar el tamano del modelo.

Es relevante porque demuestra que es posible especializar un modelo de 0,5B en una tarea concreta de agentes (function calling) en una GPU de consumo y en aproximadamente 3 horas de entrenamiento, un caso practico de post-entrenamiento eficiente. No obstante, los resultados de evaluacion muestran un intercambio claro: la precision de tool calling mejora, pero la capacidad de abstenerse ante herramientas irrelevantes se degrada notablemente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-0.5B-Instruct) + adaptador LoRA |
| Parametros totales | 0,49B (modelo base Qwen2.5-0.5B-Instruct); el adaptador LoRA anade un numero no especificado de parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card del adaptador (el base Qwen2.5-0.5B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; las cuantizaciones dependen del base) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,49B parametros. El adaptador LoRA se entrena con la libreria PEFT. El entrenamiento se realizo con Post-Training Lab y el dataset `uygarkurt/xlam-tool-calling-mixed`. La primera fase consistio en 2.800 actualizaciones de SFT (0,4 horas); la segunda continuo el adaptador SFT con 7.040 actualizaciones de OPD (2,6 horas), sumando 3,0 horas de tiempo de bucle de entrenamiento (sin contar carga de modelo, preparacion de datos ni evaluacion externa).

La innovacion tecnica es la on-policy distillation: el estudiante genera sus propias respuestas y aprende de las probabilidades token a token del profesor congelado Qwen2.5-3B-Instruct. El objetivo declarado es entrenar tool calling estructurado y abstención cuando las herramientas ofrecidas son irrelevantes. El dataset mezcla ejemplos de tool calling de xLAM. No se especifican el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling / function calling estructurado (formato de llamadas a herramientas).
- Abstención ante herramientas irrelevantes (entrenada explicitamente, aunque con resultados limitados segun la evaluacion).
- Razonamiento basico y matematicas (evaluado con MMLU y MATH-500).
- Seguimiento de instrucciones (evaluado con IFEval).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Prototipado de agentes con tool calling en entornos con recursos limitados: el adaptador permite experimentar con function calling sobre un modelo de 0,5B que cabe en GPU de consumo, util para validar pipelines de agentes antes de escalar a modelos mayores.
- Investigacion en post-entrenamiento eficiente: sirve como caso de estudio reproducible de SFT + OPD sobre un modelo pequeno con un profesor de 3B, documentado con tiempos y metricas.
- Enrutamiento de llamadas a herramientas en aplicaciones de bajo coste: para tareas donde el conjunto de herramientas es fijo y conocido, el modelo puede generar llamadas estructuradas con una precision de nombre de funcion del 86,88% en el split de test del dataset mixto.
- Educacion y demos de function calling: util para mostrar como un modelo pequeno aprende a emitir llamadas a herramientas en talleres y tutoriales.
- Filtrado o clasificacion de intenciones con herramientas: en escenarios donde se quiere detectar si una consulta requiere una herramienta concreta, aunque la baja puntuacion de irrelevancia (10,51%) limita su uso como filtro de abstención.
- Base para fine-tuning adicional: al ser un adaptador LoRA, puede combinarse o continuarse con otros adaptadores para tareas especificas de agentes.

## Benchmarks y rendimiento

Los datos provienen de la model card. Todas las puntuaciones son porcentajes. La primera fila es el adaptador SFT inicial; la segunda es el adaptador SFT + OPD actual.

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT (2.800 updates) | 39,80% | 18,40% | 29,57% | 75,88% | 95,76% | 51,76% | 83,33% | 58,83% |
| SFT + OPD (7.040 updates) | 39,89% | 17,20% | 29,02% | 67,05% | 86,88% | 58,19% | 100,00% | 10,51% |

Notas: xLAM ETC es exactitud exacta de llamada a herramienta; xLAM FNA es exactitud de nombre de funcion. Las puntuaciones xLAM usan el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 omitidos por el limite de prompt de 640 tokens. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance corresponden a subconjuntos seleccionados de relevancia. IFEval usa exactitud estricta a nivel de prompt.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo base de 0,49B, en FP16 requiere aproximadamente 1 GB de VRAM; en cuantizacion de 8 bits, alrededor de 0,5 GB; en 4 bits, menos de 0,5 GB. El adaptador LoRA anade una cantidad minima de memoria.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en GPU integradas y CPU.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el base), vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama (requiere fusionar el adaptador con el base y convertir a GGUF), TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA) | 0,49B | no disponible (base: 32.768) | Si, especializado | no disponible | Hugging Face (37 descargas) |
| Qwen2.5-0.5B-Instruct (base) | 0,49B | 32.768 | Generico | Apache 2.0 (segun el base) | Hugging Face |
| Qwen2.5-3B-Instruct (profesor) | 3B | 32.768 | Generico | Apache 2.0 (segun el base) | Hugging Face |

No se dispone de datos de benchmarks comparativos directos con otros adaptadores de tool calling en la informacion proporcionada.

## Limitaciones y advertencias

- La capacidad de abstenerse ante herramientas irrelevantes se degrada fuertemente tras OPD: la puntuacion de Irrelevance cae del 58,83% al 10,51%, lo que indica que el modelo tiende a emitir llamadas aunque las herramientas no sean relevantes.
- La exactitud exacta de llamada a herramienta (xLAM ETC) baja del 75,88% al 67,05% y la exactitud de nombre de funcion (xLAM FNA) del 95,76% al 86,88% tras OPD.
- El rendimiento en MATH-500 (17,20%) e IFEval (29,02%) es bajo, propio de un modelo de 0,5B.
- Solo soporta ingles segun la model card.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de alucinacion inherente a un modelo de 0,49B; no se han publicado evaluaciones de sesgo.
- El adaptador requiere cargarse sobre el modelo base Qwen2.5-0.5B-Instruct; no es un modelo autonomo.
- Las evaluaciones xLAM usan scripts personalizados y un split propio, por lo que no son directamente comparables con resultados publicos de terceros.
- El limite de prompt de 640 tokens en la evaluacion dejo fuera 743 ejemplos, lo que puede sesgar los resultados.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-opd7040-lora
- Adaptador SFT inicial: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
