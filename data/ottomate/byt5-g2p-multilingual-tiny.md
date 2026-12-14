# ottomate/byt5-g2p-multilingual-tiny

## Resumen

Floravox ByT5 multilingual G2P (tiny, v8) es un modelo de conversión grafema-fonema (G2P) desarrollado por ottomate, basado en la arquitectura ByT5 de Google. Su función es transformar una palabra escrita en su transcripción fonética en Alfabeto Fonético Internacional (IPA), recibiendo como entrada una etiqueta de idioma y una palabra (`<lang>: word`) y devolviendo una secuencia de tokens IPA separados por espacios. Está pensado para integrarse en pipelines de síntesis de voz (TTS) y aplicaciones de accesibilidad.

El modelo cuenta con 17,9 millones de parámetros y cubre 264 etiquetas de idioma y variedad, entrenado desde cero sobre 5,44 millones de filas procedentes de Wiktionary, gruut y otros léxicos abiertos del proyecto floravox-lexicons. Su tamaño reducido (72 MB en safetensors, 19 MB en ONNX int8) permite ejecutarlo en dispositivos móviles. La versión v8, publicada el 2 de diciembre de 2026, mejora notablemente respecto a la versión tiny anterior en idiomas medianos y grandes.

Es relevante porque ofrece una solución G2P multilingüe ligera y de código abierto (CC BY-SA 4.0) que cubre un número inusualmente amplio de idiomas con un coste computacional mínimo, aunque con precisión limitada en inglés y en idiomas con pocos datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ByT5 (T5 encoder-decoder sobre bytes), 256 de ancho, 12 capas de encoder y 4 de decoder |
| Parámetros totales | 17.934.080 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | fp32 (safetensors y ONNX), int8 dinámico (ONNX) |
| Idiomas soportados | Multilingüe, 264 etiquetas de idioma y variedad |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ByT5, una variante de T5 que opera directamente sobre bytes en lugar de tokens subword, lo que le permite manejar cualquier sistema de escritura sin tokenizador específico. La configuración tiny tiene 256 de dimensión, 12 capas de encoder y 4 de decoder. La convención de consumo es: id de token = byte + 3, EOS añadido a la entrada del encoder, y el decoder requiere una máscara causal explícita y un arranque de longitud 2.

El entrenamiento se realizó desde cero sobre el corpus de floravox-lexicons (5,44 millones de filas, semilla 7), con familias de palabras excluidas del entrenamiento para la evaluación. Se ejecutaron tres épocas completas (254.823 pasos con batch 64), conservando el checkpoint del paso 240.000 seleccionado por coincidencia exacta en una muestra de validación equilibrada por idioma. El entrenamiento completo duró 8,9 horas en una única RTX 3090. Los datos provienen de Wiktionary, WikiPron (CUNY-CL), gruut (rhasspy, cuyas filas de inglés estadounidense provienen de CMUdict) y otros léxicos abiertos.

## Capacidades

- Conversión grafema-fonema (G2P) a IPA para 264 etiquetas de idioma y variedad.
- Entrada con formato `<lang>: word` y salida de tokens IPA separados por espacios.
- Cobertura multilingüe amplia, incluyendo español, inglés (US y UK), francés, alemán, hindi, ruso, suajili y muchos otros.
- Manejo de sistemas de escritura diversos (latino, devanagari, cirílico, etc.) gracias a la tokenización por bytes de ByT5.
- Diseñado para integrarse en pipelines de TTS y herramientas de accesibilidad.
- No dispone de tool calling, modo de razonamiento ni capacidades de visión o audio.

## Casos de uso

- Síntesis de voz (TTS) en dispositivos móviles: el modelo convierte palabras a IPA en local con solo 19 MB en int8, integrándose en motores TTS como Piper para generar pronunciaciones sin depender de la nube.
- Aplicaciones de accesibilidad: lectura en voz alta de texto para personas con discapacidad visual, donde el G2P determina la pronunciación correcta de palabras poco frecuentes o nombres propios.
- Aprendizaje de idiomas: generación de transcripciones fonéticas automáticas para diccionarios y materiales didácticos en múltiples idiomas.
- Procesamiento de léxicos abiertos: normalización y expansión de bases de datos fonéticas a partir de Wiktionary y otras fuentes.
- Sistemas de reconocimiento de voz (ASR): generación de léxicos de pronunciación para modelos acústicos en idiomas con recursos limitados.
- Investigación lingüística: análisis comparativo de patrones fonológicos entre las 264 variedades cubiertas.
- Integración en pipelines de CI/CD para validación de pronunciaciones en proyectos de código abierto de voz.

## Benchmarks y rendimiento

Evaluación en conjunto de test retenido (127.392 palabras nunca vistas, en familias de palabras excluidas del entrenamiento, 264 idiomas): **81,1 % de coincidencia exacta**; media por idioma del 65,8 %. El modelo small v8 obtiene un 86,1 % en las mismas filas.

