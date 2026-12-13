# tysirai/CRNN-MJST-STR

## Resumen

CRNN-MJST-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) de aproximadamente 8,3 millones de parámetros, entrenada para la tarea image-to-text: recibe una imagen que contiene una palabra o línea de texto y devuelve la cadena de caracteres correspondiente. Su arquitectura sigue el enfoque clásico descrito por Shi, Bai y Yao en el paper arXiv:1507.05717, que combina una CNN para extraer rasgos visuales, una capa recurrente para modelar la secuencia y una CTC para la decodificación.

El modelo se ha entrenado con los datasets sintéticos MJSynth-STR y SynthText-STR, ambos alojados en el propio espacio del autor, y se evalúa en el banco de pruebas STR-Leaderboard-results (versión 2026.6, ejecución 85c6b1511ea93750). Los resultados declarados cubren diez benchmarks estándar de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom) además de varios subconjuntos del benchmark Union14M-L, lo que permite situarlo con precisión frente a otros reconocedores.

Es relevante ahora porque ofrece una alternativa ligera y de licencia Apache-2.0 para pipelines de OCR donde no se necesita un modelo multimodal grande: con menos de 9 millones de parámetros puede ejecutarse en CPU o en GPU de gama baja, y su rendimiento en texto horizontal limpio es competitivo, aunque cae notablemente en texto curvo, multi-orientado o artístico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + capa recurrente + CTC), según arXiv:1507.05717 |
| Parametros totales | 8.333.861 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (entrenado con MJSynth y SynthText, predominantemente inglés) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento con restricciones (ver limitaciones) |
| Formato de pesos | safetensors |
| Tarea | image-to-text (str/recognition) |
| Librería | tysirai |
| Descargas | 150 |
| Tamaño del repo | 0.0 GB (no disponible con precisión) |

## Arquitectura y entrenamiento

El modelo es una CRNN, el diseño canónico para reconocimiento de texto en escena: una pila convolucional extrae un mapa de rasgos de la imagen de entrada, que se recorre en columnas para producir una secuencia de vectores; una capa recurrente (LSTM o GRU, el detalle no se especifica en la información disponible) modela la dependencia entre caracteres, y una cabeza de clasificación con pérdida CTC permite alinear secuencias de longitud variable sin segmentación explícita a nivel de carácter. Con 8,3 millones de parámetros, es un modelo muy compacto en comparación con los reconocedores basados en transformers visuales.

El entrenamiento se realizó sobre MJSynth-STR y SynthText-STR, dos conjuntos sintéticos generados por el autor a partir de los corpus originales MJSynth y SynthText. No se documentan en la información proporcionada el número exacto de tokens, épocas, composición del dataset ni si hubo ajuste fino con RLHF/DPO (algo improbable en esta familia de modelos). Tampoco se detallan innovaciones como decodificación especulativa o atención lineal; el modelo se limita al esquema CRNN+CTC estándar.

## Capacidades

- Reconocimiento de texto en imágenes (image-to-text) para palabras y líneas de texto horizontal.
- Decodificación CTC de secuencias de longitud variable sin segmentación previa.
- Funcionamiento sobre imágenes de escena en color o escala de grises, según el preprocesado del pipeline.
- Evaluación estandarizada en diez benchmarks de STR y en subconjuntos de Union14M-L.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües documentadas.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá del reconocimiento de texto.

## Casos de uso

- Digitalización de tickets y recibos: el modelo puede extraer líneas de texto horizontal de fotografías de tickets, adecuado por su bajo coste computacional y su precisión en texto limpio (89,28 % de word accuracy en IC03).
- Lectura de matrículas y señalización: para texto impreso horizontal y bien alineado, el modelo ofrece un reconocimiento fiable con un consumo mínimo de recursos, lo que permite desplegarlo en dispositivos edge.
- Preprocesado de documentos escaneados: integrado en un pipeline OCR previo a un modelo de lenguaje, sirve para transcribir recortes de palabras o líneas antes de tareas de extracción de entidades.
- Indexación de archivos fotográficos: permite etiquetar automáticamente imágenes que contienen rótulos, carteles o texto visible, usando el modelo como primer filtro de contenido textual.
- Automatización de inventario en retail: lectura de etiquetas y códigos de producto en estanterías con texto horizontal, donde el modelo pequeño cabe en GPUs de gama baja o incluso en CPU.
- Verificación de calidad en líneas de producción: inspección de impresiones y etiquetas para detectar errores de texto, aprovechando la velocidad de inferencia de un modelo de 8,3 M de parámetros.
- Prototipado e investigación en STR: como baseline reproducible y ligero para comparar arquitecturas CRNN frente a enfoques transformer en el banco STR-Leaderboard.

