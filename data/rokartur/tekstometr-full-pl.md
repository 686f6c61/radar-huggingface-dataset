# rokartur/tekstometr-full-pl

## Resumen

Tekstometr Full PL es un clasificador de texto en polaco con tres etiquetas (`AI`, `Mixed` y `Original`) desarrollado por rokartur. Se presenta como un detector de texto generado por IA orientado a documentos completos, no a fragmentos aislados: el repositorio incluye una herramienta offline que trocea el documento y agrega las predicciones cuando el texto excede la ventana de entrada del modelo. Está construido sobre `sdadas/polish-roberta-large-v2`, un modelo base en arquitectura RoBERTa de 24 capas y 434 964 483 parámetros, lo que lo sitúa en la categoría de modelos de clasificación de ~435 M de parámetros, muy por encima de los detectores ligeros habituales basados en modelos de 100-150 M.

Su relevancia ahora es práctica: ofrece una alternativa ejecutable en local (CPU, Apple Silicon, CUDA, ROCm, XPU y DirectML) sin enviar documentos a servicios externos, con licencia Apache 2.0 y artefactos en `safetensors`, ONNX y MLX. El autor es explícito sobre el alcance: el modelo reconoce patrones estadísticos y no puede determinar autoría; la etiqueta `Original` no acredita autoría humana ni ausencia de plagio, y no estima el porcentaje de palabras generadas por IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (encoder transformer), 24 capas |
| Parametros totales | 434 964 483 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card indica que el texto puede superar la longitud de entrada del modelo y se trocea con la herramienta incluida) |
| Tipos de cuantizacion | FP16 (pesos `safetensors`, 870,0 MB); ONNX CPU con pesos comprimidos (417,3 MB); ONNX GPU (`model_gpu.onnx`, que referencia `model.safetensors`); grafo MLX para Apple Silicon |
| Idiomas soportados | pl (polaco) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX, MLX |
| Tarea | text-classification (3 etiquetas: AI, Mixed, Original) |
| Modelo base | sdadas/polish-roberta-large-v2 |
| Tamano del repositorio | 1,3 GB |
| Backends soportados | PyTorch (CPU, MPS, CUDA, ROCm, XPU), ONNX Runtime (CPU, CUDA, DirectML), MLX (Metal) |
| Librerias | transformers, onnx, safetensors, tokenizers, mlx |

## Arquitectura y entrenamiento

El modelo es un ajuste de `sdadas/polish-roberta-large-v2`, un encoder RoBERTa en polaco de 24 capas y ~435 M de parámetros, adaptado a clasificación de secuencias con tres clases. La cabecera de clasificación produce, según la model card, tres etiquetas mutuamente excluyentes: `AI` cuando el texto se parece a muestras generadas presentes en el conjunto de entrenamiento, `Original` cuando se parece a muestras etiquetadas como humanas y `Mixed` cuando detecta características de una mezcla de dos fuentes o indicios contradictorios en distintas partes del documento.

Los conjuntos de datos declarados en la model card son `strebeyko/smigiel`, `rafalposwiata/plsc`, `PiotrSty/sejm-speeches-corpus`, `SlayerLab/polish-dynaword`, `JohnTdi/bielik-distill-polish-10k`, `shefowl/polish-sft-bielik` y `shefowl/polish-sft-synthetic`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF, DPO u otras técnicas de alineación, algo por otra parte inusual en un modelo discriminativo de clasificación. Tampoco se documenta el número de épocas, la tasa de aprendizaje ni el esquema de validación.

La innovación operativa más destacable no está en el bloque transformer, sino en el envoltorio: un lector offline (`tekstometr.py`) que evalúa documentos completos, incluso cuando el texto supera la longitud de entrada del modelo, mediante troceado y agregación. El script incluye un `--self-test` que comprueba la suma de pesos y ejecuta un perfil breve de operaciones sobre una entrada sintética; en el caso de ONNX en GPU, el cómputo en la tarjeta debe confirmarse mediante el campo `gpu_nodes`, porque parte de las operaciones auxiliares puede ejecutarse en CPU.

