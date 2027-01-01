# rokartur/tekstometr-lite-pl

## Resumen
Tekstometr Lite PL es un clasificador de texto en polaco con tres etiquetas (`AI`, `Mixed`, `Original`) desarrollado por rokartur, orientado a la deteccion de texto generado por inteligencia artificial. Se construye sobre `sdadas/polish-roberta-base-v2` como modelo base y se distribuye como un modelo compacto de 8 capas y 95 897 091 parametros totales, con pesos en FP16 de 191,8 MB y una variante ONNX para CPU de 89,2 MB.

El modelo resuelve un problema practico de moderacion y evaluacion documental: clasificar si un texto polaco presenta patrones estadisticos propios de texto generado, de texto humano o de una mezcla de ambos. Incluye en el repositorio una herramienta offline que evalua el documento completo incluso cuando supera la longitud de entrada del modelo, de modo que el analisis no se limita a los primeros tokens.

Su relevancia actual radica en que se ejecuta localmente en CPU y GPU (MLX en Apple Silicon, PyTorch/ONNX en otras plataformas), sin enviar documentos a servicios externos. La licencia Apache 2.0 facilita su integracion en productos y pipelines internos. El autor advierte explicitamente de que el detector reconoce patrones estadisticos y no puede establecer la autoria real de un texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder de 8 capas) |
| Parametros totales | 95 897 091 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos FP16 de 191,8 MB y ONNX CPU comprimido de 89,2 MB) |
| Idiomas soportados | polaco (`pl`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (`model_gpu.onnx`), MLX |

## Arquitectura y entrenamiento
El modelo es un clasificador de secuencias basado en RoBERTa derivado de `sdadas/polish-roberta-base-v2`, compactado a 8 capas con 95 897 091 parametros. Realiza una tarea de clasificacion de texto con tres clases: `AI`, que indica que el texto se parece a muestras generadas presentes en el conjunto de entrenamiento; `Mixed`, que indica rasgos de combinacion de dos fuentes o indicios contradictorios en distintas partes del documento; y `Original`, que indica que el texto se parece a muestras etiquetadas como escritas por humanos.

El entrenamiento se ha realizado sobre una combinacion de siete conjuntos de datos en polaco: `strebeyko/smigiel`, `rafalposwiata/plsc`, `PiotrSty/sejm-speeches-corpus`, `SlayerLab/polish-dynaword`, `JohnTdi/bielik-distill-polish-10k`, `shefowl/polish-sft-bielik` y `shefowl/polish-sft-synthetic`. La model card no detalla el numero de tokens, la composicion exacta de cada fuente ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion arquitectonica especifica mas alla de la propia del encoder RoBERTa.

## Capacidades
- Clasificacion de texto en polaco en tres categorias: `AI`, `Mixed` y `Original`.
- Deteccion de patrones estadisticos asociados a texto generado, sin pretension de atribucion de autoria.
- Analisis de documentos completos mediante la herramienta incluida, que segmenta entradas que exceden la longitud de entrada del modelo.
- Ejecucion local en CPU y GPU sin conexion a internet tras la descarga de los archivos.
- Soporte de multiples backends: MLX en Apple Silicon (Metal), PyTorch con MPS, CUDA, ROCm e XPU, y ONNX Runtime en CPU, CUDA y DirectML.
- Modo `--self-test` para verificar la disponibilidad y el prefijo de ejecucion en el dispositivo elegido.
- Comando `--info` que reporta el dispositivo seleccionado y el numero de operaciones o nodos GPU registrados (`gpu_nodes`).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling.

## Casos de uso
- Moderacion de contenido en plataformas editoriales en polaco: el clasificador puede etiquetar articulos o comentarios como `AI`, `Mixed` u `Original` antes de pasar a revision humana, gracias a que funciona localmente y no exige enviar el documento a terceros.
- Triaje de textos academicos y editoriales: la salida de tres clases permite priorizar manualmente los textos marcados como `Mixed`, que son los que presentan indicios contradictorios entre distintas partes del documento.
- Curaduria de corpus de entrenamiento: con la etiqueta `AI` se pueden filtrar muestras sospechosas de proceder de generadores antes de incorporarlas a un dataset polaco, reduciendo contaminacion por textos sinteticos.
- Integracion en pipelines de publicacion: la herramienta offline procesa documentos enteros aunque superen la longitud de entrada del modelo, por lo que puede invocarse como paso previo en un sistema de gestion de contenidos.
- Analisis forense preliminar en dispositivos de campo: con 191,8 MB en FP16 y 89,2 MB en ONNX CPU, el modelo cabe en equipos modestos y puede ejecutarse sin conexion, lo que sirve como primera senal antes de un analisis mas profundo.
- Aplicaciones de escritorio en macOS: con el backend MLX sobre Apple Silicon y el backend MPS de PyTorch se puede empaquetar el clasificador en una utilidad local sin dependencia de la nube.
- Investigacion sobre deteccion de IA en polaco: la publicacion del modelo y de su configuracion permite reproducir resultados y servir de base para comparar clasificadores en un idioma con menos recursos que el ingles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. Los pesos FP16 ocupan 191,8 MB y la variante ONNX CPU comprimida 89,2 MB, por lo que la huella en memoria es pequena.
- GPU recomendadas: la model card indica que se han probado MLX y Metal en un Apple M1 Max. Para NVIDIA se documenta el uso de CUDA, para AMD ROCm y para Intel XPU, pero el autor indica que solo se ha verificado la logica de seleccion de dispositivo y que no hay mediciones en tarjetas fisicas de esos fabricantes.
- Consumer GPU: si, el tamano de los pesos (191,8 MB FP16) cabe holgadamente en cualquier GPU de consumo actual; se recomienda ejecutar `--self-test` en el equipo objetivo.
- Opciones de despliegue: MLX (macOS), PyTorch con MPS, CUDA, ROCm o XPU, ONNX Runtime en CPU, CUDA o DirectML; el repositorio incluye `tekstometr.py` como utilidad de linea de comandos con `--self-test` e `--info`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rokartur/tekstometr-lite-pl | 95 897 091 | no disponible | Clasificacion de texto (pl) | Apache 2.0 | Hugging Face |
| rokartur/tekstometr-full-pl | no disponible | no disponible | Clasificacion de texto (pl) | no disponible | Hugging Face |
| sdadas/polish-roberta-base-v2 | no disponible | no disponible | Modelo base RoBERTa en polaco | no disponible | Hugging Face |

El modelo base `sdadas/polish-roberta-base-v2` es un encoder general en polaco, mientras que Tekstometr Lite PL lo especializa en clasificacion de texto generado por IA. La variante `tekstometr-full-pl` se menciona en la model card como version completa, aparentemente mas grande, pero los datos comparativos concretos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- El resultado no prueba la autoria del texto: la etiqueta `Original` no confirma trabajo propio ni descarta plagio.
- El modelo detecta patrones estadisticos y no puede establecer quien escribio un texto.
- Riesgo de error elevado en textos cortos, traducciones, citas, descripciones tecnicas y contenido editado.
- No estima el porcentaje de palabras escritas por IA; la `Mixed` indica indicios, no una proporcion numerica.
- La model card desaconseja usar sus indicaciones como base unica para decisiones academicas, de contratacion o disciplinarias.
- Solo se ha entrenado y evaluado para polaco; no se documenta soporte multilingue.
- Para NVIDIA CUDA, AMD ROCm, Intel XPU y Windows DirectML no existen mediciones en hardware fisico; solo se ha comprobado la logica de seleccion.
- El soporte de DirectML se describe como experimental y requiere un entorno aislado con `onnxruntime-directml`.
- Los archivos de las variantes Lite y Full deben mantenerse en directorios separados porque difieren en pesos y tokenizador.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos de los conjuntos de datos de entrenamiento si se redistribuye el modelo derivado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/rokartur/tekstometr-lite-pl
- Variante completa: https://huggingface.co/rokartur/tekstometr-full-pl
- Modelo base: https://huggingface.co/sdadas/polish-roberta-base-v2
- MLX: https://github.com/ml-explore/mlx
- PyTorch MPS: https://docs.pytorch.org/docs/stable/notes/mps.html
- PyTorch ROCm/HIP: https://docs.pytorch.org/docs/stable/notes/hip.html
- PyTorch Intel XPU: https://docs.pytorch.org/docs/stable/notes/get_start_xpu.html
- ONNX Runtime DirectML: https://onnxruntime.ai/docs/execution-providers/DirectML-ExecutionProvider.html
- ONNX Runtime CUDA: https://onnxruntime.ai/docs/execution-providers/CUDA-ExecutionProvider.html
