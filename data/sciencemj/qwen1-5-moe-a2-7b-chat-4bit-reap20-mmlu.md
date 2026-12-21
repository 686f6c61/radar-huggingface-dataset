# sciencemj/Qwen1.5-MoE-A2.7B-Chat-4bit-REAP20-MMLU

## Resumen

Qwen1.5-MoE-A2.7B-Chat-4bit-REAP20-MMLU es una variante podada del modelo Qwen1.5-MoE-A2.7B-Chat de Alibaba, publicada por el usuario sciencemj en formato MLX y cuantizada a 4 bits. El modelo original emplea una arquitectura MoE (mixture of experts) con 60 expertos enrutados por capa y un experto compartido, con 2.700 millones de parametros activos por token. Esta version elimina 12 de los 60 expertos enrutados por capa (288 de 1.440 en total) mediante la tecnica REAP, calibrada con 1.492 preguntas del split de validacion de MMLU, reduciendo el peso de 8,50 GB a 7,10 GB (-16,5 %).

El modelo resulta relevante para desarrolladores que despliegan en Apple Silicon (MLX) y necesitan reducir el consumo de memoria en un 16,5 % a costa de una perdida media de 4,0 puntos en MMLU. Es una referencia util para estudiar el compromiso entre tamano y precision en modelos MoE podados sin reentrenamiento: los pesos restantes no se reentrenaron y el experto compartido, la atencion y los embeddings permanecen intactos.