## Capacidades

- Clasificación de texto en polaco en tres categorías: `AI`, `Mixed` y `Original`.
- Evaluación de documentos largos mediante la herramienta incluida, que trocea el texto y agrega resultados a nivel de documento.
- Ejecución completamente local y offline una vez descargados los artefactos: el script no envía documentos a servicios externos.
- Soporte multi-backend: PyTorch (CPU, MPS, CUDA, ROCm, XPU), ONNX Runtime (CPU, CUDA, DirectML) y MLX sobre Metal en Apple Silicon.
- Autodiagnóstico de entorno (`--info` y `--self-test`) para verificar el dispositivo seleccionado y, en ONNX GPU, el número de operaciones registradas en GPU.
- Distribución en formatos cuantizados/comprimidos: variante ONNX CPU de 417,3 MB frente a 870,0 MB en FP16.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades de agente: es un modelo exclusivamente discriminativo.

## Casos de uso

- Triaje editorial interno: antes de publicar contenidos enviados por colaboradores, se pasa el documento por la herramienta y se revisan manualmente los casos marcados como `AI` o `Mixed`, usando siempre la señal como indicio y no como veredicto.
- Auditoría de corpus para investigación: al construir datasets en polaco, se filtra o etiqueta el texto generado por IA para mantener una proporción controlada de muestras sintéticas y humanas, útil en estudios sobre contaminación de corpus.
- Detección de contenido generado masivamente en foros o formularios: integrado en un pipeline de moderación, permite marcar mensajes sospechosos para revisión humana sin enviar datos de usuarios a terceros.
- Análisis de discursos parlamentarios y documentos públicos: los corpus de referencia incluyen `PiotrSty/sejm-speeches-corpus`, por lo que el modelo puede aplicarse a estudios sobre incorporación de texto asistido por IA en discursos institucionales.
- Herramienta de escritorio para correctores y traductores: ejecutable en Mac con MLX o en equipos con CUDA/ROCm/XPU/DirectML, permite comprobar localmente encargos recibidos sin subir material confidencial a la nube.
- Verificación en entornos con requisitos de privacidad: al proceso no salir de la máquina, encaja en organizaciones que no pueden contratar APIs externas por normativa, siempre que el resultado se interprete como heurístico.
- Control de calidad en generación de contenido asistida: clasificar salidas propias como `AI` o `Mixed` para separar lotes íntegramente sintéticos de otros con edición humana y priorizar la revisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye métricas de exactitud, F1, AUC ni tasas de falsos positivos y falsos negativos. Tampoco figura una evaluación frente a detectores alternativos en polaco. El único dato de rendimiento disponible es de tipo operativo: se comprobó la ejecución en un Mac Studio con Apple M1 Max (MLX, PyTorch MPS, PyTorch CPU y ONNX Runtime CPU), y para NVIDIA CUDA, AMD ROCm, Intel XPU y Windows DirectML solo se validó la lógica de selección de dispositivo, sin mediciones en tarjetas físicas de esos fabricantes. No hay cifras de latencia o throughput publicadas.

## Requisitos de hardware

