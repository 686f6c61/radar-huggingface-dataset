# ZenxPrince/ZENITH-5-FABLE-2B-ZenxPrince

## Resumen

ZENITH-5-FABLE-2B-ZenxPrince es un ajuste fino (fine-tune) de 2.516.756.480 parametros derivado de saidutta69/MiniCPM5-2B-Claude-Fable5-heretic, una variante a su vez basada en la familia MiniCPM. Lo publica el usuario ZenxPrince en Hugging Face bajo licencia Apache 2.0, con soporte declarado para ingles y chino, y con etiquetas que lo orientan a inferencia local, uso conversacional, razonamiento y flujos agente.

El modelo se distribuye en formato transformers y tambien en GGUF, lo que permite ejecutarlo tanto con la libreria de Hugging Face como en entornos de inferencia local optimizados para CPU y GPU de consumo. Su tamano de aproximadamente 2,5 mil millones de parametros lo situa en la categoria de modelos pequenos, pensados para despliegue en hardware modesto y para tareas de generacion de texto y razonamiento ligero.

La relevancia de esta ficha es limitada pero informativa: se trata de un modelo recien creado (diciembre de 2026) con cero descargas y cero likes en el momento de la consulta, y la model card no aporta detalles sobre arquitectura interna, datos de entrenamiento, benchmarks ni hiperparametros. Esta ficha recoge unicamente los datos verificables disponibles y marca explicitamente como "no disponible" todo aquello que el autor no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta "minicpm"; familia MiniCPM, sin detalle de capas ni atencion) |
| Parametros totales | 2.516.756.480 (aproximadamente 2,5 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se ofrece formato GGUF, sin listar variantes concretas) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Transformers (safetensors presumible) y GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. La etiqueta "minicpm" y el campo base_model apuntan a la familia MiniCPM, y el modelo base declarado es saidutta69/MiniCPM5-2B-Claude-Fable5-heretic, un fine-tune previo de 2B parametros. El modelo se presenta como un ajuste adicional sobre ese base, con el dataset saidutta69/fable-5-premium-v2 como unico dataset referenciado en la model card.

No se publican datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO, SFT) ni innovaciones tecnicas concretas. Tampoco se especifica si el ajuste se realizo mediante LoRA, QLoRA o entrenamiento completo. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y tareas de "cognition" segun las etiquetas declaradas por el autor.
- Soporte orientado a flujos agente ("Agentic") segun etiquetas, sin documentacion adicional sobre tool calling o function calling.
- Inferencia local en hardware de consumo, gracias a su tamano de 2B y a la disponibilidad de pesos GGUF.
- Capacidades multilingues limitadas a ingles y chino.
- No se documentan capacidades de vision, audio, modo thinking ni decodificacion especulativa.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse en un portatil o estacion de trabajo con GPU de consumo para mantener conversaciones en ingles o chino sin depender de APIs externas, dado su tamano de 2,5B parametros.
- Prototipado de agentes ligeros: las etiquetas "Agentic" y "reasoning" sugieren su uso en pipelines de agentes sencillos, aunque el autor no documenta soporte formal de tool calling, por lo que habria que validarlo experimentalmente.
- Generacion de texto en aplicaciones de bajo recurso: util para entornos donde no hay acceso a GPU de datacenter y se requiere un modelo pequeno con licencia permisiva Apache 2.0.
- Filtrado y clasificacion de texto en ingles y chino: por su tamano reducido, es adecuado para tareas de preprocesado o etiquetado en pipelines de datos.
- Base para nuevos fine-tunes: al estar bajo Apache 2.0 y publicarse en transformers y GGUF, sirve como punto de partida para ajustes especificos de dominio.
- Experimentacion academica con modelos MiniCPM: permite estudiar el efecto de fine-tunes sucesivos sobre un base de 2B en entornos de investigacion con recursos limitados.
- Despliegue en edge o dispositivos con memoria restringida mediante GGUF y motores como llama.cpp u Ollama, siempre que se valide el rendimiento real antes de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por tamano (2,5B parametros), en FP16 rondaria unos 5 GB de pesos, y en cuantizaciones de 4 bits aproximadamente 1,5-2 GB, aunque estos valores son estimaciones generales no confirmadas por el autor.
- GPU recomendadas: no disponibles; por tamano, cabria en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores, sin datos oficiales de rendimiento.
- Cabe en GPU de consumo: si, previsiblemente, en cualquier GPU con al menos 4-6 GB de VRAM en cuantizacion, aunque no hay confirmacion del autor.
- Opciones de despliegue: transformers (libreria declarada) y GGUF (formato incluido en el repo), lo que habilita llama.cpp, Ollama y otros motores compatibles con GGUF; no se mencionan vLLM, TGI ni otros.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZENITH-5-FABLE-2B-ZenxPrince | 2,5B | No disponible | Apache 2.0 | Hugging Face (transformers, GGUF) |
| saidutta69/MiniCPM5-2B-Claude-Fable5-heretic (base) | 2B (aprox.) | No disponible | No disponible | Hugging Face |
| MiniCPM familia 2B | 2B (aprox.) | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria. La comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Modelo recien publicado (diciembre de 2026) con cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion comunitaria.
- La model card no documenta arquitectura, contexto, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad real.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados por el autor.
- Idiomas limitados a ingles y chino; no se garantiza soporte de castellano.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de un modelo base cuyas condiciones no se detallan en la informacion disponible, conviene revisar la licencia del base_model antes de uso comercial.
- El nombre del base_model incluye el termino "heretic", lo que sugiere un ajuste orientado a reducir rechazos o salvaguardas; no hay documentacion sobre implicaciones de seguridad.
- No se documenta soporte formal de tool calling, agentes ni modo thinking, pese a las etiquetas; debe validarse antes de asumirlo.
- Tamano del repo de 22,8 GB: indica presencia de multiples formatos o cuantizaciones, pero no se detalla cuales.

## Enlaces

- Hugging Face: https://huggingface.co/ZenxPrince/ZENITH-5-FABLE-2B-ZenxPrince
- Modelo base: https://huggingface.co/saidutta69/MiniCPM5-2B-Claude-Fable5-heretic
- Dataset referenciado: https://huggingface.co/datasets/saidutta69/fable-5-premium-v2