## Benchmarks y rendimiento

Resultados declarados por el autor en el STR-Leaderboard 2026.6 (ejecución 85c6b1511ea93750); no verificados de forma independiente.

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K | 82,17 | 94,02 |
| SVT | 82,53 | 93,72 |
| IC03 | 89,28 | 94,58 |
| IC13 | 84,38 | 92,91 |
| IC15 | 62,25 | 82,66 |
| SVTP | 68,06 | 87,30 |
| CUTE80 | 62,85 | 80,75 |
| SVHN | 58,80 | 60,13 |
| COCO-Text-V2 | 51,51 | 69,59 |
| TextZoom | 78,22 | 89,30 |
| Union14M-L curve | 3,87 | 30,85 |
| Union14M-L multi-oriented | 0,44 | 8,49 |
| Union14M-L artistic | no disponible en la información proporcionada | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (8,3 M de parámetros, unos 33 MB de pesos) más el coste de activaciones, que depende de la resolución de entrada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en GTX 1650, RTX 3050, RTX 4090, A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer e incluso en CPU (inferencia en decenas de milisegundos por imagen en hardware moderno).
- Opciones de despliegue: la librería propia `tysirai` referenciada en la model card; al ser safetensors, los pesos pueden cargarse con PyTorch y exportarse a TorchScript u ONNX para servir con TorchServe, ONNX Runtime o Triton. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Licencia | Word accuracy (IIIT5K) | Disponibilidad |
|---|---|---|---|---|---|
| CRNN-MJST-STR (este) | 8,3 M | STR (image-to-text) | Apache-2.0 (pesos); datos con restricciones | 82,17 | Hugging Face |
| CRNN original (Shi et al., 2015) | ~8 M (referencia) | STR | Código de investigación | no disponible en la información | Repos académicos |
| TrOCR (Microsoft) | 334 M (base) / 558 M (large) | STR | MIT | no disponible en la información | Hugging Face |
| PARSeq | ~24 M | STR | Apache-2.0 | no disponible en la información | Hugging Face |

La comparación con TrOCR y PARSeq se incluye como referencia de categoría; no se dispone de sus resultados en los mismos benchmarks dentro de la información proporcionada, por lo que no se ofrece una comparación numérica directa.

## Limitaciones y advertencias

- Rendimiento muy bajo en texto curvo (3,87 % de word accuracy en Union14M-L curve) y prácticamente nulo en texto multi-orientado (0,44 %), lo que limita su uso a texto horizontal.
- Caída notable en escenas complejas: IC15 (62,25 %), SVTP (68,06 %) y CUTE80 (62,85 %) quedan lejos de los resultados en texto limpio.
- El rendimiento en SVHN (58,80 %) y COCO-Text-V2 (51,51 %) sugiere dificultades con texto en contextos naturales y dígitos.
- Riesgo de alucinación de caracteres: como todo modelo CTC, puede producir secuencias plausibles pero incorrectas en imágenes borrosas o de baja resolución.
- Sesgos de dominio: entrenado con datos sintéticos (MJSynth, SynthText), puede generalizar peor a tipografías, idiomas o alfabetos no representados.
- Restricciones de licencia: aunque los pesos son Apache-2.0, los datos de entrenamiento tienen condiciones dispares; SynthText se distribuye bajo VGG Terms of Access (grupo 2: solo investigación, sin uso comercial), lo que puede condicionar el uso comercial del modelo derivado. MJSynth figura como "unknown".
- No hay información sobre idiomas soportados ni sobre el vocabulario de salida; se asume inglés por los datasets de entrenamiento.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- No apto para tareas de razonamiento, generación de lenguaje, tool calling ni agentes; es exclusivamente un reconocedor de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/CRNN-MJST-STR
- Paper de referencia CRNN: https://arxiv.org/abs/1507.05717
- Dataset MJSynth-STR: https://huggingface.co/datasets/tysirai/MJSynth-STR
- Dataset SynthText-STR: https://huggingface.co/datasets/tysirai/SynthText-STR
- Resultados del leaderboard STR: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Benchmark Union14M-L-STR: https://huggingface.co/datasets/tysirai/Union14M-L-STR
