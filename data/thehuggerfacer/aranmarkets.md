# TheHuggerFacer/AranMarkets

## Resumen

AranMarkets es un modelo de extracción de características y clasificación de opciones múltiples construido sobre Qwen/Qwen3.5-9B (8.333.882.769 parámetros) por el usuario TheHuggerFacer. Su tarea es ordenar entre 2 y 16 resultados posibles de una pregunta, a partir de evidencia fechada y, opcionalmente, precios de mercado, devolviendo la opción mejor puntuada y una puntuación por alternativa. Está orientado a mercados de predicción (prediction markets) y ejecución local con Transformers.

El modelo se distribuye con código personalizado (`trust_remote_code=True`) y requiere `transformers==5.5.4`, Python 3.10+ y PyTorch con soporte BF16. El repositorio ocupa 34,9 GB y los pesos unos 17,5 GB en disco. La model card reporta una precisión del 70,69% (164/232) sobre eventos históricos de Polymarket en configuración de un paso con precios, frente al 68,10% del favorito de mercado y de dos modelos LogitCast comparados.

La relevancia actual es acotada: se trata de un fine-tune especializado de nicho, con cero descargas y cero likes en el Hub, licencia no especificada y resultados de evaluación con significación estadística débil (p = 0,21 frente al favorito de mercado). No hay resultados de trading en vivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.5-9B); detalles internos no disponibles |
| Parámetros totales | 8.333.882.769 |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (la model card solo menciona BF16 para inferencia) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Pipeline | multiple-choice |
| Librería | transformers (con código personalizado) |
| Tamaño del repositorio | 34,9 GB |
| Modelo base | Qwen/Qwen3.5-9B |

## Arquitectura y entrenamiento

AranMarkets es un fine-tune de Qwen/Qwen3.5-9B con arquitectura transformer, adaptado a una tarea de ranking de opciones (multiple-choice) mediante una API `predict()` implementada en `modeling_aranmarkets.py`. El modelo recibe una pregunta, una lista de 2 a 16 opciones mutuamente excluyentes, evidencia fechada (`state`) y, opcionalmente, precios de mercado, y devuelve un índice de elección y puntuaciones por opción. Las puntuaciones no están calibradas y pueden ser negativas.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí describe el procedimiento de inferencia: un parámetro `steps` controla el número de pasos de razonamiento (por defecto 5; el ejemplo usa 1) y `seed` fija la reproducibilidad. Una llamada puntúa un único orden de opciones; la evaluación promedia varios órdenes. No se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Ranking de 2 a 16 resultados posibles de una pregunta, con puntuación por opción y selección de la mejor.
- Clasificación de preguntas binarias (formato `["Yes", "No"]`), de opción múltiple y de rangos numéricos.
- Procesamiento de evidencia fechada en texto libre (`state`) junto con la pregunta.
- Integración opcional de historial de precios de mercado como señal adicional.
- Modo de razonamiento configurable mediante el parámetro `steps` (1 o 5 pasos).
- Ejecución local con Transformers, sin llamadas a servicios externos.
- El modelo no obtiene noticias, no recupera precios ni ejecuta operaciones: el usuario debe aportar la instantánea de datos.

## Casos de uso

- Evaluación de mercados de predicción: el modelo ordena los resultados posibles de un evento de Polymarket a partir de evidencia fechada y precios, y devuelve la opción con mayor puntuación para comparar con el favorito del mercado.
- Preguntas de rangos numéricos: para preguntas del tipo "¿en qué rango caerá la asistencia final?", el modelo elige entre rangos ofrecidos; según la model card, este es el tipo de pregunta donde AranMarkets obtiene mayor ventaja frente al favorito de mercado (24 aciertos de 38 frente a 17).
- Clasificación de opción múltiple con evidencia: dado un conjunto de alternativas mutuamente excluyentes y un estado textual fechado, el modelo puntúa cada alternativa para priorizar la más probable.
- Análisis retrospectivo de eventos históricos: el modelo puede reproducir rankings sobre paneles de eventos pasados con precios y evidencia, útil para estudiar la calibración de señales de mercado.
- Priorización de hipótesis en investigación: cualquier tarea que consista en ordenar entre 2 y 16 alternativas con contexto textual puede formularse como pregunta de opción múltiple y resolverse con `predict()`.
- Simulación de estrategias de selección: la model card describe simulaciones de retorno bruto invirtiendo 10 USD por evento en la opción mejor rankeada, lo que permite estudiar el comportamiento del modelo como regla de selección (sin órdenes reales).
- Filtrado previo en pipelines de decisión: usar las puntuaciones por opción como señal auxiliar en un sistema mayor que combine varias fuentes, teniendo en cuenta que las puntuaciones no están calibradas.

## Benchmarks y rendimiento

Evaluación sobre 232 eventos históricos de Polymarket (mismos eventos en todas las filas; ambas condiciones incluyen evidencia fechada):

