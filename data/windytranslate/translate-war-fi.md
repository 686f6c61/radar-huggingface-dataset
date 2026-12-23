# WindyTranslate/translate-war-fi

## Resumen

`translate-war-fi` es un modelo de traduccion automatica neuronal especializado en un unico par de idiomas: de waray (`war`, lengua austronesia hablada en Filipinas) a finlandes (`fi`). Lo publica Windstorm Labs bajo el identificador `WindyTranslate/translate-war-fi` y deriva del modelo base `Helsinki-NLP/opus-mt-war-fi`, sobre el que se ha aplicado un ajuste fino con LoRA posteriormente fusionado en los pesos. La arquitectura es Marian (transformer encoder-decoder de tipo seq2seq), con 75.790.083 parametros y un repositorio de 0,3 GB en formato safetensors.

Su relevancia es acotada pero clara: cubre un par de idiomas de bajos recursos que practicamente no tiene cobertura en modelos multilingues generalistas, y lo hace con una licencia permisiva (Apache 2.0) y una huella de memoria pequena, apta para CPU. No obstante, la propia evaluacion publicada por el autor situa la calidad en una banda "Limited", con chrF++ de 23,07 sobre 48 frases de FLORES-200 dev, por lo que debe tratarse como un modelo experimental o de nicho mas que como una solucion de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 75.790.083 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio (el autor indica que otras builds, incluida CTranslate2 INT8, no se incluyen) |
| Idiomas soportados | waray (`war`) como origen y finlandes (`fi`) como destino, en una sola direccion |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (build unica de transformers) |

## Arquitectura y entrenamiento

El modelo es un Marian de tipo encoder-decoder, la familia empleada por Helsinki-NLP para sus modelos OPUS-MT. El punto de partida es `Helsinki-NLP/opus-mt-war-fi`, que Windstorm Labs no entreno: su aportacion consiste en un ajuste fino con LoRA entrenado sobre datos de corpus paralelo y fusionado despues en los pesos base mediante el metodo denominado `windy-hallmark`.

El autor documenta la magnitud del cambio a nivel de tensor: se modificaron 36 de los 254 tensores, con un delta absoluto maximo de peso de 6,413e-05, verificado tensor a tensor contra el original el 26 de julio de 2026. Es decir, la desviacion respecto al modelo original es muy pequena, lo que sugiere un ajuste conservador. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus paralelo, ni si hubo tecnicas de alineacion o filtrado adicionales.

## Capacidades

- Traduccion de texto de waray a finlandes, en una unica direccion.
- Generacion de texto seq2seq mediante la API estandar de transformers (`AutoModelForSeq2SeqLM`).
- Procesamiento por lotes con padding, segun el ejemplo de uso de la model card.
- No dispone de soporte de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de modo de razonamiento explicito, vision ni audio.
- Capacidad multilingue limitada al par `war` → `fi`.

## Casos de uso

- Traduccion de documentacion administrativa para la comunidad waray en Finlandia: el modelo permite convertir avisos, formularios o notas informativas del waray al finlandes en un entorno local sin dependencia de APIs de pago, aunque la calidad "Limited" obliga a revision humana.
- Preprocesado en pipelines de investigacion linguistica: util para generar traducciones preliminares de corpus en waray que despues se usan como punto de partida en anotacion o en estudios comparativos de lenguas de bajos recursos.
- Traduccion asistida en entornos sin GPU: con 75,8 millones de parametros y 0,3 GB de pesos, el modelo se ejecuta en CPU y cabe en entornos con poca memoria, lo que lo hace viable para prototipos en portatiles o contenedores pequenos.
- Integracion en aplicaciones web de traduccion de bajo coste: la licencia Apache 2.0 permite incrustarlo en productos comerciales, y el pipeline `translation` de transformers simplifica su exposicion mediante una API interna.
- Generacion de subtitulos o transcripciones bilingues para contenido audiovisual en waray: el modelo traduce segmentos cortos por lotes, adecuado para flujos de postproduccion donde se acepta una primera pasada automatica.
- Banco de pruebas para evaluacion de MT de bajos recursos: sirve como referencia reproducible (pesos verificados tensor a tensor frente al original) en experimentos que comparan tecnicas de ajuste fino o cuantizacion sobre pares de idiomas con pocos datos.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (waray → finlandes) | 23,07 | 3,62 | Limited |

El autor mide el resultado el 4 de agosto de 2026 y lo califica explicitamente como una puntuacion de cribado, no como un resultado publicable. La escala de bandas declarada es: Excellent ≥60, Good 45-60, Usable 30-45, Limited 15-30, Not recommended <15 (chrF++). No se han publicado resultados adicionales ni comparaciones con otros sistemas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en precision completa (fp32), dado el tamano de 75,8 millones de parametros; en fp16 o cuantizado baja de forma notable.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente y esta sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer, e incluso en entornos sin GPU dedicada.
- Opciones de despliegue: transformers (soporte nativo, unica build incluida en el repositorio), y potencialmente CTranslate2 u ONNX si el usuario convierte los pesos, aunque el autor indica que esas builds no se distribuyen aqui.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-war-fi | 75,8 M | no disponible | chrF++ 23,07 / BLEU 3,62 (FLORES-200 dev, 48 frases) | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-war-fi | no disponible en la informacion | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Modelos multilingues generalistas (por ejemplo, NLLB-200) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo documentado es el modelo base `Helsinki-NLP/opus-mt-war-fi`, del que este deriva y del que difiere en 36 tensores. No se dispone de datos de rendimiento del base ni de alternativas multilingues en la informacion proporcionada.

## Limitaciones y advertencias

- Unica direccion de traduccion: `war` → `fi`. No soporta el sentido inverso ni otros pares.
- La evaluacion es una puntuacion de cribado sobre 48 frases, no un resultado de publicacion; la banda declarada es "Limited" (chrF++ 23,07), lo que implica calidad insuficiente para uso sin revision humana.
- La verificacion tensor a tensor demuestra que los pesos difieren del original, pero es una afirmacion sobre procedencia, no sobre mejora de calidad.
- El autor advierte de que la calidad no es monotona con el tamano del modelo ni con la cantidad de ajuste fino aplicado.
- No se documentan sesgos conocidos ni riesgos especificos de alucinacion, aunque al tratarse de un modelo seq2seq de traduccion el riesgo de omisiones o mistraducciones es inherente a la tarea.
- No se especifica la longitud maxima de contexto; debe asumirse la del modelo Marian base, no documentada aqui.
- La licencia Apache 2.0 permite uso comercial, pero la atribucion a Helsinki-NLP y a Windstorm Labs debe mantenerse.
- No se incluyen builds cuantizadas (CTranslate2 INT8) en el repositorio, por lo que el despliegue optimizado requiere conversion por parte del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-war-fi
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-war-fi
- Catalogo de modelos de Windstorm Labs: https://windytranslate.com/models/translate-war-fi
- Aplicacion web Windy Traveler: https://windytraveler.com
