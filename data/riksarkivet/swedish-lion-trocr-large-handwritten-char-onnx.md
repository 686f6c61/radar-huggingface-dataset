# Riksarkivet/swedish-lion-trocr-large-handwritten-char-onnx

## Resumen

Swedish Lion (large, character-based) en formato ONNX es la exportación a ONNX Runtime de un modelo de reconocimiento de escritura manuscrita (HTR, *handwritten text recognition*) en sueco desarrollado por Riksarkivet, los Archivos Nacionales de Suecia. El modelo base está entrenado para transcribir líneas de documentos archivísticos suecos, mayoritariamente de los siglos XVII a XIX, y fue ajustado a partir de `microsoft/trocr-large-handwritten`. Esta versión ONNX conserva los pesos originales en precisión completa y no introduce ningún entrenamiento adicional.

La relevancia de esta publicación es eminentemente práctica: los archivos `encoder.onnx` (1,32 GB) y `decoder.onnx` (709 MB) están pensados para [ra-atr](https://github.com/AI-Riksarkivet/ra-atr), una herramienta que transcribe páginas de archivo directamente en el navegador mediante ONNX Runtime Web. La arquitectura sigue el esquema TrOCR: un encoder de visión procesa la imagen de una línea (1024 × 192 píxeles) y un decoder autorregresivo genera los caracteres uno a uno con caché KV explícita (`past`/`present` y `cross` key/value), de modo que ningún token se recalcula dos veces.

El resultado es un modelo de 2,0 GB de repositorio que ejecuta inferencia de OCR manuscrito sin necesidad de GPU ni de servicios en la nube, con validación de paridad exacta frente a la implementación PyTorch original sobre 757 líneas de un conjunto de evaluación fuera de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder de visión ViT + decoder transformer autorregresivo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (entrada de imagen fija de 1024 × 192 píxeles; generación limitada a 256 tokens en el ejemplo de la model card) |
| Tipos de cuantizacion | no disponible (los pesos exportados están en precisión completa) |
| Idiomas soportados | sueco (sv) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx) + tokenizer.json propio de ra-atr |
| Libreria / runtime | onnxruntime |
| Pipeline | image-to-text |
| Tamano del repositorio | 2,0 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR de Microsoft (`microsoft/trocr-large-handwritten`), sobre la que Riksarkivet hizo un ajuste fino con manuscritos suecos. En la exportación a ONNX se han producido tres transformaciones concretas: el modelo se convirtió en dos grafos ONNX separados (encoder y decoder), la parte del decoder que depende únicamente de la imagen se movió al encoder (de ahí las salidas `cross.<i>.key` y `cross.<i>.value`), y el tokenizador se escribió en un formato compacto (1 KB) legible por ra-atr.

La inferencia es por líneas: el encoder recibe `pixel_values` con la imagen preparada por el `TrOCRProcessor` original (RGB, 1024 × 192 píxeles) y devuelve las claves y valores de atención cruzada; el decoder recibe `input_ids` (último token), las claves/valores cruzados y las cachés `past.<i>.key`/`past.<i>.value`, y devuelve `logits` más las nuevas cachés `present`. El ejemplo de la model card comienza con el token 2 (BOS) y termina al generar el token 1 (EOS). No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre imágenes de líneas de documentos históricos suecos de los siglos XVII a XIX.
- Generación de texto carácter a carácter desde la imagen (image-to-text) con el decoder autorregresivo.
- Transcripción de páginas completas mediante segmentación previa en líneas (unidad de inferencia = una línea).
- Ejecución en navegador con ONNX Runtime Web: la herramienta ra-atr procesa páginas enteras localmente en el cliente.
- Funcionamiento con caché KV explícita entre pasos del decoder (`past`/`present`), lo que reduce el cómputo por token generado.
- Compatible con decodificación voraz (greedy) de serie y con búsqueda por haces (beam search de 4 haces, como en la evaluación original en PyTorch).
- No dispone de tool calling, function calling, capacidades de agentes, visión general ni audio.

## Casos de uso

