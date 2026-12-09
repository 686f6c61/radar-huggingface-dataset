# patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.3500.5062

## Resumen

webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.3500.5062 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo esta especializado en la tarea WebShop, un entorno de compra online simulado en el que un agente debe navegar por un catalogo de productos y ejecutar acciones para completar objetivos de compra expresados en lenguaje natural. No se trata de un modelo de proposito general, sino de un checkpoint de investigacion orientado a experimentos de aprendizaje por experiencia (experience learning) en agentes.

El entrenamiento se realizo con LlamaFactory mediante SFT (supervised fine-tuning) sobre 20.246 filas que combinan 15.678 filas expertas liberadas del dataset Early Experience de osunlp y 4.568 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de resultados de un world model denominado MemoSim. El checkpoint publicado corresponde al paso 3.500 de una programacion de 5.062 pasos, es decir, aproximadamente 0,69 epocas, por lo que los pesos representan una instantanea intermedia del entrenamiento y no el modelo final.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigacion con 26 descargas y sin likes, cuyo interes reside en documentar la metodologia (arm MemoSimInv, generacion de reflexiones con un modelo mayor, filtrado con el modelo base) y en los resultados reportados en WebShop (31,6 de exito, 45,8 de puntuacion). No esta pensado para uso en produccion ni para tareas fuera del entorno WebShop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.212.749.824 parametros con atencion causal estandar. El ajuste es completo (no LoRA ni adaptadores), con learning rate 1e-5, programacion coseno con un 3% de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0. El entrenamiento se ejecuto con LlamaFactory en SFT.

El dataset de la etapa ILSR combina dos fuentes: 15.678 filas expertas del split webshop/expert_sft.jsonl del dataset Early Experience de osunlp, y 4.568 filas de reflexion escritas por Qwen3.8-27B-FP8 a partir de resultados del world model MemoSim (ronda 2). Las alternativas invalidas se representan como la pagina sin cambios (MEMOSIM_INVALID=unchanged, decision D-125) y el conjunto se filtro con el modelo base (decisiones D-108 y D-122). El total son 20.246 filas mezcladas y barajadas, con un batch efectivo de 4 filas por paso. El checkpoint publicado corresponde al paso 3.500 de 5.062, es decir, 0,69 epocas. El estado del optimizador no se publica; el directorio `resume/` contiene la configuracion exacta, los hashes del dataset y el commit de git.

## Capacidades

- Generacion de texto y razonamiento de proposito general heredados de Llama-3.2-3B-Instruct.
- Ejecucion de acciones en el entorno WebShop: busqueda de productos, clic en resultados, seleccion de opciones y compra.
- Interpretacion de objetivos de compra en lenguaje natural dentro del simulador.
- Aprendizaje por imitacion de trayectorias expertas y de reflexiones generadas por un modelo mayor.
- Soporte de tool calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes multi-paso: si, en el contexto acotado de WebShop (hasta 15 pasos por episodio en la evaluacion).
- Capacidades multilingues: no disponible; el entrenamiento se realizo sobre datos en ingles del benchmark WebShop.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion en aprendizaje por experiencia para agentes: el modelo sirve como punto de comparacion (arm MemoSimInv) frente a otras variantes del mismo proyecto imagined-experience, permitiendo aislar el efecto de las reflexiones generadas por un world model.
- Reproduccion de experimentos de WebShop: al publicarse junto con la configuracion de reanudacion y los hashes del dataset, permite reanudar o replicar el entrenamiento desde el paso 3.500.
- Evaluacion de agentes de compra simulada: util para medir tasas de exito y puntuacion en entornos con catalogo de 1.000 productos y objetivos sinteticos, tal como se describe en la evaluacion reportada.
- Estudio de destilacion de reflexiones: las 4.568 filas de reflexion de Qwen3.8-27B-FP8 permiten analizar como un modelo de 3B absorbe razonamiento generado por un modelo mucho mayor en un dominio concreto.
- Baseline para ajustes finos en dominios de agentes: sirve como punto de partida para quien quiera experimentar con SFT sobre Llama-3.2-3B-Instruct en tareas de navegacion web o interaccion con entornos.
- Analisis de checkpoints intermedios: al ser una instantanea al 69% del schedule, permite estudiar la evolucion del rendimiento a lo largo del entrenamiento si se combina con otros checkpoints del mismo run.

## Benchmarks y rendimiento

Evaluacion reportada por el autor en WebShop: 256 episodios muestreados como en la validacion de verl-agent (semillas 1000+, 1.000 productos, objetivos sinteticos), 15 pasos por episodio, temperatura 0,4, pesos en la actualizacion 3.500 de 5.062.

| Metrica | Valor |
|---|---|
| Tasa de exito (success) | 31,6 |
| Puntuacion (score) | 45,8 |
| Episodios evaluados | 256 |
| Pasos por episodio | 15 |
| Temperatura | 0,4 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB con contexto de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits, alrededor de 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para evaluacion por lotes a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas con 6 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers con safetensors; al no publicarse pesos GGUF, la cuantizacion requeriria conversion propia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimInv (este) | 3.212.749.824 | 4.096 | Agente WebShop (checkpoint intermedio) | llama3.2 | Hugging Face, 26 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128.000 (modelo base) | Proposito general, instrucciones | llama3.2 | Hugging Face, ampliamente disponible |
| Otros checkpoints del run imagined-experience | no disponible | no disponible | Variantes del mismo experimento | llama3.2 (presumible) | Repositorio del autor |

La comparacion con el modelo base es la mas informativa: este checkpoint reduce el contexto efectivo a 4.096 tokens y especializa el comportamiento en WebShop, a cambio de perder generalidad. No se dispone de datos de benchmarks del modelo base en WebShop en la informacion proporcionada para cuantificar la mejora.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.500 de 5.062), no el modelo final del schedule; el rendimiento puede no representar el del entrenamiento completado.
- Especializado exclusivamente en WebShop; su uso fuera de ese entorno degrada drasticamente su utilidad y no debe emplearse como asistente general.
- Entrenado sobre datos en ingles del benchmark; el comportamiento en castellano u otros idiomas no esta evaluado ni documentado.
- Riesgo de alucinacion en la seleccion de productos y acciones, especialmente con temperatura alta; la evaluacion reportada usa temperatura 0,4.
- Sesgos: no documentados por el autor; al derivar de Llama-3.2-3B-Instruct hereda los sesgos del modelo base, no evaluados en esta ficha.
- Licencia llama3.2: el uso comercial esta sujeto a la Llama 3.2 Community License, que impone restricciones (por ejemplo, umbral de 700 millones de usuarios mensuales para licencia adicional) y obligaciones de atribucion ("Built with Llama").
- El estado del optimizador no se publica; reanudar el entrenamiento exactamente requiere reconstruirlo a partir de la configuracion en `resume/`.
- No se han publicado evaluaciones de seguridad, robustez ni toxicidad.
- El modelo depende de un world model (MemoSim) y de un generador de reflexiones externo (Qwen3.8-27B-FP8) en su pipeline de datos; la reproducibilidad completa requiere acceso a esos componentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.3500.5062
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset Early Experience (osunlp): https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
