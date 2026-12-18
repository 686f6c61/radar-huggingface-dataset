# olaverse/MIST-Extract-1.0

## Resumen

MIST-Extract-1.0 es un modelo de extracción estructurada de información desarrollado por Olaverse, un fine-tune completo de Qwen/Qwen3.5-4B-Base (4.539.265.536 parámetros) con el codificador de visión congelado. Su tarea es convertir un documento (texto, fotografía o escaneo) en JSON siguiendo una plantilla proporcionada por el usuario, devolviendo además una confianza calibrada por campo (error de calibración de 0,008 en campos de validación). Está orientado a documentos de negocios africanos y a inglés, con soporte para más de 30 idiomas, incluidas 21 lenguas africanas.

El modelo destaca por su rendimiento en extracción sin OCR en documentos en inglés (91,8 % de documentos completamente correctos en un conjunto de 486 documentos) y por ser el mejor evaluado en extracción de entidades en 21 lenguas africanas (0,728 en MasakhaNER 2.0, frente a 0,393 de NuExtract3). Comparte el formato de plantilla de NuExtract, lo que facilita migrar plantillas existentes sin cambios.

Es relevante ahora porque cubre un nicho poco atendido —documentos de mobile money, recibos, cartas y formularios en lenguas africanas— con un modelo de 4B que puede desplegarse en hardware modesto y que ofrece confianza por campo para enrutar valores dudosos a revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5, `Qwen3_5ForConditionalGeneration`), codificador de visión congelado |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens en el base; servido a 131.072 |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en, fr, ar, pt, es, ru, zh, hi, id, tr, de, yo, ig, ha, pcm, sw, am, so, zu, xh, rw, lg, luo, ny, sn, tn, tw, wo, ee, fon, bm, mos, bbj |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (Apache-2.0) mediante un fine-tune completo, manteniendo congelado el codificador de visión. La entrada es una plantilla JSON (que define la forma de la salida y el tipo de cada hoja: `verbatim-string`, `string`, `number`, `integer`, `date`, `date-time`, `boolean`, enumeraciones, listas y listas de objetos), un documento en texto y/o una imagen (escalada a aproximadamente 1,3 megapíxeles) y, opcionalmente, instrucciones adicionales. La salida es un JSON con la forma de la plantilla más una confianza en [0, 1] por campo.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. La innovación destacable es la confianza calibrada por campo, calculada a partir de las probabilidades de token, y el enfoque OCR-free: el modelo procesa la imagen directamente sin pipeline de OCR previo. El repositorio incluye `mist_extract.py` con la clase `Extractor` para inferencia y procesamiento por lotes.

## Capacidades

- Extracción de información estructurada a JSON a partir de texto, imagen o ambos, guiada por plantilla.
- Confianza calibrada por campo para decidir qué valores requieren revisión humana.
- Comprensión de documentos sin OCR (recibos, avisos, correos, contratos, formularios, capturas de pantalla).
- Extracción de entidades nombradas en 21 lenguas africanas (personas, organizaciones, lugares, fechas).
- Soporte multilingüe en más de 30 idiomas, con especial foco en inglés y lenguas africanas.
- Instrucciones opcionales para normalizar formatos o definir campos (por ejemplo, "importes en kobo").
- Compatible con plantillas de NuExtract sin modificaciones.
- Inferencia por lotes (`extract_batch`) y despliegue en vLLM como checkpoint `Qwen3_5ForConditionalGeneration`.
- No se menciona soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Procesamiento de confirmaciones de mobile money y alertas bancarias: el modelo extrae importe, remitente, fecha y referencia desde SMS o capturas de pantalla, usando la confianza por campo para marcar transferencias dudosas antes de conciliarlas.
- Digitalización de recibos y facturas de comercios africanos: a partir de una foto del recibo, rellena una plantilla con comercio, artículos, cantidades, precios y método de pago en naira, cedis, chelines o rand, sin necesidad de OCR.
- Extracción de datos de cartas y formularios (alquiler, escolar, avisos, reclamaciones): convierte documentos en texto o escaneados en JSON con campos tipados (`date`, `number`, enumeraciones) listos para bases de datos.
- Enriquecimiento de entidades en corpus multilingües africanos: extrae nombres de personas, organizaciones y lugares en 21 lenguas africanas para pipelines de anonimización, búsqueda o análisis.
- Automatización de back-office con revisión humana selectiva: umbral de confianza (por ejemplo, 0,8) para enviar automáticamente los campos seguros y derivar a un operador los inciertos, reduciendo el coste de revisión manual.
- Integración en pipelines de extracción por lotes: con `extract_batch` o vLLM se procesan miles de documentos en paralelo; el modelo base de 4B permite servir en una sola GPU.
- Normalización de formatos variables: con `instructions` se fuerza, por ejemplo, que los importes se devuelvan en kobo o que las fechas salgan en ISO `YYYY-MM-DD`, facilitando la carga en sistemas contables.

