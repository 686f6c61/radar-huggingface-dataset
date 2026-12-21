# Yuukitake/Fukidashi-MT-1.8B-omni

## Resumen

Fukidashi-MT-1.8B-omni es un modelo de traduccion automatica especializado en texto de manga (fukidashi hace referencia a los globos de dialogo), publicado por el usuario Yuukitake en Hugging Face. Se trata de un checkpoint derivado de tencent/Hy-MT3-1.8B: un adaptador de traduccion multilingue ("Intl") fue fusionado con el modelo base de Tencent y posteriormente cuantizado a Q4_K_M en formato GGUF.

El modelo cuenta con 1.791.080.448 parametros (aproximadamente 1.8B) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial. Su relevancia radica en que ofrece un endpoint compatible con la API de OpenAI a traves de llama.cpp, lo que facilita su integracion en pipelines de traduccion de manga sin necesidad de infraestructura GPU dedicada.

No se dispone de informacion detallada sobre el dataset de entrenamiento, los idiomas exactos soportados ni resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de tencent/Hy-MT3-1.8B; detalles no disponibles) |
| Parametros totales | 1.791.080.448 (~1.8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible (se describe como "multilingual") |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de tencent/Hy-MT3-1.8B, un checkpoint de traduccion de Tencent de 1.8B de parametros. Sobre ese modelo base se aplico un adaptador de traduccion multilingue denominado "Intl", que fue fusionado (merged) con los pesos del modelo base. Posteriormente, el checkpoint resultante se cuantizo a Q4_K_M y se exporto en formato GGUF para su uso con llama.cpp.

La model card indica que el re-export fue verificado en cuanto a los IDs de tokens especiales del modelo base y a una respuesta completa de traduccion en Colab. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas mas alla de la fusion del adaptador y la cuantizacion.

## Capacidades

- Traduccion automatica de texto, orientada al dominio del manga (globos de dialogo).
- Traduccion multilingue (el autor la describe como "multilingual", sin detallar los pares de idiomas).
- Servicio mediante endpoint compatible con la API de OpenAI a traves de llama.cpp.
- Etiqueta de pipeline "translation" y caracter "conversational" en los metadatos del Hub.
- No se documentan capacidades de vision, audio, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Traduccion de globos de dialogo en manga: el modelo esta especializado en texto breve y conversacional propio de los fukidashi, por lo que encaja en flujos de localizacion de capitulos completos donde cada globo se traduce de forma independiente.
- Localizacion editorial automatizada: integrable en un pipeline que extraiga texto OCR de paginas de manga y lo traduzca por lotes antes de la revision humana.
- Servicio de traduccion via API compatible con OpenAI: al exponerse con llama.cpp, puede conectarse a clientes y orquestadores que ya hablan el protocolo OpenAI sin cambios de codigo.
- Traduccion en entornos con recursos limitados: al estar cuantizado a Q4_K_M (repo de 1.1 GB), puede ejecutarse en equipos sin GPU dedicada o con GPU de consumo.
- Prototipado de aplicaciones multilingues: util como componente de traduccion en asistentes conversacionales o lectores de manga digitales.
- Evaluacion comparativa de adaptadores de traduccion: sirve como referencia para medir el efecto de fusionar adaptadores especializados sobre un modelo base de traduccion de 1.8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de una cuantizacion Q4_K_M de un modelo de ~1.8B parametros, se estima en torno a 1-2 GB de VRAM o RAM, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponibles en la documentacion; por tamano, cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en consumer GPU: si, dado el tamano del checkpoint cuantizado (repo de 1.1 GB).
- Opciones de despliegue: llama.cpp (endpoint compatible con OpenAI, segun la model card); otras opciones como vLLM, Ollama o TGI no se mencionan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Fukidashi-MT-1.8B-omni | ~1.8B | no disponible | Apache 2.0 | GGUF (Q4_K_M) | Adaptador "Intl" fusionado sobre Hy-MT3-1.8B |
| tencent/Hy-MT3-1.8B | ~1.8B | no disponible | no disponible | no disponible | Modelo base del que deriva |
| Otros modelos de traduccion de ~1.8B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de sesgo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en traduccion automatica existe riesgo de omisiones o invenciones en textos ambiguos.
- Idiomas soportados no especificados: aunque se describe como multilingue, no se enumeran los pares de idiomas, lo que impide garantizar cobertura para un idioma concreto.
- Longitud de contexto no disponible: no se puede confirmar el manejo de textos largos.
- La cuantizacion Q4_K_M puede introducir perdida de calidad frente a los pesos originales en precision completa.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de la licencia del modelo base tencent/Hy-MT3-1.8B, que no se detalla en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Yuukitake/Fukidashi-MT-1.8B-omni
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
