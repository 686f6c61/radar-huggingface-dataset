# Sawfwair/Qwen4-35B-A3B-MLX-HC8-Attention-Down

## Resumen

Qwen4-35B-A3B MLX HC8 Attention Down es una cuantizacion de precision mixta en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba y adaptado por el usuario Sawfwair. El checkpoint parte de la variante HC8 publicada por el mismo autor y restaura cuatro proyecciones down de atencion (Hyper-Connection) de las capas 0 a 3 a cuantizacion afina de 4 bits con grupo de 64, empleando para ello los tensores originales de MLX. El resto de tensores se conserva de HC8.

El modelo resuelve el problema de ejecutar un modelo MoE multimodal de gran tamano en hardware Apple Silicon mediante MLX, permitiendo inferencia local de texto e imagen en un Mac con memoria unificada. El pipeline declarado es image-text-to-text y la libreria es mlx-vlm, lo que lo orienta a tareas de comprension de documentos, OCR y dialogo multimodal.

Es relevante porque demuestra un flujo de ajuste fino de la receta de cuantizacion (no del modelo base) con evaluacion empirica pareada: el autor reporta una mejora de 8 respuestas revisadas sobre 220 casos frente al checkpoint stock de 4 bits. La licencia es Apache 2.0 y el repo ocupa 32,7 GB con 55.964.571.376 parametros almacenados en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (qwen4_moe, mlx-vlm) |
| Parametros totales | 55.964.571.376 (segun safetensors) |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | 32K usados en la evaluacion del autor; maximo nativo no disponible |
| Tipos de cuantizacion | 4 bits afino, group size 64 (precision mixta con modulos restaurados) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), repo de 32,7 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) y capacidad multimodal de entrada texto e imagen. Este checkpoint concreto no reentrena pesos: es una receta de cuantizacion. Parte de la variante HC8 del autor y sustituye cuatro proyecciones down de atencion Hyper-Connection en las capas 0 a 3 por los tensores stock de MLX en 4 bits afino con grupo de 64, manteniendo el resto de tensores de HC8. El payload resultante pesa 4.259.840 bytes menos que el HC8 publicado.

El autor documenta la receta en quantization_recipe.json (con las cuatro modulos restaurados y ambas revisiones de origen) y los checksums SHA256SUMS del payload. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) ni innovaciones de decodificacion. La evaluacion se realizo con MLX 0.32.5 sobre un Apple M5 Max, con limite de generacion de 4.096 tokens y ventana de 32K.

## Capacidades

- Generacion de texto conversacional y respuesta a instrucciones.
- Entrada de imagen y texto (image-text-to-text): comprension de documentos, OCR y lectura de importes impresos.
- Razonamiento multimodal en contextos de hasta 32K tokens (segun la configuracion de evaluacion).
- Capacidad MoE del modelo base (Qwen4-35B-A3B) para reparto de computo entre expertos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking, vision avanzada o audio: solo se confirma vision de entrada; el resto no disponible.

## Casos de uso

- Procesamiento de documentos OCR en local: el modelo lee paneles de documentos y extrae importes impresos; en la evaluacion del autor acerto 116/120 respuestas en dos paneles OCR, lo que lo hace adecuado para digitalizacion de facturas y formularios en un Mac.
- Atencion al cliente multimodal: puede gestionar conversaciones multi-turno con capturas de pantalla o imagenes adjuntas gracias a la ventana de 32K tokens usada en las pruebas.
- Asistente de escritorio en Apple Silicon: al estar en formato MLX con 4 bits, se ejecuta en memoria unificada de un Mac de gama alta sin GPU dedicada, ideal para herramientas internas de productividad.
- Extraccion de datos de recibos y tickets: la capacidad demostrada de leer importes impresos (con un fallo documentado en un importe fiscal) lo orienta a pipelines de contabilidad con revision humana.
- Prototipado de agentes multimodales: sirve como backend local para experimentar con flujos de razonamiento sobre imagenes antes de pasar a despliegues en servidor.
- Evaluacion comparativa de recetas de cuantizacion: el repo incluye receta y checksums, por lo que es util como referencia reproducible para ingenieros que ajustan precision mixta en MLX.
- Investigacion en eficiencia de inferencia: permite medir el impacto de restaurar modulos concretos a 4 bits sobre la calidad, con un protocolo de revision enmascarada documentado.

