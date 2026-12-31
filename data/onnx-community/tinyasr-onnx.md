# onnx-community/TinyASR-ONNX

## Resumen

TinyASR-ONNX es la conversión a ONNX del modelo de reconocimiento automático del habla (ASR) TinyASR, desarrollado originalmente por TelegramMessenger y empaquetado por onnx-community para su uso con Transformers.js. El modelo resuelve la transcripción de voz a texto en más de una treintena de idiomas y variantes dialectales, y su relevancia actual radica en que permite ejecutar ASR completamente en local (Node CPU, y presumiblemente navegador) sin depender de servicios en la nube ni de pipelines nativos específicos.

La arquitectura subyacente es de tipo Zipformer/Zapformer, una familia de codificadores eficientes orientados a reconocimiento de voz, con decodificación integrada TDT o RNN-T dentro del propio grafo ONNX. El repositorio se organiza en carpetas independientes por paquete de idiomas (por ejemplo, `en-es-it-pt`, `he`, `ar`, `ja`), cada una con su propio tokenizador, configuración de preprocesamiento y pesos ONNX, lo que permite descargar únicamente el reconocedor necesario para cada caso de uso.

El tamaño total del repositorio es de 17,0 GB, distribuido entre los distintos paquetes y precisiones (fp32, q8, q4, q4f16). No se han publicado datos detallados de parámetros ni de contexto en la información disponible, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (codificador para ASR con decodificacion TDT o RNN-T integrada en el grafo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible; para Zapformer las distancias relativas saturan a 6.000 posiciones del codificador (aproximadamente dos minutos en la tasa de frames mas alta) |
| Tipos de cuantizacion | fp32 (`model.onnx`), q8 (`model_quantized.onnx`), q4 (`model_q4.onnx`), q4f16 (`model_q4f16.onnx`) |
| Idiomas soportados | Multiples paquetes por idioma o familia: am, ar (y variantes), be, bg-sr-hr-bs-sl-mk, bn, el, en-es-it-pt, en-fa, en-km, en-ru-uk, fa, fr-de, gu-bn-pa-si-or-as, he, hi-mr-ur, hu-fi-et, id-ms, ja, ka-hy, kk-ky, ko, ku, entre otros |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (un grafo por paquete y precision) |

## Arquitectura y entrenamiento

TinyASR emplea un codificador de la familia Zipformer/Zapformer, diseñado para reconocimiento de voz eficiente con atención de contexto completo. El grafo ONNX exportado incluye tanto el frontend de extracción de características como la búsqueda greedy TDT o RNN-T, de modo que la entrada es directamente audio mono a 16 kHz en float32 con forma `[1, samples]` y un índice de idioma `[1]` en int64, y la salida son identificadores de token (`sequences`). No se ha detallado en la información disponible la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron etapas de RLHF o DPO.

Una particularidad relevante de esta conversión es que algunos paquetes provienen de pesos originales de Telegram y otros están marcados como "expanded", es decir, checkpoints dequantizados proporcionados por Telegram; en esos casos la conversión no puede recuperar la precisión original de entrenamiento. Además, la búsqueda greedy integrada sustituye a las capacidades de streaming, detección de idioma, timestamps, formateo de párrafos y beam search que sí existen en el runtime original, por lo que estas funciones no están disponibles en la versión ONNX.

## Capacidades

- Transcripción de voz a texto en audio mono de 16 kHz en formato float32, una locución por llamada.
- Soporte multilingüe mediante paquetes independientes por idioma o familia de idiomas (por ejemplo, `en-es-it-pt` cubre inglés, español, italiano y portugués).
- Selección explícita de idioma mediante un índice entero definido en `preprocessor_config.json`.
- Decodificación greedy TDT o RNN-T integrada en el propio grafo ONNX, sin necesidad de pipeline nativo de TinyASR.
- Ejecución en Node CPU con Transformers.js 4.2.0 o superior, sin registro de pipeline específico.
- Compatibilidad con navegador y WebGPU no verificada según la model card.
- No se documentan capacidades de detección automática de idioma, timestamps, streaming, formateo de párrafos ni beam search en esta conversión.

## Casos de uso

- Transcripción local en aplicaciones de escritorio: integración del grafo ONNX en una app Node o Electron para convertir notas de voz a texto sin enviar audio a servidores externos, usando el paquete `en-es-it-pt` para usuarios hispanohablantes.
- Subtitulado offline de grabaciones cortas: procesar clips de menos de dos minutos con el paquete de idioma correspondiente y generar transcripciones en lotes sobre CPU.
- Asistentes de voz en navegador (con reservas): la model card indica que la compatibilidad con navegador y WebGPU no está verificada, pero el formato ONNX y Transformers.js están pensados para ese escenario, por lo que es un caso de uso a validar experimentalmente.
- Procesamiento de audio confidencial en entornos sanitarios o legales: al ejecutarse íntegramente en local, permite transcribir entrevistas o dictados sin salida de datos a la nube.
- Pipeline de análisis de llamadas multilingües: usar distintos paquetes (`en-es-it-pt`, `fr-de`, `en-ru-uk`) para transcribir grabaciones de atención al cliente en varios idiomas y alimentar sistemas de búsqueda o clasificación posteriores.
- Prototipado rápido con Transformers.js: servir como reconocedor de referencia en demos y pruebas de integración sin necesidad de registrar un pipeline nativo de TinyASR.
- Evaluación comparativa de cuantizaciones: el repositorio permite probar fp32, q8, q4 y q4f16 sobre el mismo audio para medir el impacto en calidad antes de decidir el despliegue en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible. La model card incluye una comprobación cualitativa sobre 15 clips de FLEURS en hebreo que compara ediciones de palabras entre precisiones:

| Precision | Ediciones de palabra (sobre 253 palabras de referencia) | Observaciones |
|---|---|---|
| FP32 | 53 | Referencia |
| Q8 | 55 | Recomendada para empezar en CPU |
| Q4 | 69 | Omitio el habla en un clip |
| Q4F16 | 64 | Omitio el habla en un clip |

Los smoke tests para `tk` y `tt-ba` solo verifican la ejecución, no la precisión. Estos datos no establecen la calidad en el resto de idiomas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño del repositorio es de 17,0 GB repartido entre todos los paquetes y precisiones, por lo que cada paquete individual ocupa una fracción.
- Ejecución verificada en Node CPU con la cuantización Q8.
- GPU recomendadas: no disponible; no se han publicado pruebas en A100, H100, RTX 4090 ni otras GPU.
- Compatibilidad con GPU consumer: no verificada en la información disponible.
- Opciones de despliegue: Transformers.js 4.2.0 o superior (`@huggingface/transformers`), con carga mediante `PreTrainedModel.from_pretrained` y selección de `dtype` (`fp32`, `q8`, `q4`, `q4f16`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card advierte de que la atención de contexto completo tiene coste de memoria cuadrático, por lo que recomienda clips cortos.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos ASR en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinyASR-ONNX | no disponible | no disponible (saturacion a 6.000 posiciones en Zapformer) | Apache 2.0 | ONNX en Hugging Face, uso con Transformers.js |
| Modelos ASR alternativos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La ventana de atención de contexto completo tiene coste de memoria cuadrático: se recomienda usar clips cortos.
- En Zapformer las distancias relativas saturan a 6.000 posiciones del codificador, aproximadamente dos minutos en la tasa de frames más alta.
- La compatibilidad con navegador y WebGPU no está verificada; solo se ha probado en Node CPU.
- Los paquetes marcados como "expanded" provienen de checkpoints dequantizados cedidos por Telegram; la conversión no puede recuperar la precisión original de entrenamiento.
- Las cuantizaciones de 4 bits (Q4 y Q4F16) degradan la calidad en hebreo y omitieron el habla en un clip de la prueba FLEURS; la model card recomienda empezar con Q8 en CPU y validar la calidad por idioma antes de bajar a 4 bits.
- Las funciones de streaming, detección de idioma, timestamps, formateo de párrafos y beam search descritas para el runtime original no están disponibles en esta conversión ONNX.
- No hay datos de sesgos conocidos ni de riesgo de alucinación publicados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `TelegramMessenger/TinyASR`.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria extensa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/onnx-community/TinyASR-ONNX
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Paquete npm de Transformers.js: https://www.npmjs.com/package/@huggingface/transformers
- Carpetas por idioma en el repositorio: https://huggingface.co/onnx-community/TinyASR-ONNX/tree/main/am, https://huggingface.co/onnx-community/TinyASR-ONNX/tree/main/ar, https://huggingface.co/onnx-community/TinyASR-ONNX/tree/main/en-es-it-pt, https://huggingface.co/onnx-community/TinyASR-ONNX/tree/main/he (y el resto disponibles en la raíz del repositorio)
