# Seaofstarstc/DTLR-DeepSeek-R1-Distill-Qwen-1.5B-GSM8K

## Resumen

DTLR-DeepSeek-R1-Distill-Qwen-1.5B-GSM8K es un checkpoint experimental publicado por el usuario Seaofstarstc que aplica la tecnica DTLR (entrenamiento de razonamiento latente con tokens suaves diferenciables) sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B. La tecnica procede del trabajo "Training Latent Reasoning with Differentiable Soft Tokens" de Yu Yao, Xiangyu Duan y Kang Wang (Soochow University), y este repositorio concreto contiene los pesos resultantes de un ajuste fino supervisado sobre GSM8K con aumentacion de razonamiento inverso, con las actualizaciones LoRA ya fusionadas en el backbone.

El modelo conserva la arquitectura Qwen2 del modelo base (transformer denso de aproximadamente 1.777 millones de parametros) y esta pensado para inferencia con tokens suaves, no con generacion discreta convencional. Para explotar la trayectoria latente entrenada es necesario usar el motor SGLang modificado del proyecto Soft Thinking, con decodificacion Gumbel de tokens suaves (temperatura de distribucion 0.6, temperatura Gumbel 0.5, top-k 50). Con `generate()` estandar de Transformers el modelo funciona, pero solo produce generacion discreta y no aprovecha el entrenamiento DTLR.

Su relevancia es fundamentalmente de investigacion: demuestra como se puede entrenar un razonamiento latente de extremo a extremo con una perdida de entropia cruzada sobre la respuesta final, propagada a traves de trayectorias de tokens suaves diferenciables. No es un modelo de produccion generalista: esta especializado en problemas aritmeticos de GSM8K y su uso esta limitado al entorno de evaluacion descrito por los autores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (hereda de DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en bfloat16) |
| Idiomas soportados | en |
| Licencia | MIT (con avisos upstream de DeepSeek MIT y Qwen2.5 Apache 2.0) |
| Formato de pesos | safetensors (formato Transformers estandar, tokenizer incluido) |

## Arquitectura y entrenamiento

El backbone es el transformer denso Qwen2 del modelo DeepSeek-R1-Distill-Qwen-1.5B, sin cambios estructurales en la red. La innovacion esta en el procedimiento de entrenamiento DTLR: en lugar de generar tokens discretos y aplicar la perdida sobre ellos, el modelo produce trayectorias de tokens suaves (combinaciones ponderadas de embeddings) que son diferenciables, y la entropia cruzada de la respuesta final se propaga hacia atras a traves de esas trayectorias. Esto permite optimizar directamente el razonamiento latente sin necesidad de anotaciones intermedias paso a paso.

Los datos de entrenamiento son GSM8K con aumentacion de razonamiento inverso, un unico dataset orientado a problemas matematicos de primaria. Las actualizaciones LoRA se han fusionado en el backbone, por lo que el checkpoint es un modelo completo listo para cargar con Transformers. No se documentan en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset aumentado, ni si hubo fases de RLHF o DPO posteriores. La decodificacion de tokens suaves requiere el motor SGLang modificado del proyecto Soft Thinking, con los hiperparametros de Gumbel indicados por el autor.

## Capacidades

- Generacion de texto autoregresiva estandar mediante `AutoModelForCausalLM` y `generate()` de Transformers.
- Razonamiento matematico sobre problemas tipo GSM8K, especialidad principal del ajuste fino.
- Razonamiento latente con tokens suaves cuando se ejecuta con el motor SGLang modificado de Soft Thinking (decodificacion Gumbel con temperatura de distribucion 0.6, temperatura Gumbel 0.5 y top-k 50).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad documentada; el modelo esta orientado a un unico turno de resolucion de problemas.
- Capacidades multilingues: no, solo ingles segun la model card.
- Capacidades especiales: modo de pensamiento latente (soft thinking) a traves del launcher de evaluacion DTLR; sin vision ni audio.

## Casos de uso

