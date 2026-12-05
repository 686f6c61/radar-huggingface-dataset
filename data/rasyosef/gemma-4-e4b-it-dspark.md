# rasyosef/gemma-4-E4B-it-dspark

## Resumen

Gemma-4-E4B-it-DSpark es un modelo borrador (draft model) para decodificacion especulativa sobre el verificador google/gemma-4-E4B-it. Lo desarrolla el usuario rasyosef mediante la libreria speculators del proyecto vLLM, y su funcion no es generar texto de forma autonoma, sino proponer bloques de tokens que el verificador valida en una sola pasada forward. El resultado es una aceleracion sin perdida: la salida es identica a la del verificador ejecutado en solitario.

El modelo tiene 546.828.289 parametros (aproximadamente 0,55B) en bfloat16, con un decoder de estilo Qwen3 de 4 capas y un vocabulario borrador reducido a 32.000 tokens frente a los 262.144 del verificador. Propone 8 tokens por paso y alcanza una longitud media de aceptacion de 3,24 tokens por paso de verificacion, con picos de 6,05 en math_reasoning y 4,91 en HumanEval.

Es relevante porque demuestra que un borrador compacto y entrenado especificamente puede igualar en media al borrador MTP oficial de Gemma (2,57x frente a 2,60x de speedup) y superarlo claramente en cargas de razonamiento matematico y codigo, donde la prediccion del siguiente token es mas determinista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer de estilo Qwen3, 4 capas, attention GQA con sliding-window en las 3 primeras capas y atencion completa en la ultima |
| Parametros totales | 546.828.289 (aproximadamente 0,55B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; ventana deslizante de 2048 en las tres primeras capas y atencion completa en la cuarta; entrenado con secuencias de 4096 |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

El borrador es un decoder de 4 capas con hidden size 2560, MLP de 8192 y 32 cabezas de consulta sobre 8 cabezas KV (GQA, dimension de cabeza 128). Las tres primeras capas emplean atencion de ventana deslizante de 2048 tokens y la cuarta atencion completa. El bloque de propuesta es de 8 tokens y el vocabulario borrador se reduce a 32.000 entradas seleccionadas por frecuencia de tokens sobre los datos de entrenamiento. El modelo consume estados ocultos auxiliares del verificador extraidos de las capas 2, 10, 20, 30 y 40.

El entrenamiento se realizo durante 3 epocas con learning rate 5e-4, optimizador Muon y schedule coseno con 4% de warmup. La funcion de perdida combina cross-entropy con peso 0,1 y una divergencia total variation con peso 0,9. Los datos son 216.000 prompts filtrados de Open PerfectBlend, con cada respuesta regenerada por el propio verificador, en un split 96/4 de entrenamiento y validacion. Los prompts se preparan a 2560 tokens y la longitud de secuencia de entrenamiento es 4096, con hasta 512 anclas por muestra. Los estados ocultos del verificador se obtienen bajo demanda desde un servidor vLLM en ejecucion y se eliminan tras su uso.

## Capacidades

- No genera texto de forma autonoma: actua exclusivamente como borrador especulativo del verificador google/gemma-4-E4B-it.
- Propone 8 tokens por paso de verificacion, validados en una unica pasada forward del verificador.
- Decodificacion sin perdida: la distribucion de salida es identica a la del verificador solo.
- Mayor tasa de aceptacion en tareas deterministas y estructuradas (matematicas, codigo, preguntas), con menor rendimiento en tareas generativas abiertas (resumen, traduccion, recuperacion).
- Integracion con vLLM mediante endpoints compatibles con la API de OpenAI.
- Soporte de tool calling y agentes heredado del verificador, aunque con tasas de aceptacion mas bajas en esos subsets.
- Capacidades multilingues: no disponibles de forma especifica; dependen del verificador.

## Casos de uso

- Aceleracion de inferencia en produccion sobre Gemma-4-E4B-it: desplegar el borrador junto al verificador en vLLM para multiplicar el throughput por 2,57x de media sin alterar las respuestas generadas.
- Razonamiento matematico y resolucion de problemas: con una longitud de aceptacion de 6,05 y 456,4 tokens/s en math_reasoning, es el escenario donde el borrador aporta el mayor ahorro de latencia (4,66x sobre la linea base).
- Generacion de codigo en pipelines de CI/CD: en HumanEval alcanza 4,91 de aceptacion y 376,0 tokens/s (3,85x), adecuado para autocompletado y revision de codigo a gran escala.
- Servicio de chat y preguntas factuales de baja latencia: los subsets question y writing superan a MTP en un 10-14% de throughput, utiles en atencion al cliente automatizada con respuestas cortas y predecibles.
- Despliegue en una unica GPU A100 40GB: el modelo esta validado en ese hardware con vLLM 0.31.0 y utilizacion de memoria de 0,8, lo que simplifica la infraestructura.
- Evaluacion comparativa de estrategias de decodificacion especulativa: sirve como referencia para medir aceptacion y throughput frente al borrador MTP oficial de Gemma en los nueve subsets de speculator_benchmarks.

## Benchmarks y rendimiento

Longitud de aceptacion media por subset (media de tokens confirmados por paso de verificacion, incluyendo el token bonus; suelo 1,0 y techo 9,0 con bloque de 8):

| Subset | Longitud de aceptacion |
|---|---|
| math_reasoning | 6,048 |
| HumanEval | 4,905 |
| question | 2,904 |
| writing | 2,882 |
| translation | 2,757 |
| rag | 2,753 |
| tool_call | 2,697 |
| qa | 2,281 |
| summarization | 2,189 |
| Media ponderada | 3,244 (96.410 pasos de verificacion) |

Throughput en tokens/s (A100 40GB, concurrencia 1, vLLM 0.31.0):

| Subset | Baseline | MTP | DSpark | Speedup DSpark |
|---|---|---|---|---|
| math_reasoning | 98,0 | 394,5 | 456,4 | 4,66x |
| HumanEval | 97,7 | 362,2 | 376,0 | 3,85x |
| question | 97,9 | 231,1 | 254,0 | 2,59x |
| writing | 97,8 | 225,8 | 257,1 | 2,63x |
| translation | 98,2 | 280,3 | 212,6 | 2,16x |
| rag | 93,7 | 208,6 | 176,5 | 1,88x |
| tool_call | 94,0 | 219,0 | 180,2 | 1,92x |
| qa | 97,7 | 174,6 | 182,5 | 1,87x |
| summarization | 94,5 | 168,5 | 148,4 | 1,57x |
| Media de speedup | 1,00x | 2,60x | 2,57x | 2,57x |

## Requisitos de hardware

- VRAM estimada para inferencia: el borrador ocupa aproximadamente 1,1 GB en bfloat16 (0,55B parametros); el repo pesa 2,2 GB. Debe sumarse la memoria del verificador Gemma-4-E4B-it.
- GPU recomendadas: validado en una A100 40GB con vLLM 0.31.0 y gpu-memory-utilization 0,8.
- Cabe en GPU de consumo: no hay datos publicados; el borrador por si solo es pequeno, pero el verificador condiciona el requisito total.
- Opciones de despliegue: vLLM (carga el verificador automaticamente desde la configuracion, sin pasarlo por separado), con endpoint compatible con OpenAI en /v1. No se documentan opciones para llama.cpp, Ollama o TGI.
- Latencia y throughput: 456,4 tokens/s en math_reasoning y 148,4 tokens/s en summarization a concurrencia 1 en A100 40GB.

## Comparativa con modelos similares

| Modelo | Parametros | Tokens borrador | Longitud de aceptacion media | Speedup medio | Licencia |
|---|---|---|---|---|---|
| Gemma-4-E4B-it-DSpark (este) | 0,55B | 8 | 3,244 | 2,57x | apache-2.0 |
| google/gemma-4-E4B-it-assistant (MTP) | no disponible | 8 | no disponible | 2,60x | no disponible |

Frente al borrador MTP oficial de Gemma, DSpark es mas rapido en 5 de los 9 subsets (math_reasoning, HumanEval, question, writing y qa) y MTP lo es en 4 (translation, rag, tool_call y summarization). La media de speedup es practicamente identica (2,57x frente a 2,60x), pero el perfil de DSpark favorece cargas de razonamiento y codigo, con un 16% de ventaja sobre MTP en math_reasoning.

## Limitaciones y advertencias

- No es un modelo generativo autonomo: requiere el verificador google/gemma-4-E4B-it y no puede usarse de forma independiente.
- Rendimiento desigual por tarea: la aceptacion cae a 2,19 en summarization y 2,28 en qa, con speedups de solo 1,57x y 1,87x.
- Es mas lento que MTP en translation, rag, tool_call y summarization, por lo que la eleccion del borrador debe hacerse segun la carga de trabajo.
- Los datos de evaluacion se limitan a una A100 40GB, concurrencia 1 y vLLM 0.31.0; el comportamiento a mayor concurrencia o en otro hardware no esta documentado.
- No se especifican idiomas soportados ni sesgos conocidos; dependen del verificador.
- Riesgo de alucinacion: no aplica de forma directa al ser un borrador sin perdida, pero la calidad final del texto es la del verificador.
- Licencia apache-2.0 para el borrador; el uso comercial del verificador se rige por la licencia de Gemma, que debe verificarse por separado.
- El vocabulario borrador reducido a 32.000 tokens puede limitar la aceptacion en dominios con vocabulario especializado poco representado en los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rasyosef/gemma-4-E4B-it-dspark
- Modelo base (verificador): https://huggingface.co/google/gemma-4-E4B-it
- Borrador MTP oficial de Gemma: https://huggingface.co/google/gemma-4-E4B-it-assistant
- Codigo de entrenamiento: https://github.com/rasyosef/train-dspark-draft-models
- Libreria speculators: https://github.com/vllm-project/speculators
- Dataset de entrenamiento: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Benchmarks de referencia: https://huggingface.co/datasets/RedHatAI/speculator_benchmarks
