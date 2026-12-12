# superMohammad/Moh-llm-101m-rl

## Resumen

Moh-llm-101m-rl es un modelo de lenguaje de 100.684.032 parametros (aproximadamente 101M) desarrollado por Mohammad Almalke (superMohammad) como proyecto de clase. Se trata de la tercera fase de la familia Moh-llm-101m: parte del modelo base preentrenado con 2B tokens, pasa por un ajuste supervisado (SFT) orientado a chat y culmina en esta version entrenada con aprendizaje por refuerzo mediante GRPO (Group Relative Policy Optimization) usando los entornos de NeMo Gym y NeMo RL de NVIDIA.

La particularidad tecnica del modelo es que la recompensa del RL no proviene de etiquetas humanas, sino de un verificador programatico que evalua cuatro comprobaciones binarias sobre cada respuesta: idioma correcto, finalizacion autonoma (sin corte a 300 tokens), ausencia de bucles de repeticion y longitud minima de 10 tokens. Esto lo convierte en un ejemplo didactico y reproducible de RL con recompensas verificables aplicado a un modelo pequeno.

El modelo esta orientado a generacion de texto conversacional bilingue arabe-ingles, con licencia Apache 2.0 y arquitectura basada en Qwen3 (segun los tags del repositorio). Su relevancia actual radica en demostrar que es posible entrenar un modelo de chat funcional en una unica RTX 3090 en 0,63 horas de RL, aunque sus capacidades factuales y de razonamiento son muy limitadas por su tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (segun tags del repositorio) |
| Parametros totales | 100.684.032 (aproximadamente 101M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 y W8A16 (variantes AutoRound en la familia); ONNX fp32 y q8 |
| Idiomas soportados | arabe (ar) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); variantes ONNX disponibles en la familia |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa de aproximadamente 101M de parametros, etiquetada como qwen3 en el repositorio. La fase de RL se realizo sobre el checkpoint SFT (superMohammad/Moh-llm-101m-sft) mediante GRPO con NeMo RL, usando vLLM para la generacion y el servidor de NeMo Gym para calcular las recompensas. El entrenamiento consistio en 200 pasos de GRPO con 32 prompts por paso y 8 respuestas por prompt (50% en arabe, 50% en ingles), tasa de aprendizaje 2e-6 y coeficiente KL de 0,01, ejecutado en una sola RTX 3090 durante 0,63 horas.

La innovacion principal es el diseno de la funcion de recompensa como verificador programatico en lugar de anotacion humana. El verificador evalua cuatro criterios 0/1: que al menos el 70% de las letras esten en el idioma de la pregunta, que el modelo termine la respuesta por si mismo (sin alcanzar el corte de 300 tokens), que ninguna frase de 4 palabras se repita mas de 3 veces y que la respuesta tenga al menos 10 tokens. La recompensa final es la media de estas cuatro comprobaciones. Los datos de entrenamiento incluyen AdaMLLab/SmolKalam-Arabic-Conversational-SFT, HuggingFaceTB/smoltalk, open-r1/OpenR1-Math-220k y arbml/CIDAR. No se especifica el numero de tokens de contexto ni la composicion exacta del dataset de preentrenamiento mas alla de los 2B tokens indicados para el modelo base.

## Capacidades

- Generacion de texto conversacional corto en arabe e ingles.
- Respuestas de chat multi-turno mediante plantilla de chat (`apply_chat_template`).
- Finalizacion autonoma de respuestas (mejorada del 53,0% al 78,5% tras el RL).
- Reduccion de bucles de repeticion (del 46,5% al 66,0% sin loops tras el RL).
- Mantenimiento del idioma de la pregunta (97,5% de acierto en el conjunto de evaluacion).
- No dispone de tool calling ni function calling documentado.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de vision, audio ni modo thinking.
- Capacidades matematicas y factuales muy limitadas por el tamano del modelo.

## Casos de uso

- Demostracion educativa de RL con recompensas verificables: el modelo sirve como ejemplo reproducible de un pipeline GRPO completo con NeMo Gym y NeMo RL en una sola GPU consumer, util para cursos y talleres.
- Prototipado de chatbots bilingues arabe-ingles de bajo coste: permite validar flujos conversacionales y plantillas de chat antes de escalar a modelos mayores, gracias a su reducido footprint de aproximadamente 0,4 GB.
- Pruebas de integracion en pipelines de transformers: su compatibilidad con `AutoModelForCausalLM` y `text-generation-inference` facilita tests de humo en CI/CD para verificar plantillas de chat y decodificacion.
- Despliegue en navegador o entornos edge: la variante ONNX fp32/q8 de la familia permite ejecutar el modelo con Transformers.js en el navegador para demos interactivas sin backend.
- Generacion de texto corto en aplicaciones de bajo consumo: tareas como respuestas breves, saludos o completado de plantillas donde no se requiera precision factual.
- Investigacion sobre verificadores de recompensa: el codigo del verificador (idioma, stop, no loop, longitud) puede reutilizarse como base para disenar funciones de recompensa en otros modelos pequenos.
- Fine-tuning posterior como punto de partida: al ser un checkpoint SFT+RL pequeno y con licencia Apache 2.0, sirve como inicializacion para experimentos de ajuste en arabe con recursos limitados.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 200 prompts reservados, decodificacion greedy, evaluados con el mismo verificador (`gym eval run`):

