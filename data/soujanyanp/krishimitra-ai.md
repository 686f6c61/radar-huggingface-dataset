# Soujanyanp/KrishiMitra-AI

## Resumen

KrishiMitra AI es un adaptador LoRA de generacion de texto afinado sobre el modelo base google/gemma-3-4b-pt, desarrollado por Soujanya Nagaraj Pyati (usuario de Hugging Face Soujanyanp). Su proposito es actuar como asistente agricola bilingue en kannada e ingles, respondiendo consultas sobre cultivos, irrigacion, agricultura organica, plagas y ciencias del suelo.

El modelo se ha entrenado mediante Supervised Fine-Tuning con LoRA (rango 32, alpha 64) sobre un dataset sintetico de pares pregunta-respuesta de tematica agricola, cubriendo cinco dominios: cultivo, agua e irrigacion, agricultura sostenible, gestion de plagas y enfermedades, y edafologia. El repositorio contiene unicamente los pesos del adaptador en formato SafeTensors (0,3 GB), no el modelo completo, por lo que requiere cargar el base Gemma 3 4B para su uso.

Es relevante como ejemplo de adaptacion de bajo coste de un LLM generalista a un dominio vertical y a un idioma de bajos recursos como el kannada, un caso frecuente en proyectos academicos y de impacto social. No obstante, el autor declara explicitamente que no existen evaluaciones formales de rendimiento y que el proyecto es experimental y educativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3 4B) con adaptador LoRA |
| Parametros totales | No disponible (adaptador LoRA sobre base de 4B; el repo pesa 0,3 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en SafeTensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Kannada (kn) e ingles (en) |
| Licencia | other (terminos no detallados en la model card) |
| Formato de pesos | SafeTensors (adapter_model.safetensors) con configuracion PEFT (adapter_config.json) |

## Arquitectura y entrenamiento

KrishiMitra AI no es un modelo entrenado desde cero, sino un adaptador LoRA acoplado al modelo base google/gemma-3-4b-pt. La arquitectura subyacente es la de Gemma 3 en su variante de 4.000 millones de parametros, y el adaptador introduce matrices de bajo rango en las capas del transformer para especializar el comportamiento sin modificar los pesos originales. El adaptador se ha entrenado con la libreria PEFT (version 0.15.1) y se distribuye como fichero SafeTensors independiente.

El entrenamiento consistio en Supervised Fine-Tuning sobre un dataset sintetico de preguntas y respuestas agricolas generado por el autor, con 3 epocas, tasa de aprendizaje 0,00005, rango LoRA 32 y alpha 64. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta el hardware utilizado ni el impacto ambiental asociado al entrenamiento.

## Capacidades

- Generacion de texto conversacional en kannada e ingles sobre tematica agricola.
- Respuesta a preguntas sobre cinco dominios: cultivo, irrigacion y gestion del agua, agricultura organica y sostenible, plagas y enfermedades, y ciencias del suelo.
- Orientacion sobre practicas de cultivo y concienciacion sobre agricultura sostenible.
- Soporte de conversaciones multi-turno heredado del modelo base Gemma 3.
- Capacidad de seguir instrucciones y mantener contexto conversacional gracias al modelo base.
- No se documenta soporte especifico de tool calling, function calling, agentes o modo de razonamiento extendido.
- No se documenta capacidad multimodal (vision o audio) en el adaptador, aunque el modelo base Gemma 3 la soporta en su variante completa.

## Casos de uso

- Asistente agricola para agricultores de habla kannada: el modelo responde en kannada a consultas sobre cultivos, riego o plagas, facilitando el acceso a informacion tecnica a usuarios que no dominan el ingles.
- Chatbot de extension agraria: integrado en una interfaz conversacional, puede atender consultas frecuentes de agricultores y derivar los casos complejos a tecnicos humanos, reduciendo la carga de los servicios de extension.
- Soporte a tecnicos y agentes de campo: como herramienta de consulta rapida en ingles o kannada para recordar practicas de manejo de suelo, calendarios de riego o medidas basicas de control de plagas.
- Educacion y divulgacion agricola: generacion de explicaciones sencillas sobre agricultura organica y sostenible para materiales formativos o talleres comunitarios.
- Prototipado de asistentes verticales: sirve como plantilla para equipos que quieran reproducir el flujo LoRA + Gemma 3 sobre otro dominio o idioma, dado que el codigo de carga con PEFT esta documentado.
- Investigacion academica sobre adaptacion de LLM a idiomas de bajos recursos: el modelo permite estudiar el comportamiento de LoRA sobre kannada con un coste computacional reducido.
- Punto de partida para sistemas de recomendacion agricola: puede combinarse con bases de datos locales o APIs meteorologicas para enriquecer las respuestas, aunque esta integracion no esta implementada en el adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que "formal benchmark evaluation and performance metrics have not yet been established".

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador LoRA sobre Gemma 3 4B, los requisitos son los del modelo base. En precision bf16 se estiman aproximadamente 8-10 GB de VRAM; en cuantizacion de 8 bits, en torno a 5-6 GB; en cuantizacion de 4 bits, alrededor de 3-4 GB. Estas cifras son estimaciones orientativas, no datos publicados por el autor.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con alta concurrencia; RTX 4090, RTX 3090 o A6000 para inferencia en bf16.
- Compatibilidad con GPU de consumo: si cabe en GPUs consumer de gama alta (RTX 4090, 3090) en bf16, y en GPUs de 8-12 GB (RTX 4070, 3060 de 12 GB) si se cuantiza el modelo base.
- Opciones de despliegue: el adaptador se carga con PEFT y Transformers; para servir en produccion puede combinarse con vLLM o TGI tras fusionar el adaptador con el base, o con llama.cpp/Ollama si se convierte el modelo fusionado a GGUF. No se documentan configuraciones de despliegue especificas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KrishiMitra AI (este modelo) | Adaptador LoRA sobre Gemma 3 4B | No disponible | Asistente agricola kn/en | other | Hugging Face (58 descargas) |
| google/gemma-3-4b-pt | 4B | No disponible en la informacion | LLM generalista multilingue | Gemma Terms of Use | Hugging Face |
| Modelos agricolas genericos (p. ej. adaptaciones LoRA de Llama o Mistral) | Variable | Variable | Asistente agricola | Variable | No disponible como comparacion concreta |

La comparativa se limita al modelo base porque no se dispone de datos verificables de otros asistentes agricolas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte que las respuestas pueden contener informacion inexacta y que la calidad en kannada puede variar.
- Las recomendaciones agricolas dependen de condiciones geograficas concretas; el modelo no tiene en cuenta ubicacion, clima ni tipo de suelo del usuario.
- No sustituye a expertos agricolas ni debe usarse para diagnosticos garantizados de enfermedades de cultivos.
- No debe emplearse para tomar decisiones sobre pesticidas sin verificacion experta.
- No ofrece garantias de resultados agricolas ni financieros.
- No se han publicado evaluaciones formales, por lo que el rendimiento real en produccion es desconocido.
- La licencia figura como "other" sin terminos detallados; antes de un uso comercial es necesario consultar los terminos del modelo base Gemma 3 y del adaptador.
- El dataset de entrenamiento es sintetico, lo que puede introducir sesgos y lagunas respecto a conocimiento agricola real y local.
- El proyecto se declara experimental y educativo; no hay soporte ni mantenimiento documentado.
- El identificador del modelo aparece como "Soujanyanp/KrishiMitra-AI" en la ficha de Hugging Face, mientras que el ejemplo de carga de la model card usa "Soujanyanp/krishimitra-ai"; conviene verificar el identificador exacto antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Soujanyanp/KrishiMitra-AI
- Repositorio GitHub: https://github.com/soujanyapyati/krishimitra-ai
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