- Investigacion sobre razonamiento latente: reproducir los experimentos del paper DTLR cargando este checkpoint con el launcher `eval_softthinking.sh` y comparar la precision en GSM8K frente al modelo base con generacion discreta.
- Evaluacion de tecnicas de soft thinking: servir como referencia para medir el efecto de la decodificacion Gumbel de tokens suaves sobre la calidad del razonamiento aritmetico en un modelo de 1.5B.
- Baseline para ajustes finos posteriores: al estar en formato Transformers estandar con tokenizer incluido, se puede partir de el para experimentar con otras tecnicas de entrenamiento sobre GSM8K u otros datasets matematicos.
- Docencia y divulgacion: ejemplo compacto (1.777 millones de parametros, 3.6 GB en bfloat16) para explicar como se propaga una perdida a traves de trayectorias diferenciables de tokens.
- Pruebas de pipelines de inferencia con SGLang: validar la integracion del motor Soft Thinking y los hiperparametros de decodificacion en un entorno controlado antes de escalar a modelos mayores.
- Analisis de robustez aritmetica: comparar la tasa de acierto en problemas GSM8K entre decodificacion discreta y decodificacion con tokens suaves para estudiar donde falla cada modo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de precision en GSM8K ni comparaciones numericas con el modelo base; solo describe el procedimiento de evaluacion y los hiperparametros de decodificacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3.6 GB en bfloat16 para los pesos; en la practica se recomienda reservar 6-8 GB para el contexto y las activaciones.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; una RTX 4090 o A100 funciona con holgura. Para el motor SGLang modificado conviene una GPU con soporte CUDA reciente.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 8 GB, RTX 4060 Ti, RTX 4070, RTX 4090).
- Opciones de despliegue: Transformers con `generate()` para generacion discreta; SGLang modificado del proyecto Soft Thinking para decodificacion con tokens suaves. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DTLR-DeepSeek-R1-Distill-Qwen-1.5B-GSM8K | 1.777 M | no disponible | Razonamiento latente en GSM8K | MIT | Hugging Face (repo del autor) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.777 M | no disponible en la informacion | Razonamiento general destilado de R1 | MIT | Hugging Face (oficial) |
| Qwen2.5-1.5B | 1.5 B | no disponible en la informacion | Generacion generalista | Apache 2.0 | Hugging Face (oficial) |

La comparacion cuantitativa de rendimiento no esta disponible: no hay resultados publicados de GSM8K para este checkpoint ni para el modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: entrenado unicamente sobre GSM8K con aumentacion de razonamiento inverso; no se debe esperar un comportamiento generalista fuera de problemas aritmeticos de ese estilo.
- Requiere un motor de inferencia especifico: la decodificacion con tokens suaves solo funciona con el SGLang modificado de Soft Thinking; con `generate()` estandar se pierde la ventaja del entrenamiento DTLR.
- Idioma: solo ingles segun la model card; no hay evidencia de capacidades en castellano ni en otros idiomas.
- Riesgo de alucinacion: como cualquier modelo de 1.5B, puede producir cadenas de razonamiento plausibles pero incorrectas; sin benchmarks publicados no se puede acotar la tasa de error.
- Sesgos: no documentados por el autor; al derivar de Qwen2.5 y DeepSeek-R1 hereda los sesgos de sus datos de preentrenamiento, no evaluados en este checkpoint.
- Licencia: MIT para las contribuciones DTLR, pero con avisos upstream de DeepSeek (MIT) y Qwen2.5 (Apache 2.0) que deben conservarse; conviene revisar los ficheros LICENSE-DeepSeek, LICENSE-Qwen y NOTICE antes de un uso comercial.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion, no un modelo validado para produccion.
- Contexto: la longitud de contexto no esta documentada en la model card, por lo que no se debe asumir la del modelo base sin verificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Seaofstarstc/DTLR-DeepSeek-R1-Distill-Qwen-1.5B-GSM8K
- Repositorio DTLR (codigo y resultados): https://github.com/yuyao-cs/DTLR
- Instrucciones de entorno de inferencia DTLR: https://github.com/yuyao-cs/DTLR/blob/main/docs/inference.md
- Proyecto Soft Thinking (motor SGLang modificado): https://github.com/UCSB-AI/Soft-Thinking
- Modelo base DeepSeek-R1-Distill-Qwen-1.5B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
