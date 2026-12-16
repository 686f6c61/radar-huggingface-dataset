# skarbona/flat-price-radar-valuer

## Resumen

Flat Price Radar valuer es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Llama 3.2 3B de Meta, desarrollado por el usuario skarbona. Su proposito es estimar el precio de oferta por metro cuadrado (en zlotys polacos, zł) de pisos nuevos en la ciudad de Wroclaw, Polonia, a partir de una descripcion del inmueble, los pisos mas similares de su misma promocion inmobiliaria y los de promociones cercanas, junto con sus precios de oferta publicados.

El adaptador forma parte del proyecto Flat Price Radar, que monitoriza los precios de oferta que las promotoras publican en dane.gov.pl. La propuesta es interesante porque demuestra que un adaptador de bajo coste (entrenado en una GPU T4 de Google Colab en 2 horas 16 minutos sobre 9.338 pisos) puede acercarse al rendimiento de un LLM comercial con recuperacion (gpt-6-luna) en una tarea vertical de valoracion inmobiliaria, eliminando el coste por inferencia asociado a la API.

El modelo tiene un tamano de repositorio de 0,1 GB, usa la libreria PEFT y se distribuye bajo la licencia llama3.2, lo que implica que su uso esta sujeto a los terminos del modelo base, que ademas esta restringido (gated) en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B) con adaptador LoRA (rank 32, alpha 64, dropout 0,1) en las capas de atencion |
| Parametros totales | No disponible (el adaptador LoRA se anade sobre Llama 3.2 3B, cuyos parametros totales no se detallan en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA (base en 4 bits durante el entrenamiento); no se detallan cuantizaciones de inferencia |
| Idiomas soportados | Ingles (en) y polaco (pl) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 (alpha 64, dropout 0,1) aplicado sobre las capas de atencion de Llama 3.2 3B. El entrenamiento se realizo con QLoRA, manteniendo el modelo base cuantizado en 4 bits, en una GPU T4 de Google Colab durante 2 horas y 16 minutos, con una sola epoca sobre 9.338 pisos listados antes de abril de 2026 del dataset `skarbona/flat-price-radar-prompts`. La tasa de aprendizaje fue de 1e-4 con un schedule coseno, y la funcion de perdida solo computa el token del precio (no el resto del prompt). El notebook de entrenamiento esta publicado en el repositorio del proyecto.

La innovacion principal no es arquitectonica sino de dominio: el prompt se construye de forma estructurada con la descripcion del piso, los pisos mas similares de su misma promocion y los de promociones cercanas, junto con sus precios de oferta previos. El adaptador aprende a predecir el precio por metro cuadrado en zł directamente a partir de ese contexto recuperado, funcionando como un valuador especializado con retrieval integrado en el prompt.

## Capacidades

- Generacion de texto especializada en valoracion de precios de oferta de pisos nuevos en Wroclaw.
- Prediccion de precio por metro cuadrado (zł/m²) a partir de descripcion del inmueble y contexto de comparables.
- Razonamiento sobre contexto estructurado de comparables (pisos similares de la misma promocion y de promociones cercanas).
- Soporte multilingue limitado a ingles y polaco.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad de inferencia determinista con `do_sample=False` y generacion corta (`max_new_tokens=4`), lo que sugiere que el modelo emite directamente el valor numerico del precio.

## Casos de uso

- Valoracion automatizada de pisos nuevos en Wroclaw: el modelo recibe la descripcion del inmueble y los comparables recuperados, y devuelve el precio de oferta por m² en zł, sirviendo como estimador de referencia para compradores o analistas.
- Monitorizacion de precios de promotoras: integrado en un pipeline que procesa los precios publicados en dane.gov.pl, el adaptador permite generar valoraciones de referencia para detectar desviaciones o cambios de estrategia de precios.
- Analisis de mercado inmobiliario local: al ejecutarse en local sin coste por inferencia, permite valorar grandes volumenes de pisos de forma periodica (el proyecto lo compara con XGBoost reentrenado mensualmente).
- Deteccion de anomalias en listados: comparar el precio de oferta publicado con la valoracion del adaptador para senalar pisos potencialmente sobrevalorados o infravalorados.
- Investigacion academica o prototipado en valoracion inmobiliaria con LLMs: el adaptador y su notebook de entrenamiento sirven como ejemplo reproducible de QLoRA aplicado a un dominio vertical con retrieval en el prompt.
- Evaluacion comparativa de metodos de valoracion: el proyecto publica una comparativa frente a XGBoost y a un LLM comercial con retrieval, por lo que el adaptador puede usarse como baseline local en estudios de metodologia.
- Despliegue en entornos con restricciones de privacidad o coste: al ser un adaptador local sobre Llama 3.2 3B, evita enviar datos de inmuebles a APIs externas.

## Benchmarks y rendimiento

Los resultados publicados en la model card miden el error mediano del precio de oferta por m² en pisos listados despues de los usados en entrenamiento:

| Valoracion | Abril a junio 2026 | Desde julio 2026 (test) | Test, nuevas promociones | Test, sesgo |
|---|---|---|---|---|
| XGBoost | 4,4% | 10,4% | 13,0% | -5,0% |
| LLM con retrieval (gpt-6-luna) | 4,3% | 7,1% | 9,4% | +0,0% |
| Mezcla de ambos (valoracion del radar) | 3,8% | 6,8% | 9,0% | -1,0% |
| Este adaptador | 5,0% | 7,6% | 9,3% | -4,0% |

XGBoost se reentrena mensualmente con los mismos pisos; el LLM recibe los mismos prompts; la mezcla es una media geometrica ponderada (80% LLM, 20% XGBoost). El adaptador se acerca al LLM con retrieval sin coste por valoracion, pero requiere GPU. El adaptador aprendio los precios hasta marzo de 2026 y en los meses de test sus estimaciones son un 4% demasiado bajas, porque los pisos nuevos se han listado mas caros desde entonces.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de Llama 3.2 3B en bfloat16, se estima un requisito en torno a 6-8 GB de VRAM, aunque la informacion proporcionada no lo confirma.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una GPU T4 de Google Colab.
- Cabe en GPU de consumo: no confirmado en la informacion, aunque el tamano del modelo base (3B) sugiere compatibilidad con GPUs de consumo de gama media-alta.
- Opciones de despliegue: la model card muestra uso con `transformers` y `peft` (`AutoPeftModelForCausalLM`), con `device_map="auto"` y `dtype=torch.bfloat16`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (error mediano test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flat Price Radar valuer (este adaptador) | Adaptador LoRA sobre Llama 3.2 3B | No disponible | 7,6% | llama3.2 | Hugging Face (requiere aceptar licencia del base) |
| LLM con retrieval (gpt-6-luna) | No disponible | No disponible | 7,1% | No disponible | API comercial |
| XGBoost (proyecto) | No aplica | No aplica | 10,4% | No disponible | Entrenamiento propio |
| Mezcla LLM + XGBoost (radar) | No disponible | No disponible | 6,8% | No disponible | Proyecto Flat Price Radar |

## Limitaciones y advertencias

- El modelo valora precios de oferta de pisos nuevos en Wroclaw segun las listas de precios de promotoras, no los precios de venta reales.
- El prompt debe construirse exactamente como lo hace el proyecto: mediante `prompts` en `flat_price_radar.llm_valuation` y `as_prompt` en `flat_price_radar.fine_tuning`. Un formato distinto degrada la calidad de la prediccion.
- Sesgo temporal: el adaptador aprendio precios hasta marzo de 2026 y en los meses de test subestima un 4% porque los pisos nuevos se han listado mas caros desde entonces.
- El modelo base `meta-llama/Llama-3.2-3B` esta restringido (gated) en Hugging Face: es necesario aceptar su licencia antes de usarlo.
- La licencia llama3.2 impone restricciones de uso comercial derivadas del modelo base; conviene revisar los terminos de Meta antes de un despliegue productivo.
- Riesgo de alucinacion no evaluado en la informacion disponible; al ser un modelo de generacion de texto, puede producir valores numericos plausibles pero incorrectos fuera de la distribucion de entrenamiento.
- Cobertura geografica y de dominio muy acotada (Wroclaw, pisos nuevos); no es un modelo generalista.
- Idiomas limitados a ingles y polaco.
- Requiere GPU para ejecutarse, a diferencia de XGBoost, lo que condiciona el coste de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skarbona/flat-price-radar-valuer
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Dataset de prompts: https://huggingface.co/datasets/skarbona/flat-price-radar-prompts
- Repositorio del proyecto: https://github.com/Skarbona/flat-price-radar
- Notebook de entrenamiento: https://github.com/Skarbona/flat-price-radar/blob/main/notebooks/09_fine_tune_on_colab.ipynb
- Fuente de datos de precios: https://dane.gov.pl
