# PUSHTYPE/punct-cap-seg-en-coreml

## Resumen

`punct-cap-seg-en-coreml` es una conversión a CoreML del modelo `1-800-BAD-CODE/punctuation_fullstop_truecase_english`, una red neuronal de etiquetado por token que añade puntuación (comas, puntos, signos de interrogación), mayúsculas y segmentación de frases a transcripciones de voz en inglés. El modelo original lo desarrolla 1-800-BAD-CODE y esta versión la publica PUSHTYPE para integrarla en su aplicación de dictado, autocompletado en línea y notas de reuniones en macOS.

La relevancia práctica del repositorio no está en la arquitectura ni en el rendimiento del modelo, sino en el formato de despliegue: un paquete `.mlmodelc` compilado para macOS 15 o superior con pesos cuantizados a int8 (bloques de 32) y activaciones en FP32, que se ejecuta en el dispositivo sin necesidad de red ni GPU dedicada. El repositorio ocupa 0,1 GB e incluye el vocabulario SentencePiece exportado a texto (`vocab.tsv`). No es un modelo generativo ni un modelo de lenguaje: es un postprocesador de ASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de etiquetado por token con atención y máscara de atención (arquitectura exacta no disponible; conversión desde ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 256 tokens (entrada `input_ids` de forma `[1, 256]`) |
| Tipos de cuantizacion | int8 con cuantización por bloque de 32 en pesos lineales; activaciones en FP32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML compilado (`.mlmodelc`, macOS 15+), más `vocab.tsv` con el vocabulario SentencePiece unigram (`spe_32k_lc_en.model`) |

## Arquitectura y entrenamiento

El modelo base es `1-800-BAD-CODE/punctuation_fullstop_truecase_english`, un modelo de etiquetado por token que recibe una secuencia de IDs de token (BOS, texto en minúsculas, EOS, padding) y produce cuatro salidas: `post_preds` (puntuación posterior a cada token: nulo, acrónimo, punto, coma o interrogación), `cap_preds` (capitalización por carácter, 16 clases), `seg_preds` (límites de frase) y `pre_preds` (etiqueta previa no utilizada). La arquitectura interna concreta del modelo original no se detalla en la model card de esta conversión; el grafo incluye una máscara de atención como constante.

El proceso de conversión, documentado por el autor del repositorio, es ONNX → PyTorch (mediante `onnx2torch`) → coremltools 9.0 con precisión de cálculo FP32, seguido de cuantización lineal de pesos a int8. Se parte del commit `b26fd1c40e88678859048898218ea4edcc24c84a` del archivo `punct_cap_seg_en.onnx`. Se evita deliberadamente el uso de activaciones FP16 porque la constante de máscara de atención del grafo desborda en media precisión y degrada la calidad de forma silenciosa. No hay reentrenamiento: los cambios son exclusivamente de formato y cuantización. El autor indica que la salida coincide con el modelo ONNX original en las 15 frases de prueba.

## Capacidades

- Inserción de puntuación en inglés: puntos, comas y signos de interrogación tras cada token.
- Truecasing: reconstrucción de mayúsculas y minúsculas por carácter (16 clases en `cap_preds`).
- Segmentación de frases mediante `seg_preds`.
- Detección de etiqueta de acrónimo en `post_preds`.
- Procesamiento completamente en dispositivo mediante CoreML, sin conexión a red.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente.
- Soporte multilingüe limitado a inglés.
- Ventana de entrada fija de 256 tokens, con BOS (1), EOS (2) y padding (3).

## Casos de uso

- Postprocesado de dictado en macOS: la app PUSHTYPE pasa la salida del reconocimiento de voz en dispositivo por este modelo para insertar comas, puntos e interrogaciones y corregir mayúsculas antes de mostrar o guardar el texto; el tamaño reducido y la ejecución CoreML lo hacen adecuado para uso interactivo en Apple Silicon.
- Notas de reuniones transcritas: la segmentación de frases (`seg_preds`) y la truecasing permiten convertir transcripciones planas en bloques de texto legibles para resúmenes posteriores.
- Autocompletado en línea en editores de macOS: al recibir texto parcial en minúsculas, el modelo devuelve la versión con puntuación y capitalización coherente en unos 9 ms por frase, compatible con sugerencias en tiempo real.
- Normalización de corpus ASR para entrenamiento o evaluación: el modelo puede procesar lotes de transcripciones de 256 tokens para generar referencias con puntuación y mayúsculas antes de calcular métricas como WER normalizado.
- Subtitulado y actas en aplicaciones de accesibilidad: inserción de límites de frase y puntuación en salidas de reconocimiento de voz para mejorar la lectura en pantalla.
- Limpieza de texto de formularios dictados: corrección de capitalización y puntuación en campos de texto libre capturados por voz en aplicaciones de productividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento aportado por el autor es que la conversión coincide con el modelo ONNX original en 15 frases de prueba y que el tiempo de inferencia es de aproximadamente 9 ms por frase en Apple Silicon.

## Requisitos de hardware

- Ejecución en dispositivo mediante CoreML, orientada a macOS 15 o superior.
- No requiere VRAM de GPU dedicada; el repositorio ocupa 0,1 GB y los pesos están cuantizados a int8.
- Hardware objetivo: Apple Silicon (el autor reporta unos 9 ms por frase en Apple Silicon); no se especifican modelos concretos de chip.
- No hay datos de despliegue con vLLM, llama.cpp, Ollama o TGI: el formato `.mlmodelc` es específico de CoreML y no es portable a esos motores.
- No se dispone de estimaciones de throughput por lotes ni de latencia en hardware no Apple.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `PUSHTYPE/punct-cap-seg-en-coreml` | Puntuación, truecasing y segmentación (inglés) | 256 tokens | Apache 2.0 | CoreML int8 | Conversión de `punctuation_fullstop_truecase_english`; ~9 ms/frase en Apple Silicon |
| `1-800-BAD-CODE/punctuation_fullstop_truecase_english` | Puntuación, truecasing y segmentación (inglés) | 256 tokens | Apache 2.0 | ONNX | Modelo original; misma funcionalidad sin cuantizar ni compilar para CoreML |
| Alternativas de puntuación ASR (p. ej. modelos de la familia de restauración de puntuación para inglés) | Puntuación | No disponible | Variable | Variable | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- Solo inglés: no debe usarse con transcripciones en otros idiomas.
- Ventana fija de 256 tokens: los textos más largos deben trocearse antes de la inferencia.
- Es un postprocesador de etiquetado, no un modelo generativo; no corrige errores léxicos del ASR ni reformula el texto.
- La cuantización a int8 introduce una pérdida potencial de precisión frente al modelo ONNX original, aunque el autor reporta coincidencia en 15 frases de prueba; no hay una evaluación exhaustiva publicada.
- Las activaciones FP16 no son seguras en este grafo (desbordamiento de la máscara de atención), por lo que cualquier reexportación debe mantener FP32 en activaciones.
- Dependencia de plataforma: el formato `.mlmodelc` requiere macOS 15+ y no es utilizable directamente en Linux, Windows o servidores sin CoreML.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; el crédito del modelo corresponde a 1-800-BAD-CODE.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PUSHTYPE/punct-cap-seg-en-coreml
- Modelo base: https://huggingface.co/1-800-BAD-CODE/punctuation_fullstop_truecase_english
- Aplicación PUSHTYPE: https://www.pushtype.app