## Benchmarks y rendimiento

| Benchmark / conjunto | MIST-Extract-1.0 | NuExtract3 | Qwen3.5-4B | GLiNER2.5-multi |
|---|---|---|---|---|
| Documentos en inglés completamente correctos (486 documentos) | 91,8 % | 67,9 % | no disponible | no disponible |
| Exactitud de campos en conjunto de validación general | 0,941 | 0,922 | no disponible | no disponible |
| MasakhaNER 2.0 (21 lenguas africanas, exactitud de campo) | 0,728 | 0,393 | 0,432 | 0,452 |
| Velocidad (documentos/segundo) | 6,0 | 5,6 | no disponible | no disponible |
| Error de calibración (campos de validación) | 0,008 | no disponible | no disponible | no disponible |

En recibos fotografiados en inglés el modelo obtiene todos los campos correctos según la model card. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 4.539.265.536 parámetros ocupan aproximadamente 9,1 GB de pesos; con caché KV y procesamiento de imagen se recomienda al menos 12-16 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para servicio de alto rendimiento; RTX 4090 (24 GB) para desarrollo y producción de volumen medio.
- Cabe en GPU de consumo: sí, en RTX 4090 y GPUs con 16 GB o más en bf16; con cuantización a 8 bits o 4 bits (no publicada en el repo) cabría en GPUs de 8-12 GB, aunque no se ofrecen pesos cuantizados oficiales.
- Opciones de despliegue: transformers (>=5.17) con el script `mist_extract.py` incluido en el repo, vLLM como `Qwen3_5ForConditionalGeneration` (soportado tal cual), y API gestionada de Olaverse (`mist-extract-1.0` en `POST /v1/extract`).
- Latencia y throughput: 6,0 documentos por segundo según la model card, ligeramente superior a NuExtract3 (5,6 documentos por segundo) en el mismo tamaño.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (documentos inglés correctos) | MasakhaNER 2.0 | Licencia |
|---|---|---|---|---|---|
| MIST-Extract-1.0 | 4,5B | 262.144 (servido a 131.072) | 91,8 % | 0,728 | Apache-2.0 |
| NuExtract3 | 4B (mismo base) | no disponible | 67,9 % | 0,393 | no disponible en la información |
| MIST-Extract-Flash-1.0 | 2B | no disponible | no disponible (1,6× más rápido) | no disponible | no disponible |
| Qwen3.5-4B (base) | 4B | 262.144 | no disponible | 0,432 | Apache-2.0 |
| GLiNER2.5-multi | no disponible | no disponible | no disponible | 0,452 | no disponible |

MIST-Extract-1.0 supera a NuExtract3 en todas las partes del conjunto de validación (0,941 frente a 0,922 en documentos generales) con el mismo tamaño y algo más de velocidad. Frente a Qwen3.5-4B base y GLiNER2.5-multi, la ventaja en lenguas africanas es amplia (0,728 frente a 0,432 y 0,452).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el entrenamiento está sesgado hacia documentos de negocios africanos y documentos en inglés, lo que puede reducir el rendimiento en otros dominios.
- Riesgo de alucinación: como todo modelo generativo, puede inventar valores en campos ausentes; la confianza calibrada mitiga el riesgo, pero no lo elimina, y conviene aplicar umbrales de revisión.
- Limitaciones de contexto e idioma: aunque soporta más de 30 idiomas, el foco declarado son inglés y lenguas africanas; para facturas occidentales generales, PDF multipágina y recibos extranjeros el autor recomienda un extractor general como NuExtract3.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero el modelo base y el codificador de visión congelado deben cumplir también sus respectivas licencias.
- Caveats para producción: las confianzas por campo requieren probabilidades de token, por lo que en vLLM hay que decodificar con acceso a logprobs o usar el `Extractor` del repo; las imágenes se escalan a ~1,3 megapíxeles, lo que puede perder detalle en documentos muy densos; no hay pesos cuantizados oficiales publicados.
- El modelo tiene 59 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es aún escasa.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/MIST-Extract-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Versión Flash (2B): https://huggingface.co/olaverse/MIST-Extract-Flash-1.0
- NuExtract3 (comparativa): https://huggingface.co/numind/NuExtract3
- Consola de desarrollador de Olaverse: https://console.olaverselab.com
- Documentación de la API de extracción: https://docs.olaverselab.com/api/extraction/
