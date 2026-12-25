# WindyTranslate/translate-tc-big-it-en

## Resumen

`WindyTranslate/translate-tc-big-it-en` es un modelo de traduccion automatica neuronal para la direccion italiano a ingles, publicado por Windstorm Labs (bajo la marca WindyTranslate) dentro de su catalogo abierto de modelos. Se trata de un fine-tune completo del modelo `Helsinki-NLP/opus-mt-tc-big-it-en`, que a su vez deriva de la familia Marian de Helsinki-NLP, orientada a traduccion neuronal de secuencias texto a texto mediante transformers encoder-decoder.

El modelo resuelve la tarea concreta de traducir texto en italiano a ingles. Su relevancia practica es limitada: la evaluacion publicada por el propio autor en FLORES-200 dev arroja chrF++ de 1,54 y BLEU de 0,00 sobre 48 frases, lo que el autor clasifica como "Not recommended". Cuenta con 232.139.926 parametros en formato safetensors (repo de 1,9 GB) y hereda la arquitectura Marian del modelo base.

La ficha se completa con los datos disponibles en el Hub y en la model card; los apartados sin informacion se marcan explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder, seq2seq) |
| Parametros totales | 232.139.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card indica que existen builds CTranslate2 INT8, no incluidas en este repo) |
| Idiomas soportados | italiano (it) a ingles (en); el campo de idiomas del Hub no esta informado |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian propia de la familia `opus-mt`: un transformer encoder-decoder de traduccion automatica neuronal con 232.139.926 parametros. El modelo base es `Helsinki-NLP/opus-mt-tc-big-it-en`, al que se le ha aplicado un fine-tune completo (`deep-finetune`) sobre datos del corpus paralelo OPUS-100.

Segun la model card, se modificaron 37 de 254 tensores respecto al original, con un delta maximo absoluto de peso de 2,943e-01, verificado tensor a tensor el 26 de julio de 2026. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre tecnicas de refinamiento como RLHF o DPO.

## Capacidades

- Traduccion automatica de texto de italiano a ingles, unica direccion soportada.
- Pipeline de generacion texto a texto apto para `transformers` mediante `AutoModelForSeq2SeqLM`.
- Procesamiento por lotes con tokenizer y padding, segun el ejemplo de la model card.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento.
- Capacidad multilingue: limitada a la pareja it-en.

## Casos de uso

- Traduccion de documentacion tecnica de italiano a ingles: el modelo puede traducir bloques de texto en un pipeline `transformers`, aunque la calidad medida es muy baja y requeriria revision humana.
- Generacion de subtitulos o transcripciones traducidas: util como etapa preliminar en un flujo de post-edicion, con control de calidad posterior obligatorio.
- Preprocesado de corpus para investigacion: puede usarse para generar traducciones sinteticas a gran escala donde la calidad no sea critica.
- Traduccion por lotes en entornos offline: el formato safetensors y un tamano de 1,9 GB permiten ejecucion local sin dependencias externas.
- Integracion en APIs compatibles con endpoints de inference: el modelo incluye el tag `endpoints_compatible`, lo que facilita su despliegue en infraestructura gestionada.
- Experimentos de investigacion sobre fine-tuning de Marian: sirve como punto de partida o referencia para estudiar el efecto del fine-tune completo sobre un modelo preentrenado.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (it a en) | 1,54 | 0,00 | Not recommended |

La banda "Not recommended" corresponde a chrF++ inferior a 15 segun la escala del autor (Excellent >=60, Good 45-60, Usable 30-45, Limited 15-30, Not recommended <15). La medicion se realizo el 4 de agosto de 2026 y es una puntuacion de cribado, no un resultado de publicacion.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,93 GB solo de pesos (232 millones de parametros), mas overhead de activaciones y tokenizer; en fp16/bf16 se reduce a unos 0,46 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente, incluidas GTX 1080, RTX 3060 o superiores; tambien A100 y H100 para despliegues de alto rendimiento.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM`; la model card menciona builds CTranslate2 INT8 externas (no incluidas en el repo); tambien es compatible con endpoints de inference.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `WindyTranslate/translate-tc-big-it-en` | 232,1 M | no disponible | chrF++ 1,54 / BLEU 0,00 (FLORES-200 dev, 48 frases) | cc-by-4.0 | Hugging Face |
| `Helsinki-NLP/opus-mt-tc-big-it-en` | no disponible | no disponible | no disponible | cc-by-4.0 | Hugging Face |
| Otros modelos opus-mt it-en | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativos adicionales.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: inherente a todo modelo de traduccion neuronal; sin datos especificos en esta ficha.
- Limitacion de idioma: unica direccion it a en; no admite otros pares ni direccion inversa.
- La evaluacion publicada muestra chrF++ de 1,54 y BLEU de 0,00, lo que sugiere un deterioro severo de la calidad respecto al modelo base; no se recomienda su uso en produccion sin validacion propia.
- Restricciones de licencia: cc-by-4.0 permite uso comercial con atribucion obligatoria a Windstorm Labs y al modelo base Helsinki-NLP.
- La model card aclara que los pesos han sido modificados respecto al original y que la verificacion tensor a tensor acredita procedencia, no calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-tc-big-it-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-it-en
- Catalogo Windstorm Labs: https://windytranslate.com/models/translate-tc-big-it-en
- Aplicacion Windy Traveler: https://windytraveler.com
