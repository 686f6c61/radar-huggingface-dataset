# PhilippSpohn/obelus-1-e2b

## Resumen

Obelus-1 E2B es un modelo de clasificación de texto especializado en la detección de contenido generado por IA, desarrollado por PhilippSpohn y etiquetado como parte de la familia obelus-1. Está construido sobre la arquitectura Gemma 4 E2B (etiqueta `gemma4_text` en el Hub) y se distribuye como un clasificador binario/de fracción con dos salidas: presencia de IA y fracción de texto generado por IA. El repositorio ocupa 27,1 GB e incluye pesos en safetensors (BF16 fusionados), ONNX FP16, ONNX INT8 y ONNX INT4 con bloques de 32.

El modelo resuelve un problema concreto: determinar si un texto contiene contenido generado por IA y estimar qué proporción del mismo es sintética, con umbrales de operación calibrados para tasas de falsos positivos del 1,0 % y del 0,1 %. Su relevancia práctica reside en que ofrece variantes cuantizadas ligeras (Q4 de 2,48 GB y Q8 de 4,69 GB en ONNX) que permiten desplegar detección de IA en entornos con recursos limitados, algo poco habitual en clasificadores basados en modelos de lenguaje de miles de millones de parámetros.

Los metadatos del Hub indican 4.628.581.669 parámetros en los pesos completos. No se dispone de información sobre licencia, idiomas soportados ni resultados de benchmarks en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Gemma 4 E2B (`gemma4_text`), clasificador con cabeza de dos salidas (logits `[batch, 2]`) |
| Parametros totales | 4.628.581.669 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors), FP16 (ONNX), INT8 (ONNX), INT4 block-32 (ONNX) |
| Idiomas soportados | no disponible (el autor lo describe como multilingüe) |
| Licencia | no disponible |
| Formato de pesos | safetensors, ONNX |
| Pipeline | text-classification |
| Tamano del repositorio | 27,1 GB |
| Salidas | `logits[:, 0]`: logit de contiene-IA; `logits[:, 1]`: logit de fracción de IA |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E2B y añade una cabeza de clasificación que produce dos logits por secuencia: el primero indica la probabilidad de que el texto contenga contenido generado por IA (aplicando sigmoid con una temperatura `T` calibrada) y el segundo estima la fracción de texto que es IA (sigmoid directo). El repositorio incluye un archivo `modeling_obelus.py` junto a `config.json`, tokenizer y pesos fusionados en BF16, lo que indica una implementación personalizada de la cabeza de clasificación sobre el backbone de Gemma 4.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO. La model card remite al informe técnico Obelus-1 para la arquitectura, el entrenamiento y los benchmarks completos, pero esos datos no están incluidos en la información proporcionada. Como innovación destacable, el modelo publica umbrales de operación calibrados por variante cuantizada (Q4 con `T` = 2,31; Q8/FP16 con `T` = 1,93), lo que permite ajustar el punto de corte según la tasa de falsos positivos objetivo.

## Capacidades

- Clasificación de texto para detección de contenido generado por IA (salida binaria contiene-IA).
- Estimación de la fracción de texto generado por IA mediante un segundo logit independiente.
- Umbrales de operación calibrados para 1,0 % y 0,1 % de falsos positivos, diferenciados por variante cuantizada.
- Soporte multilingüe según la descripción del autor (sin lista de idiomas confirmada).
- Ejecución en ONNX Runtime en FP16, INT8 e INT4, además de PyTorch en BF16.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio: es un modelo exclusivamente de clasificación.

## Casos de uso

- Moderación de contenido en plataformas: el modelo puede integrarse como filtro previo para marcar textos sospechosos de ser generados por IA, usando el umbral de 0,1 % de FPR cuando se prioriza evitar falsos positivos sobre la cobertura.
- Detección de fraude académico: la salida de fracción de IA permite estimar qué proporción de un ensayo o trabajo es sintética, no solo si contiene algún fragmento generado.
- Verificación de reseñas y opiniones en comercio electrónico: clasificar reseñas de producto para detectar campañas de opiniones generadas automáticamente, con la variante Q4 desplegable en infraestructura modesta.
- Análisis de contenido en redes sociales: procesar grandes volúmenes de publicaciones con la variante INT8 o INT4 en ONNX Runtime para estimar la prevalencia de texto sintético en un corpus.
- Auditoría de datasets de entrenamiento: filtrar o etiquetar corpus recopilados de la web para cuantificar la contaminación por contenido generado por IA antes de usarlos en entrenamiento.
- Filtrado en pipelines de datos a escala: al ser un clasificador con salidas deterministas y umbrales calibrados, puede ejecutarse por lotes en ONNX Runtime sobre GPUs consumer o incluso CPU con la variante INT4 de 3,9 GB.
- Sistemas de confianza y seguridad: combinar la salida de contiene-IA con la de fracción de IA para construir puntuaciones de riesgo ajustables por política según el umbral de FPR elegido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al informe técnico Obelus-1 en athetize.com para los detalles de benchmarks, pero no incluye cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,3 GB en BF16 (safetensors), 9,3 GB en ONNX FP16, 4,6 GB en ONNX INT8 y 3,9 GB en ONNX INT4.
- GPU recomendadas: para BF16/FP16, GPUs con al menos 12 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100). Para INT8, GPUs de 8 GB o más. Para INT4, GPUs de 6-8 GB.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB y superiores en BF16/FP16; en GPUs de 8 GB con INT8 o INT4.
- Opciones de despliegue: ONNX Runtime (variantes FP16, INT8, INT4), PyTorch con safetensors y `modeling_obelus.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo se basa en Gemma 4 E2B, pero no se han facilitado cifras de rendimiento de ese backbone ni de alternativas de detección de IA.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Obelus-1 E2B | 4.628.581.669 | no disponible | no disponible | Hugging Face (PhilippSpohn/obelus-1-e2b) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es un riesgo relevante antes de integrarlo en producción.
- Idiomas soportados no confirmados: el autor lo describe como multilingüe, pero no hay lista de idiomas ni evaluación por idioma.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación; los umbrales calibrados mitigan el primero a costa de cobertura.
- Los umbrales de operación dependen de la variante cuantizada (Q4 frente a Q8/FP16): usar el umbral incorrecto degrada la calibración de la tasa de falsos positivos.
- El repositorio ocupa 27,1 GB por incluir múltiples formatos; el despliegue debe seleccionar solo la variante necesaria.
- No se documentan sesgos conocidos ni evaluación sobre dominios específicos (código, texto técnico, idiomas distintos del inglés).
- La fecha de creación en el Hub (2026-12-19) y la ausencia de descargas y likes indican un modelo muy reciente y sin validación comunitaria observable.
- No hay soporte documentado para motores de inferencia habituales de LLM (vLLM, llama.cpp, Ollama); la integración debe hacerse vía ONNX Runtime o PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/PhilippSpohn/obelus-1-e2b
- Informe técnico Obelus-1: https://athetize.com/#obelus-1
