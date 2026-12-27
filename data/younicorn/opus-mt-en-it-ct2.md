# Younicorn/opus-mt-en-it-CT2

## Resumen

`Younicorn/opus-mt-en-it-CT2` es una conversión a CTranslate2 del modelo de traducción automática `Helsinki-NLP/opus-mt-en-it`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo traduce de inglés a italiano y está pensado para despliegues de inferencia en producción con CTranslate2, la librería de traducción de alto rendimiento desarrollada por SYSTRAN y mantenida por OpenNMT.

Younicorn publica dos carpetas de pesos cuantizados: una en `float16` (177 MB) y otra en `int8_float16` (93 MB), con la peculiaridad de que cada carpeta puede cargarse en distintos tipos de cómputo en tiempo de carga (float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16). El objetivo es ofrecer una alternativa lista para servir en GPU o CPU con menor huella de memoria que el checkpoint original de Hugging Face Transformers.

La relevancia de esta ficha es acotada: es un modelo de traducción unidireccional en y hacia dos idiomas, sin benchmarks publicados frente a la línea base original, con 0 descargas y 0 likes en el momento de la consulta. Resulta útil como referencia para quienes despliegan pipelines de traducción con CTranslate2 y quieren comparar el coste de cuantizar a int8 frente a float16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de traducción neuronal (arquitectura original de OPUS-MT), convertido a formato CTranslate2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 (int16 para CPU Intel); dos carpetas: `float16/` (177 MB) e `int8_float16/` (93 MB) |
| Idiomas soportados | inglés (en) e italiano (it), dirección en→it |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (`ctranslate2` como librería) |
| Tamano del repositorio | 0,3 GB |
| Pipeline | translation |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-en-it` sigue la arquitectura estándar de los modelos OPUS-MT de Helsinki-NLP: un transformer encoder-decoder entrenado con los datos paralelos del corpus OPUS para el par inglés-italiano. No hay información en la model card sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicó RLHF o DPO; los OPUS-MT originales son modelos supervisados entrenados sobre datos paralelos, sin ajuste por preferencias.

La conversión realizada por Younicorn consiste en llevar los pesos originales a CTranslate2 y aplicar cuantización a 8 bits en los casos `int8_*`. No se documenta ningún cambio en la arquitectura ni reentrenamiento: se trata únicamente de una transformación de formato y precisión para inferencia eficiente. La model card destaca que la carpeta `float16/` puede cargarse como cualquiera de los ocho tipos de cómputo enumerados, mientras que `int8_float16/` se carga únicamente con los tipos int8.

## Capacidades

- Traducción automática unidireccional de inglés a italiano.
- Generación de texto traducido con la calidad propia del modelo OPUS-MT original.
- Inferencia en GPU (CUDA) y en CPU gracias a CTranslate2.
- Carga flexible de precisión en tiempo de ejecución (float16, bfloat16, int8, int16, float32).
- Cuantización int8 con una huella de memoria reducida aproximadamente a la mitad frente a float16.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso (no documentado).
- No dispone de modo de razonamiento, visión, audio ni otras capacidades multimodales.

## Casos de uso

- Traducción de documentación técnica: el modelo puede integrarse en un pipeline de CTranslate2 para traducir manuales, fichas de producto o documentación de API de inglés a italiano con baja huella de memoria (93 MB en int8), lo que permite servirlo en una sola GPU compartida con otros servicios.
- Localización de contenido web a escala: con 154 frases por segundo en GPU en int8, es adecuado para traducir lotes masivos de textos cortos (titulares, descripciones de producto, metadatos) de forma asíncrona en segundo plano.
- Subtitleado y transcripción multilingüe: la ventana de contexto estándar de OPUS-MT suele bastar para segmentos de subtítulos; el modelo traduce líneas individuales de inglés a italiano con baja latencia y consumo de memoria moderado.
- Traducción dentro de aplicaciones de escritorio o embebidas: la carpeta int8_float16 de 93 MB y la versión float16 de 177 MB caben en prácticamente cualquier equipo con CPU moderna, lo que permite ofrecer traducción offline sin dependencias de servicios en la nube.
- Filtrado y anonimización de contenidos: en un pipeline de moderación, el modelo puede traducir texto en inglés a italiano para que modelos de clasificación en italiano puedan analizarlo con mayor precisión.
- Investigación en traducción automática: investigadores que necesitan reproducir experimentos con OPUS-MT en CTranslate2 pueden usar este conversor para medir el impacto de la cuantización int8 en métricas chrf (59,41 en int8_float16 frente a 59,33 en float16 sobre fleurs-en-it).
- Servidores de traducción de bajo coste: en una plataforma multi-inquilino con GPUs compartidas, la cuantización int8 reduce el consumo a 409 MB por proceso frente a 505 MB en float16, permitiendo mayor densidad de modelos por GPU.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card del autor, medidos en una NVIDIA RTX 4070 Ti de 12 GB con CTranslate2 y CUDA:

| Variante | Tamaño | Calidad (fleurs-en-it, chrf) | Velocidad (GPU) | Memoria en proceso |
|---|---|---|---|---|
| `float16/` | 177 MB | 59,33 | 224,6 frases/s | 505 MB |
| `int8_float16/` | 93 MB | 59,41 | 154,0 frases/s | 409 MB |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, BLEU estándar) en la información disponible. La memoria indicada corresponde a carga ligera; un batch mayor incrementa el consumo.

## Requisitos de hardware

- VRAM estimada para inferencia: 409 MB por proceso en `int8_float16` y 505 MB en `float16` con carga ligera, medidos en una RTX 4070 Ti. Con batches grandes el consumo aumenta.
- GPU recomendadas: NVIDIA RTX 4070 Ti (medida por el autor), A100, H100, RTX 4090 y cualquier GPU con CUDA compatible. Con holgura para este modelo, basta una GPU de gama media-baja como RTX 3060.
- Cabe en GPU de consumo: sí. Las 505 MB de `float16` y 409 MB de `int8_float16` caben incluso en tarjetas con 4 GB de VRAM.
- Opciones de despliegue: CTranslate2 es la librería nativa del modelo; puede usarse directamente desde Python, o integrarse en servidores de traducción basados en CTranslate2 como TranslateLocally o NLLB/LibreTranslate configurados con el backend CTranslate2. No se proporcionan pesos GGUF ni safetensors originales en el repo.
- Latencia y throughput: 224,6 frases/s en float16 y 154,0 frases/s en int8_float16 sobre RTX 4070 Ti. No se informa de latencia individual ni de cifras en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `Younicorn/opus-mt-en-it-CT2` | no disponible | no disponible | en→it | Apache 2.0 | CTranslate2, cuantizado | Conversión de `Helsinki-NLP/opus-mt-en-it` a float16 e int8 |
| `Helsinki-NLP/opus-mt-en-it` | no disponible | no disponible | en→it | Apache 2.0 (según repositorio original) | PyTorch (safetensors/bin) | Modelo original del grupo Helsinki-NLP del proyecto OPUS |
| `facebook/nllb-200-distilled-600M` | ~600 M | ~512 tokens (según documentación pública de NLLB) | 200 idiomas | CC-BY-NC 4.0 | PyTorch | Modelo multilingüe; cubre en→it pero con licencia no comercial en la variante base |
| `facebook/m2m100_418M` | ~418 M | ~1024 tokens | 100 idiomas | MIT | PyTorch | Multilingüe, cubre el par en→it con menor tamaño que NLLB |

Advertencia: esta comparativa se basa en datos públicos de los modelos citados y debe verificarse antes de usarse en decisiones de despliegue. El modelo `Younicorn/opus-mt-en-it-CT2` no tiene benchmarks comparativos publicados frente a estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de OPUS-MT, hereda los sesgos de los datos paralelos OPUS, habitualmente no auditados.
- Riesgo de alucinación: inherente a los modelos de traducción neuronal; OPUS-MT puede deformar contenidos en textos muy largos, por lo que no conviene superar la longitud de contexto esperada sin segmentar.
- Idiomas: solo inglés e italiano en dirección en→it. No admite it→en ni otros pares.
- Licencia: Apache 2.0, permisiva para uso comercial, pero conviene verificar los términos exactos del modelo base original `Helsinki-NLP/opus-mt-en-it`, ya que la model card indica la licencia de este repositorio, no necesariamente la del antecesor.
- Caveat de producción: el autor advierte que la memoria reportada corresponde a carga ligera y que un batch mayor incrementa el consumo.
- Calidad: no hay evaluaciones de calidad comparadas con el modelo base original ni con NLLB/M2M; los únicos datos son los chrf sobre fleurs-en-it indicados en la model card.
- Disponibilidad: 0 descargas y 0 likes en Hugging Face en el momento de la consulta; el repositorio es muy reciente (creado y actualizado el 26 de diciembre de 2026) y no tiene mantenimiento demostrado.
- Precisión: la carpeta `int8_float16/` solo carga con tipos int8, lo que puede limitar la portabilidad a entornos sin soporte int8 en CPU.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-it-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-it
- Repositorio CTranslate2: https://github.com/OpenNMT/CTranslate2
- Proyecto OPUS: https://opus.nlpl.eu/
- Documentación de Hugging Face sobre CTranslate2: https://huggingface.co/docs/transformers/main/en/ctranslate2
