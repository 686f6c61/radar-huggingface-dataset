# Xylolabs/PaddleOCR-VL-1.8-MLX-4bit

## Resumen
PaddleOCR-VL-1.8-MLX-4bit es una cuantizacion en 4 bits del modelo PaddleOCR-VL-1.8 de PaddlePaddle, publicada por Xylolabs y calibrada para ejecutarse con la libreria mlx-vlm sobre Apple Silicon. El modelo original es un sistema de OCR y parsing de documentos (image-text-to-text) que transforma imagenes de paginas en texto estructurado, por lo que resuelve tareas de extraccion de contenido en documentos escaneados, tablas y formularios.

La relevancia de esta version radica en la eficiencia: los pesos cuantizados ocupan 0,70 GB, frente a 0,90 GB en la variante de 6 bits y 1,09 GB en la de 8 bits del mismo autor, lo que permite desplegar OCR de documentos en portatiles Mac con memoria unificada limitada. El precio a pagar en calidad es sustancial segun las metricas de divergencia del propio autor: la variante 4-bit obtiene un KL medio de 0,467809 y un Top-1 del 53,26 % frente a BF16, mientras que la 6-bit alcanza 0,060223 y 82,21 %, y la 8-bit 0,005431 y 94,68 %.

El contexto y el numero de parametros del modelo base no estan documentados en la informacion disponible; el recuento de parametros del repositorio aparece sin verificar y no debe usarse para inferir el tamano ni el consumo de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base PaddleOCR-VL-1.8; pipeline image-text-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el autor publica ademas variantes 6-bit y 8-bit |
| Idiomas soportados | no disponible (la model card menciona cobertura multilingue "mas amplia" en 1.8, sin lista) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, libreria mlx) |

Otros datos disponibles: tamano del repositorio 0,70 GB; libreria `mlx`; tags `mlx-vlm`, `quantized`, `ocr`, `document-parsing`, `paddleocr`, `custom_code`; revision del modelo base `7ce6ff8e4aac`; creado el 2026-12-20 y actualizado el 2026-12-24; 60 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento
La ficha describe exclusivamente el proceso de cuantizacion, no la arquitectura interna del modelo base: se indica que la revision 1.8 parte de PaddleOCR-VL-1.6 durante el entrenamiento y que la cuantizacion se ha calibrado para `mlx-vlm` en Apple Silicon. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La evaluacion de la cuantizacion se realizo en una NVIDIA H200 con PyTorch 2.15.0+cu132 y TF32 desactivado, comparando contra la referencia BF16 sobre tres conjuntos de 40x512 tokens: WikiText-2, chat y texto reservado (held-out). Los resultados de divergencia KL y acuerdo Top-1 se muestran en la seccion de benchmarks.

## Capacidades
- OCR extremo a extremo sobre imagenes de documentos y paginas, con salida en texto conversacional.
- Parsing de documentos estructurados (bloques de texto, tablas y formularios segun los tags `document-parsing`).
- Modalidad image-text-to-text: acepta una imagen y un prompt textual (por ejemplo `"OCR:"`).
- Generacion de hasta 1024 tokens de salida en el ejemplo de referencia.
- Uso mediante `mlx-vlm` en Apple Silicon, tanto por linea de comandos como en codigo.
- Tareas de tipo conversacional declaradas en los tags del repositorio.
- No se documentan capacidades de tool calling, agentes, vision general mas alla de OCR, audio ni modo de razonamiento con etiquetas think.

## Casos de uso
- Digitalizacion de archivos escaneados en un Mac: ejecutar `mlx_vlm.generate` sobre lotes de imagenes para obtener texto plano sin depender de servicios en la nube, aprovechando los 0,70 GB de pesos.
- Extraccion de contenido de facturas y recibos: procesar la imagen y emitir el texto con estructura para luego aplicar expresiones regulares y poblar una base de datos contable.
- Pipelines de OCR en portatiles de desarrollo: validar rapidamente la calidad de un parser de documentos antes de mover el flujo a la variante 6-bit u 8-bit en produccion.
- Herramientas locales de busqueda en documentacion escaneada: indexar PDF convertidos a imagen y generar texto para un indice de busqueda semantica o lexica en el propio equipo.
- Preprocesamiento en aplicaciones de escritorio: integrar mlx-vlm en un cliente macOS que permita al usuario arrastrar una imagen y obtener su transcripcion sin salir del entorno local.
- Prototipado de agentes con limitacion de memoria: usar esta variante cuando el presupuesto total de memoria unificada obliga a un modelo de 0,70 GB y el objetivo es OCR y no razonamiento complejo.