| Metrica | SFT | RL |
|---|---|---|
| Recompensa media | 0,742 | 0,850 |
| Idioma correcto | 97,5% | 97,5% |
| Termina por si mismo | 53,0% | 78,5% |
| Sin bucles | 46,5% | 66,0% |
| Al menos 10 tokens | 100% | 98,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,4 GB de pesos mas overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada con cuantizacion W4A16: en torno a 0,1 GB de pesos, apta para entornos muy limitados.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el autor entreno la fase RL en una RTX 3090.
- Cabe en GPU consumer: si, incluidas GTX 1060, RTX 3050, RTX 4090 y similares.
- Opciones de despliegue: transformers, vLLM (usado en el entrenamiento), text-generation-inference (tag `text-generation-inference`), ONNX Runtime y Transformers.js para navegador.
- Latencia y throughput: no disponibles de forma explicita; por el tamano del modelo se espera latencia de milisegundos por token en GPU moderna, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Moh-llm-101m-rl | 101M | no disponible | ar, en | Apache 2.0 | RL con verificador programatico, entrenado en 1x RTX 3090 |
| Moh-llm-101m-sft | 101M | no disponible | ar, en | Apache 2.0 | Fase previa sin RL; mismo autor |
| SmolLM2-135M | 135M | no disponible en esta ficha | en (principalmente) | Apache 2.0 | Alternativa de tamano similar de HuggingFaceTB, sin foco en arabe |
| Qwen2.5-0.5B | 500M | no disponible en esta ficha | multilingue | Apache 2.0 | Alternativa mayor con mejor calidad general, mayor coste de inferencia |

La comparativa con modelos de la misma categoria es limitada porque no se dispone de benchmarks estandar del modelo evaluado; las alternativas se incluyen por tamano y licencia, no por rendimiento verificado.

## Limitaciones y advertencias

- Con 101M de parametros, el modelo tiene hechos y razonamiento debiles y tiende a inventar informacion; el propio autor advierte que no debe usarse para consejos ni datos factuales.
- No ha recibido ajuste de seguridad (safety tuning); puede generar contenido inapropiado.
- Entrenado como proyecto de clase en una sola RTX 3090, sin validacion extensa en produccion.
- El verificador de recompensa premia caracteristicas superficiales (idioma, longitud, ausencia de bucles), no la correccion factual, por lo que el RL no mejora la veracidad.
- Aunque la licencia del modelo es Apache 2.0, los datos de entrenamiento tienen licencias propias (AraMix con licencia personalizada, Wikipedia CC BY-SA, FineWeb ODC-By) que pueden imponer restricciones adicionales al uso comercial.
- Cobertura limitada a arabe e ingles; no se documenta soporte de otros idiomas.
- Longitud de contexto no documentada; el ejemplo de uso limita la generacion a 200 tokens nuevos y el verificador asume un corte a 300 tokens.
- Riesgo de sesgos derivados de los datasets de preentrenamiento y SFT no evaluado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superMohammad/Moh-llm-101m-rl
- Modelo base SFT: https://huggingface.co/superMohammad/Moh-llm-101m-sft
- Modelo base preentrenado: https://huggingface.co/superMohammad/Moh-llm-101m-base
- Variante W4A16 AutoRound: https://huggingface.co/superMohammad/Moh-llm-101m-rl-W4A16-AutoRound
- Variante W8A16 AutoRound: https://huggingface.co/superMohammad/Moh-llm-101m-rl-W8A16-AutoRound
- Variante ONNX: https://huggingface.co/superMohammad/Moh-llm-101m-rl-ONNX
- NeMo Gym (GitHub): https://github.com/NVIDIA-NeMo/Gym
- NeMo RL (GitHub): https://github.com/NVIDIA-NeMo/RL
- GitHub del autor: https://github.com/superMohammad
- LinkedIn del autor: https://www.linkedin.com/in/mohammad-almalke
