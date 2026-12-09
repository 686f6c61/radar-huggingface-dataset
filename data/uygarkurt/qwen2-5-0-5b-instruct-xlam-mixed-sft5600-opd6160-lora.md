# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-opd6160-lora

## Resumen

El modelo `uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-opd6160-lora` es un adaptador LoRA sobre el modelo base Qwen2.5-0.5B-Instruct, desarrollado por Uygar Kurt dentro de su proyecto Post-Training Lab. Su proposito es especializar un modelo pequeno (0,5 mil millones de parametros) en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta. El adaptador se entrena en dos fases: primero un ajuste supervisado (SFT) de 5.600 actualizaciones y despues una destilacion on-policy (OPD) de 6.160 actualizaciones usando como profesor congelado a Qwen2.5-3B-Instruct.

La relevancia de este modelo reside en su enfoque metodologico mas que en su rendimiento absoluto: demuestra que es posible especializar un modelo de 0,5B en una tarea concreta (function calling con abstención) en unas 3,1 horas de entrenamiento en una GPU de consumo. El adaptador forma parte de un estudio publicado en Research Square sobre post-entrenamiento de modelos pequenos en hardware asequible. No obstante, los resultados de evaluacion muestran un comportamiento erratico en la fase OPD: mejora la precision de llamadas a funciones en BFCL (de 53,04% a 56,83%) y la relevancia (de 83,33% a 100%), pero degrada notablemente la deteccion de irrelevancia (de 49,46% a 9,18%) y la precision exacta de tool-call en xLAM (de 78,99% a 68,81%).

El modelo esta pensado para entornos de investigacion y experimentacion con tool calling en ingles, no como un asistente generalista. Su licencia no esta declarada en la model card, lo que supone una limitacion importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base); el adaptador LoRA anade un numero no disponible de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-0.5B-Instruct soporta 32.768 tokens, pero la evaluacion limita los prompts a 640 tokens |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos del adaptador en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros. El entrenamiento consta de dos etapas sobre el dataset `uygarkurt/xlam-tool-calling-mixed`: una primera fase de SFT con 5.600 actualizaciones (0,9 horas) y una segunda fase de destilacion on-policy (OPD) con 6.160 actualizaciones adicionales (2,2 horas). En la fase OPD, el estudiante (el adaptador SFT) genera respuestas y aprende de las probabilidades por token del profesor congelado Qwen2.5-3B-Instruct sobre esas mismas respuestas generadas. El tiempo total de entrenamiento reportado es de 3,1 horas, excluyendo carga de modelo, preparacion de datos y evaluacion externa.

La innovacion tecnica principal es el uso de OPD sobre un adaptador SFT ya entrenado para reforzar el comportamiento de tool calling y abstención, en lugar de un RLHF clasico. El dataset mezcla ejemplos de tool calling estructurado con casos donde las herramientas ofrecidas son irrelevantes, de ahi que se evalue tanto la relevancia como la irrelevancia. No se especifican en la model card el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas como decodificacion especulativa o attention lineal.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: genera llamadas a funciones en formato estructurado, evaluado con las metricas xLAM ETC (exact tool-call accuracy) y xLAM FNA (function-name accuracy).
- Abstención ante herramientas irrelevantes: el adaptador esta entrenado para no invocar funciones cuando las herramientas ofrecidas no son pertinentes, aunque los resultados de evaluacion muestran un deterioro severo en esta capacidad tras la fase OPD (9,18% de acierto en irrelevancia frente a 49,46% del adaptador SFT previo).
- Razonamiento basico y matematicas: evaluado con MMLU (39,40%) y MATH-500 (17,00%), con rendimiento modesto propio de un modelo de 0,5B.
- Seguimiento de instrucciones: evaluado con IFEval en precision estricta a nivel de prompt (31,61%).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio, modo thinking ni soporte de agentes multi-paso mas alla del tool calling de un solo turno.

## Casos de uso

- Investigacion en post-entrenamiento: el adaptador sirve como caso de estudio reproducible para comparar SFT frente a SFT+OPD en modelos pequenos, con metricas publicadas y scripts de evaluacion disponibles en Post-Training Lab.
- Prototipado de tool calling en entornos con recursos limitados: al partir de un modelo de 0,5B, permite experimentar con function calling en una GPU de consumo antes de escalar a modelos mayores.
- Evaluacion de abstención en asistentes con herramientas: util para estudiar como se comporta un modelo pequeno cuando las herramientas ofrecidas no encajan con la consulta, aunque los resultados actuales de irrelevancia son bajos.
- Docencia y formacion: ejemplo practico de entrenamiento LoRA con destilacion on-policy en menos de 4 horas, adecuado para cursos de ajuste fino.
- Generacion de texto conversacional basica en ingles: el modelo base subyacente puede mantener dialogos simples, aunque el adaptador esta especializado en tool calling.
- Benchmarking de pipelines de evaluacion: las metricas xLAM, BFCL, MMLU, MATH-500 e IFEval reportadas permiten validar herramientas de evaluacion propias contra resultados publicados.