## Benchmarks y rendimiento
Metricas de cuantizacion publicadas por el autor (medidas en NVIDIA H200, PyTorch 2.15.0+cu132, TF32 off, frente a BF16; 40x512 tokens por conjunto):

| Variante | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 0,70 GB | 0,363060 | 0,610685 | 0,429683 | 0,467809 | 53,26 % |
| Xylolabs MLX 6-bit | 0,90 GB | 0,025840 | 0,111693 | 0,043137 | 0,060223 | 82,21 % |
| Xylolabs MLX 8-bit | 1,09 GB | 0,001888 | 0,004708 | 0,009697 | 0,005431 | 94,68 % |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K ni metricas de OCR como CER/WER) en la informacion disponible.

## Requisitos de hardware
- Memoria: el repositorio ocupa 0,70 GB en disco; en Apple Silicon los pesos se cargan en memoria unificada, por lo que el consumo base es de ese orden mas el overhead de mlx-vlm (activaciones y cache KV no documentados).
- Plataforma recomendada: Apple Silicon (M1/M2/M3/M4), unico entorno soportado por la libreria `mlx`; no hay build para CUDA.
- Cabe en GPU consumer: si, en cualquier Mac con al menos unos pocos GB libres de memoria unificada; las cifras de GPU dedicadas (RTX 4090, A100, H100) no aplican a esta libreria.
- Despliegue: `mlx-vlm` como unica via documentada (`pip install -U mlx-vlm`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Cuantizacion | Mean KL vs BF16 | Top-1 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Xylolabs/PaddleOCR-VL-1.8-MLX-4bit | 0,70 GB | 4-bit | 0,467809 | 53,26 % | Apache-2.0 | MLX / Apple Silicon |
| Xylolabs/PaddleOCR-VL-1.8-MLX-6bit | 0,90 GB | 6-bit | 0,060223 | 82,21 % | Apache-2.0 | MLX / Apple Silicon |
| Xylolabs/PaddleOCR-VL-1.8-MLX-8bit | 1,09 GB | 8-bit | 0,005431 | 94,68 % | Apache-2.0 | MLX / Apple Silicon |
| PaddlePaddle/PaddleOCR-VL-1.8 | no disponible | BF16 (referencia) | 0 (referencia) | 100 % | Apache-2.0 | HF / ModelScope, PyTorch |

La ficha no ofrece comparaciones con builds MLX publicos de terceros; el autor remite a su archivo `BENCHMARKS.md` y a `accuracy-by-size.csv` para esas cifras, que no se han podido consultar aqui.

## Limitaciones y advertencias
- La degradacion de calidad es alta: con 4-bit y menos de 4,5 bpw la divergencia KL media es de 0,467809 y solo el 53,26 % de las posiciones coinciden con BF16, por lo que los textos extraidos pueden contener errores de caracteres, cifras o estructura.
- El autor la recomienda explicitamente "para configuraciones con memoria limitada"; la 6-bit es el punto intermedio y la 8-bit la opcion casi sin perdida.
- Solo funciona con `mlx` sobre Apple Silicon; no hay soporte documentado para CUDA, CPU ni servidores Linux de produccion.
- El modelo emite requiere `custom_code`: hay que confiar en el codigo remoto del repositorio, lo que implica un riesgo de ejecucion de codigo no auditado.
- No hay datos publicados sobre sesgos, idiomas concretos soportados ni metricas de OCR (CER/WER), lo que impide verificar la precision real en documentos de produccion.
- Riesgo de alucinacion en OCR: al no publicarse evaluations especificas de fidelidad de transcripcion, debe validarse con un conjunto propio antes de usarse en documentos legales, medicos o financieros.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el archivo `NOTICE` incluido, que documenta la revision de origen y las modificaciones introducidas.
- La model card contiene notas internas sin resolver (`TODO` sobre licencia y sobre el modelo base), lo que indica que la documentacion no esta completamente revisada.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-MLX-4bit
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8 (revision `7ce6ff8e4aac`)
- Variante 6-bit: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-MLX-8bit
- Benchmarks del autor: BENCHMARKS.md (referenciado en la model card del repositorio)
- CSV de precision por tamano: accuracy-by-size.csv (referenciado en la model card del repositorio)
- Repositorio de codigo de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Paper referenciado en los tags: arXiv:2612.04209
- ModelScope del modelo base: referenciado en la model card del repositorio