- Memoria para inferencia: los pesos FP16 ocupan 870,0 MB y la variante ONNX CPU comprimida 417,3 MB; con activaciones y overhead de runtime, cabe en sistemas con 2-4 GB de memoria disponible.
- CPU: la variante ONNX CPU está diseñada para ejecución sin GPU; el autor reporta pruebas en Apple M1 Max como referencia.
- Apple Silicon: MLX sobre Metal en macOS arm64, con `--device metal`; también PyTorch MPS con `--backend torch --device mps`.
- GPU NVIDIA: PyTorch con `--device cuda:0` o ONNX Runtime GPU con `--backend onnx --device cuda:0`; no hay mediciones en tarjetas físicas NVIDIA en la información disponible.
- GPU AMD e Intel: soporte declarado vía ROCm (`rocm:0`) y XPU (`xpu:0`) en PyTorch, validado únicamente en lógica de selección de dispositivo.
- Windows y DirectML: variante experimental con `onnxruntime-directml` y `--device dml:0`, para tarjetas compatibles con DirectX 12.
- GPU de consumo: por tamaño (menos de 1 GB de pesos), cabe en cualquier GPU con 2 GB o más de VRAM, incluidas GTX/RTX de gama media y baja, aunque no se han publicado latencias.
- Despliegue: no se documenta integración con vLLM, llama.cpp, Ollama ni TGI; el repositorio incluye su propio script (`tekstometr.py`) y los artefactos ONNX y MLX. Figure también la etiqueta text-embeddings-inference y endpoints_compatible en Hub, sin detalles adicionales.
- Comprobación obligatoria en destino: ejecutar `--self-test` en la máquina final; los datos del autor solo cubren Apple Silicon de forma empírica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Tekstometr Full PL | 434 964 483 | no disponible | pl | apache-2.0 | safetensors, ONNX, MLX | Clasificación de 3 clases para detección de IA en documentos completos; herramienta offline incluida |
| Tekstometr Lite PL | no disponible | no disponible | pl | no disponible | no disponible | Variante ligera del mismo autor, mencionada en la model card; requiere directorio y tokenizador distintos |
| sdadas/polish-roberta-large-v2 | no disponible | no disponible | pl | no disponible | no disponible | Modelo base sobre el que se ajusta Tekstometr Full PL |

No se han proporcionado datos de benchmarks comparativos entre estos modelos ni con otros detectores de texto en polaco. Cualquier comparación de rendimiento quedaría fuera de la información disponible.

## Limitaciones y advertencias

- El modelo detecta patrones estadísticos; no puede establecer quién escribió un texto y su resultado no constituye prueba de autoría.
- La etiqueta `Original` no confirma autoría humana ni ausencia de plagio.
- El autor advierte de que las predicciones pueden ser erróneas, especialmente en textos cortos, traducciones, citas, descripciones técnicas y contenidos que han pasado por edición.
- No estima el porcentaje de palabras escritas por IA; solo asigna una de tres etiquetas.
- No debe emplearse de forma autónoma para resolver asuntos académicos, de selección de personal ni disciplinarios.
- El modelo está entrenado y evaluado solo en polaco; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- No se publican métricas de exactitud, sesgos ni evaluaciones de robustez, por lo que los umbrales de uso en producción no tienen respaldo experimental.
- La longitud de contexto efectiva no está documentada; los documentos largos dependen del troceado del script y de la agregación de predicciones, que puede introducir errores.
- Cobertura de hardware real desigual: las pruebas empíricas son sobre Apple M1 Max; CUDA, ROCm, XPU y DirectML solo cuentan con validación de la lógica de selección de dispositivo. DirectML se marca como experimental.
- Los ficheros Lite y Full son incompatibles entre sí (distintos pesos y tokenizadores) y deben guardarse en directorios separados.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones epistemológicas obradas en la model card desaconsejan tratarlo como sistema decisionario de alto impacto.

## Enlaces

- Hugging Face: https://huggingface.co/rokartur/tekstometr-full-pl
- Tekstometr Lite PL: https://huggingface.co/rokartur/tekstometr-lite-pl
- Modelo base: https://huggingface.co/sdadas/polish-roberta-large-v2
- MLX: https://github.com/ml-explore/mlx
- PyTorch MPS: https://docs.pytorch.org/docs/stable/notes/mps.html
- PyTorch ROCm: https://docs.pytorch.org/docs/stable/notes/hip.html
- PyTorch XPU: https://docs.pytorch.org/docs/stable/notes/get_start_xpu.html
- PyTorch instalacion local: https://pytorch.org/get-started/locally/
- ONNX Runtime DirectML: https://onnxruntime.ai/docs/execution-providers/DirectML-ExecutionProvider.html
- ONNX Runtime CUDA: https://onnxruntime.ai/docs/execution-providers/CUDA-ExecutionProvider.html
