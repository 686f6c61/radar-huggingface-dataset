# zjgkkn/qwen3.5-2b-steam-reviews-lora

## Resumen

El modelo `zjgkkn/qwen3.5-2b-steam-reviews-lora` es un adaptador LoRA (Low-Rank Adaptation) construido sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario zjgkkn. Su proposito es muy especifico: a partir de una captura de pantalla de un videojuego de Steam, junto con su ano de lanzamiento, generos y etiquetas de usuario, predice dos variables discretas: el numero de resenas de usuarios que recibira el juego y el porcentaje de resenas positivas. No se trata de un modelo de proposito general, sino de un clasificador especializado que reutiliza las capacidades multimodales del modelo base.

La relevancia de este adaptador reside en su enfoque practico y acotado: demuestra como un modelo de vision-lenguaje de 2.000 millones de parametros puede adaptarse mediante LoRA a una tarea de prediccion estructurada con datos tabulares y visuales combinados. El adaptador clasifica la prediccion en dos digitos (clase 0-9), donde el primer digito representa el rango de numero de resenas y el segundo el rango de porcentaje de resenas positivas.

El adaptador tiene un tamano de repositorio de 0,1 GB, lo que refleja que solo se distribuyen los pesos del adaptador, no el modelo base completo. Esta pensado para ejecutarse en una GPU de 8 GB en bfloat16 y se distribuye bajo licencia Apache-2.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre Qwen/Qwen3.5-2B (transformer multimodal vision-lenguaje) |
| Parametros totales | No disponible (el adaptador LoRA distribuido ocupa 0,1 GB; los parametros del modelo base son 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat16 (probado); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-2B, un modelo multimodal de tipo image-text-to-text. La adaptacion LoRA utiliza rango 16 y alpha 32, aplicada sobre las proyecciones de atencion y MLP de todas las capas del modelo de lenguaje. La torre de vision permanece congelada durante el entrenamiento, y la funcion de perdida solo computa los tokens de la respuesta, no los del prompt. Esta configuracion es coherente con un ajuste eficiente orientado a una tarea de clasificacion estructurada.

El entrenamiento se realizo con datos del dataset FronkonGames Steam Games Dataset (licencia MIT), que cubre juegos lanzados en Steam entre 2013 y 2026. Para cada juego se utilizaron hasta cuatro capturas de pantalla (miniaturas de 600×338 de Steam), el ano de lanzamiento, los generos, las etiquetas de usuario, y el numero y porcentaje de resenas positivas mostrados en la tienda en noviembre de 2026. Se entrenó con 105.059 juegos de 2013-2025 y 13.258 de 2026. Los datos no se distribuyen publicamente.

La innovacion tecnica principal no esta en la arquitectura, sino en el metodo de inferencia: en lugar de generar texto autoregresivamente, el adaptador lee las probabilidades de los diez tokens correspondientes a los digitos 0-9 inmediatamente despues del prompt. La media de estas probabilidades, o clase esperada, constituye un pronostico mas fino que la simple generacion del digito mas probable. Para el porcentaje de resenas positivas, se anade la clase de resenas mas probable a partir de 10 resenas y se leen de nuevo los digitos.

## Capacidades

- Prediccion del numero de resenas de Steam de un videojuego a partir de una captura de pantalla, ano de lanzamiento, generos y hasta cinco etiquetas de usuario.
- Prediccion del porcentaje de resenas positivas del mismo juego, clasificado en rangos de 10 clases.
- Clasificacion en dos digitos (0-9) para cada una de las dos variables, con capacidad de devolver "-" cuando hay menos de 10 resenas.
- Lectura de probabilidades de tokens para obtener una prediccion continua (media de la distribucion sobre las clases) en lugar de una unica clase discreta.
- Procesamiento de imagenes: acepta capturas de pantalla redimensionadas a 600×338 sin ampliacion.
- Capacidad multimodal heredada del modelo base (vision y texto), aunque el adaptador esta especializado en la tarea descrita.
- No soporta tool calling ni function calling de forma nativa para esta tarea.
- No esta disenado para razonamiento multi-paso ni para uso como agente.
- Capacidades multilingues limitadas al ingles (idioma declarado en la model card).

## Casos de uso

- Prediccion de rendimiento comercial de videojuegos indie: un estudio o publisher puede introducir una captura de pantalla de su juego, el ano previsto de lanzamiento, los generos y las etiquetas de Steam para obtener una estimacion del numero de resenas y del porcentaje de resenas positivas, y comparar su proyecto con juegos similares del mismo ano y genero.
- Analisis de mercado para inversores y analistas: permite estimar el atractivo potencial de un catalogo de juegos a partir de material visual y metadatos, comparando juegos del mismo ano y genero primario para normalizar las expectativas.
- Herramienta educativa o de divulgacion: el demo "Steam Review Forecaster" en Hugging Face Spaces permite a cualquier usuario probar el modelo en el navegador, lo que lo hace util para talleres sobre modelos multimodales y adaptadores LoRA.
- Juego interactivo "Shot Call": el modelo se integra en un juego de navegador donde el usuario debe elegir, entre dos juegos del mismo genero lanzados en 2026, cual tendra mas resenas; el modelo actua como oponente o referencia de prediccion.
- Investigacion sobre adaptacion eficiente: sirve como caso de estudio reproducible (el codigo de recoleccion, entrenamiento y evaluacion esta en GitHub) para investigadores que quieran aplicar LoRA a tareas de prediccion estructurada con datos multimodales.
- Filtrado o priorizacion en plataformas de descubrimiento de juegos: un sistema podria usar el modelo para ordenar o etiquetar juegos candidatos segun su potencial de resenas, aunque con las cautelas descritas en las limitaciones.
- Prototipado rapido de clasificadores multimodales: dado que el adaptador ocupa solo 0,1 GB y cabe en una GPU de 8 GB, es adecuado para experimentar con tecnicas de lectura de probabilidades de tokens en lugar de generacion autoregresiva.

## Benchmarks y rendimiento

Los resultados de evaluacion proporcionados en la model card son los siguientes. La evaluacion se realizo sobre juegos reservados para test. El pronostico de un juego es la media sobre sus capturas de pantalla. Un par de juegos del mismo ano y genero primario cuyos recuentos de resenas difieren al menos el doble se ordena correctamente cuando el juego con mas resenas tiene el pronostico mas alto; el azar es del 50%.

| Metrica | 2026: 3.315 juegos, todas las capturas | 2013-2025: 2.000 juegos, una captura cada uno |
|---|---|---|
| Pares en el orden correcto | 78,3% | 76,9% |
| Pares con diferencia cuatriple, el juego mayor con 10+ resenas | 84,1% | 81,8% |
| Clase de resenas exacta | 34,1% | 32,3% |
| Clase de resenas con desviacion maxima de una | 74,1% | 72,5% |
| Error del porcentaje de resenas positivas, juegos con 10+ resenas | 11,1 puntos | 11,3 puntos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el adaptador esta especializado en una tarea de prediccion concreta y no en tareas generales de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: cabe en una GPU de 8 GB en bfloat16, segun la model card.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con al menos 8 GB de VRAM deberia ser suficiente (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070, A100, H100).
- Cabe en GPU de consumo: si, en GPUs consumer con 8 GB o mas de VRAM.
- Opciones de despliegue: el adaptador se usa con las librerias PyTorch, Transformers y PEFT (probado con Python 3.12, PyTorch 2.11, Transformers 5.23 y PEFT 0.22). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (adaptadores LoRA especializados en prediccion de resenas de Steam sobre modelos multimodales). El modelo base Qwen/Qwen3.5-2B podria considerarse una referencia, pero no es un modelo especializado en esta tarea y no se dispone de sus especificaciones completas en la informacion facilitada.

## Limitaciones y advertencias

- Los recuentos de resenas son una instantanea: los juegos de 2026 llevaban semanas o meses a la venta en el momento de la captura de datos (noviembre de 2026), por lo que las predicciones para juegos recientes pueden estar sesgadas.
- El modelo solo ve una captura de pantalla, el ano, los generos y cinco etiquetas; no tiene acceso al precio, trailers, marketing ni al propio juego, factores que influyen decisivamente en el exito comercial.
- Conoce unicamente Steam: su audiencia, etiquetas y generos de 2013-2026. No es extrapolable a otras plataformas ni a otros periodos.
- Una sola captura produce un pronostico ruidoso; se recomienda promediar varias capturas para reducir la varianza.
- El modelo juzga por la apariencia y la descripcion, no por la calidad real del juego: muchos juegos buenos reciben pocas resenas, por lo que el pronostico debe interpretarse como "juegos que se parecen a este suelen recibir aproximadamente esta cantidad de resenas".
- Riesgo de alucinacion: aunque la tarea es de clasificacion y no de generacion libre, el modelo podria producir digitos fuera de rango o respuestas malformadas en casos limite; el script `predict.py` mitiga esto leyendo probabilidades de tokens.
- Limitacion de idioma: solo se declara soporte de ingles; generos y etiquetas deben usar los nombres en ingles de Steam.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse; el adaptador hereda la licencia Apache-2.0.
- No esta afiliado ni respaldado por Valve; Steam es una marca registrada de Valve Corporation.
- Los datos de entrenamiento no se distribuyen, lo que limita la reproducibilidad completa del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zjgkkn/qwen3.5-2b-steam-reviews-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Codigo de recoleccion, entrenamiento y evaluacion: https://github.com/kvladsrc/gym/tree/main/qwen_review
- Demo en Hugging Face Spaces (Steam Review Forecaster): https://huggingface.co/spaces/hugging-apps/steam-review-forecaster
- Juego interactivo Shot Call: https://shotcall.bonfirelit.dev/
- Dataset FronkonGames Steam Games Dataset (MIT): no se proporciona enlace directo en la informacion disponible.
