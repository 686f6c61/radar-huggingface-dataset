# tommmxsx/SFT-Qwen3-0.6B-WebShop

## Resumen

SFT-Qwen3-0.6B-WebShop es un checkpoint de ajuste fino supervisado (SFT) del modelo Qwen3-0.6B de Alibaba, especializado en la tarea de compra asistida dentro del entorno WebShop. Lo publica el usuario tommmxsx en Hugging Face y esta pensado como punto de partida antes de aplicar aprendizaje por refuerzo (RL) sobre tareas de agente web.

El modelo resuelve un problema concreto: dado un entorno de compra simulado con 1.000 productos, el agente debe interpretar una instruccion de compra en lenguaje natural, navegar por el catalogo mediante acciones y seleccionar el producto correcto. Se entrena a partir de trayectorias exitosas generadas por un modelo mayor (GiGPO-Qwen2.5-7B-Instruct-WebShop), lo que lo convierte en un destilado de comportamiento experto en un modelo de apenas 0,75 mil millones de parametros.

Su relevancia es doble: por un lado, demuestra que un modelo de menos de 1B puede alcanzar un 75,91% de exito en el conjunto de validacion pequeno de WebShop; por otro, sirve como base ligera y reproducible para experimentos de RL en entornos de agente, donde el coste computacional de entrenamiento es bajo. La informacion publicada sobre licencia, idiomas y cuantizaciones es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 751.632.384 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors en BF16/FP32 segun repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-0.6B |
| Tamano del repositorio | 3.0 GB |
| Tipo de ajuste | SFT (supervised fine-tuning) sobre WebShop |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-0.6B, un transformer decoder-only denso de la familia Qwen3. No se trata de un modelo MoE ni de una arquitectura hibrida. El autor indica que se ajustaron todos los parametros (full fine-tuning) con una tasa de aprendizaje de 1e-5 y un tamano de batch global de 8. No se especifica el numero de tokens de entrenamiento ni la composicion del corpus mas alla del conjunto de trayectorias de WebShop.

Los datos de entrenamiento se generaron con langfeng01/GiGPO-Qwen2.5-7B-Instruct-WebShop sobre el entorno WebShop de 1.000 productos. Se conservaron 500 trayectorias exitosas y se dividieron en 2.330 ejemplos de entrenamiento y 255 de validacion; cada paso de una trayectoria se convierte en un ejemplo independiente. Cada ejemplo tiene como entrada la instruccion de compra, la observacion actual y hasta dos pares observacion-accion previos, y como salida la accion del experto. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de acciones de agente en entornos de compra simulados (WebShop).
- Interpretacion de instrucciones de compra en lenguaje natural y observaciones del entorno.
- Razonamiento multi-paso limitado: el modelo esta entrenado con hasta dos pares observacion-accion previos en el contexto.
- Formato conversacional (tag `conversational` en Hugging Face).
- Compatible con text-generation-inference y endpoints compatibles.
- No se documentan capacidades de vision, audio, tool calling generico ni modo thinking.
- Capacidades multilingues: no documentadas; el entrenamiento se realizo sobre WebShop, que opera en ingles.

## Casos de uso

- Investigacion en agentes web: usar el modelo como politica inicial ligera antes de aplicar RL (por ejemplo, GiGPO o PPO) sobre WebShop, aprovechando que el coste de entrenamiento es minimo con 0,75B parametros.
- Reproduccion de experimentos de SFT: el checkpoint permite replicar el pipeline de destilacion desde un modelo experto de 7B a uno de 0,6B y comparar curvas de aprendizaje.
- Baseline en benchmarks de agentes: sirve como referencia de partida para medir la mejora que aporta el RL sobre SFT en tareas de compra.
- Prototipado de asistentes de compra: en un entorno controlado y simulado, el modelo puede generar acciones de navegacion y seleccion de producto a partir de instrucciones.
- Evaluacion de destilacion de comportamiento: util para estudiar cuanto comportamiento experto se transfiere a un modelo pequeno con solo 2.330 ejemplos.
- Docencia y experimentacion con bajo presupuesto: cabe en GPUs de consumo y permite a estudiantes experimentar con agentes y SFT sin infraestructura grande.
- Generacion de datos sinteticos de trayectorias: el modelo puede emplearse para producir rollouts que alimenten pipelines de RL o de evaluacion.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, con un maximo de 15 pasos de interaccion:

| Evaluacion | Tareas | Exito | Puntuacion |
|---|---:|---:|---:|
| WebShop small (validacion) | 495 | 75,91% | 86,69 |
| WebShop official test | 500 | 39,00% | 64,31 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,5 GB solo para pesos; con overhead de contexto y runtime, entre 2 y 4 GB.
- VRAM estimada en FP32: aproximadamente 3 GB para pesos.
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, e incluso GPUs con 4-6 GB en cuantizacion de 8 bits o inferior.
- GPU recomendadas para entrenamiento: una sola A100 40 GB o RTX 4090 24 GB es mas que suficiente para full fine-tuning con batch 8; tambien viable en RTX 3090.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM y llama.cpp si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera un throughput alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFT-Qwen3-0.6B-WebShop | 751M | no disponible | Agente WebShop (SFT) | no disponible | Hugging Face |
| Qwen/Qwen3-0.6B | 751M | no disponible | Generacion de texto general | Apache 2.0 (segun el modelo base) | Hugging Face |
| langfeng01/GiGPO-Qwen2.5-7B-Instruct-WebShop | 7B | no disponible | Agente WebShop (RL) | no disponible | Hugging Face |
| Qwen2.5-0.5B-Instruct | 494M | no disponible | Generacion de texto general | Apache 2.0 | Hugging Face |

El modelo se posiciona como una alternativa ligera frente al experto de 7B usado para generar los datos, con una fraccion del coste computacional. La comparacion directa de rendimiento con el modelo experto no se incluye en la informacion disponible.

## Limitaciones y advertencias

- Especializado exclusivamente en WebShop: fuera de ese entorno, su comportamiento no esta validado y probablemente degrade.
- Entrenado solo con 500 trayectorias exitosas y 2.330 ejemplos, lo que limita la diversidad de comportamientos aprendidos.
- La brecha entre validacion small (75,91%) y test oficial (39,00%) sugiere sobreajuste al conjunto de validacion o diferencias de distribucion en el test.
- No se documentan sesgos; al derivar de un modelo base general, puede heredar sesgos de Qwen3-0.6B.
- Riesgo de alucinacion en la generacion de acciones no validas o productos inexistentes dentro del catalogo.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base Qwen3-0.6B (Apache 2.0) antes de reutilizarlo.
- Idiomas no documentados; el entrenamiento se realizo en ingles.
- Contexto maximo no documentado; el entrenamiento usa hasta dos pares observacion-accion previos, lo que sugiere ventanas cortas.
- Es un checkpoint previo a RL: no incorpora las mejoras de un entrenamiento por refuerzo posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tommmxsx/SFT-Qwen3-0.6B-WebShop
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo experto usado para generar datos: https://huggingface.co/langfeng01/GiGPO-Qwen2.5-7B-Instruct-WebShop
- Repositorio WebShop: https://github.com/princeton-nlp/WebShop