## Benchmarks y rendimiento

Resultados reportados en la model card (porcentajes). La primera fila es el adaptador SFT previo; la segunda, el adaptador SFT+OPD actual.

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT 5.600 (adaptador inicial) | 39,42% | 18,00% | 31,24% | 78,99% | 96,86% | 53,04% | 83,33% | 49,46% |
| SFT + OPD 6.160 (este adaptador) | 39,40% | 17,00% | 31,61% | 68,81% | 87,35% | 56,83% | 100,00% | 9,18% |

Notas de evaluacion segun la model card: xLAM ETC es precision exacta de tool-call y xLAM FNA es precision de nombre de funcion, medidos sobre el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 omitidos por el limite de 640 tokens de prompt. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance reportan los subconjuntos de relevancia seleccionados. IFEval usa precision estricta a nivel de prompt. Las evaluaciones xLAM usan scripts propios de Post-Training Lab.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en precision completa (fp16) ocupa aproximadamente 1 GB de pesos; en cuantizacion de 4 bits, alrededor de 0,3-0,5 GB. El adaptador LoRA anade una cantidad minima de memoria. No se dispone de cifras oficiales en la model card.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia; el entrenamiento reportado se realizo en una GPU de consumo segun el titulo del paper asociado.
- Cabe en GPU de consumo: si, con amplio margen, al tratarse de un modelo de 0,5B.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el modelo base), llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF, y vLLM o TGI tras fusionar los pesos. La model card solo documenta el uso via PEFT/transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B-Instruct + LoRA SFT+OPD) | 0,5B | no disponible (base: 32.768) | Especializado, con abstención | no disponible | Hugging Face (44 descargas) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 | Generico, no especializado | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente disponible |
| Qwen2.5-3B-Instruct (profesor usado en OPD) | 3B | 32.768 | Generico | Apache 2.0 (segun el modelo base) | Hugging Face |
| Adaptador SFT previo del mismo autor | 0,5B | no disponible (base: 32.768) | Especializado, con mejor irrelevancia | no disponible | Hugging Face |

La comparativa se limita a modelos del mismo ecosistema Qwen2.5 porque no se dispone de datos de benchmarks de otros adaptadores de tool calling de 0,5B en la informacion proporcionada. El adaptador SFT previo obtiene mejores resultados en xLAM ETC (78,99% frente a 68,81%) e irrelevancia (49,46% frente a 9,18%), mientras que este adaptador mejora en BFCL (56,83% frente a 53,04%) y relevancia (100% frente a 83,33%).

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del adaptador, lo que impide determinar si el uso comercial esta permitido. Conviene consultar la licencia del modelo base (Apache 2.0 en Qwen2.5) y contactar con el autor antes de un uso en produccion.
- Degradacion en deteccion de irrelevancia: la fase OPD reduce el acierto en irrelevancia del 49,46% al 9,18%, lo que indica que el modelo tiende a invocar herramientas aunque no sean pertinentes. Es un riesgo serio para asistentes con herramientas en produccion.
- Degradacion en precision exacta de tool-call: xLAM ETC baja del 78,99% al 68,81% y xLAM FNA del 96,86% al 87,35% tras OPD.
- Rendimiento general modesto: MMLU 39,40%, MATH-500 17,00% e IFEval 31,61%, propios de un modelo de 0,5B; no es adecuado para tareas de razonamiento complejo.
- Solo ingles: la model card declara unicamente el idioma ingles.
- Ventana de evaluacion limitada: las pruebas xLAM omiten 743 ejemplos por el limite de 640 tokens de prompt, por lo que los resultados no cubren consultas largas.
- Riesgo de alucinacion: inherente a modelos de este tamano; no se han publicado evaluaciones especificas de factualidad.
- Sesgos: no se documentan analisis de sesgo en la model card.
- Madurez: 44 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion, no un modelo validado para produccion.
- Requiere cargar el modelo base Qwen2.5-0.5B-Instruct por separado; el repositorio solo contiene los pesos del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-opd6160-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor usado en OPD: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper citado (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
