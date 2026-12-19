# strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage

## Resumen

`strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage` es una version compacta y cuantizada en ONNX del modelo de reconocimiento de formulas matematicas Pix2Text MFR 1.5, originalmente entrenado y publicado por BreezeDeus. Su proposito es convertir imagenes de ecuaciones y expresiones matematicas en codigo LaTeX, un paso critico en pipelines de digitalizacion de documentos cientificos, libros de texto y apuntes manuscritos. El modelo mantiene la arquitectura vision-encoder-decoder del original, pero el encoder se almacena en FP16 (43,91 MB frente a los 87,51 MB del FP32) y el decoder conserva la cache de inferencia en ONNX Runtime.

La relevancia de esta variante es practica: reduce el tamano de descarga un 36,4% (de 119,83 MB a 76,22 MB) manteniendo resultados identicos al modelo FP32 con cache en las pruebas del autor. En cuatro paginas de PDF, 94 cadenas LaTeX coincidieron exactamente, y el tiempo medio por pagina en CPU Apple M4 fue de 9,26 s frente a 9,49 s del FP32. Esta pensado para ejecucion en CPU con ONNX Runtime, lo que facilita su despliegue en entornos sin GPU y en navegador (via Deriv).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (transformer) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 en almacenamiento del encoder; decoder en cache ONNX; ejecucion del encoder en FP32 |
| Idiomas soportados | no disponible (orientado a notacion matematica y LaTeX) |
| Licencia | MIT |
| Formato de pesos | ONNX (con cache de decoder y almacenamiento FP16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Pix2Text MFR 1.5 de BreezeDeus: un vision-encoder-decoder disenado para image-to-text aplicado a reconocimiento de formulas matematicas (MFR, math formula recognition). El encoder procesa la imagen de la ecuacion y el decoder autoregresivo genera la secuencia LaTeX correspondiente. Strange Lab realizo la exportacion a ONNX con cache de inferencia (kv-cache) y convirtio los pesos del encoder a FP16 para almacenamiento, manteniendo el decoder byte-identico respecto a su variante `pix2text-mfr-1.5-onnx-cache`. En tiempo de ejecucion, el encoder opera en FP32.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de RLHF o DPO en el modelo base. El autor original, BreezeDeus, entreno y publico el modelo; Strange Lab unicamente realizo la exportacion, cache y conversion de pesos para almacenamiento optimizado.

## Capacidades

- Reconocimiento de formulas matematicas en imagenes y conversion a LaTeX.
- Procesamiento de recortes de ecuaciones individuales y de paginas completas de PDF dentro del flujo de Pix2Text.
- Ejecucion en CPU mediante ONNX Runtime con cache de decoder habilitada.
- Integracion en navegador (demo de Deriv) y en pipelines Python con la libreria Pix2Text 1.1.7.
- Soporte de salida en Markdown y extraccion de assets cuando se usa el flujo completo de Pix2Text.
- No se documentan capacidades de tool calling, agentes, vision general fuera de formulas ni modo de razonamiento extendido.

## Casos de uso

- Digitalizacion de articulos cientificos: convertir ecuaciones de PDFs a LaTeX para reconstruir documentos en editores como Overleaf o generar HTML/Markdown con MathJax, aprovechando que el modelo procesa paginas completas en unos 9 s por pagina en CPU.
- Extraccion de formulas de libros de texto escaneados: integrar el modelo en un pipeline de OCR de pagina completa (Pix2Text) para obtener LaTeX junto con el texto circundante y los assets extraidos.
- Conversion de apuntes manuscritos de matematicas: reconocer recortes de formulas tomadas con camara o escaneadas y devolver LaTeX reutilizable en cuadernos digitales.
- Generacion de bancos de ejercicios y contenido educativo: procesar lotes de imagenes de ecuaciones para poblar bases de datos de problemas en formato LaTeX.
- OCR en navegador sin servidor: usar la demo de Deriv o integrar el modelo via ONNX Runtime Web para convertir formulas directamente en el cliente, sin enviar imagenes a un backend.
- Pipelines de publicacion academica: automatizar la conversion de preprints y tesis escaneadas a LaTeX editable dentro de flujos de CI o scripts de procesamiento por lotes.
- Indexacion y busqueda de contenido matematico: extraer LaTeX de figuras y ecuaciones para habilitar busqueda semantica o indexacion en repositorios documentales.

## Benchmarks y rendimiento

Resultados declarados por el autor (Strange Lab) en `model-index`, medidos con Pix2Text 1.1.7 sobre CPU Apple M4, comparando cuatro paginas de PDF frente al modelo FP32 con cache:

| Metrica | Valor |
|---|---|
| Tamano de archivos del modelo (MB) | 76,22 |
| Tamano de archivos del modelo FP32 de referencia (MB) | 119,83 |
| Cadenas de formula que coinciden con FP32 cacheado | 94 de 94 |
| Mediana de tiempo de procesamiento en caliente por pagina (s) | 9,26 |
| Mediana de tiempo de procesamiento en caliente por pagina, FP32 (s) | 9,49 |

El autor indica ademas que ambos paquetes devolvieron LaTeX identico en 32 recortes de UniMER-Test y 12 ejemplos de Pix2Text. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo esta disenado para ejecucion en CPU con ONNX Runtime.
- GPU recomendadas: no se documentan; el caso de uso principal es CPU (probado en Apple M4).
- Cabe en consumer GPU: previsiblemente si, dado el tamano de 76,22 MB en disco, aunque no se han medido comportamientos en GPU.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), libreria Pix2Text 1.1.7, y navegador via Deriv (ONNX Runtime Web). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: mediana de 9,26 s por pagina en caliente en CPU Apple M4 para el flujo de pagina completa de PDF; no se reportan cifras de throughput por imagen individual ni en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage` | no disponible | no disponible | 94/94 cadenas LaTeX identicas a FP32; 9,26 s/pagina en M4 CPU | MIT | Hugging Face |
| `breezedeus/pix2text-mfr-1.5` (modelo base) | no disponible | no disponible | no disponible en la informacion proporcionada | MIT | Hugging Face |
| `strangelab/pix2text-mfr-1.5-onnx-cache` (FP32 con cache) | no disponible | no disponible | 119,83 MB; 9,49 s/pagina en M4 CPU | MIT | Hugging Face |

No se dispone de datos de otros modelos comparables de reconocimiento de formulas matematicas (por ejemplo, variantes de LaTeX-OCR o Nougat) en la informacion proporcionada.

## Limitaciones y advertencias

- Las pruebas del autor miden unicamente acuerdo con el paquete FP32 cacheado; no se ha medido la precision absoluta frente a ground truth en documentos externos.
- El consumo de memoria en tiempo de ejecucion, el comportamiento en GPU y la precision en otros documentos permanecen sin medir segun la propia model card.
- La demo de Deriv devolvio sintaxis de matriz con binomios en lugar de estructura matricial correcta en el ejemplo del determinante; conviene revisar la estructura de matrices antes de reutilizar el LaTeX.
- El ejemplo de la integral gaussiana devolvio comandos de espaciado extra; el LaTeX generado puede requerir limpieza.
- No se documentan sesgos conocidos ni cobertura multilingue; el modelo esta orientado a notacion matematica.
- Licencia MIT, sin restricciones documentadas para uso comercial, pero se recomienda verificar los terminos del modelo base de BreezeDeus.
- La dependencia de ONNX Runtime y de versiones concretas de Pix2Text (1.1.7) y librerias asociadas puede complicar la integracion en entornos con versiones distintas.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage
- Modelo base: https://huggingface.co/breezedeus/pix2text-mfr-1.5/tree/1cef9f0bdcd6a4c63df7de1311fb0894593340cc
- Variante FP32 con cache: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache
- README con mediciones y limitaciones: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage/blob/83d989fa42628bc104e889d370ca13a07de47379/README.md
- Demo en navegador (Deriv): https://sagbdev.github.io/deriv/simple
- Repositorio Pix2Text: https://github.com/breezedeus/Pix2Text
- Dataset UniMER-Test: https://huggingface.co/datasets/wanderkid/UniMER_Dataset/tree/2343ddd963290469da36ca83e3a56c66e068add9
