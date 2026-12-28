# strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage

## Resumen

`strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage` es una exportación optimizada del modelo Pix2Text MFR 1.5 de BreezeDeus, un vision-encoder-decoder especializado en reconocimiento de fórmulas matemáticas (Math Formula Recognition, MFR): convierte imágenes de ecuaciones en LaTeX. El modelo original fue entrenado y publicado por BreezeDeus; esta variante ha sido exportada a ONNX con caché de decodificador activada y almacenamiento en FP16 por Strange Lab.

El objetivo de esta versión es reducir el peso de descarga y el coste de inferencia en CPU manteniendo la salida idéntica. El paquete pasa de 119,83 MB (FP32 con caché) a 76,22 MB, una reducción del 36,4 %, gracias a convertir el encoder de 87,51 MB a 43,91 MB en FP16; el decoder cacheado permanece byte a byte idéntico. El encoder se ejecuta en FP32 durante la inferencia.

Es relevante ahora porque permite desplegar OCR de fórmulas fuera de GPU, incluido en el navegador: el scratchpad de Deriv (sagbdev.github.io/deriv/simple) descarga automáticamente este compacto para reconocer ecuaciones. La licencia MIT y el formato ONNX lo hacen directamente integrable en pipelines locales y aplicaciones web.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (transformers, pipeline image-to-text); exportación ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 para almacenamiento de pesos del encoder (ejecución del encoder en FP32); decoder cacheado sin cambios respecto a la versión FP32 |
| Idiomas soportados | no disponible (salida en LaTeX, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (con caché de KV en el decoder); tamaño del repo 0,1 GB |

## Arquitectura y entrenamiento

El modelo base es Pix2Text MFR 1.5 de BreezeDeus, un vision-encoder-decoder orientado a math formula recognition: recibe una imagen (recorte de ecuación o página) y genera la cadena LaTeX correspondiente. Strange Lab tomó el modelo base, exportó la inferencia con caché del decodificador (KV cache) a ONNX y reconvirtió los pesos del encoder a FP16 solo para almacenamiento; el encoder se ejecuta en FP32 en tiempo de inferencia. El decoder cacheado se mantiene byte a byte idéntico a la versión FP32 de referencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; estos datos corresponden al modelo base y no aparecen en la información disponible. La innovación práctica de esta exportación es la combinación de caché de decodificador, ejecución ONNX Runtime en CPU (`CPUExecutionProvider`) y compresión FP16 del encoder, que reduce el tamaño sin alterar las salidas verificadas.

## Capacidades

- Reconocimiento de fórmulas matemáticas en imagen y conversión a LaTeX (formula OCR / math OCR).
- Procesamiento de recortes de ecuaciones individuales (`LatexOCR.recognize`) y de páginas completas dentro del flujo de Pix2Text.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Soporte de caché de KV en el decoder (`use_cache`) para acelerar la generación.
- Integración en el pipeline image-to-text de `transformers` y en la librería Pix2Text 1.1.7.
- Uso en navegador: el scratchpad de Deriv carga el modelo automáticamente para reconocer ecuaciones (conversión local en el cliente).
- No se han documentado capacidades de tool calling, agentes, visión general (más allá de OCR de fórmulas), audio ni modo de razonamiento.

## Casos de uso

- Digitalización de apuntes y libros de matemáticas: pasar páginas escaneadas por el flujo completo de Pix2Text con este paquete como modelo de fórmulas, obteniendo Markdown con LaTeX a partir de PDFs e imágenes.
- Generación de LaTeX en editores y cuadernos web: el scratchpad de Deriv lo usa para convertir un recorte de ecuación en LaTeX copiable sin servicio servidor, gracias a que el paquete de 76,22 MB se descarga y ejecuta en CPU en el navegador.
- Pipelines de publicación científica: extraer ecuaciones de artículos en PDF y volcarlas a LaTeX/Markdown para bases de datos o preprints, aprovechando la licencia MIT para uso comercial.
- Sistemas de estudio y evaluación automática: en una app educativa, el alumno sube una foto de su desarrollo matemático y el modelo extrae las expresiones en LaTeX para compararlas con la solución.
- Despliegue en entornos sin GPU: servidores modestos, portátiles o dispositivos con Apple M4 pueden ejecutar la inferencia con ONNX Runtime y `CPUExecutionProvider`; las mediciones del autor dan 9,26 s medianos por página en caliente.
- Preprocesado para modelos de razonamiento matemático: convertir ecuaciones de imágenes en texto LaTeX limpio antes de pasarlas a un LLM que resuelva el problema, reduciendo errores de transcripción.
- Archivado e indexación de documentación técnica: extraer fórmulas de manuales en PDF hacia formatos estructurados para búsqueda posterior.

## Benchmarks y rendimiento

Datos declarados por el autor (Strange Lab, Pix2Text 1.1.7 sobre CPU Apple M4, cuatro páginas PDF comparadas con la versión FP32 cacheada; métricas marcadas como no verificadas en el model-index):

| Métrica | Valor |
|---|---:|
| Tamaño de ficheros del modelo | 76,22 MB |
| Tamaño de ficheros del modelo FP32 cacheado (referencia) | 119,83 MB |
| Reducción de descarga | 36,4 % |
| Cadenas LaTeX idénticas a FP32 cacheado | 94 de 94 |
| Tiempo mediano de proceso en caliente por página | 9,26 s |
| Tiempo mediano de proceso en caliente por página (referencia FP32) | 9,49 s |
| Tamaño del encoder (FP16) | 43,91 MB (frente a 87,51 MB en FP32) |

Además, el autor indica salidas LaTeX idénticas en 12 ejemplos de Pix2Text y 32 recortes de UniMER-Test seleccionados por hash. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; las pruebas miden acuerdo con la versión FP32 cacheada, no precisión absoluta frente a ground truth.

## Requisitos de hardware

- Tamaño de ficheros: 76,22 MB (encoder FP16 de 43,91 MB + decoder cacheado); el repositorio ocupa 0,1 GB.
- VRAM/RAM: no se ha medido el uso de memoria en ejecución; por tamaño de pesos es compatible con CPU y con GPUs de consumo básicas, pero el autor indica que el consumo de memoria y el comportamiento en GPU no están medidos.
- GPUs recomendadas: no disponible (la validación del autor es en CPU Apple M4); el ejecutor ONNX está configurado con `CPUExecutionProvider`.
- Cabe en cualquier equipo sin GPU: el caso medido es un Apple M4 en CPU.
- Opciones de despliegue: ONNX Runtime (incluido, ejecución en CPU o navegador), librería Pix2Text 1.1.7 con ONNX Runtime 1.32.0, y `transformers` como librería declarada. No se documentan vLLM, llama.cpp ni TGI (no aplica: es un modelo OCR vision-encoder-decoder).
- Latencia: 9,26 s medianos por página en caliente en el test de cuatro páginas PDF en M4 CPU (9,49 s para la versión FP32); no se han publicado throughput ni latencias para otros documentos o hardware.
- Entorno probado: Python 3.12, pix2text 1.1.7, cnstd 1.2.7.1, cnocr 2.3.2.3, torch 2.7.1, torchvision 0.22.1, transformers 4.52.3, optimum 1.27.0, onnxruntime 1.32.0, huggingface-hub 0.36.0.

## Comparativa con modelos similares

| Modelo | Tamaño de ficheros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Este paquete (`pix2text-mfr-1.5-onnx-cache-fp16-storage`) | 76,22 MB | no disponible | 94/94 cadenas LaTeX idénticas a FP32; 9,26 s/página (M4 CPU) | MIT | Hugging Face; descarga automática en Deriv |
| `strangelab/pix2text-mfr-1.5-onnx-cache` (FP32 cacheado) | 119,83 MB | no disponible | Referencia; 9,49 s/página (M4 CPU) | MIT | Hugging Face |
| `breezedeus/pix2text-mfr-1.5` (modelo base, autor original) | no disponible | no disponible | no disponible | MIT (según el paquete derivado) | Hugging Face |

No se dispone de datos de benchmark de alternativas de la misma categoría (otras librerías de OCR de fórmulas) en la información proporcionada.

## Limitaciones y advertencias

- Las pruebas del autor miden acuerdo con la versión FP32 cacheada, no precisión absoluta: no valida la corrección de las fórmulas frente a un ground truth general.
- El uso de memoria en ejecución, el comportamiento en GPU y la precisión en otros documentos no han sido medidos.
- La model card advierte de errores en estructuras complejas: en el ejemplo del determinante, el resultado fue correcto pero usó sintaxis de binomio para la matriz; se recomienda revisar la estructura de matrices antes de reutilizar el LaTeX.
- En el ejemplo de la gaussiana se añadieron comandos de espaciado extra a la salida.
- Sesgos conocidos: no disponibles en la información proporcionada (no es un modelo generativo de lenguaje abierto; es OCR).
- Riesgo de alucinación / error de transcripción: el modelo puede producir LaTeX incorrecto en fórmulas complejas; requiere validación posterior en producción.
- Idiomas: la salida es LaTeX y el modelo no está documentado con capacidades multilingües de texto natural.
- Licencia MIT heredada del modelo base: permite uso comercial, pero el usuario debe conservar el aviso de licencia.
- No es un sustituto de un LLM: no hace tool calling, razonamiento de múltiples pasos ni textos generales.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage
- Modelo base: https://huggingface.co/breezedeus/pix2text-mfr-1.5/tree/1cef9f0bdcd6a4c63df7de1311fb0894593340cc
- Versión FP32 cacheada: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache
- Mediciones y limitaciones de Strange Lab: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage/blob/83d989fa42628bc104e889d370ca13a07de47379/README.md
- Licencia: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage/blob/badfdf117a8029f7ba64331b5a6918ab583eb0fc/LICENSE
- Demo (scratchpad de Deriv): https://sagbdev.github.io/deriv/simple
- Dataset UniMER-Test: https://huggingface.co/datasets/wanderkid/UniMER_Dataset/tree/2343ddd963290469da36ca83e3a56c66e068add9
- Repositorio Pix2Text: https://github.com/breezedeus/Pix2Text
