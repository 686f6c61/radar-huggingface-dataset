# SonoJot/sonojot-global-mobile-v1

## Resumen

SonoJot Compact Global v1 es un modelo de reconocimiento automático del habla (ASR) multilingüe desarrollado por SonoJot, orientado a la transcripción local en el navegador y en dispositivos móviles. Está construido como un fine-tune de CohereLabs/cohere-transcribe-2.0-nano (con ufakai/ufakzeka-kulak como base secundaria) y se distribuye en formato ONNX comprimido en nueve ficheros `.gz` que suman 196.056.086 bytes y se expanden a 223.721.935 bytes antes de la inferencia.

El modelo cubre 15 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, turco, vietnamita y chino mandarín) con una única instalación. Su propuesta principal es la eficiencia: el codificador multilingüe emplea una mezcla de pesos de 2 y 4 bits, el decodificador usa pesos de 4 bits y el adaptador de árabe se expande como tensor externo solo cuando se activa ese idioma.

Es relevante porque demuestra que un ASR multilingüe puede ejecutarse íntegramente en el cliente (navegador de escritorio con aproximadamente 1 GiB de memoria adicional del renderer) sin depender de servicios en la nube, con licencia Apache 2.0 y sin necesidad de conexión tras la descarga inicial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador tipo transformer para ASR, con adaptador específico para árabe y reconocedor compacto separado para turco |
| Parametros totales | no disponible (pesos cuantizados; el paquete comprimido ocupa 196.056.086 bytes y se expande a 223.721.935 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (acepta audio mono a 16 kHz en fragmentos de hasta 35 segundos) |
| Tipos de cuantizacion | Codificador: mezcla de 2 bits y 4 bits; decodificador: 4 bits; adaptador de árabe expandido como tensor externo; reconocedor turco con pesos agrupados y tabla posicional acortada |
| Idiomas soportados | 15: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, tr, vi, zh |
| Licencia | Apache 2.0 (extractor de características: MIT) |
| Formato de pesos | ONNX comprimido en 9 ficheros `.gz` (requiere el runtime Compact Global de SonoJot) |

## Arquitectura y entrenamiento

El modelo sigue un esquema codificador-decodificador propio de sistemas ASR transformer. El codificador multilingüe comparte grafos entre idiomas y utiliza una combinación de pesos de 2 y 4 bits; el decodificador opera con pesos de 4 bits. Para árabe se añade un adaptador entrenado que el cargador expande como tensor externo y activa únicamente cuando se selecciona ese idioma. Para turco se emplea un reconocedor compacto independiente, con pesos agrupados y una tabla posicional reducida, además de un formateador que convierte números hablados en dígitos conservando la transcripción original.

El adaptador de árabe se entrenó con voz árabe filtrada y normalizada procedente de Google FLEURS (Conneau et al., 2022, CC BY 4.0). No se detallan en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base es CohereLabs/cohere-transcribe-2.0-nano, con ufakai/ufakzeka-kulak como segunda referencia de base.

La innovación técnica destacable es la compresión agresiva (2/4 bits) combinada con un runtime específico que incluye carga de grafos ONNX, extracción de características, prompts de idioma y lógica de decodificación. No es compatible con un pipeline genérico de Transformers: requiere el runtime Compact Global de SonoJot.

## Capacidades

- Transcripción de voz a texto en 15 idiomas con una sola instalación.
- Selección explícita de idioma antes de la transcripción (el idioma se suministra como prompt).
- Procesamiento de audio mono a 16 kHz en fragmentos de hasta 35 segundos.
- Ejecución local y offline tras la descarga inicial, sin llamadas a servicios externos.
- Formateo de números hablados en turco a dígitos, manteniendo la transcripción original.
- Adaptador específico para árabe con normalización de diacríticos en la evaluación.
- Ejecución en navegador de escritorio con aproximadamente 1 GiB adicional de memoria del renderer.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción en el navegador sin servidor: una aplicación web puede cargar los nueve ficheros `.gz` y transcribir audio del usuario localmente, evitando enviar grabaciones a la nube y reduciendo costes de infraestructura.
- Subtitulado de reuniones y notas de voz en dispositivos móviles: el tamaño expandido (223,7 MB) y la ejecución offline permiten transcribir fragmentos de hasta 35 segundos en un móvil o portátil sin conexión.
- Atención al cliente multilingüe: con 15 idiomas en una sola instalación, un centro de soporte puede transcribir llamadas en español, árabe, turco o japonés con el mismo componente y seleccionar el idioma por prompt.
- Accesibilidad y dictado por voz: integración en editores o formularios para dictado local en escritorio, con la ventaja de que los datos de voz no salen del dispositivo.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de grabaciones de hasta 35 segundos para generar texto buscable en archivos personales o corporativos.
- Aplicaciones de campo con conectividad intermitente: el modelo funciona offline una vez descargado, lo que resulta adecuado para entornos con red limitada donde se necesita transcripción en varios idiomas.
- Procesamiento de audio en el borde (edge) con requisitos de privacidad: al ejecutarse en el cliente, cumple escenarios donde la normativa exige que el audio no abandone el dispositivo.

## Benchmarks y rendimiento

| Evaluación | Corpus | Métrica | Resultado |
|---|---|---|---|
| Turco (runtime de navegador) | 743 grabaciones FLEURS test | WER antes del formateo de números | 12,66 % |
| Turco (runtime de navegador) | 743 grabaciones FLEURS test | WER después del formateo de números | 11,18 % |
| Árabe (reconocedor adaptado) | 300 grabaciones FLEURS test | CER sin diacríticos | 2,95 % |
| Árabe (reconocedor adaptado) | 300 grabaciones FLEURS test | WER en inferencia nativa | 7,28 % |

No se han publicado resultados de benchmarks para el resto de idiomas en la información disponible. Las cifras corresponden a voz leída con el idioma suministrado; el propio autor advierte que el ruido, los acentos y el habla espontánea pueden alterar la precisión. El formateador de números en turco se desarrolló tras examinar los errores de este mismo corpus, por lo que la mejora de 12,66 % a 11,18 % no es una evaluación independiente.

## Requisitos de hardware

- VRAM/memoria: los ficheros comprimidos ocupan 196.056.086 bytes y se expanden a 223.721.935 bytes antes de la inferencia; en pruebas de navegador de escritorio se midieron aproximadamente 1 GiB adicionales de memoria del renderer.
- GPU recomendadas: no disponible; el modelo está pensado para ejecución en CPU/navegador mediante ONNX.
- Cabe en GPU de consumo: no disponible; no se documenta despliegue en GPU dedicada.
- Opciones de despliegue: runtime Compact Global de SonoJot (carga de grafos ONNX, extracción de características, prompts de idioma y decodificación). No es cargable directamente con un pipeline genérico de Transformers.
- Latencia y throughput: no disponible; el rendimiento depende del dispositivo, el navegador y la duración del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SonoJot Compact Global v1 | no disponible (223,7 MB expandidos) | fragmentos de hasta 35 s a 16 kHz | 15 | Apache 2.0 | ONNX comprimido (runtime propio) |
| CohereLabs/cohere-transcribe-2.0-nano (modelo base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Whisper (referencia de la categoría) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Requiere el runtime Compact Global de SonoJot; no funciona con un pipeline estándar de Transformers, lo que limita la portabilidad.
- El idioma debe seleccionarse antes de transcribir; no se documenta detección automática de idioma.
- Los fragmentos de audio están limitados a 35 segundos, lo que obliga a segmentar grabaciones largas.
- Las métricas publicadas solo cubren turco y árabe, y corresponden a voz leída; el rendimiento en ruido, acentos y habla espontánea puede degradarse.
- La mejora del formateador turco se midió sobre el mismo corpus usado para desarrollarlo, por lo que puede estar sobreestimada.
- Los ficheros `.gz` deben mantenerse juntos, verificarse contra SHA256SUMS y servirse como binarios sin cabecera Content-Encoding; un mirror mal configurado puede corromper la carga.
- El adaptador de árabe se entrena con Google FLEURS (CC BY 4.0) y el extractor de características usa licencia MIT; conviene revisar las notas de fuentes y modificación (NOTICE) antes de redistribuir.
- No se documentan sesgos específicos, pero al ser un modelo multilingüe entrenado sobre corpus de voz leída, es esperable un sesgo hacia ese tipo de habla.
- Riesgo de alucinación en ASR: no se documenta comportamiento en audio no verbal, silencios o ruido extremo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SonoJot/sonojot-global-mobile-v1
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Base secundaria: https://huggingface.co/ufakai/ufakzeka-kulak
- Dataset de evaluación: https://huggingface.co/datasets/google/fleurs
- Ficheros de verificación y licencias referenciados en el repositorio: SHA256SUMS, NOTICE, LICENSE, MIT-onnx-asr.txt (en la raíz del repositorio del modelo)