| Modelo o regla | Con historial de precios | Sin historial de precios |
|---|---:|---:|
| AranMarkets · un paso | 164/232 (70,69%) | 132/232 (56,90%) |
| AranMarkets · cinco pasos (por defecto) | 162/232 (69,83%) | 129/232 (55,60%) |
| LogitCast · JEV | 158/232 (68,10%) | 143/232 (61,64%) |
| Qwen 3.5 9B LogitCast | 158/232 (68,10%) | 138/232 (59,48%) |
| Mayor último precio suministrado | 158/232 (68,10%) | — |

Aciertos por tipo de pregunta:

| Precios | Tipo de pregunta | Eventos | Un paso | Cinco pasos | JEV | Qwen | Mercado |
|---|---|---:|---:|---:|---:|---:|---:|
| Con | Binaria | 115 | 95 | 96 | 95 | 98 | 98 |
| Con | Opción múltiple | 79 | 45 | 46 | 44 | 41 | 43 |
| Con | Rangos numéricos | 38 | 24 | 20 | 19 | 19 | 17 |
| Sin | Binaria | 115 | 87 | 86 | 93 | 92 | — |
| Sin | Opción múltiple | 79 | 38 | 34 | 39 | 39 | — |
| Sin | Rangos numéricos | 38 | 7 | 9 | 11 | 7 | — |

Simulación de retornos brutos (10 USD por evento, con historial de precios, sin órdenes reales):

| Regla de selección | Ganancia o pérdida bruta | Retorno sobre el total apostado |
|---|---:|---:|
| AranMarkets · un paso | +85,68 USD | +3,69% |
| AranMarkets · cinco pasos | +13,21 USD | +0,57% |
| LogitCast · JEV | +46,41 USD | +2,00% |
| Qwen 3.5 9B LogitCast | −124,82 USD | −5,38% |
| Favorito de mercado | −239,15 USD | −10,31% |

Significación estadística: con precios, AranMarkets (un paso) y el favorito de mercado discreparon en 22 eventos; AranMarkets acertó solo en 11, el mercado en 5 y ambos fallaron en 6. El test exacto pareado bilateral da p = 0,21; frente a JEV, p = 0,34; frente a Qwen, p = 0,24.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos en BF16 ocupan unos 17,5 GB en disco, por lo que se necesita memoria adicional para activaciones y contexto.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño (8,33 mil millones de parámetros en BF16), encaja en GPU de 24 GB o más (por ejemplo, RTX 4090, A100 40/80 GB, H100), aunque el dato no está confirmado por el autor.
- GPU de consumo: no confirmado; con cuantización no documentada, el BF16 de 17,5 GB exigiría al menos 24 GB de VRAM.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y `transformers==5.5.4`, Python 3.10+ y PyTorch con BF16. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modo `steps=1` es más rápido que el modo por defecto de 5 pasos, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión con precios (232 eventos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AranMarkets | 8,33 B | No disponible | 70,69% (un paso) | No disponible | Hugging Face (0 descargas) |
| LogitCast · JEV | No disponible | No disponible | 68,10% | No disponible | Hugging Face |
| Qwen 3.5 9B LogitCast | ~9 B (según nombre) | No disponible | 68,10% | No disponible | Hugging Face |
| Favorito de mercado (regla) | — | — | 68,10% | — | — |

Sin historial de precios, ambos modelos LogitCast superan a AranMarkets (61,64% y 59,48% frente a 56,90%).

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las obligaciones de atribución.
- Código personalizado: requiere `trust_remote_code=True`; la model card recomienda revisar `modeling_aranmarkets.py` antes de habilitarlo y fijar la misma revisión en las dos cargas con `revision=`.
- Puntuaciones sin calibrar y potencialmente negativas: no deben interpretarse como probabilidades.
- La ventaja frente al favorito de mercado no es estadísticamente significativa (p = 0,21) y la simulación es sensible a pocos eventos: eliminar las dos mayores ganancias deja el resultado en −2,51 USD; pagar dos céntimos más por acción lo reduce a +2,76 USD y tres céntimos más lo lleva a −33,69 USD.
- Sin resultados de trading en vivo; la simulación no verifica cotizaciones ejecutables, tamaño disponible, comisiones, spread ni deslizamiento.
- Solo inglés; no se documenta soporte multilingüe.
- El modelo no obtiene noticias, no recupera precios ni ejecuta operaciones: depende por completo de la instantánea que aporte el usuario.
- La última observación de precio puede estar obsoleta.
- Longitud de contexto no documentada: no se puede garantizar el manejo de evidencias largas.
- Evaluación repetida durante el desarrollo: la model card advierte de incertidumbre adicional por este motivo y por la correlación entre preguntas relacionadas.
- El modelo base (Qwen/Qwen3.5-9B) puede introducir sesgos no evaluados; no se publican análisis de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/TheHuggerFacer/AranMarkets
- Código de inferencia: https://huggingface.co/TheHuggerFacer/AranMarkets/blob/main/modeling_aranmarkets.py
- LogitCast · JEV: https://huggingface.co/kutaytire01/LogitCast/tree/7cef53034fef731d5224798aa357a84334be15e7
- Qwen 3.5 9B LogitCast: https://huggingface.co/kutaytire01/Qwen-3.5-9B-LogitCast/tree/957e76c4e1de6119cbb5b8b73af25c722474baac
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