| Idioma | Exacto |
|---|---|
| Español | 98,1 % |
| Suajili | 99,9 % |
| Hindi | 93,6 % |
| Francés | 86,1 % |
| Alemán | 81,4 % |
| Ruso | 66,4 % |
| Inglés (US) | 55,7 % |
| Inglés (UK) | 54,5 % |

Comparación con el modelo tiny anterior en las mismas palabras (46.763 palabras de test compartidas con la misma pronunciación):

| Métrica | Anterior | v8 |
|---|---|---|
| Exacto | 65,7 % | 82,0 % |
| 27 idiomas con 200–1.000 palabras | 51,0 % | 75,3 % |
| 9 idiomas más grandes | 71,7 % | 86,9 % |
| Inglés americano (2.767 palabras) | 61,4 % | 60,4 % |
| Inglés británico (606 palabras) | 48,3 % | 51,3 % |

Verificación de exportaciones ONNX: fp32 obtiene 79,2 % exacto y int8 obtiene 79,4 % exacto en una muestra de mil filas de test (frente al 81,1 % del modelo completo).

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32; aproximadamente 100 MB en int8.
- GPU recomendadas: cualquier GPU consumer, incluidas RTX 3090, RTX 4090 o inferiores; también funciona en CPU.
- Cabe holgadamente en GPU consumer y en dispositivos móviles (19 MB en ONNX int8).
- Opciones de despliegue: ONNX Runtime (CPU), transformers (versiones 4.51 a 4.57 y 5.23 probadas), text-generation-inference y endpoints compatibles.
- Latencia y throughput: no disponibles; el entrenamiento requirió 8,9 horas en una RTX 3090 para 254.823 pasos.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Exacto (test) | Licencia |
|---|---|---|---|---|
| Floravox ByT5 tiny v8 | 17,9 M | 264 etiquetas | 81,1 % | CC BY-SA 4.0 |
| Floravox ByT5 small v8 | No disponible | 264 etiquetas | 86,1 % | CC BY-SA 4.0 |
| Floravox ByT5 tiny anterior | No disponible | 142 etiquetas | 65,7 % | CC BY-SA 4.0 |

El modelo small v8 es aproximadamente cuatro veces mayor que el tiny (según la model card) y obtiene 5 puntos porcentuales más de coincidencia exacta. El tiny v8 supera al tiny anterior en 16,3 puntos porcentuales en las palabras compartidas.

## Limitaciones y advertencias

- Un modelo de este tamaño "adivina más de lo que lee": incluso palabras comunes pueden fallar (por ejemplo, *colour* sale con la vocal incorrecta en ambos acentos).
- Muchos de los idiomas más pequeños obtienen puntuaciones ligeramente inferiores al modelo tiny anterior.
- La coincidencia exacta exige igualdad de la palabra completa, por lo que una sola vocal errónea cuenta como fallo.
- El inglés estadounidense está prácticamente igual que en la versión anterior (60,4 % frente a 61,4 %).
- La notación IPA cambió respecto a la versión anterior: en inglés la marca de acento es un token propio y va antes de la vocal acentuada, solo se marca el acento primario y los diptongos son dos tokens; los tonos del mandarín son dígitos. Los consumidores que dividan por espacios y traten `ˈx` como un símbolo necesitan ajustes.
- El inglés británico ahora incluye marcas de acento (el léxico anterior no las tenía).
- Licencia CC BY-SA 4.0 con share-alike heredado de Wiktionary y WikiPron: requiere atribución a Wiktionary, WikiPron (CUNY-CL), gruut (rhasspy, con filas de inglés estadounidense de CMUdict) y Google byt5-small (Apache-2.0).
- La primera subida de v8 no cargaba en transformers 4; se reparó el 2 de diciembre de 2026 y la etiqueta `v8` apunta al commit reparado.
- La tabla por idioma en `eval/` detalla el rendimiento de cada uno de los 264 idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ottomate/byt5-g2p-multilingual-tiny
- Repositorio floravox-lexicons: https://github.com/AACTools/voicegarden-lexicons
- Script de referencia ONNX: https://github.com/AACTools/voicegarden-lexicons/blob/main/scripts/train_byt5/onnx_reference.py
- Código de entrenamiento: https://github.com/AACTools/voicegarden-lexicons/tree/main/scripts/train_byt5
- Repositorio floravox-training: https://github.com/AACTools/floravox-training
- Modelo base google/byt5-small: https://huggingface.co/google/byt5-small
- Dataset CUNY-CL/wikipron: https://huggingface.co/datasets/CUNY-CL/wikipron
- Dataset rhasspy/gruut: https://huggingface.co/datasets/rhasspy/gruut
- Dataset willwade/floravox-lexicons: https://huggingface.co/datasets/willwade/floravox-lexicons
