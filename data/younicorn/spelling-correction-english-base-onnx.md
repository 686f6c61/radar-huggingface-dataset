# Younicorn/spelling-correction-english-base-ONNX

## Resumen

`spelling-correction-english-base-ONNX` es una exportación a formato ONNX del modelo `oliverguhr/spelling-correction-english-base`, un modelo basado en la arquitectura BART orientado a la corrección ortográfica y gramatical de texto en inglés. Lo publica el usuario Younicorn y su aportación principal no es el modelo en sí, sino empaquetar en un único repositorio gráficos ONNX listos para producción en varias precisiones (fp16, fp8, int16, q8 y mxfp4), con pesos externos en ficheros `*.onnx_data` adyacentes.

El objetivo es facilitar el despliegue del corrector en cualquier runtime compatible con ONNX Runtime: Python, C++, C#, transformers.js o incluso navegador mediante WebGPU y WASM. Al incluir precisiones cuantizadas de 8 y 4 bits, permite ejecutar el modelo en CPU y en GPUs de consumo con huellas de memoria reducidas (desde 232 MB en q8 hasta 703 MB en int16).

Es relevante ahora porque demuestra un patrón práctico de distribución de modelos de corrección de texto en entornos sin GPU dedicada y en aplicaciones web, con métricas de fidelidad respecto al grafo original en float32 y datos de rendimiento medidos sobre hardware concreto (RTX 4070 Ti de 12 GB e Intel i7-8700K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART (transformer encoder-decoder, base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8 (int8 dinamico), mxfp4 (4-bit float, bloques de 32) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es `oliverguhr/spelling-correction-english-base`, un transformer encoder-decoder de la familia BART adaptado a la tarea de corrección ortográfica y gramatical en inglés. La model card del repositorio ONNX no documenta detalles del entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO), por lo que esos datos no están disponibles en la información proporcionada.

La aportación técnica de esta exportación es la generación de grafos ONNX en múltiples precisiones a partir de un grafo de referencia en float32 (no publicado). La model card reporta métricas de fidelidad (similitud coseno de las salidas respecto al float32) y calidad sobre el benchmark `jfleg-en` en términos de chrF. Se han eliminado las variantes que perdían calidad o no aportaban ganancias.

## Capacidades

- Corrección ortográfica y gramatical de texto en inglés (tarea principal).
- Generación de texto en modalidad encoder-decoder (pipeline `text-generation`).
- Ejecución en múltiples runtimes ONNX: Python, C++, C#, transformers.js.
- Ejecución en navegador mediante onnxruntime-web con WebGPU o WASM (requiere onnxruntime-web 1.30 o superior para WebGPU).
- Cuantización a 8 bits y 4 bits (mxfp4) para despliegue en CPU y GPUs compatibles con FP4.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Corrección de texto en editores y formularios web: el grafo q8 (232 MB) o fp16 (434 MB) puede cargarse en el navegador con onnxruntime-web vía WebGPU/WASM y corregir frases del usuario en tiempo real sin enviar datos a un servidor.
- Procesamiento por lotes en CPU de correos o documentación en inglés: la versión q8 procesa aproximadamente 3,3 frases por segundo en un i7-8700K, adecuada para pipelines de preprocesado de texto en servidores sin GPU.
- Servicio de API de corrección a baja latencia en GPU: el grafo fp8 rinde 92,8 frases por segundo en una RTX 4070 Ti (medido con TensorRT), apropiado para integrarse en un endpoint HTTP que valide y corrija texto de entrada.
- Integración en aplicaciones de escritorio o móviles basadas en ONNX Runtime (C++, C#): los ficheros ONNX con pesos externos se cargan directamente sin dependencias del ecosistema de Python.
- Limpieza y normalización de datasets en inglés antes del entrenamiento de otros modelos: corregir errores ortográficos en corpus de texto de forma automatizada con los grafos int16 o fp16, manteniendo fidelidad 1.000 respecto al float32.
- Validación de textos generados por otros sistemas: el modelo puede actuar como paso de postprocesado para corregir erratas en salidas de pipelines de generación de texto en inglés.

## Benchmarks y rendimiento

| Precision | Tamano | Calidad (jfleg-en, chrF) | Fidelidad a fp32 | Velocidad | Memoria | Hardware/runtime |
|---|---|---|---|---|---|---|
| fp16 | 434 MB | 89,04 % | 1,000 | 86,8 frases/s | 803 MB | RTX 4070 Ti (CUDA) |
| fp8 | 353 MB | no disponible | 0,998 | 92,8 frases/s | 653 MB | TensorRT (ganancia sobre fp16) |
| int16 | 703 MB | no disponible | 1,000 | no disponible | no disponible | NPU, CPU, WebNN, WASM |
| q8 | 232 MB | 89,00 % | 0,998 | 3,3 frases/s | 327 MB | CPU (i7-8700K) |
| mxfp4 | 232 MB | no disponible | 0,986 | no disponible | no disponible | TensorRT, CPU (calidad medida decodificando a fp16) |

Notas de la model card: la velocidad y memoria de fp8 son la ganancia sobre fp16 en TensorRT aplicada a la fila de fp16. La calidad de mxfp4 se midió con los mismos pesos decodificados a float16 porque ONNX Runtime 1.29 no tiene kernels para cómputo de float 4-bit en la máquina de pruebas. Las celdas vacías corresponden a precisiones no medidas en sus propias condiciones.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: en GPU, fp16 ocupa aproximadamente 803 MB de memoria de proceso; fp8 en TensorRT, 653 MB. En CPU, q8 consume 327 MB.
- GPU recomendadas: RTX 4070 Ti (12 GB) es la GPU usada en las mediciones de la model card; fp8 requiere TensorRT o CUDA. mxfp4 está pensado para GPUs con cómputo FP4 (no se especifican modelos).
- Cabe en GPU de consumo: sí, cualquier GPU moderna con al menos 1 GB de VRAM libre puede ejecutar fp16; las versiones q8 corren en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, C), onnxruntime-web con WebGPU o WASM (versión 1.30 o superior para WebGPU), TensorRT (para fp8 y mxfp4).
- Latencia y throughput medidos: 86,8 frases/s en fp16 en GPU; 92,8 frases/s en fp8 (TensorRT); 3,3 frases/s en q8 sobre Intel i7-8700K. No hay datos de latencia por petición individual.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamano/formato | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/spelling-correction-english-base-ONNX | BART base, ONNX (múltiples precisiones) | 232–703 MB por variante | Ingles | MIT | Hugging Face (ONNX) |
| oliverguhr/spelling-correction-english-base | BART base, modelo original | no disponible | Ingles | MIT | Hugging Face (PyTorch) |
| Modelos generalistas tipo T5/GPT para correccion | transformer | no disponible | multiidioma con entrenamiento especifico | variable | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones comparativas de otros modelos similares en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado ni validado para otros idiomas.
- La tarea es corrección ortográfica y gramatical, no generación abierta ni razonamiento; usar el modelo para otras tareas genera resultados no fiables.
- La model card advierte que las versiones fp8 y mxfp4 dependen de kernels específicos (TensorRT, cómputo FP4); en runtimes sin ellos pueden no ejecutarse o hacerlo con fallback.
- mxfp4 presenta fidelidad 0,986 respecto al float32 y no se ha medido su velocidad ni memoria; el uso en producción exige validar la calidad en el propio dominio.
- En navegador, usar la importación `onnxruntime-web/webgpu` con onnxruntime-web 1.30 o posterior; la importación antigua `onnxruntime-web` produce salidas incorrectas en algunos grafos fp16.
- Los tamaños de memoria reportados corresponden a carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- No hay información pública sobre sesgos del modelo base ni sobre su comportamiento fuera de la corrección de textos.
- La licencia MIT permite uso comercial sin restricciones, siempre que se mantenga el aviso de copyright.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/spelling-correction-english-base-ONNX
- Modelo base: https://huggingface.co/oliverguhr/spelling-correction-english-base
- Documentación de ONNX Runtime Web: no disponible en la información proporcionada
- Paper de BART: no disponible en la información proporcionada
