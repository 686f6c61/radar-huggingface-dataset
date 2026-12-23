# WindyTranslate/translate-windy-hplt-ml-en

## Resumen

`translate-windy-hplt-ml-en` es un modelo de traducción automática neuronal bilingüe (malayalam a inglés) publicado por WindyTranslate bajo el paraguas de Windstorm Labs. Se trata de un fine-tuning con LoRA del modelo Marian `HPLT/translate-ml-en-v2.0-hplt_opus` del proyecto HPLT, convertido posteriormente a CTranslate2 en cuantización INT8 para maximizar la velocidad de inferencia en CPU.

El modelo resuelve un caso muy concreto: traducción directa malayalam-inglés en entornos donde no hay GPU disponible, con un tamaño de repositorio de apenas 0,1 GB. Es relevante para despliegues ligeros, pipelines de traducción por lotes y aplicaciones en navegador o servidores modestos, ya que CTranslate2 INT8 permite ejecutar el modelo en CPU con latencia baja.

Al estar construido sobre una arquitectura Marian (transformer encoder-decoder para traducción), no es un modelo generativo de propósito general: su única tarea es la traducción de un par de idiomas, lo que simplifica su integración y reduce los requisitos de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder para traduccion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | malayalam (ml) a ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), derivado de Marian |
| Tamano del repositorio | 0,1 GB |
| Libreria | ctranslate2 |
| Modelo base | HPLT/translate-ml-en-v2.0-hplt_opus |
| Pipeline | translation |

## Arquitectura y entrenamiento

El modelo parte de `HPLT/translate-ml-en-v2.0-hplt_opus`, un modelo Marian del proyecto HPLT entrenado sobre datos de OPUS. Sobre esa base, Windstorm Labs aplicó un fine-tuning con LoRA de rango 8 y alpha 16, con learning rate 2.5e-06 durante 50 pasos, atacando los módulos `q_proj` y `v_proj` de la atención. Se modificaron 36 tensores en total. Los datos de entrenamiento fueron 2.000 pares de frases de `opus100_ml-en`, con semilla 42.

Tras el fine-tuning, los adaptadores se fusionaron en los pesos base y el modelo se convirtió a CTranslate2 con cuantización INT8. El autor publica hashes SHA-256 del `model.bin` original y del artefacto final para verificar la procedencia. La arquitectura Marian es un transformer encoder-decoder clásico para traducción automática, sin mecanismos de decodificación especulativa ni atención lineal.

## Capacidades

- Traducción automática bilingüe malayalam a inglés.
- Inferencia optimizada en CPU gracias a la cuantización INT8 de CTranslate2.
- Decodificación con beam search (la evaluación usa beam 4).
- Modelo pequeño (0,1 GB) apto para despliegues con recursos limitados.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de código.
- No tiene capacidades multimodales (visión, audio) ni modo de razonamiento extendido.
- No es un modelo multilingüe general: solo cubre el par ml-en.

## Casos de uso

- Traducción de documentación técnica y artículos de noticias del malayalam al inglés en servidores sin GPU: el modelo cabe en 0,1 GB y corre en CPU con CTranslate2, lo que permite procesar lotes en máquinas modestas.
- Localización de contenido web en Kerala o comunidades malayalam-hablantes: se integra en pipelines de preprocesado que traducen reseñas, formularios o comentarios antes de pasarlos a un modelo de análisis en inglés.
- Traducción por lotes en pipelines de datos para investigación: al ser bilingüe y ligero, se puede ejecutar en paralelo en varios procesos CPU para traducir corpus de entrenamiento o evaluación.
- Atención al cliente en inglés para usuarios que escriben en malayalam: el modelo traduce la consulta entrante y el sistema responde con un modelo generativo en inglés, reduciendo la dependencia de APIs de traducción externas.
- Sistemas embebidos o aplicaciones de escritorio: el tamaño reducido y la inferencia CPU permiten incluirlo en herramientas offline sin requisitos de GPU.
- Evaluación comparativa de traducción automática de bajo coste: útil como baseline ligero en experimentos de traducción ml-en con FLORES-200 u otros conjuntos.

## Benchmarks y rendimiento

Evaluación publicada por el autor en FLORES-200 devtest (200 frases, beam 4, CTranslate2 INT8 en CPU):

| Metrica | Valor |
|---|---:|
| spBLEU | 28,97 |
| chrF | 55,08 |

No se han publicado resultados comparativos con otros modelos en la información disponible. El autor indica que FLORES-200 es prosa periodística y enciclopédica y que no se realizó evaluación humana.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para inferencia en CPU con CTranslate2 INT8.
- Tamaño en disco: aproximadamente 0,1 GB.
- GPU recomendadas: no son necesarias; cualquier GPU sería sobredimensionada para este modelo.
- Cabe en cualquier equipo consumer, incluso en Raspberry Pi o portátiles básicos, al ejecutarse en CPU.
- Opciones de despliegue: CTranslate2 (librería nativa), con bindings en Python. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un formato GGUF ni un modelo generativo estándar.
- Latencia y throughput: no disponibles en la información proporcionada; al ser INT8 en CPU y 0,1 GB, se espera baja latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| translate-windy-hplt-ml-en | no disponible | no disponible | ml-en | CC-BY-4.0 | CTranslate2 INT8 |
| HPLT/translate-ml-en-v2.0-hplt_opus | no disponible | no disponible | ml-en | CC-BY-4.0 | Marian |
| Otros modelos Marian de OPUS ml-en | no disponible | no disponible | ml-en | variable | Marian / CTranslate2 |

La comparativa directa con el modelo base HPLT es la más relevante: este modelo añade un fine-tuning LoRA sobre 2.000 pares y la conversión a CTranslate2 INT8, lo que reduce el tamaño y acelera la inferencia en CPU a cambio de una posible pérdida mínima de calidad por la cuantización. No se dispone de datos de benchmarks del modelo base en la información proporcionada para comparar spBLEU directamente.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta sesgos específicos.
- Riesgo de alucinación: en traducción automática el riesgo se manifiesta como omisiones, repeticiones o traducciones incorrectas, especialmente en dominios fuera de noticias y enciclopedia.
- Limitaciones de contexto o idioma: solo cubre malayalam a inglés; no traduce en sentido inverso ni otros idiomas.
- Evaluación limitada: solo 200 frases de FLORES-200 y sin evaluación humana; los resultados pueden no generalizar a otros dominios.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es obligatorio mantener la atribución a HPLT y a Windstorm Labs.
- Caveat de producción: el fine-tuning se hizo con solo 2.000 pares y 50 pasos, por lo que la mejora sobre el modelo base puede ser marginal; conviene validar en el dominio concreto antes de desplegar.
- El modelo está cuantizado a INT8, lo que puede introducir pequeñas degradaciones frente a la versión en punto flotante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-ml-en
- Modelo base: https://huggingface.co/HPLT/translate-ml-en-v2.0-hplt_opus
- Catálogo de modelos de Windstorm Labs: https://windytranslate.com/models/translate-windy-hplt-ml-en
- Aplicación web Windy Traveler: https://windytraveler.com
