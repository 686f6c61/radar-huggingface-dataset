# RandomArx/populist-natural_mmbert-base

## Resumen

populist-natural_mmbert-base es un clasificador de texto afinado para la deteccion de discurso populista (`populist`), publicado por el usuario RandomArx en Hugging Face. Se construye mediante fine-tuning supervisado del modelo base jhu-clsp/mmBERT-base, un encoder multilingue derivado de la familia ModernBERT, y se distribuye como un conjunto de subcarpetas, cada una correspondiente a una ejecucion de entrenamiento independiente (conjunto de datos y semilla).

El modelo aborda el problema del desequilibrio de datos entre idiomas en la clasificacion de populismo. Para ello aplica una estrategia de "presupuesto igualado" (matched budget): cada conjunto de entrenamiento contiene el mismo numero total de publicaciones, fijado por el idioma con menos ejemplos, y cada idioma conserva su proporcion natural de ejemplos positivos. El conjunto de test se mantiene completo, lo que permite evaluar la generalizacion real por idioma.

Por su naturaleza es un modelo compacto de clasificacion (encoder base, no generativo) orientado a investigacion en ciencias sociales computacionales y analisis de discurso politico multilingue. La informacion publica disponible es escasa: no se detallan resultados de benchmarks, licencia ni lista de idiomas soportados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base: jhu-clsp/mmBERT-base, familia ModernBERT) |
| Parametros totales | no disponible (el modelo base mmBERT-base es de escala base; cifra exacta no publicada en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; cifra no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 25 idiomas segun la model card (lista concreta no disponible) |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato estandar de transformers; no confirmado explicitamente) |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias (`AutoModelForSequenceClassification`) construido sobre jhu-clsp/mmBERT-base, un encoder multilingue de la familia ModernBERT. La cabeza de clasificacion produce dos etiquetas, donde la etiqueta 1 corresponde a contenido populista. No se trata de un modelo generativo ni de mezcla de expertos, sino de un encoder bidireccional para clasificacion de texto.

El entrenamiento sigue el procedimiento del cuaderno `06_matched_budget_natural.ipynb`. Se generan multiples ejecuciones: el conjunto de entrenamiento es `all` (los 25 idiomas) o un unico idioma (por ejemplo, `english`), y cada ejecucion se repite con semillas 42 a 46. Cada subcarpeta `<training_set>_s<seed>/` contiene un modelo afinado con su propio README con la tasa de aprendizaje y detalles. El presupuesto de entrenamiento se iguala al numero de publicaciones del idioma con menos ejemplos, manteniendo la proporcion natural de positivos por idioma; el early stopping usa solo las muestras igualadas, mientras que la evaluacion se realiza sobre el conjunto de test completo. No se documentan en la informacion disponible el volumen de tokens, la composicion exacta del dataset ni el uso de RLHF/DPO (no aplicable a un clasificador de este tipo).

## Capacidades

- Clasificacion binaria de texto: distingue contenido populista (etiqueta 1) de no populista (etiqueta 0).
- Clasificacion multilingue: cubre hasta 25 idiomas segun la model card, con modelos especificos por idioma y un modelo agregado `all`.
- Analisis de discurso politico: orientado a detectar retorica populista en publicaciones y textos breves.
- Integracion con transformers: carga directa mediante `AutoTokenizer` y `AutoModelForSequenceClassification` con el parametro `subfolder`.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede desplegarse en Hugging Face Inference Endpoints.
- No soporta generacion de texto, tool calling, agentes ni vision; es exclusivamente un clasificador.

## Casos de uso

- Monitorizacion de discurso politico en redes sociales: el modelo clasifica publicaciones multilingues como populistas o no populistas, permitiendo medir la prevalencia de retorica populista por idioma y periodo. Es adecuado por su cobertura de 25 idiomas y su diseno para comparar entre lenguas con presupuestos igualados.
- Investigacion en ciencias sociales computacionales: permite replicar estudios comparados entre paises usando el modelo agregado `all` o los modelos por idioma, con semillas multiples (42-46) para estimar la varianza del entrenamiento.
- Moderacion de contenido asistida: como senal auxiliar para priorizar revision humana de mensajes con posible retorica populista o polarizante, sin sustituir la decision editorial.
- Analisis de medios y seguimiento electoral: clasificacion por lotes de articulos y tuits para construir series temporales de intensidad populista por candidato o partido.
- Filtrado y enriquecimiento de corpus: etiquetado previo de grandes volumenes de texto para seleccionar subconjuntos relevantes antes de un analisis cualitativo o de un modelo generativo posterior.
- Evaluacion comparada de estrategias de entrenamiento: al incluir variantes `all` y por idioma con semillas fijas, sirve como banco de pruebas para estudiar el efecto del presupuesto de datos entre lenguas en tareas de clasificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; al tratarse de un encoder de escala base, la inferencia en FP32 requiere del orden de varios GB y en FP16/INT8 se reduce notablemente. No se confirman cifras en la informacion proporcionada.
- GPU recomendadas: no disponible. Por su tamano de encoder base, es probable que quepa en GPU de consumo, pero no se confirma.
- Cabe en GPU de consumo: probablemente si (modelo de escala base), sin confirmacion explicita.
- Opciones de despliegue: transformers (carga directa), Hugging Face Inference Endpoints (etiqueta `endpoints_compatible`). Compatibilidad con vLLM, llama.cpp, Ollama o TGI no confirmada; al ser un encoder de clasificacion, las opciones generativas no aplican directamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| populist-natural_mmbert-base | no disponible (base) | no disponible | Clasificacion de populismo | no disponible | Hugging Face (RandomArx) |
| jhu-clsp/mmBERT-base (modelo base) | escala base | no disponible | Encoder multilingue general | no disponible en la informacion | Hugging Face (jhu-clsp) |
| Alternativas especificas de clasificacion de populismo | no disponible | no disponible | Clasificacion de populismo | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otros clasificadores de populismo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre datos de redes sociales, puede heredar sesgos de dominio, plataforma y muestra.
- Riesgo de alucinacion: no aplica en sentido generativo, pero el clasificador puede producir falsos positivos y falsos negativos; la etiqueta binaria no captura matices de intensidad.
- Limitaciones de contexto o idioma: la lista concreta de los 25 idiomas no se detalla; el rendimiento por idioma puede variar segun el volumen de datos disponible, ya que el presupuesto se fija por el idioma con menos ejemplos.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no puede asumirse uso comercial sin verificacion previa.
- Caveats para produccion: el modelo se publica como multiples subcarpetas con semillas distintas; es necesario seleccionar explicitamente la variante (`subfolder`) y validar su comportamiento en el dominio objetivo. El repositorio registra cero descargas y cero likes, lo que sugiere ausencia de validacion externa.
- La fecha de creacion indicada (2026-12-07) es futura respecto a la fecha habitual de consulta; conviene verificar la vigencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RandomArx/populist-natural_mmbert-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Cuaderno de entrenamiento citado: `06_matched_budget_natural.ipynb` (no se proporciona URL directa en la informacion disponible)
- Paper, blog, repositorio o demo adicionales: no disponible
