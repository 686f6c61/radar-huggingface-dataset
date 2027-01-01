# XDcobra/Nemotron-3.5-Parse-ONNX

## Resumen

Nemotron-3.5-Parse ONNX es una exportación a ONNX Runtime del modelo de visión-lenguaje `nvidia/Nemotron-3.5-Parse`, publicada por el usuario XDcobra. El modelo original está especializado en parseo de documentos (OCR estructurado, extracción de texto, detección de cajas de layout y clasificación de regiones), y esta versión lo adapta para inferencia en dispositivos mediante ONNX Runtime, orientada al SDK móvil `react-native-sherpa-onnx` para React Native (Android e iOS).

La arquitectura combina un codificador visual C-RADIOv4-SO400M con un decodificador mBART causal de tipo prefix de 10 capas. El repositorio incluye dos variantes: una FP16 para escritorio (1,44 GB) y una INT8 compacta para móviles de gama alta (810 MB), ambas con grafos ONNX completos, tokenizador y procesador.

Su relevancia radica en demostrar que un VLM de parseo documental puede ejecutarse de forma totalmente offline en hardware móvil, con una pérdida de fidelidad muy reducida frente a la inferencia de referencia en Transformers FP32 (cobertura de layout de 1,00 en OmniDocBench para ambas variantes). El modelo tiene un uso muy específico —parseo de documentos— y no está pensado como un VLM conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: codificador visual C-RADIOv4-SO400M (ViT de 27 capas) + decodificador mBART causal-prefix de 10 capas |
| Parametros totales | no disponible (repo ONNX de 2,7 GB; variantes FP16 de 1,44 GB e INT8 de 810 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (escritorio) e INT8 (móvil/escritorio compacto): visión de 8 bits con MatMulNBits en bloques de 32, decodificador INT8, embeddings INT8, `lm_head` de 8 bits, `pos_embed` en FP16 |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | ONNX (grafo) con `pos_embed.npy`; carpeta `onnx/fp16` y carpeta `onnx/int8` |

## Arquitectura y entrenamiento

El modelo original es un VLM de parseo documental que empareja un backbone visual C-RADIOv4-SO400M (ViT de 27 capas, patch embedding lineal de 768 a 1152 y `pos_embed` de 128×128) con un decodificador de tipo mBART causal-prefix de 10 capas. El decodificador emite una secuencia estructurada que incluye texto, cajas delimitadoras codificadas como bins (por ejemplo, `<x_0.9961><y_0.9938>`) y etiquetas de clase (`<class_Text>`), controladas mediante perfiles de prompt como `markdown_none_pic`, `markdown_boxes_nopic` o `plain_boxesAndClasses_nopic`.

No se proporciona información sobre los datos de entrenamiento del modelo original (número de tokens, composición del dataset, si hubo RLHF o DPO). La model card detalla únicamente el proceso de exportación y cuantización posteriores: están prohibidos los grafos cuantizados a 4 bits en la visión (un Q4 uniforme o solo-MLP degrada el coseno del codificador a ~0,87-0,91 e invierte tokens de bounding box). Se documenta un experimento controlado de recortes de tamaño: cuantizar el decodificador a Q4 hace desaparecer la cabecera de página, por lo que la variante compacta usa decodificador INT8. Con la visión de 8 bits (una escala por cada 32 pesos) la variación de caracteres frente al original es del 1,7 % en 17 imágenes de prueba, frente al 13,4 % con `quantize_dynamic`.

## Capacidades

- OCR y extracción de texto de documentos con salida estructurada.
- Parseo de layout: estimación de cajas delimitadoras por bin y clasificación de regiones (texto, tablas, etc.).
- Generación de salida en Markdown o texto plano controlada mediante perfiles de prompt (`markdown`, `plain`, con o sin cajas y clases).
- Reconocimiento de contenido complejo: en la página de OmniDocBench de prueba emite cabecera, título, línea de fuente en cursiva, pie de página, pie de tabla y tablas en LaTeX.
- Captura de texto dentro de imágenes mediante la opción `predict_text_in_pic`.
- Inferencia offline en dispositivo (CPU ARM sin SME) con ONNX Runtime.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento en la información disponible.

## Casos de uso

- Digitalización offline de documentos en aplicaciones móviles: la variante INT8 (810 MB) permite ejecutar OCR y parseo de layout en Android e iOS sin conexión, integrada en el SDK `react-native-sherpa-onnx`.
- Extracción de tablas a LaTeX o Markdown: el modelo emite tabular en LaTeX y columnas latinas, útil para pipelines de conversión de informes y diapositivas a formatos reutilizables.
- Procesamiento de documentos confidenciales sin salida de datos: al ejecutarse localmente, evita enviar páginas con datos sensibles a servidores externos.
- Indexación previa a RAG sobre escaneos: la salida con cajas y clases permite segmentar un documento por regiones antes de alimentar un pipeline de búsqueda.
- Lectura de formularios y sellos: la model card documenta la extracción de sellos entre las capacidades del modelo, aplicable a verificación documental.
- Embebido en apps React Native de gestión documental: las dos variantes publicadas cubren escritorio (FP16) y móvil de gama alta (INT8) desde un mismo empaquetado ONNX.

## Benchmarks y rendimiento

La información disponible no incluye benchmarks estándar (MMLU, HumanEval, GSM8K), pero sí pruebas de paridad y calidad de cuantización frente a la referencia Hugging Face Transformers 5.14.1 FP32 en CPU:

| Prueba | FP32 (referencia) | FP16 | INT8 compacto |
|---|---:|---:|---:|
| Hello World sintético: coseno de visión | 1,00 | 0,99997 | 0,995 |
| Hello World: coseno de logits | 1,00 | 1,00 | 0,999 |
| Hello World: tokens greedy exactos | 9/9 | 9/9 | 9/9 |
| OmniDocBench: tokens exactos | 128/128 | 127/128 | 126/128 |
| OmniDocBench: cobertura de layout | 1,00 | 1,00 | 1,00 |
| OmniDocBench: cabecera de página | sí | sí | sí |

Paridad de instrucciones (decode greedy en CPU, 14 perfiles × 3 páginas = 42 ejecuciones, HF Transformers FP32 frente a `onnx/int8`): 13/42 ejecuciones idénticas token a token. Fueron idénticos al 100 % los perfiles `markdown_none_pic`, `markdown_none_nopic` y `plain_none_nopic` (3/3 cada uno); 1/3 en `plain_none_pic`, `markdown_boxes_nopic`, `plain_boxes_nopic` y `plain_boxesAndClasses_nopic`; y 0/3 en los 7 perfiles restantes con cajas o clases (incluido el perfil por defecto de NVIDIA, `markdown_boxesAndClasses_nopic`). En 25 de las 29 ejecuciones no idénticas todas las palabras y clases coinciden y solo difieren coordenadas de caja, en un máximo de 0,002 de la página. El prompt de control recomendado para el paquete INT8 es `</s><s><no_bbox><no_classes><output_markdown><predict_text_in_pic>`.

Experimentos de recorte de tamaño (2026-10-26): `pos_embed` en FP16 (1,24 GB), embeddings INT8 por fila (1,20 GB) y `lm_head` MatMulNBits de 8 bits (1,21 GB) no añaden pérdida visible; el decodificador Q4 (697 MB) elimina la cabecera de página y fue rechazado frente al INT8 (753 MB medido, 810 MB publicado, que conserva la cabecera).

## Requisitos de hardware

- Variante FP16 (1,44 GB): escritorio; no se detalla VRAM mínima.
- Variante INT8 (810 MB): móviles de gama alta y escritorio compacto; la medición de cuantización se hizo con ORT CPU en ARM sin instrucciones SME.
- El gate de paridad se ejecutó íntegramente en CPU; CUDA no forma parte de la evaluación. No se publican cifras de VRAM, GPU recomendadas ni compatibilidad con tarjetas consumer.
- Despliegue: ONNX Runtime (librería `onnxruntime`), a través del SDK `react-native-sherpa-onnx` para React Native, Android e iOS.
- Latencia y throughput: no disponibles.
- Cada carpeta de variante es un paquete completo (grafos, tokenizador y procesador), lo que simplifica el despliegue.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-3.5-Parse ONNX (este, FP16) | VLM parseo documental, ONNX | 1,44 GB | openmdw-1.1 | HF, ONNX Runtime |
| Nemotron-3.5-Parse ONNX (este, INT8) | VLM parseo documental, ONNX | 810 MB | openmdw-1.1 | HF, ONNX Runtime; offline en móvil |
| nvidia/Nemotron-3.5-Parse | VLM parseo documental (original) | no disponible | no disponible | HF Transformers |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo específico de parseo de documentos; no está orientado a conversación general ni a razonamiento complejo.
- Riesgo de alucinación no cuantificado; en salidas con cajas, los perfiles con `boxes` y `boxesAndClasses` muestran paridad nula (0/3) frente a la referencia en el gate de instrucciones, aunque las diferencias suelen limitarse a coordenadas.
- Está desaconsejado usar grafos Q4 en la visión: degrada el codificador (coseno ~0,87-0,91) e invierte tokens de caja. Tampoco se recomienda Q4 en el decodificador si se necesitan cabeceras de página.
- La variante INT8 tiene un prompt de control recomendado distinto al perfil por defecto de la model card de NVIDIA; usar el perfil por defecto empeora la coincidencia token a token.
- El gate de paridad no se ejecutó sobre `onnx/fp16`; el sesgo y comportamiento en idiomas distintos del inglés no están documentados (idiomas: no disponibles).
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; la model card no detalla restricciones adicionales.
- Los enlaces a la app VoiceLab y al SDK son de terceros (XDcobra); la autoría del modelo base es de NVIDIA.
- Uso en producción: solo se han publicado pruebas en dos páginas de referencia y 17 imágenes; la validación con datos propios es imprescindible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XDcobra/Nemotron-3.5-Parse-ONNX
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- SDK: https://github.com/XDcobra/react-native-sherpa-onnx
- VoiceLab en Google Play: https://play.google.com/store/apps/details?id=com.xdcobra.voicelab
- VoiceLab en App Store: https://apps.apple.com/us/app/voice-lab-stt-tts-more/id6761100598
- Página del producto: https://xdcobra.github.io/voice-lab-offline-tools/
- Dataset de referencia OmniDocBench: `opendatalab/OmniDocBench`
