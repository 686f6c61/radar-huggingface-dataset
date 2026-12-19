# thasaladev/rangsiman-moss-tts

## Resumen

Rangsiman MOSS TTS es un modelo ligero de síntesis de voz (text-to-speech) multilingüe desarrollado por thasaladev, orientado a tailandés (idioma principal), inglés y árabe, con soporte específico para frases en tailandés que mezclan palabras en inglés o árabe. Se distribuye como un único grafo ONNX de entre 24 y 94 MB según la cuantización, con 23,3 millones de parámetros en inferencia y una frecuencia de muestreo de 24 kHz mono.

La propuesta de valor es el despliegue en entornos con recursos muy limitados: el modelo funciona sobre ONNX Runtime en CPU, navegador (WASM y WebGPU), Android, iOS y escritorio, con un factor de tiempo real de 0,023 en int8 con 4 hilos sobre un Apple M4 Pro. La versión actual es 0.3-preview (step 220.000) y se publica bajo licencia Apache-2.0.

Es relevante ahora porque cubre un hueco poco atendido: TTS tailandés de calidad razonable, con mezcla de idiomas y sin dependencias de GPU, empaquetado en un formato portable y con un léxico de pronunciaciones de 61.515 palabras incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (grafo ONNX de inferencia; el autor no detalla la arquitectura interna) |
| Parametros totales | 23,3 M en inferencia |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | w8 (24,2 MB), int8 (28,9 MB), fp16 (47,3 MB), fp32 (93,7 MB) |
| Idiomas soportados | tailandés (principal), inglés, árabe |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX; incluye léxico `th_lexicon.tsv` de 61.515 palabras |
| Frecuencia de muestreo | 24 kHz mono |
| Voces | 6 voces sintéticas predefinidas (kawin, phupha, rin, mint, korn, kanya); sin clonación de voz |
| Version | 0.3-preview (step 220.000) |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El autor no publica detalles de la arquitectura interna (tipo de red, capas, mecanismo de atención ni diseño del decodificador de audio); la información disponible solo indica que el modelo se distribuye como un grafo ONNX único y que se ha obtenido mediante destilación, según la etiqueta `distillation` de la model card. El modelo tiene 23,3 M de parámetros en inferencia, lo que lo sitúa en la categoría de TTS compacto para dispositivos.

El dato más concreto sobre el entrenamiento es la existencia de un modelo profesor: el autor compara el CER en tailandés del modelo publicado (0,20 sobre frases reservadas) con el 0,09 del profesor, lo que confirma un proceso de destilación. La versión 0.3 introduce un cambio en el frontend de texto: las palabras tailandesas presentes en el léxico `th_lexicon.tsv` (61.515 entradas) se envían al modelo como fonemas y tonos, mientras que las palabras desconocidas caen a una representación por letras. Este cambio redujo el CER en tailandés de 0,36 a 0,20 y el de árabe de 0,45 a 0,41. No se han publicado datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Síntesis de voz en tailandés, inglés y árabe a 24 kHz mono.
- Manejo de frases mixtas: tailandés con palabras o frases insertadas en inglés y en árabe (hay muestras publicadas de tailandés + inglés y de tailandés + inglés + árabe).
- Seis voces sintéticas predefinidas seleccionables por nombre (`kawin`, `phupha`, `rin`, `mint`, `korn`, `kanya`).
- Control de velocidad mediante el parámetro `--speed`.
- Frontend de texto en Python que realiza normalización, segmentación de palabras tailandesas, conversión de números, consulta del léxico de pronunciaciones y asignación de identificadores de idioma por token.
- Ejecución en CPU, navegador (WASM y WebGPU), Android, iOS y escritorio mediante ONNX Runtime.
- No soporta clonación de voz ni síntesis zero-shot con voces arbitrarias.
- No se documentan capacidades de tool calling, agentes ni razonamiento; es un modelo exclusivamente de text-to-speech.

## Casos de uso

- Atención al cliente en tailandés: el modelo permite generar respuestas habladas en tailandés en servidores sin GPU, con un coste de inferencia muy bajo (RTF de 0,023 en int8 sobre CPU de sobremesa), adecuado para volúmenes altos de llamadas o mensajes de voz automatizados.
- Lectura de notificaciones y contenidos en aplicaciones móviles: al ejecutarse en ONNX Runtime para Android e iOS con un grafo de 24-29 MB, puede integrarse en apps que lean en voz alta noticias, mensajes o alertas sin enviar texto a la nube.
- Síntesis en el navegador: el soporte de WASM y WebGPU permite leer contenido web en voz alta en cliente, útil para accesibilidad en sitios en tailandés o para funciones de lectura de artículos sin coste de servidor.
- Anuncios y avisos con números y fechas: el frontend normaliza números y el modelo tiene muestras publicadas con precios y fechas en tailandés (por ejemplo, "ราคา 1,299 บาท วันที่ 10 ธันวาคม 2569"), lo que lo hace apto para avisos de comercio electrónico y recordatorios.
- Contenido educativo bilingüe tailandés-inglés: la capacidad de mezclar idiomas dentro de una misma frase permite generar material de aprendizaje de inglés para hablantes de tailandés, o de tailandés para hablantes de inglés, con una sola voz.
- Contenido religioso o cultural con términos árabes: las muestras publicadas incluyen frases tailandesas con términos árabes (por ejemplo, "Tawhid" y "التوحيد"), lo que resulta adecuado para aplicaciones de contenido islámico en tailandés.
- Sistemas empotrados y kioscos: al no requerir GPU y caber en 24 MB en w8, puede desplegarse en dispositivos con poca memoria para avisos hablados en comercios, transporte o administración pública.

