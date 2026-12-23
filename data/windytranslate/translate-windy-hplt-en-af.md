# WindyTranslate/translate-windy-hplt-en-af

## Resumen

translate-windy-hplt-en-af es un modelo de traducción automática neuronal bilingüe para el par inglés-afrikáans, desarrollado por Windstorm Labs y publicado bajo el perfil WindyTranslate. Se trata de un fine-tuning mediante LoRA del modelo HPLT/translate-en-af-v2.0-hplt_opus, convertido posteriormente a CTranslate2 en cuantización INT8 para inferencia rápida en CPU. La arquitectura subyacente es Marian, un transformer encoder-decoder clásico de traducción automática.

El modelo está pensado para despliegues ligeros en entornos sin GPU, con un tamaño de repositorio de 0,1 GB. Su relevancia radica en que ofrece una alternativa empaquetada y lista para producción (formato CTranslate2 INT8) para un par de idiomas de bajos recursos como el afrikáans, con licencia CC-BY-4.0 y atribución al proyecto HPLT.

El ajuste se realizó sobre 2.000 pares de frases del corpus opus100_en-af, con LoRA de rango 8 y alpha 16 sobre los módulos q_proj y v_proj, y una tasa de aprendizaje de 2,5e-06 durante 50 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | inglés (en) y afrikáans (af) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (binario .bin) |

## Arquitectura y entrenamiento

El modelo parte de HPLT/translate-en-af-v2.0-hplt_opus, un modelo Marian de traducción automática neuronal. La arquitectura Marian es un transformer encoder-decoder estándar, adecuado para tareas de traducción secuencia a secuencia. No se dispone de datos sobre el número de parámetros, la longitud de contexto ni la composición completa del dataset original de HPLT.

El proceso de adaptación consistió en una conversión desde la release Marian original, un fine-tuning con LoRA (rango 8, alpha 16, módulos objetivo q_proj y v_proj, tasa de aprendizaje 2,5e-06, 50 pasos, semilla 42) sobre 2.000 pares de frases de opus100_en-af, la fusión de los pesos LoRA en los pesos base y una cuantización final a INT8. Se modificaron 36 tensores. El autor publica hashes SHA-256 del modelo base y del artefacto resultante para verificación de procedencia.

## Capacidades

- Traducción automática bilingüe en la dirección inglés a afrikáans.
- Inferencia optimizada para CPU mediante CTranslate2 con cuantización INT8.
- Decodificación con beam search (la evaluación se realizó con beam 4).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- No se documenta soporte multilingüe más allá del par en-af.

## Casos de uso

- Traducción de contenido editorial y noticias del inglés al afrikáans: el modelo se evaluó en FLORES-200, un corpus de prosa periodística y enciclopédica, por lo que es adecuado para traducir artículos y textos informativos en ese dominio.
- Localización de documentación técnica y páginas web: al ejecutarse en CPU con CTranslate2 INT8, puede integrarse en pipelines de localización sin necesidad de GPU.
- Traducción por lotes en servidores sin aceleración gráfica: el formato INT8 y el tamaño de 0,1 GB permiten desplegar el modelo en máquinas modestas o contenedores ligeros.
- Servicio de traducción bajo demanda en aplicaciones web: la latencia reducida en CPU facilita su uso como microservicio de traducción para textos cortos.
- Procesamiento de corpus paralelos para investigación: útil para generar traducciones preliminares en estudios de lingüística computacional sobre afrikáans.
- Integración en herramientas de traducción asistida: puede servir como motor de sugerencias en entornos de traducción profesional para el par en-af.

## Benchmarks y rendimiento

Evaluación publicada en FLORES-200 devtest (200 frases, beam 4, CTranslate2 INT8 en CPU):

| Metrica | Valor |
|---|---|
| spBLEU | 39,19 |
| chrF | 63,06 |

No se han publicado resultados comparativos con otros modelos en la información disponible. No se realizó evaluación humana.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el repositorio ocupa 0,1 GB en disco.
- GPU recomendadas: no disponibles; el modelo está optimizado para CPU mediante CTranslate2 INT8.
- Cabe en cualquier equipo consumer, incluidos portátiles sin GPU dedicada, dado su tamaño reducido.
- Opciones de despliegue: CTranslate2 (librería nativa del formato), con posibles integraciones en servidores de traducción basados en CTranslate2.
- Latencia y throughput estimados: no disponibles; el autor no publica cifras de rendimiento en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-en-af | no disponible | no disponible | spBLEU 39,19 / chrF 63,06 en FLORES-200 | CC-BY-4.0 | Hugging Face (CTranslate2 INT8) |
| HPLT/translate-en-af-v2.0-hplt_opus | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otros modelos en-af | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable directo identificado es el modelo base HPLT del que deriva este fine-tuning; no se dispone de datos de rendimiento del base en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre la dirección inglés a afrikáans; no soporta la dirección inversa ni otros pares.
- El fine-tuning se realizó con solo 2.000 pares de frases, lo que puede limitar la generalización fuera del dominio de entrenamiento.
- La evaluación se hizo únicamente sobre FLORES-200 (prosa periodística y enciclopédica) y sin evaluación humana; el rendimiento en otros dominios (conversacional, técnico, literario) es desconocido.
- Riesgo de alucinación y errores de traducción en textos ambiguos o de dominio especializado, inherente a los modelos Marian de este tamaño.
- La licencia CC-BY-4.0 exige atribución al proyecto HPLT y a Windstorm Labs; es compatible con uso comercial siempre que se respete la atribución.
- No se dispone de información sobre sesgos lingüísticos o culturales específicos del par en-af.
- El modelo está empaquetado en CTranslate2, por lo que requiere esa librería para su uso directo; no se ofrecen pesos en safetensors ni GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-en-af
- Modelo base: https://huggingface.co/HPLT/translate-en-af-v2.0-hplt_opus
- Catálogo y puntuaciones del autor: https://windytranslate.com/models/translate-windy-hplt-en-af
- Aplicación web del autor: https://windytraveler.com
