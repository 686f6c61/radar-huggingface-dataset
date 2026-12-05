# pvlabs/Hlupak-14M-Instruct

## Resumen

Hlupak-14M-Instruct es un modelo de lenguaje causal de tipo instructivo, extremadamente pequeno, desarrollado por PingVortex Labs (pvlabs) y entrenado desde cero sobre la arquitectura Qwen3. Con 15,7 millones de parametros reales (segun los pesos safetensors) y una ventana de contexto de 1024 tokens, esta disenado para responder preguntas cortas y sencillas en ingles: hechos basicos, sumas pequenas, explicaciones breves y poemas cortos. Su interes no reside en la capacidad bruta, sino en servir como base de investigacion y como ejemplo de modelo que cabe en un navegador web gracias a sus exportaciones ONNX.

El modelo emplea una arquitectura transformer densa de 8 capas, con un tamano oculto de 384, 6 cabezas de atencion y 2 cabezas KV (GQA), MLP SwiGLU de 1024 y un vocabulario propio de 8192 tokens BPE. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso experimental y su integracion en entornos docentes o de prototipado sin restricciones comerciales.

Es relevante ahora como referencia de "modelo juguete" reproducible y de bajo coste, util para validar pipelines de entrenamiento, cuantizacion y despliegue en el navegador. El propio autor advierte de que existe una version posterior y mejor, Hlupak-2 (13M y 10M), que incorpora busqueda en Wikipedia, calculadora, contexto de 8k y un modo de razonamiento previo a la respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 8 capas, hidden 384, 6 cabezas de atencion, 2 cabezas KV, head dim 64, MLP SwiGLU 1024 |
| Parametros totales | 15.736.192 (15,7M con embeddings atados; 12,6M sin ellos) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | ONNX fp32 (63 MB) y ONNX int8 dinamico (26 MB); pesos PyTorch en fp16 recomendado |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en su variante mas pequena: un transformer causal denso de 8 capas con atencion de grupos de consultas (GQA) de 6 cabezas de atencion y 2 cabezas KV, dimension de cabeza 64 y MLP SwiGLU con dimension intermedia 1024. El vocabulario es un BPE personalizado de 8192 tokens, mucho mas reducido que el de los modelos Qwen3 estandar, lo que reduce el coste de la capa de embeddings y del softmax de salida. Los embeddings de entrada y salida estan atados, de ahi la diferencia entre 15,7M y 12,6M de parametros.

El autor indica que el modelo fue entrenado desde cero y ajustado para instrucciones, pero la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El formato de chat es propio, con etiquetas `<|user|>`, `<|assistant|>` y `<|end|>`, y el modelo detiene la generacion al emitir `<|end|>` o `<|end_of_text|>`.

## Capacidades

- Generacion de texto breve en ingles: respuestas a preguntas factuales simples, pequenas sumas, explicaciones cortas y poemas de poca extension.
- Conversacion multi-turno basica mediante el formato de etiquetas de rol (`<|user|>`, `<|assistant|>`, `<|end|>`).
- Plantilla de chat integrada accesible via `tokenizer.apply_chat_template`.
- Exportacion ONNX con cache KV explicito, apta para inferencia en navegador o en entornos sin PyTorch.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento (thinking mode).
- No tiene capacidades de vision ni audio.
- No cubre generacion de codigo ni matematicas mas alla de sumas pequenas.

## Casos de uso

- Docencia y divulgacion: sirve para mostrar de forma tangible como funciona un LLM completo (tokenizacion, atencion, generacion autoregresiva) con un coste computacional minimo y sin dependencias de GPU.
- Inferencia en navegador: gracias a las exportaciones ONNX (fp32 de 63 MB e int8 de 26 MB) con cache KV explicito, puede ejecutarse en el cliente dentro de una pagina web para demos interactivas sin backend.
- Baseline de investigacion: util como punto de comparacion en experimentos de entrenamiento desde cero, ajuste por instrucciones o cuantizacion, al ser reproducible y de codigo abierto.
- Pruebas de pipelines de despliegue: permite validar integraciones con transformers, text-generation-inference y endpoints compatibles antes de escalar a modelos mayores.
- Prototipado de interfaces conversacionales: sirve para disenar y probar formatos de prompt, plantillas de chat y flujos multi-turno en entornos controlados.
- Test de cuantizacion: el par ONNX fp32/int8 permite medir la degradacion de calidad al cuantizar, ya que el autor documenta que las respuestas largas del int8 difieren notablemente del original.
- Juguete conversacional: responde a preguntas triviales y genera poemas cortos en contextos de ocio o demostracion, siempre con la advertencia de que no es fiable como fuente de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona una puntuacion cualitativa interna de aproximadamente 10,5/20 en "test chats" del autor, frente a los aproximadamente 16/20 de los modelos Hlupak-2. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni de ningun otro benchmark estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (unos 31 MB de pesos) y aun menor en int8 ONNX (26 MB de fichero). Cabe holgadamente en cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una GTX 1650, RTX 3050 o incluso una iGPU son suficientes.
- Cabe en GPU consumer: si, en practicamente todas, incluidas las de gama baja y las integradas.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (incluido en navegador via WebAssembly/WebGPU), text-generation-inference y endpoints compatibles. No se documenta soporte especifico para vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamano del modelo, la generacion en GPU es practicamente instantanea y en CPU es viable para respuestas cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Herramientas | Licencia | Notas |
|---|---|---|---|---|---|---|
| Hlupak-14M-Instruct | 15,7M | 1024 | Ingles | No | Apache 2.0 | Modelo juguete, sin modo de razonamiento |
| Hlupak-2-13M-Instruct | ~13M | 8192 | Ingles | Si (Wikipedia, calculadora) | No disponible en la informacion | Version posterior, ~16/20 en test chats del autor |
| Hlupak-2-10M-Instruct | ~10M | 8192 | Ingles | Si (Wikipedia, calculadora) | No disponible en la informacion | Version posterior mas pequena, ~16/20 en test chats del autor |

No se dispone de datos de benchmarks estandar ni de comparaciones con modelos de terceros de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Conocimiento muy limitado: inventa hechos, nombres y fechas con frecuencia y los presenta con seguridad, por lo que no debe usarse como fuente de informacion.
- Solo respuestas cortas: las respuestas largas tienden a repetirse o a desviarse del tema.
- Solo ingles: no soporta otros idiomas.
- No apto para codigo, matematicas mas alla de sumas pequenas ni aplicaciones criticas para la seguridad.
- Riesgo elevado de alucinacion inherente a su escala y a su entrenamiento limitado.
- Las penalizaciones por repeticion deben evitarse, ya que tambien penalizan digitos repetidos y rompen la aritmetica.
- La exportacion ONNX int8 produce respuestas largas notablemente distintas del modelo original; usar fp32 si se requiere fidelidad.
- Licencia Apache 2.0: permite uso comercial, pero el propio autor desaconseja su uso en produccion por su falta de fiabilidad.
- Existe una version posterior (Hlupak-2) que el autor recomienda en su lugar salvo que se necesite un modelo sin herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pvlabs/Hlupak-14M-Instruct
- Version posterior Hlupak-2-13M-Instruct: https://huggingface.co/pvlabs/Hlupak-2-13M-Instruct
- Version posterior Hlupak-2-10M-Instruct: https://huggingface.co/pvlabs/Hlupak-2-10M-Instruct
- Repositorio de PingVortex Labs: https://github.com/PingVortexLabs
- Sitio web de PingVortex: https://pingvortex.com