- Transcripción masiva de actas y libros parroquiales suecos: el modelo lee líneas individuales de manuscritos de los siglos XVII-XIX, permitiendo digitalizar fondos históricos que no pueden pasar por OCR convencional.
- Acceso público a archivos desde el navegador: integrar los grafos ONNX en ra-atr permite que un usuario consulte un documento escaneado y obtenga la transcripción localmente, sin enviar imágenes a servidores externos.
- Investigación genealógica y histórica: los investigadores pueden transcribir registros de nacimientos, matrimonios y defunciones de forma automatizada y buscar después sobre el texto resultante.
- Procesamiento de lotes archivísticos en entornos sin GPU: con 30 líneas procesadas en 4,5 minutos en Chrome sobre cuatro núcleos de un Xeon w7-3565X, es viable ejecutar la transcripción en servidores modestos o estaciones de trabajo sin acelerador.
- Pipelines de digitalización patrimonial con verificación posterior: la paridad exacta con la implementación PyTorch (letter by letter sobre 757 líneas) facilita sustituir el modelo de referencia por la versión ONNX en flujos ya existentes sin recalibrar resultados.
- Despliegue offline en instituciones culturales: al tratarse de un modelo bajo CC BY 4.0 con pesos ONNX autocontenidos, bibliotecas y archivos pueden ejecutarlo en su propia infraestructura cumpliendo las condiciones de atribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente documenta una verificación de paridad: se leyeron las 757 líneas de `Riksarkivet/eval_htr_out_of_domain_lines` con los ficheros ONNX y con el modelo original en PyTorch, ambos sin haces, y el texto obtenido fue idéntico carácter a carácter en todas las líneas. El rendimiento en las métricas del modelo original se midió con cuatro haces y no se reproduce en esta ficha.

## Requisitos de hardware

- Repositorio total de 2,0 GB: `encoder.onnx` (1,32 GB) y `decoder.onnx` (709 MB), en precisión completa sin cuantizar.
- VRAM: no disponible de forma explícita; al ser pesos en precisión completa se requiere al menos del orden de los 2 GB para cargar los grafos, más las cachés KV de las 12 capas del decoder (no cuantificadas en la documentación).
- GPU recomendadas: no se especifican; el caso de uso publicado es CPU y navegador. Una GPU consumer (por ejemplo RTX 4090) permitiría ejecutarlo con holgura por tamaño, aunque no hay cifras de latencia publicadas para GPU.
- Cabe en GPU consumer: sí por tamaño de pesos (el dato de latencia en GPU no está disponible).
- Opciones de despliegue: ONNX Runtime (Python y Web); la model card indica que "funcionan donde funcione onnxruntime". No se documenta soporte específico de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput conocidos: en Chrome, sobre cuatro núcleos de un Xeon w7-3565X, una página de 30 líneas tarda cuatro minutos y medio (aproximadamente 9 segundos por línea, decodificación voraz).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Riksarkivet/swedish-lion-trocr-large-handwritten-char-onnx (este) | no disponible | Línea de 1024 × 192 px; generación limitada a 256 tokens en el ejemplo | Paridad exacta con el modelo base en 757 líneas | CC BY 4.0 | ONNX en Hugging Face |
| Riksarkivet/swedish-lion-trocr-large-handwritten-char (modelo base) | no disponible | no disponible | Resultados publicados con 4 haces (no reproducidos aquí) | CC BY 4.0 | PyTorch / Transformers en Hugging Face |
| microsoft/trocr-large-handwritten | no disponible | no disponible | no disponible en la información proporcionada | no disponible | Transformers en Hugging Face |

## Limitaciones y advertencias

- Dominio restringido: está entrenado para manuscritos suecos, mayoritariamente de los siglos XVII a XIX; no hay datos de su rendimiento sobre impresos, otras lenguas ni manuscritos contemporáneos.
- Solo sueco: el idioma soportado declarado es `sv`; no se documenta cobertura multilingüe.
- Riesgo de alucinación en decodificación: al generar carácter a carácter de forma autorregresiva, el decoder puede producir transcripciones plausibles pero incorrectas sobre líneas degradadas o fuera de dominio; la paridad verificada es de igualdad de salida entre implementaciones, no de exactitud frente a la verdad de referencia.
- Sin cuantización disponible en este repositorio: los pesos se exportan en precisión completa; cualquier reducción de tamaño requeriría un proceso adicional no documentado.
- Decodificación voraz por defecto en el ejemplo: la model card advierte de que los números del modelo original se midieron con cuatro haces, de modo que la decodificación greedy puede rendir peor en calidad.
- Formato de tokenizador no estándar: el `tokenizer.json` de 1 KB está pensado para ra-atr; otros programas deben usar el tokenizador del modelo original.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribución a Riksarkivet y mantener la licencia; además hay que declarar los cambios realizados (conversión a ONNX y reorganización del decoder).
- Existen numerosas letras suecas antiguas con variantes históricas; no hay información sobre cómo se tratan en la salida.

## Enlaces

- Modelo ONNX: https://huggingface.co/Riksarkivet/swedish-lion-trocr-large-handwritten-char-onnx
- Modelo base: https://huggingface.co/Riksarkivet/swedish-lion-trocr-large-handwritten-char
- Modelo de partida (Microsoft): https://huggingface.co/microsoft/trocr-large-handwritten
- Herramienta ra-atr: https://github.com/AI-Riksarkivet/ra-atr
- Script de exportación: https://github.com/AI-Riksarkivet/ra-atr/blob/main/tools/export-trocr/export_trocr.py
- Dataset de evaluación: https://huggingface.co/datasets/Riksarkivet/eval_htr_out_of_domain_lines
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
