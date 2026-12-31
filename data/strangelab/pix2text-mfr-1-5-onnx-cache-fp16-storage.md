# strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage

## Resumen

`strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage` es una version compacta y cuantizada del modelo de reconocimiento de formulas matematicas Pix2Text MFR 1.5, desarrollado originalmente por BreezeDeus y empaquetado por Strange Lab para ejecucion en CPU con ONNX Runtime. Su proposito es convertir imagenes de ecuaciones (impresas o manuscritas) en cadenas LaTeX, un paso critico en pipelines de digitalizacion de documentos cientificos, libros de texto y apuntes.

El paquete reduce el tamano de descarga un 36,4 % respecto a la variante FP32 cacheada (de 119,83 MB a 76,22 MB) manteniendo salidas identicas en las pruebas del autor. El encoder se almacena en FP16 (pasa de 87,51 MB a 43,91 MB) pero se ejecuta en FP32, mientras que el decoder cacheado permanece byte a byte identico. Es relevante porque permite OCR de formulas de alta fidelidad en portatiles y equipos sin GPU, con un coste de almacenamiento y de memoria sensiblemente menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (image-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 storage en encoder (ejecucion en FP32); decoder cacheado sin cambios |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (exportado con optimum, compatible con ONNX Runtime); repo de 0,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `breezedeus/pix2text-mfr-1.5`: un encoder de vision que procesa la imagen de la formula y un decoder autoregresivo que emite la secuencia LaTeX correspondiente. Esta variante mantiene el decoder con cache de clave-valor (`kv-cache`) activado y solo modifica el almacenamiento del encoder a FP16, que se descomprime a FP32 durante la inferencia para conservar la precision numerica del original.

Los datos de entrenamiento, el numero de tokens y el proceso de ajuste (RLHF, DPO, etc.) no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable de este paquete es el empaquetado ONNX con cache de decoder y almacenamiento FP16 del encoder, orientado a reducir el peso descargable y el uso de memoria en CPU sin degradar la salida.

## Capacidades

- Reconocimiento de formulas matematicas en imagenes y conversion a LaTeX.
- Procesamiento de formulas impresas y manuscritas; el autor advierte de errores concretos en aritmetica manuscrita (por ejemplo, leer "9 + 9" como "q + q").
- Integracion con la libreria Pix2Text 1.1.7 para el flujo completo de OCR de paginas (texto y formulas).
- Ejecucion en CPU con ONNX Runtime (`CPUExecutionProvider`) y cache de decoder activada.
- Uso en navegador mediante ONNX Runtime Web, segun la demo Deriv mencionada por el autor.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad de audio.

## Casos de uso

- Digitalizacion de articulos cientificos: extraer formulas de PDFs y convertirlas a LaTeX para reeditarlas en LaTeX o Markdown, aprovechando el flujo de Pix2Text sobre paginas completas.
- Creacion de bancos de ejercicios de matematicas: procesar capturas de enunciados y obtener el LaTeX de cada ecuacion para reutilizarla en plataformas educativas.
- OCR en portatil sin GPU: el paquete de 76,22 MB se ejecuta en CPU (probado en Apple M4) con un tiempo mediano de 9,26 s por pagina en caliente, adecuado para uso interactivo puntual.
- Herramientas de accesibilidad: convertir formulas de libros escaneados a texto LaTeX legible por lectores de pantalla y motores de renderizado matematico.
- Edicion de apuntes manuscritos: capturar ecuaciones a mano alzada y obtener una version LaTeX editable, verificando manualmente digitos y exponentes por el riesgo de errores.
- Integracion en un editor web tipo scratchpad: la demo Deriv carga el modelo automaticamente en el navegador en el primer uso, lo que permite ofrecer OCR de formulas sin backend.
- Pipelines de publicacion tecnica: normalizar formulas dispersas en documentacion interna a un formato LaTeX unico antes de compilar.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en el model-index:

| Metrica | Valor |
|---|---|
| Tamano de archivos del modelo | 76,22 MB |
| Tamano del paquete FP32 de referencia | 119,83 MB |
| Cadenas de formula identicas al FP32 cacheado | 94 de 94 |
| Tiempo mediano por pagina en caliente (M4 CPU) | 9,26 s |
| Tiempo mediano por pagina del FP32 de referencia | 9,49 s |

El autor indica ademas salidas identicas en 32 recortes seleccionados de UniMER-Test y 12 ejemplos de Pix2Text. En una prueba independiente de aritmetica manuscrita (30 ecuaciones del conjunto CROHME 2023), Pix2Text acerto 4, frente a 14 de TexTeller 3 fp16. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: probado con Python 3.12, Pix2Text 1.1.7 y ONNX Runtime 1.32.0 en Apple M4; no se reporta consumo de memoria en tiempo de ejecucion.
- VRAM estimada: no disponible; el modelo esta orientado a CPU.
- GPU recomendadas: no disponibles; el autor indica que el comportamiento en GPU no se ha medido.
- Cabe en cualquier equipo consumer: el paquete ocupa 76,22 MB en disco y el encoder se ejecuta en FP32.
- Opciones de despliegue: ONNX Runtime (CPU y navegador via ONNX Runtime Web), Pix2Text 1.1.7 con `LatexOCR` o `Pix2Text.from_config`, y `optimum` para exportacion ONNX.
- Latencia: mediana de 9,26 s por pagina en caliente en Apple M4 CPU; el reintento con TexTeller 3 fp16 anade unos 627 MB de descarga y 6,5 s medianos en Chrome CPU.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pix2text-mfr-1.5-onnx-cache-fp16-storage | 76,22 MB | no disponible | 94/94 cadenas iguales al FP32; 9,26 s/pagina en M4 | MIT | Hugging Face |
| pix2text-mfr-1.5-onnx-cache (FP32 de referencia) | 119,83 MB | no disponible | 9,49 s/pagina en M4 | MIT | Hugging Face |
| TexTeller 3 fp16 | ~627 MB de descarga en primer uso | no disponible | 14/30 aciertos en CROHME 2023 frente a 4/30 de Pix2Text | no disponible | Demo Deriv |
| FormulaNet | ~80 MB de descarga en primer uso | no disponible | Corrigio una suma que Pix2Text fallo, pero fallo otra que Pix2Text acerto | no disponible | Demo Deriv |

## Limitaciones y advertencias

- Riesgo de errores en formulas manuscritas: el autor documenta confusiones de digitos ("9 + 9" leido como "q + q") y matrices representadas con sintaxis de binomio.
- Las pruebas del autor miden solo acuerdo con el paquete FP32 cacheado; la precision frente a otros documentos, el uso de memoria y el comportamiento en GPU no se han medido.
- El modelo esta pensado para OCR de formulas; no se documentan capacidades de texto general, codigo ni razonamiento.
- Idiomas soportados: no disponible; la salida es LaTeX, independiente del idioma, pero no hay datos sobre el idioma de entrada.
- Licencia MIT, permisiva para uso comercial, aunque el modelo base es de BreezeDeus y conviene revisar su licencia.
- En el flujo completo de Pix2Text, el resto de modelos OCR se descargan por separado en el primer uso.
- Los benchmarks del model-index estan marcados como no verificados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage
- README con mediciones y limitaciones: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage/blob/83d989fa42628bc104e889d370ca13a07de47379/README.md
- Modelo base: https://huggingface.co/breezedeus/pix2text-mfr-1.5
- Variante cacheada FP32: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache
- Demo Deriv: https://sagbdev.github.io/deriv/simple
- Repositorio Pix2Text: https://github.com/breezedeus/Pix2Text
- Dataset UniMER-Test: https://huggingface.co/datasets/wanderkid/UniMER_Dataset/tree/2343ddd963290469da36ca83e3a56c66e068add9
- Conjunto CROHME 2023: https://doi.org/10.5281/zenodo.8428035
