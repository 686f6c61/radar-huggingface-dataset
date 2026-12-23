# Xylolabs/medgemma-2-E4B-it-NVFP4

## Resumen

MedGemma-2-E4B-it-NVFP4 es una version cuantizada en NVFP4 (FP4 E2M1 con escalas de grupo 16) del modelo multimodal google/medgemma-2-E4B-it, orientado a tareas de imagen-texto a texto en el ambito sanitario. La cuantizacion la ha realizado Xylolabs mediante OBS/GPTQ sobre las 42 capas del decodificador de texto y la proyeccion `per_layer_model_projection`, manteniendo el resto de componentes en BF16.

El objetivo es reducir el peso de los pesos de 15,99 GB (BF16) a 10,20 GB, facilitando el despliegue en hardware con VRAM limitada, como una NVIDIA DGX Spark, sin perder apenas precision: la divergencia KL media frente a BF16 es de 0,11188 y la concordancia top-1 del 87,46% en las ventanas evaluadas. Es relevante ahora porque permite ejecutar un modelo medico multimodal con contexto de hasta 32.768 tokens en GPUs de gama profesional con formato NVFP4 nativo.

Al ser una cuantizacion de un modelo base de Google bajo la licencia Health AI Developer Foundations, hereda las restricciones de uso de dicha licencia, incluida la politica de usos prohibidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Gemma 4; decodificador de texto de 42 capas |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group-16) via ModelOpt; resto de componentes en BF16; existen variantes GGUF y MLX (8, 6, 4 y 3 bits) |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations Terms of Use (licencia "other") |
| Formato de pesos | safetensors (repo de 10,2 GB) |

## Arquitectura y entrenamiento

El modelo base es google/medgemma-2-E4B-it, un modelo multimodal de la familia Gemma 4 que procesa entradas de imagen y texto y genera texto. La version NVFP4 conserva la arquitectura original y solo modifica la precision de los pesos: se cuantizan a NVFP4 las 42 capas del decodificador de texto y la `per_layer_model_projection`, mientras que el resto de modulos permanece en BF16. La cuantizacion se ha realizado con OBS/GPTQ (ModelOpt, group-16 FP4 E2M1).

La revision de 2026-12-23 reemplazo los pesos para que las capas que vLLM fusiona compartan una unica escala y se eliminaron las escalas de activacion, ya que redondear las activaciones degradaba demasiado la precision. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto multimodal: procesa imagenes y texto como entrada (pipeline image-text-to-text).
- Razonamiento y respuesta conversacional en el ambito sanitario, segun el proposito del modelo base MedGemma.
- Contexto largo de hasta 32.768 tokens, adecuado para historiales clinicos extensos o documentos con imagenes.
- No se dispone de informacion explicita sobre soporte de tool calling, function calling, agentes, modo thinking, audio u otras capacidades especiales en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Analisis de imagenes medicas en entornos de investigacion: el modelo puede recibir radiografias, imagenes dermatologicas o de patologia junto con una pregunta en texto y generar una descripcion o respuesta, aprovechando su naturaleza image-text-to-text.
- Asistencia a la documentacion clinica: resumir informes o historiales extensos con imagenes adjuntas gracias a la ventana de 32.768 tokens.
- Prototipado en hardware limitado: su tamano de 10,20 GB en NVFP4 permite desplegarlo en una unica NVIDIA DGX Spark o GPU con 16 GB o mas, facilitando pruebas de concepto en investigacion sanitaria.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de NVFP4 frente a BF16 en tareas medicas, con metricas de KL y perplejidad ya publicadas.
- Integracion en pipelines de investigacion con vLLM: el comando `vllm serve ... --quantization modelopt_fp4` permite servir el modelo con batching para experimentos de evaluacion a escala.
- Educacion y formacion: generar explicaciones sobre casos clinicos ilustrados con imagenes en entornos controlados y con supervision humana.
- Uso en entornos con requisitos de eficiencia energetica: la reduccion de 15,99 GB a 10,20 GB disminuye el consumo de memoria y facilita el despliegue en nodos edge o estaciones de trabajo.

## Benchmarks y rendimiento

Metricas de fidelidad frente a BF16 publicadas por el autor (ventanas de 512 tokens, con las escalas que aplica vLLM):

| Metrica | Xylolabs NVFP4 (W4A16) | BF16 |
|---|---:|---:|
| Tamano | 10,20 GB | 15,99 GB |
| WikiText-2 KL | 0,13856 | - |
| Chat KL | 0,07071 | - |
| Held-out KL | 0,12638 | - |
| Mean KL | 0,11188 | - |
| Top-1 agreement | 87,46% | - |
| Respuestas correctas | 5/7 | 7/7 |
| Perplejidad en respuestas de chat | 1,220 (+4,1% sobre BF16) | 1,172 |

Con activaciones tambien en 4 bits la perplejidad sube a 1,298. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,2 GB solo para los pesos en NVFP4; con cache KV y overhead de vLLM se recomienda al menos 16 GB.
- GPU recomendadas: NVIDIA DGX Spark (validado por el autor con vLLM 0.35.0rc1.dev1031); GPUs con soporte nativo de NVFP4 (arquitecturas Blackwell y posteriores).
- Cabe en GPU consumer: no disponible de forma explicita; en GPUs sin soporte NVFP4 habria que recurrir a las variantes GGUF o MLX.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4`; variantes GGUF para llama.cpp/Ollama y MLX para Apple Silicon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/medgemma-2-E4B-it-NVFP4 | no disponible | 32.768 | NVFP4 (10,2 GB) | Health AI Developer Foundations | Hugging Face |
| google/medgemma-2-E4B-it (BF16) | no disponible | 32.768 | BF16 (15,99 GB) | Health AI Developer Foundations | Hugging Face |
| Xylolabs/medgemma-2-E4B-it-GGUF | no disponible | no disponible | GGUF | Health AI Developer Foundations | Hugging Face |
| Xylolabs/medgemma-2-E4B-it-MLX | no disponible | no disponible | 8, 6, 4 y 3 bits | Health AI Developer Foundations | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos medicos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision: 5/7 respuestas correctas frente a 7/7 en BF16 en la prueba de chat, y +4,1% de perplejidad.
- Requiere hardware con soporte NVFP4 para el formato principal; en otras GPUs hay que usar las variantes GGUF o MLX.
- Licencia Health AI Developer Foundations: las restricciones de la seccion 3.2 y la politica de usos prohibidos aplican a cualquier uso o redistribucion; revisar antes de uso comercial.
- Modelo orientado al ambito sanitario: no debe usarse como sustituto de diagnostico o decision clinica profesional.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de sesgos.
- Idiomas soportados no disponibles.
- Proyecto comunitario independiente de Xylolabs, no afiliado a Tenstorrent ni a Google.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-NVFP4
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Revision upstream: https://huggingface.co/google/medgemma-2-E4B-it/tree/394ee9f08c07a240872abc64a7b63e0bb8cbc13b
- Variante GGUF: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-GGUF
- Variantes MLX: https://huggingface.co/models?search=Xylolabs/medgemma-2-E4B-it-MLX
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix
- Licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