La ficha se centra en el checkpoint tal como se publica: cuantizado a 4 bits, en formato MLX y con la poda aplicada fisicamente (no enmascarada), lo que lo hace directamente ejecutable con `mlx-lm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen2_moe), 60 expertos enrutados por capa reducidos a 48, mas experto compartido |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | 2,7B (indicado en el nombre del modelo base Qwen1.5-MoE-A2.7B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (formato MLX) |
| Idiomas soportados | Ingles (etiqueta `en`; el resto no se ha evaluado) |
| Licencia | Tongyi Qianwen License Agreement (campo `license: other`, `license_name: tongyi-qianwen`) |
| Formato de pesos | safetensors (MLX), 7,1 GB en disco |
| Libreria de inferencia | mlx-lm |
| Poda aplicada | REAP, 20 % de expertos enrutados eliminados (12 de 60 por capa) |
| Calibracion de la poda | 1.492 preguntas del split `validation` de MMLU (excluyendo las presentes en `test`) |

## Arquitectura y entrenamiento

El modelo base Qwen1.5-MoE-A2.7B-Chat es un transformer con capas MoE: cada capa contiene 60 expertos enrutados mas un experto compartido, con 2,7B de parametros activos por token. Esta variante aplica poda estructurada con REAP: puntua cada experto sobre 1.492 preguntas de validacion de MMLU y elimina los 12 expertos con menor puntuacion en cada capa, junto con sus salidas de router. En total se eliminan 288 de 1.440 expertos enrutados. Los pesos restantes no se reentrenaron; el experto compartido, la atencion y los embeddings no se modifican.

La evaluacion de la poda se realizo enmascarando los expertos eliminados en el modelo completo; el checkpoint publicado los tiene fisicamente eliminados. Se excluyeron de la calibracion las preguntas de MMLU que tambien aparecen en el split de test. No se documenta el numero de tokens de entrenamiento del modelo original ni si hubo RLHF/DPO en su construccion, ya que la informacion proporcionada no lo detalla.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, tag `conversational`).
- Razonamiento y conocimiento general evaluado en MMLU (57 materias, zero-shot).
- Capacidad matematica parcial: el modelo original obtiene 38,9 % en las 5 materias matematicas de MMLU; esta version cae a 34,5 %.
- Soporte de chat mediante `apply_chat_template` de `mlx-lm`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Capacidades multilingues: no evaluadas; el modelo esta etiquetado solo como ingles.

## Casos de uso

- Despliegue local en Apple Silicon: el checkpoint en MLX 4 bits ocupa 7,1 GB y se carga con `mlx-lm`, por lo que cabe en Macs con 16 GB de memoria unificada para inferencia conversacional en ingles.
- Prototipado de investigacion sobre poda MoE: sirve como referencia reproducible de REAP al 20 % con calibracion MMLU, comparando directamente contra el modelo sin podar de 8,5 GB.
- Evaluacion de compromisos tamano-precision: util para medir cuanto se pierde al eliminar el 20 % de expertos (4,0 puntos en MMLU) frente a la reduccion de memoria (-16,5 %).
- Generacion de texto en ingles de proposito general en entornos con restricciones de memoria: respuestas conversacionales en aplicaciones de escritorio o notebooks locales.
- Banco de pruebas de cuantizacion y formatos: comparar el comportamiento de MLX 4 bits con y sin poda sobre las mismas preguntas de MMLU.
- Educacion y demostraciones: ejemplo practico de como la poda de expertos afecta de forma desigual a distintas materias (caida de 28,1 puntos en world religions frente a una media de 4,0).

## Benchmarks y rendimiento

Los resultados publicados comparan esta version podada con el modelo 4 bits sin podar, con diferencias emparejadas sobre las mismas preguntas e intervalos de confianza al 95 %.

| Benchmark | Preguntas | Sin podar | Este modelo | Diferencia (puntos) |
|---|---|---|---|---|
| MMLU, 57 materias | 14.042 | 55,0 % | 50,9 % | -4,0 (-4,7 a -3,3) |
| MMLU, 52 materias no matematicas | 12.978 | 56,3 % | 52,3 % | -4,0 (-4,7 a -3,3) |
| MMLU, 5 materias matematicas | 1.064 | 38,9 % | 34,5 % | -4,4 (-7,2 a -1,6) |

- MMLU se evalua en zero-shot, puntuando el primer token de respuesta.
- No se midio la precision en GSM8K para este modelo. Sobre 250 preguntas de GSM8K, la divergencia KL respecto al modelo sin podar es de 0,324 por token de respuesta, frente a 0,135 en la version con poda del 10 %.
- Caida maxima documentada por materia: world religions pierde 28,1 puntos.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 7,1 GB en disco en formato MLX 4 bits; la memoria de inferencia sera del orden de esa cifra mas overhead de activaciones y cache KV (no cuantificado en la informacion disponible).
- GPU recomendadas: Apple Silicon con memoria unificada (MLX); no se documentan requisitos para GPU NVIDIA.
- Cabe en consumer GPU: si, en configuraciones Apple Silicon con al menos 16 GB de memoria unificada; no se aportan datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: `mlx-lm` (libreria indicada en la model card). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Expertos enrutados por capa | Tamano en disco | MMLU (57 materias) | Licencia | Formato |
|---|---|---|---|---|---|
| sciencemj/Qwen1.5-MoE-A2.7B-Chat-4bit-REAP20-MMLU | 48 | 7,10 GB | 50,9 % | Tongyi Qianwen | MLX 4 bits |
| mlx-community/Qwen1.5-MoE-A2.7B-Chat-4bit | 60 | 8,50 GB | 55,0 % | Tongyi Qianwen | MLX 4 bits |
| Qwen/Qwen1.5-MoE-A2.7B-Chat | 60 | No disponible | No disponible | Tongyi Qianwen | safetensors |

La comparativa se limita a las variantes del mismo modelo base documentadas en la informacion proporcionada; no se aportan datos de modelos de otros fabricantes.

## Limitaciones y advertencias

- Precision inferior al modelo sin podar: -4,0 puntos en MMLU, con materias muy afectadas (world religions pierde 28,1 puntos).
- Las preguntas de calibracion tienen el mismo formato que el test de MMLU, por lo que los resultados de MMLU pueden no trasladarse por completo a otras tareas generales.
- Solo se evaluaron MMLU y GSM8K; no se probaron seguridad, textos largos ni idiomas distintos del ingles.
- La divergencia KL en GSM8K (0,324 por token) indica deriva respecto al modelo original en tareas matematicas, aunque no se midio la precision final.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia Tongyi Qianwen impone condiciones de uso comercial; hay que revisar `LICENSE` y `Notice` antes de desplegar en produccion.
- El formato MLX limita el despliegue a entornos Apple Silicon; no hay pesos GGUF ni safetensors estandar para otras plataformas.
- El recuento de parametros del repo no esta verificado y no debe usarse para estimar memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sciencemj/Qwen1.5-MoE-A2.7B-Chat-4bit-REAP20-MMLU
- Modelo base (MLX 4 bits): https://huggingface.co/mlx-community/Qwen1.5-MoE-A2.7B-Chat-4bit
- Modelo original: https://huggingface.co/Qwen/Qwen1.5-MoE-A2.7B-Chat
