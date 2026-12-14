# phoenixvan/wav2vec2-xlsr-53-espeak-cv-ft-onnx

## Resumen

`phoenixvan/wav2vec2-xlsr-53-espeak-cv-ft-onnx` es una exportación a formato ONNX del modelo `facebook/wav2vec2-xlsr-53-espeak-cv-ft`, un wav2vec 2.0 XLS-R 53 fine-tuneado sobre Common Voice para reconocer fonemas IPA de espeak-ng en múltiples idiomas (Xu, Baevski y Auli, 2021). El autor original es Meta AI (Facebook), y esta versión ONNX la publica el usuario `phoenixvan` como componente de Wika, una aplicación open source (AGPL-3.0) de aprendizaje de idiomas.

No se ha reentrenado nada: los pesos son los originales, convertidos a ONNX y cuantizados a int8 para la variante ligera. El modelo resuelve reconocimiento fonético y evaluación de pronunciación, no transcripción de texto libre. Su relevancia radica en que permite ejecutar un reconocedor de fonemas multilingüe en local con ONNX Runtime sin dependencias de PyTorch, con un fichero int8 de unos 356 MB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 XLS-R 53 con cabeza CTC (transformer) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio mono a 16 kHz; salida de un frame cada 20 ms / 320 muestras) |
| Tipos de cuantización | fp32 (`model.onnx`) e int8 dinámico solo en MatMul (`model.int8.onnx`) |
| Idiomas soportados | multilingüe (XLS-R 53; fonemas IPA de espeak-ng) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), más `vocab.json` |

## Arquitectura y entrenamiento

El modelo base es wav2vec 2.0 XLS-R 53, un transformer preentrenado de forma auto-supervisada sobre audio de 53 idiomas y posteriormente fine-tuneado con Common Voice para predecir fonemas IPA generados por espeak-ng, usando una cabeza CTC. La salida tiene 392 clases (vocab de espeak-ng más `<pad>` como blank CTC). La entrada es audio mono a 16 kHz normalizado por utterance a media cero y varianza unitaria.

Esta versión ONNX no modifica el entrenamiento: reproduce los pesos de `facebook/wav2vec2-xlsr-53-espeak-cv-ft` (revisión `2c733782da5604684829819a5eb744c193fe9398`). La exportación se hizo con el exportador TorchScript a opset 17 y se verificó contra PyTorch con ONNX Runtime. La cuantización int8 usa `quantize_dynamic` con `QInt8`, `per_channel=True` y solo sobre operaciones MatMul; el encoder convolucional se mantiene en fp32 porque cuantizarlo degrada la precisión fonética. El proceso es determinista: dos ejecuciones producen ficheros idénticos byte a byte.

## Capacidades

- Reconocimiento de fonemas IPA (espeak-ng) en audio de 16 kHz, multilingüe.
- Evaluación de pronunciación: comparación de posteriores fonéticas por frame.
- Salida CTC con logits por frame (392 clases, un frame cada 20 ms).
- Ejecución con ONNX Runtime 1.20 o superior, sin PyTorch.
- Cuantización int8 con precisión prácticamente equivalente a fp32 en las pruebas del autor (misma veredicto en 32 fonemas evaluados; diferencia máxima de posterior 0,11).
- No es un modelo de transcripción de texto ni de generación; no tiene tool calling ni capacidades de agente.

## Casos de uso

- Evaluación de pronunciación en apps de idiomas: el modelo produce posteriores fonéticas por frame que se comparan con la transcripción esperada para dar un veredicto por fonema, como hace Wika en producción.
- Detección de errores fonéticos concretos: al alinear la secuencia CTC con la transcripción de referencia se identifican fonemas mal pronunciados en un idioma dado.
- Ejecución en local sin GPU: la variante int8 (356 MB) corre en CPU con ONNX Runtime, adecuada para apps de escritorio o móviles que no quieren depender de la nube.
- Verificación de integridad en descargas: el repo publica SHA-256 de cada fichero, lo que permite a una app cliente validar `model.int8.onnx` y `vocab.json` antes de usarlos.
- Investigación en fonética computacional: extracción de posteriores fonéticas multilingües para estudios comparativos entre idiomas.
- Pipelines de datos de voz: filtrado o etiquetado fonético de corpus de audio en varios idiomas con un único modelo.
- Integración en herramientas de accesibilidad o enseñanza: retroalimentación fonética en tiempo casi real sobre audio corto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor sí reporta una comparación cualitativa de cuantización: en clips de prueba de Wika (voz sintética en portugués de Brasil), int8 y fp32 dan el mismo veredicto en los 32 fonemas evaluados, con una diferencia máxima de posterior de 0,11; la cuantización per-tensor cambió 6 de esos 32 veredictos.

## Requisitos de hardware

- VRAM/RAM para inferencia: `model.int8.onnx` ocupa 356.531.084 bytes (unos 340 MiB); `model.onnx` en fp32 ocupa 1.263.786.720 bytes (unos 1,2 GiB).
- GPU recomendadas: no disponible; el modelo está pensado para CPU con ONNX Runtime.
- Cabe en cualquier equipo consumer: incluso en CPU sin GPU, dado el tamaño int8.
- Opciones de despliegue: ONNX Runtime 1.20 o superior (opset 17). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `phoenixvan/wav2vec2-xlsr-53-espeak-cv-ft-onnx` | Reconocedor de fonemas IPA (ONNX) | int8 ~356 MB / fp32 ~1,2 GB | no disponible | Apache-2.0 | Hugging Face |
| `facebook/wav2vec2-xlsr-53-espeak-cv-ft` | Reconocedor de fonemas IPA (PyTorch) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Otros modelos de reconocimiento fonético | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia principal frente al modelo original de Facebook es el formato: ONNX con variante int8 y sin dependencia de PyTorch, lo que facilita el despliegue en aplicaciones cliente.

## Limitaciones y advertencias

- No es un modelo de transcripción de texto: solo predice fonemas IPA, no palabras.
- La salida es por frame (20 ms) y requiere decodificación CTC o alineamiento posterior para obtener secuencias.
- La cuantización int8 solo afecta a MatMul; el encoder convolucional permanece en fp32, por lo que el ahorro es menor que una cuantización completa.
- El modelo base puede heredar sesgos de Common Voice y de espeak-ng en la representación fonética de ciertos idiomas o acentos.
- Riesgo de errores en audio con ruido, habla solapada o fuera de 16 kHz sin remuestreo.
- La licencia del modelo es Apache-2.0, pero el script de exportación incluido pertenece a Wika y es AGPL-3.0-or-later; hay que tenerlo en cuenta si se reutiliza.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- El autor indica que la app Wika rechaza la descarga hasta fijar una revisión concreta; conviene fijar la revisión al integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/phoenixvan/wav2vec2-xlsr-53-espeak-cv-ft-onnx
- Modelo base: https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft
- Paper: https://arxiv.org/abs/2109.11680
- Script de exportación (en el repo): `export/wav2vec2_phoneme_onnx.py`
