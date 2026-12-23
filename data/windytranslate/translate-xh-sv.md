# WindyTranslate/translate-xh-sv

## Resumen

`translate-xh-sv` es un modelo de traducción automática neuronal para el par de idiomas xhosa (`xh`) → sueco (`sv`), publicado por Windstorm Labs bajo el identificador WindyTranslate/translate-xh-sv. Se trata de un fine-tune completo del modelo Marian de Helsinki-NLP `Helsinki-NLP/opus-mt-xh-sv`, entrenado sobre datos del corpus paralelo OPUS-100. El modelo resuelve la traducción unidireccional de textos en xhosa a sueco, un par de bajos recursos donde las opciones comerciales son escasas.

Arquitectura Marian (transformer encoder-decoder para traducción), con 75.772.128 parámetros en total y un tamaño de repositorio de 0,3 GB en formato safetensors. La relevancia actual radica en que ofrece una alternativa con licencia Apache 2.0, fácilmente desplegable con la librería `transformers`, para un par lingüístico poco cubierto. El autor declara que 253 de los 254 tensores originales fueron modificados mediante fine-tuning profundo, con una delta absoluta máxima de peso de 1,037e-02.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder, seq2seq) |
| Parametros totales | 75.772.128 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio (el autor menciona builds CTranslate2 INT8 fuera de este repo) |
| Idiomas soportados | Xhosa (origen) y sueco (destino); dirección única xh → sv |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un Marian de tipo transformer encoder-decoder, la arquitectura estándar de la familia OPUS-MT de Helsinki-NLP para traducción automática. El modelo base `Helsinki-NLP/opus-mt-xh-sv` fue entrenado originalmente por Helsinki-NLP; Windstorm Labs no entrenó el modelo original, sino que aplicó un fine-tune completo (`deep-finetune`) sobre datos del corpus paralelo OPUS-100. Según la model card, se modificaron 253 de los 254 tensores, verificado tensor a tensor contra el original el 2026-07-26, con una delta máxima absoluta de peso de 1,037e-02.

No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Traducción automática unidireccional de xhosa a sueco.
- Generación de texto de tipo seq2seq mediante `AutoModelForSeq2SeqLM` y `generate()`.
- Procesamiento por lotes (batch) con tokenización y padding.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multimodales (visión, audio) ni modo de razonamiento.
- Cobertura multilingüe limitada estrictamente al par xh → sv.

## Casos de uso

- Traducción de documentación y contenidos web del xhosa al sueco: el modelo permite convertir textos en xhosa a sueco mediante una simple llamada a `generate()` con la API de `transformers`, adecuado para pipelines de localización de contenido.
- Traducción de comunicaciones institucionales en Sudáfrica hacia audiencias suecas: útil en organismos con presencia en ambos contextos lingüísticos, dado que el par xh-sv tiene pocas alternativas con licencia abierta.
- Preprocesamiento en pipelines de análisis multilingüe: el modelo puede integrarse como paso previo para normalizar textos en xhosa a sueco antes de aplicar modelos de clasificación o resumen entrenados en sueco.
- Traducción por lotes de corpus de investigación: al soportar batch y ser ligero (0,3 GB), es viable procesar grandes volúmenes de texto en entornos con recursos limitados.
- Integración en aplicaciones de traducción de bajo coste: el tamaño reducido (75,7 M de parámetros) permite desplegarlo en CPU o en GPU de gama baja para servicios de traducción internos.
- Base para fine-tuning adicional: al estar en formato safetensors y con licencia Apache 2.0, puede servir como punto de partida para ajustes específicos de dominio en el par xh → sv.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (Xhosa → Sueco) | 32,70 | 7,21 | Usable |

Medido el 2026-08-04. El autor indica que es una puntuación de cribado (screening), no un resultado de publicación. Las bandas declaradas son: Excelente ≥60, Bueno 45–60, Usable 30–45, Limitado 15–30, No recomendado <15 (chrF++).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (75,7 M de parámetros, ~0,3 GB de pesos); en FP16 alrededor de 0,15 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU.
- Cabe en GPU consumer y en entornos sin GPU: el tamaño reducido lo hace apto para CPU y dispositivos de borde.
- Opciones de despliegue: `transformers` (safetensors), endpoints de Hugging Face; el autor menciona builds CTranslate2 INT8 fuera de este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-xh-sv | 75,7 M | No disponible | chrF++ 32,70 (FLORES-200 dev, 48 frases) | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-xh-sv (base) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otros modelos xh-sv | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Dirección única: solo traduce xhosa → sueco; no soporta la dirección inversa.
- La evaluación es una puntuación de cribado de 48 frases, no un resultado de publicación; la calidad real en producción puede diferir.
- La verificación de pesos demuestra que el modelo difiere del original, pero no garantiza mejoras de calidad.
- Calidad no monótona con el tamaño del modelo ni con la cantidad de fine-tuning aplicado, según el autor.
- Riesgo de alucinación y errores de traducción propios de modelos Marian de tamaño reducido, especialmente en textos largos o dominios especializados.
- No se documentan sesgos conocidos ni cobertura de variantes dialectales del xhosa.
- Licencia Apache 2.0 permite uso comercial, pero se exige atribución al modelo original de Helsinki-NLP.
- No incluye builds CTranslate2 INT8 en el repositorio; habría que obtenerlos por separado para despliegue optimizado.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-xh-sv
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-xh-sv
- Catálogo del autor: https://windytranslate.com/models/translate-xh-sv
- Aplicación web del autor: https://windytraveler.com