## Benchmarks y rendimiento

Evaluacion Mere Fused del autor: 110 casos congelados por semilla, limite de generacion de 4.096 tokens, ventana de 32K, MLX 0.32.5 en Apple M5 Max, revision con etiquetas enmascaradas.

| Checkpoint | Semilla 717 revisado | Semilla 1207 revisado | Ambas semillas revisado | Ambas semillas estricto |
|---|---:|---:|---:|---:|
| Stock MLX 4-bit | 89/110 | 90/110 | 179/220 | 136/220 |
| HC8 Attention Down | 92/110 | 95/110 | 187/220 | 148/220 |

El autor reporta una ganancia de 8 respuestas revisadas en 220 casos, con intervalo bootstrap del 95% agrupado por caso de 0 a 16 preguntas. El HC8 publicado obtuvo 86/110 en la semilla 717. En dos paneles OCR, el checkpoint ajustado logro 116/120 frente a 113/120 del stock. En una repeticion nativa de tres semillas sobre el prompt MERE42, el ajustado obtuvo 2/3 y el stock 3/3. No hay resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el repo pesa 32,7 GB en safetensors de 4 bits; se necesita memoria unificada suficiente para cargar el checkpoint mas el contexto (32K tokens en la evaluacion), por lo que se recomienda un Mac con 64 GB o mas.
- GPU recomendadas: Apple Silicon de gama alta; la evaluacion se hizo en un Apple M5 Max. No es compatible de forma nativa con CUDA sin conversion.
- Consumer GPU: no cabe en GPUs de consumo tipo RTX 4090 (24 GB) en este formato MLX; requeriria conversion a otro runtime y cuantizacion adicional.
- Despliegue: MLX y mlx-vlm son los runtimes previstos. vLLM, llama.cpp, Ollama y TGI no estan soportados para este formato segun la informacion disponible.
- Latencia y throughput: no disponibles; solo se documenta el limite de generacion de 4.096 tokens y la ventana de 32K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B MLX HC8 Attention Down | 55,96 B (safetensors) | 32K en evaluacion | MLX safetensors 4 bits | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B MLX HC8 (publicado) | mismo base | 32K en evaluacion | MLX safetensors 4 bits | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B 4bit (mlx-community) | mismo base | no disponible | MLX safetensors 4 bits | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B original (Qwen) | 35B activos segun nombre | no disponible | safetensors | Apache 2.0 | Hugging Face |

En la evaluacion del autor, HC8 Attention Down supera al stock 4-bit en 8 respuestas revisadas sobre 220 y al HC8 publicado en 6 sobre 110 en la semilla 717. No hay comparacion con modelos de otros fabricantes en la informacion disponible.

## Limitaciones y advertencias

- El modelo no se ha reentrenado: las mejoras provienen solo de la receta de cuantizacion y son modestas (intervalo bootstrap de 0 a 16 preguntas, sin significacion clara).
- Se documenta un fallo concreto: el checkpoint ajustado no leyo correctamente un importe fiscal impreso que el stock si acerto.
- En la repeticion nativa de tres semillas del prompt MERE42, el ajustado obtuvo 2/3 frente a 3/3 del stock, lo que sugiere variabilidad.
- Solo se confirma soporte de texto e imagen; no hay datos sobre tool calling, agentes ni multilingue.
- Formato exclusivo MLX: no es desplegable directamente en CUDA, vLLM, llama.cpp, Ollama ni TGI.
- Riesgo de alucinacion inherente a modelos generativos; no hay evaluacion de sesgos en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el checkpoint derivado.
- El repo tiene 0 descargas y 0 likes, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Sawfwair/Qwen4-35B-A3B-MLX-HC8-Attention-Down
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente stock MLX 4-bit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit/tree/8f55c0174eea7d6ee46ccaefdc1b59b219800209
- Fuente HC8 publicada: https://huggingface.co/Sawfwair/Qwen4-35B-A3B-MLX-HC8/tree/f4e8ad01885a86e8000ce441bb913f323671bec3
- Runtime Mere: https://github.com/sawfwair/mere-run/pull/691