## Benchmarks y rendimiento

Los únicos datos de evaluación publicados en la model card son tasas de error de caracteres (CER) sobre frases reservadas, comparadas con el modelo profesor:

| Metrica | Rangsiman MOSS TTS v0.3 | Modelo profesor |
|---|---|---|
| CER tailandés | 0,20 | 0,09 |
| CER árabe | 0,41 | no disponible |
| CER inglés | 0,20 | no disponible |

La versión anterior (v0.2-preview) tenía un CER en tailandés de 0,36 y en árabe de 0,45; la v0.3 los reduce a 0,20 y 0,41 respectivamente, mientras que el inglés se mantiene en 0,20.

En cuanto a velocidad, el autor reporta un factor de tiempo real (RTF) de 0,023 con cuantización int8 y 4 hilos sobre un Apple M4 Pro, lo que implica que un segundo de audio se genera en aproximadamente 23 milisegundos de cómputo en esa configuración.

No se han publicado resultados de benchmarks estándar (MOS, MCD, WER con modelos ASR externos) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo está pensado para CPU. En caso de ejecutarse en GPU, el grafo ocupa entre 24,2 MB (w8) y 93,7 MB (fp32), por lo que cabe en cualquier GPU con más de 1 GB de memoria.
- GPU recomendadas: no aplica; el autor no publica requisitos de GPU. Cualquier GPU moderna puede ejecutar el grafo ONNX, pero el caso de uso principal es CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo, aunque no es el escenario recomendado.
- Opciones de despliegue: ONNX Runtime para Python, ONNX Runtime Web (WASM y WebGPU), ONNX Runtime Mobile para Android e iOS, y escritorio. El repositorio de GitHub incluye un script de inferencia en Python (`inference/python/synthesize.py`) con dependencias `onnxruntime`, `numpy`, `soundfile` y `pythainlp`.
- Latencia y throughput estimados: RTF de 0,023 con int8 y 4 hilos en Apple M4 Pro; no se publican cifras para otras plataformas.
- Almacenamiento: el repositorio completo ocupa 0,4 GB, aunque el grafo de inferencia es de 24,2 MB en w8.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos de TTS en la información proporcionada. A continuación se comparan características objetivas con alternativas conocidas de la misma categoría (TTS ligero multilingüe):

| Modelo | Parametros | Idiomas | Formato | Licencia | Ejecucion en navegador |
|---|---|---|---|---|---|
| Rangsiman MOSS TTS | 23,3 M | th, en, ar | ONNX | Apache-2.0 | Si (WASM/WebGPU) |
| Piper | no disponible | muchos (voces por idioma) | ONNX | MIT (segun proyecto) | Si (WASM) |
| Coqui XTTS v2 | no disponible | 17 idiomas | PyTorch | Coqui Public Model License | No |
| Kokoro | 82 M | varios | ONNX/PyTorch | Apache-2.0 | Si (ONNX) |

Nota: los datos de los modelos comparados provienen de conocimiento general y no de la información proporcionada en esta búsqueda; deben verificarse en sus respectivas fichas antes de usarse en una decisión técnica.

## Limitaciones y advertencias

- Estado de vista previa: la versión publicada es 0.3-preview (step 220.000); el propio autor advierte de que el tailandés es usable pero no tan claro como el modelo profesor (CER 0,20 frente a 0,09).
- Los nombres propios y las palabras en inglés dentro de frases tailandesas son el punto más débil según la model card.
- El árabe tiene un CER de 0,41, notablemente peor que el tailandés y el inglés; el autor solo menciona que las frases cortas en árabe son claras.
- Sin clonación de voz: solo hay seis voces predefinidas, lo que limita la personalización.
- El frontend de texto solo está disponible en Python por ahora; el autor indica que hay un port a JavaScript planificado, pero no publicado. Esto complica el uso en navegador si se necesita el pipeline completo de normalización y segmentación.
- Las palabras tailandesas fuera del léxico de 61.515 entradas caen a una representación por letras, lo que previsiblemente degrada la pronunciación.
- Riesgo de alucinación no aplica en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de pronunciación incorrecta o de artefactos de audio en entradas fuera de distribución.
- Licencia Apache-2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las licencias de las dependencias (por ejemplo, `pythainlp`) antes de distribuir.
- No se documentan sesgos específicos del modelo; al ser un TTS, los sesgos se manifiestan en la calidad de las voces y en la cobertura de variedades dialectales, que no se detalla.
- No hay información sobre el dataset de entrenamiento, por lo que no se puede evaluar la cobertura de acentos, edades o estilos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thasaladev/rangsiman-moss-tts
- Repositorio de código: https://github.com/thasala-dev/rangsiman-moss-tts
- Página del proyecto con muestras de audio: https://thasala-dev.github.io/rangsiman-tts/moss/
- Modelo hermano (Rangsiman TTS): https://huggingface.co/thasaladev/rangsiman-tts
- Version anterior (tag v0.2-preview): https://huggingface.co/thasaladev/rangsiman-moss-tts/tree/v0.2-preview
