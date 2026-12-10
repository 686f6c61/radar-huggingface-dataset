# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.1000.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.1000.5052 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre codifica el experimento: entrenamiento sobre la tarea WebShop (entorno de compras web simulado para agentes), con el identificador de ejecucion SRq38, batch size 4, semilla 1 y un paso de entrenamiento concreto (paso 1.000 de un total de 5.052). No se trata de un modelo nuevo, sino de un artefacto intermedio de investigacion que conserva la arquitectura y el tokenizador del modelo base.

El modelo resuelve un problema acotado: servir como evidencia reproducible de un experimento de aprendizaje por refuerzo o ajuste supervisado sobre tareas de agente (ILSR, presumiblemente Imitation Learning / Self-Reward o similar) en el entorno WebShop. Su relevancia es limitada fuera de ese contexto: no es un modelo de proposito general publicado con model card descriptiva, benchmarks ni instrucciones de uso. Es un checkpoint de investigacion cuyo valor esta en la reproducibilidad del experimento, no en el rendimiento desplegable.

Arquitectura transformer decoder-only de Llama 3.2, con 3.606.752.256 parametros (3,2 mil millones nominales) y pesos en formato safetensors. El repositorio ocupa 7,2 GB. No se dispone de informacion sobre el contexto efectivo tras el ajuste ni sobre los datos exactos de entrenamiento mas alla de la referencia al repositorio github.com/patrickamadeus/imagined-experience.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el base Llama 3.2 3B Instruct soporta 128k tokens; no confirmado tras el ajuste) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (heredados del base, no documentados en esta ficha) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso con atencion causal, RoPE y GQA (grouped-query attention), entrenado originalmente por Meta con datos multilingues y ajuste por instrucciones. Sobre esa base, el autor aplica un ajuste adicional cuyo detalle exacto no se documenta en la model card: solo se indica que corresponde a la ejecucion NR_RUN=srrwsq38_s1, brazo SRreal, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience, con batch size 4 y semilla 1.

El checkpoint corresponde al paso 1.000 de un schedule de 5.052 pasos, por lo que no es el modelo final del experimento sino un estado intermedio. El autor indica explicitamente que solo se publican los pesos: el estado del optimizador permanece en la maquina de entrenamiento. El directorio resume/ contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reconstruir el experimento. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF, DPO o aprendizaje por imitacion, aunque el nombre (ILSR, WebShop) sugiere aprendizaje por imitacion o refuerzo sobre trayectorias de agente en el entorno WebShop.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados del modelo base Llama 3.2 3B Instruct.
- Seguimiento de instrucciones en formato chat (el base es Instruct).
- Razonamiento multi-paso orientado a tareas de agente, presumiblemente entrenado para el entorno WebShop (busqueda de productos, seleccion de opciones, finalizacion de compra simulada).
- Soporte de tool calling / function calling: no documentado en esta ficha; el base Llama 3.2 lo soporta, pero no se confirma que el ajuste lo preserve.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en agentes web: el checkpoint sirve para reproducir y comparar el paso 1.000 del experimento SRreal en el entorno WebShop, evaluando la evolucion del agente frente al modelo base.
- Estudio de aprendizaje por refuerzo o imitacion: permite analizar como cambia la politica del modelo tras 1.000 pasos de entrenamiento con batch size 4 y semilla 1, en comparacion con checkpoints posteriores del mismo schedule.
- Reproducibilidad de experimentos: junto con resume/ (config, hashes y commit), permite reconstruir exactamente las condiciones de entrenamiento y validar resultados de terceros.
- Analisis de olvido catastrofico: util para medir cuanto del comportamiento Instruct original se conserva tras el ajuste en WebShop, comparando respuestas en tareas generales frente al base.
- Generacion de trayectorias sinteticas: el modelo puede producir secuencias de acciones en un entorno de compras simulado, utiles como datos de entrenamiento para otros agentes.
- Evaluacion de robustez en entornos simulados: sirve como linea base para estudiar la degradacion o mejora del agente bajo distintas semillas o hiperparametros del mismo experimento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 8-10 GB para contextos moderados.
- Cuantizacion a 8 bits: alrededor de 4 GB de pesos; a 4 bits (GGUF Q4_K_M), alrededor de 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o RTX 4080 para desarrollo.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, especialmente con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate, siempre que se conviertan los pesos safetensors a GGUF si se usa llama.cpp.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.1000.5052 | 3,6 B | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128k tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32k tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128k tokens | MIT | Hugging Face |

La comparativa es orientativa: el checkpoint de patrickamadeus es un artefacto de investigacion sin benchmarks publicados, mientras que los otros tres son modelos de proposito general con evaluaciones estandarizadas y amplia adopcion. La licencia llama3.2 impone restricciones de uso comercial que los modelos Apache 2.0 y MIT no tienen.

## Limitaciones y advertencias

- Modelo de investigacion sin model card descriptiva: no hay informacion sobre datos de entrenamiento, hiperparametros completos ni evaluacion.
- Checkpoint intermedio (paso 1.000 de 5.052): no representa el estado final del experimento y su rendimiento puede ser inferior al de checkpoints posteriores.
- Sin benchmarks publicados: no es posible comparar su rendimiento con el modelo base ni con alternativas de forma objetiva.
- Riesgo de alucinacion y de degradation del comportamiento Instruct original tras el ajuste en WebShop, no medido.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos antes de cualquier despliegue.
- Idiomas soportados no documentados: no se garantiza el multilingueismo del base tras el ajuste.
- Sin soporte confirmado de tool calling ni de agentes fuera del entorno WebShop.
- 0 descargas y 0 likes: sin validacion por parte de la comunidad; usar con cautela en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.1000.5052
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
