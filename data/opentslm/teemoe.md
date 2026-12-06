# OpenTSLM/TeeMoE

## Resumen

OpenTSLM TeeMoE es un modelo de lenguaje especializado en series temporales desarrollado por el proyecto OpenTSLM, un consorcio academico que agrupa a investigadores de varias instituciones europeas. Se construye como un adaptador sobre el backbone Qwen3.6-27B y combina tres expertos LoRA (mezcla de expertos) coordinados por un controlador aprendido que pondera cada experto por peticion. Resuelve tres tareas en un unico checkpoint: prediccion numerica de series (forecasting), prediccion condicionada por contexto y analisis/razonamiento sobre series temporales.

Su relevancia radica en que un solo modelo se situa en el top tres simultaneamente en tres benchmarks de referencia del area (Context is Key, TimeSeriesExam y GIFT-Eval) segun la comparativa de septiembre de 2026 del paper asociado. Frente a aproximaciones previas que requerían modelos separados para forecasting y para razonamiento, TeeMoE unifica ambas capacidades sobre un backbone linguistico de 27.000 millones de parametros, con salida de cuantiles (niveles 0,1 a 0,9) y capacidad de responder preguntas en lenguaje natural sobre la serie.

El checkpoint publicado en Hugging Face contiene unicamente los tres adaptadores LoRA, el controlador de expertos, el conector y decodificador numerico y los pesos del ensemble; el backbone Qwen y los modelos externos de forecasting se descargan por separado. El repositorio ocupa 1,6 GB y se distribuye bajo licencia MIT para los componentes propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos LoRA sobre transformer decoder (Qwen3.6-27B) con controlador aprendido |
| Parametros totales | No disponible (backbone Qwen3.6-27B de 27.000 millones; adaptadores LoRA no cuantificados en la informacion) |
| Parametros activos | No disponible (tres expertos LoRA ponderados por peticion, sin datos de activacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT para componentes TeeMoE; backbone Qwen y modelos externos con sus licencias respectivas |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

TeeMoE se articula como una mezcla de expertos (MoE) a nivel de adaptadores: tres LoRA entrenados de forma independiente sobre el mismo backbone Qwen3.6-27B, mas un controlador aprendido que asigna pesos a cada experto en funcion de la peticion entrante. El checkpoint incluye ademas un conector numerico y un decodificador que transforman la salida del modelo en predicciones cuantilicas (24 horizontes con 9 niveles de cuantil en el ejemplo de la model card), asi como los pesos del ensemble. La inferencia combina el backbone con modelos externos de forecasting que se descargan bajo demanda.

El modelo se describe en el paper "OpenTSLM TeeMoE: A Unified Time-Series Language Model for Forecasting, Contextual Prediction, and Reasoning", aceptado en el workshop Foundation Models for Temporal Systems (FMTS) de NeurIPS 2026. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La innovacion principal es la composicion aprendida de expertos especializados sobre un unico backbone linguistico, que permite cubrir forecasting numerico, prediccion condicionada por contexto textual (por ejemplo, eventos promocionales) y razonamiento sobre series sin cambiar de modelo.

## Capacidades

- Prediccion numerica de series temporales con salida de cuantiles (niveles 0,1 a 0,9) y horizonte configurable.
- Forecasting condicionado por contexto: acepta descripciones textuales de eventos (promociones, campanas) que modulan la prediccion.
- Analisis de series en lenguaje natural: preguntas de opcion multiple sobre patrones, tendencias y estacionalidad.
- Razonamiento sobre series temporales combinado con capacidades linguisticas del backbone Qwen.
- Procesamiento por lotes mediante `forecast_batch` y `analyze_batch`.
- Soporte de multiples frecuencias temporales (el ejemplo usa frecuencia horaria `h`).
- Capacidades generales heredadas del backbone Qwen3.6-27B (generacion de texto, razonamiento), aunque no se documentan explicitamente en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Capacidades multimodales (vision, audio): no disponible.

## Casos de uso

- Prediccion de demanda con eventos conocidos: el modelo recibe el historico de ventas y un contexto textual ("una promocion empieza en la primera hora del horizonte y dura 24 horas") y devuelve cuantiles de prediccion, lo que permite planificar stock con intervalos de confianza.
- Planificacion energetica: forecasting horario de consumo o generacion con salida cuantilica para dimensionar reservas y gestionar picos con margen de riesgo.
- Monitorizacion de infraestructuras: analisis de series de metricas (latencia, CPU) con preguntas en lenguaje natural para clasificar patrones (periodico, constante, tendencia) y disparar alertas.
- Analisis financiero descriptivo: clasificacion de patrones en series de precios o volumenes mediante `analyze` con opciones predefinidas, integrable en informes automatizados.
- Investigacion en series temporales: banco de pruebas unificado para comparar forecasting numerico, prediccion contextual y razonamiento sobre los mismos datos, con resultados publicados en GIFT-Eval y TimeSeriesExam.
- Evaluacion comparativa de modelos: al puntuar en el top tres de tres benchmarks distintos, sirve como referencia para validar pipelines propios de evaluacion de modelos de series temporales.
- Generacion de informes operativos: combinacion de prediccion cuantilica y respuesta textual para producir resumenes automaticos de la evolucion esperada de una metrica.

## Benchmarks y rendimiento

Resultados publicados en la model card (comparativa del paper de 25 de septiembre de 2026):

| Benchmark | Metrica | Resultado | Posicion |
|---|---|---:|---:|
| Context is Key | RCRPS (menor es mejor) | 0,115 | 3.º |
| TimeSeriesExam v1.1 | Accuracy (mayor es mejor) | 78,55 % | 1.º |
| GIFT-Eval | Mean MASE rank (menor es mejor) | 19,990 | 3.º |

No se han publicado en la informacion disponible resultados de benchmarks generales de lenguaje (MMLU, HumanEval, GSM8K) para este checkpoint.

## Requisitos de hardware

- El setup de inferencia oficial esta pensado para Linux con una GPU NVIDIA de 80 GB (A100 o H100), segun la model card.
- VRAM estimada: no disponible de forma explicita; el backbone Qwen3.6-27B en precision completa requiere del orden de 54 GB solo en pesos, por lo que una GPU de 80 GB es el minimo razonable indicado por los autores.
- GPU consumer: no se documenta soporte en RTX 4090 u otras GPU de 24 GB; con cuantizacion no especificada podria ser viable, pero no hay datos publicados.
- Despliegue: paquete Python propio `teemoe` (Python 3.12, gestionado con `uv`), con soporte de configuracion multi-GPU segun el README del repositorio. No se menciona integracion con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de parametros, contexto o licencia de modelos comparables de la misma categoria (modelos de lenguaje para series temporales) que permitan una tabla fiable. La model card unicamente posiciona a TeeMoE frente a otros sistemas en los benchmarks Context is Key, TimeSeriesExam y GIFT-Eval, sin detallar las alternativas concretas ni sus especificaciones.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- La longitud de contexto no se especifica, lo que impide planificar usos con historicos muy largos sin validacion previa.
- El checkpoint no incluye el backbone: requiere descargar Qwen3.6-27B y modelos externos de forecasting, con sus propias licencias y requisitos de hardware.
- La licencia MIT cubre solo los componentes TeeMoE; el uso comercial del backbone Qwen queda sujeto a la licencia de Qwen.
- Riesgo de alucinacion inherente al backbone linguistico en tareas de analisis y razonamiento; las respuestas textuales deben validarse.
- El setup de inferencia exige CUDA toolkit, `nvcc` y compilador C++, lo que anade complejidad frente a despliegues estandar de transformers.
- No hay datos publicados sobre sesgos, robustez ante series anomalas ni comportamiento con datos faltantes.
- El modelo tiene un numero reducido de descargas (82) y likes (3) en el momento de la consulta, lo que sugiere validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenTSLM/TeeMoE
- Paper (arXiv): https://arxiv.org/abs/2609.40265
- Version HTML del paper con tablas de benchmarks: https://arxiv.org/html/2609.40265v1#S5.T1
- Repositorio de codigo: https://github.com/OpenTSLM/OpenTSLM-TeeMoE
- Organizacion OpenTSLM: https://github.com/OpenTSLM
- Workshop FMTS en NeurIPS 2026: https://fmts-workshop.github.io/index.html#program
- Modelo base Qwen3.6-27B: https://huggingface.co/Qwen/Qwen3.6-27B
