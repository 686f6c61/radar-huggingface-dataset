# Sawfwair/Qwen4-35B-A3B-MLX-HC8-Attention-Down

## Resumen

Qwen4-35B-A3B-MLX-HC8-Attention-Down es una cuantizacion de precision mixta en formato MLX del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen. La publica el usuario Sawfwair y su rasgo distintivo es que restaura cuatro proyecciones "down" de atencion Hyper-Connection en las capas 0 a 3 a cuantizacion afina de 4 bits con grupo de tamano 64, usando los tensores originales de MLX para esas proyecciones y conservando el resto de tensores del checkpoint HC8. El resultado es un checkpoint ligeramente mas pequeno (4.259.840 bytes menos de payload) que su predecesor HC8.

El modelo base es un MoE multimodal de 35B de parametros nominales (55.964.571.376 parametros reales en safetensors) con capacidad de entrada de texto e imagen, disenado para conversacion y tareas image-text-to-text. Esta version esta pensada exclusivamente para el ecosistema MLX de Apple Silicon, lo que la hace relevante para desarrolladores que quieren ejecutar inferencia local en Macs con memoria unificada en lugar de depender de GPUs NVIDIA.

La relevancia de esta ficha es doble: por un lado documenta una receta de cuantizacion muy especifica (ajuste fino de modulos de atencion en las primeras capas), y por otro lado el autor publica una evaluacion pareada propia ("Mere") que sugiere una mejora modesta pero medible frente al checkpoint MLX 4-bit estandar. Es un ejemplo de optimizacion de inferencia local orientada a calidad, no solo a tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen4_moe), transformer con atencion Hyper-Connection; formato MLX |
| Parametros totales | 55.964.571.376 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible en la model card; la evaluacion del autor usa ventana de 32K tokens |
| Tipos de cuantizacion | 4 bits afino, grupo de 64, precision mixta (HC8 con cuatro proyecciones down restauradas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 4-bit; repo de 32,7 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura MoE multimodal de la familia Qwen4, con pipeline image-text-to-text y capacidad de conversacion. El checkpoint aqui descrito no es un reentrenamiento, sino una cuantizacion: parte del checkpoint HC8 (a su vez derivado del MLX 4-bit stock de mlx-community) y sustituye los tensores de cuatro proyecciones down de atencion Hyper-Connection en las capas 0 a 3 por los tensores originales de MLX en 4 bits afino con grupo 64. El resto de tensores se mantiene identico al HC8.

No hay informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO) en la informacion proporcionada. La innovacion tecnica documentada es la receta de cuantizacion: el autor incluye un `quantization_recipe.json` con los cuatro modulos restaurados y las revisiones de origen, y un `SHA256SUMS` que cubre el payload del checkpoint. La motivacion parece ser recuperar calidad en las primeras capas de atencion, donde la cuantizacion agresiva suele penalizar mas, a cambio de un ahorro marginal de tamano.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Entrada de imagen y texto (image-text-to-text): descripcion, OCR y respuesta sobre documentos.
- Razonamiento y respuesta a preguntas sobre contenido visual, segun la evaluacion OCR del autor.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales (thinking mode, audio): no disponible en la informacion.

## Casos de uso

- OCR de documentos en local: el autor evalua el checkpoint en paneles OCR de documentos con 120 casos enmascarados, donde obtiene 116/120 frente a 113/120 del stock; es adecuado para digitalizar facturas y formularios en un Mac sin enviar datos a la nube.
- Procesamiento de documentos fiscales y contables: la evaluacion incluye la lectura de importes impresos ("printed tax amount"), lo que lo hace util para extraccion de campos en pipelines de contabilidad, con la advertencia de que el ajuste fallo un importe que el stock leyo correctamente.
- Asistente conversacional multimodal en escritorio: al ser un checkpoint MLX con licencia Apache 2.0, puede integrarse en aplicaciones macOS que reciben capturas de pantalla y texto y responden en conversacion.
- Prototipado de agentes visuales en Apple Silicon: la ventana de 32K usada en la evaluacion permite mantener contexto largo de documentos e historial en un solo prompt.
- Investigacion sobre cuantizacion: el `quantization_recipe.json` y los checksums permiten reproducir y auditar la receta de precision mixta, util para estudiar el impacto de restaurar capas concretas.
- Evaluacion comparativa de checkpoints: el benchmark pareado "Mere" con semillas fijas y revision enmascarada sirve como plantilla para comparar variantes de cuantizacion en tareas de OCR y QA visual.
- Inferencia offline en portatiles: el payload de 32,7 GB cabe en configuraciones de memoria unificada alta de Apple Silicon, lo que permite desplegar el modelo sin GPU dedicada.

