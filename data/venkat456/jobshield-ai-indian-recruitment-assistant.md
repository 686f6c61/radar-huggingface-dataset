# Venkat456/JobShield-AI-Indian-Recruitment-Assistant

## Resumen

JobShield-AI-Indian-Recruitment-Assistant es un ajuste fino (fine-tuning) del modelo base google/gemma-3-4b-pt, desarrollado por el usuario Venkat456 y publicado en Hugging Face bajo licencia MIT. Su proposito declarado, segun las etiquetas de la model card, es la deteccion de fraude en procesos de reclutamiento en India, con soporte multilingue para ingles, tamil e hindi. El modelo esta orientado a generacion de texto e instrucciones, con etiquetas que indican instruction-finetuning y un flujo de trabajo automatizado de tipo "autoscientist".

El modelo se apoya en la arquitectura Gemma 3 de Google en su variante de 4.000 millones de parametros (etapa pre-entrenada, sufijo "pt"), lo que le confiere una ventana de contexto amplia y capacidades multilingues de partida. Sin embargo, la model card publicada es extremadamente escueta: no incluye detalles sobre el dataset de ajuste, hiperparametros, datos de evaluacion ni resultados de benchmarks.

Su relevancia actual radica en la combinacion de un caso de uso muy especifico (fraude en reclutamiento en el mercado indio) con un modelo base pequeno y de pesos abiertos, lo que permite desplegarlo en hardware modesto. No obstante, la ausencia de documentacion tecnica y de evaluaciones publicadas limita seriamente su evaluacion objetiva y su uso en produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 3, modelo base google/gemma-3-4b-pt) |
| Parametros totales | 4.000 millones (heredados del modelo base; no se especifica en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Gemma 3 4B soporta hasta 128K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles), ta (tamil), hi (hindi) |
| Licencia | MIT |
| Formato de pesos | no disponible (no se indica si safetensors, GGUF u otro) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint pre-entrenado google/gemma-3-4b-pt, que emplea la arquitectura transformer de la familia Gemma 3 de Google. La model card no documenta el proceso de ajuste: no se especifican el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF, DPO u otras tecnicas de alineacion, ni los hiperparametros utilizados. Las etiquetas sugieren un ajuste por instrucciones (instruction-finetuning) y un flujo automatizado de generacion/ajuste de datos ("autoscientist"), pero no hay informacion verificable sobre el metodo concreto.

Tampoco se describen innovaciones tecnicas propias del ajuste, como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. Toda la informacion tecnica disponible proviene del modelo base, no del propio JobShield-AI.

## Capacidades

- Generacion de texto e instrucciones en ingles, tamil e hindi.
- Deteccion y clasificacion de posibles fraudes en procesos de reclutamiento en India (segun las etiquetas de la model card).
- Capacidades multilingues heredadas del modelo base Gemma 3.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking mode), vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Cribado de ofertas de empleo fraudulentas: el modelo puede analizar el texto de ofertas de trabajo en ingles, hindi o tamil y senalar indicios de fraude (solicitudes de pago, datos bancarios, empresas inexistentes), aprovechando su ajuste especifico en deteccion de fraude en reclutamiento.
- Revision de mensajes de reclutadores en plataformas de mensajeria: clasificacion de conversaciones de candidatos con reclutadores para detectar patrones de estafa, dado el soporte multilingue del modelo.
- Asistencia a candidatos en India: generacion de respuestas y advertencias en hindi o tamil cuando un candidato describe una oferta sospechosa, gracias a la cobertura de esos idiomas.
- Filtrado previo en portales de empleo: integracion como clasificador de primera linea para marcar anuncios antes de la revision humana, con un modelo de 4B desplegable en hardware modesto.
- Generacion de informes de riesgo: produccion de resumenes estructurados sobre los indicios detectados en una oferta o conversacion, para uso de equipos de confianza y seguridad.
- Prototipado de asistentes de concienciacion: creacion de chatbots educativos sobre fraudes laborales dirigidos a candidatos en el mercado indio, aprovechando la licencia MIT para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 4.000 millones de parametros en precision completa (fp16/bf16) se estiman aproximadamente 8-10 GB, y en cuantizacion de 4 bits alrededor de 3-4 GB, aunque estos valores son estimaciones basadas en el tamano del modelo base, no en datos de la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cabria en GPU consumer como RTX 3090, RTX 4090 o RTX 4060 Ti de 16 GB en cuantizacion.
- Cabe en GPU consumer: si, previsiblemente en cuantizacion de 4-8 bits, aunque no hay confirmacion del autor.
- Opciones de despliegue: no disponibles en la informacion proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales conocidas.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| JobShield-AI-Indian-Recruitment-Assistant | 4B (base Gemma 3 4B) | no disponible | MIT | Deteccion de fraude en reclutamiento (India), en/ta/hi |
| google/gemma-3-4b-pt | 4B | hasta 128K (segun documentacion de Google, no confirmado aqui) | Gemma Terms of Use | Modelo base generalista multilingue |
| Qwen2.5-3B-Instruct | 3B | 32K (segun documentacion del autor) | Apache 2.0 | Instrucciones generalistas multilingues |
| Llama-3.2-3B-Instruct | 3B | 128K (segun documentacion del autor) | Llama 3.2 Community License | Instrucciones generalistas |

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento ni el metodo de ajuste, lo que impide verificar la calidad y la validez del ajuste en deteccion de fraude.
- No hay resultados de benchmarks ni evaluaciones publicadas; el rendimiento real es desconocido.
- Riesgo de alucinacion: al ser un ajuste fino de un modelo de 4B sin datos de evaluacion, puede generar falsos positivos o negativos en la clasificacion de fraude.
- Cobertura linguistica limitada a ingles, tamil e hindi; no se garantiza el rendimiento en otras lenguas de India.
- Sesgos potenciales: el ajuste se centra en el contexto de reclutamiento en India, por lo que puede no generalizar a otros mercados.
- Licencia MIT: permite uso comercial, pero el modelo base Gemma 3 esta sujeto a los terminos de uso de Google, que deben respetarse en la distribucion y el uso.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia, lo que sugiere que no ha sido validado por la comunidad.
- No se especifica el formato de pesos ni la disponibilidad de cuantizaciones, lo que complica el despliegue directo.

## Enlaces

- Hugging Face: https://huggingface.co/Venkat456/JobShield-AI-Indian-Recruitment-Assistant
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