## Benchmarks y rendimiento

Evaluacion pareada "Mere" del autor: 110 casos congelados por semilla, limite de generacion de 4.096 tokens, ventana de contexto de 32K, MLX 0.32.5 sobre Apple M5 Max, revision de respuestas enmascarada.

| Checkpoint | Semilla 717 revisada | Semilla 1207 revisada | Ambas revisadas | Ambas estrictas |
|---|---:|---:|---:|---:|
| Stock MLX 4-bit | 89/110 | 90/110 | 179/220 | 136/220 |
| HC8 Attention Down | 92/110 | 95/110 | 187/220 | 148/220 |

El autor reporta una ganancia de ocho respuestas revisadas en ambas semillas, con intervalo bootstrap del 95% (agrupado por caso) de 0 a 16 preguntas sobre 220 ensayos. El HC8 original obtuvo 86/110 en la semilla 717. En la revision OCR de dos paneles, el checkpoint ajustado logro 116/120 frente a 113/120 del stock, recuperando cuatro respuestas pero fallando un importe impreso que el stock leyo bien. En una repeticion nativa de tres semillas sobre el prompt MERE42, el ajuste obtuvo 2/3 y el stock 3/3.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 32,7 GB en 4 bits; se recomienda al menos 36-40 GB de memoria unificada para inferencia comoda con contexto de 32K.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; el autor ejecuta en un Apple M5 Max. No esta pensado para GPUs NVIDIA (formato MLX).
- Cabe en consumer GPU: no en GPUs de consumo NVIDIA por formato; en Mac, modelos con 48 GB o mas (M-series Max/Ultra) son el objetivo realista.
- Opciones de despliegue: MLX y mlx-vlm; no compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion.
- Latencia y throughput: no disponibles; la evaluacion uso un limite de 4.096 tokens de generacion y contexto de 32K, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-HC8-Attention-Down | 55,96B reales (nominal 35B-A3B) | no disponible (32K en evaluacion) | MLX 4-bit | apache-2.0 | Checkpoint ajustado del autor |
| Stock MLX 4-bit (mlx-community) | mismo base | no disponible | MLX 4-bit | apache-2.0 | 179/220 revisadas frente a 187/220 del ajustado |
| HC8 original (Sawfwair) | mismo base | no disponible | MLX 4-bit | apache-2.0 | 86/110 en semilla 717 |
| Qwen4-35B-A3B (original) | mismo base | no disponible | safetensors | apache-2.0 | Pesos de referencia sin cuantizar |

## Limitaciones y advertencias

- Es una cuantizacion de 4 bits: la perdida de precision frente al modelo original no esta cuantificada en la informacion disponible.
- La mejora frente al stock es modesta y el intervalo de confianza del 95% incluye el cero (0 a 16 preguntas sobre 220), por lo que no puede considerarse concluyente.
- En la repeticion nativa de tres semillas el ajuste rindio peor que el stock (2/3 frente a 3/3) y fallo un importe fiscal que el stock leyo bien: riesgo en extraccion de datos criticos.
- Solo funciona en el ecosistema MLX (Apple Silicon); no es portable a CUDA sin conversion.
- No hay informacion sobre sesgos, idiomas soportados ni alucinacion especifica de este checkpoint.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los checkpoints intermedios.
- El autor mantiene el checkpoint HC8 original en un archivo privado, lo que limita la reproducibilidad completa de la cadena de cuantizacion.
- Fecha de creacion y actualizacion en 2026; con 67 descargas y 0 likes, la validacion por la comunidad es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/Sawfwair/Qwen4-35B-A3B-MLX-HC8-Attention-Down
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente MLX 4-bit stock: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit/tree/8f55c0174eea7d6ee46ccaefdc1b59b219800209
- Cualificacion del runtime Mere: https://github.com/sawfwair/mere-run/pull/691
- Receta de cuantizacion: quantization_recipe.json (en el repositorio)
- Checksums: SHA256SUMS (en el repositorio)
