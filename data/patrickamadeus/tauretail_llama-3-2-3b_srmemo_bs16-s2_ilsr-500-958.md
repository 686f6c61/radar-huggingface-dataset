# patrickamadeus/tauretail_Llama-3.2-3B_SRmemo_bs16-s2_ILSR.500.958

## Resumen

tauretail_Llama-3.2-3B_SRmemo_bs16-s2_ILSR.500.958 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. El modelo está especializado en tareas de agente conversacional para el dominio retail, concretamente en el benchmark tau-bench retail, donde el agente debe resolver tareas de atención al cliente (devoluciones, cambios, consultas de pedidos) interactuando con herramientas y con un cliente simulado.

El checkpoint corresponde al paso 500 de un schedule de 958 pasos de entrenamiento supervisado (SFT) con LlamaFactory. El nombre codifica la configuración experimental: brazo SRmemo, batch efectivo de 16 filas por paso, y una etapa denominada ILSR que mezcla trayectorias de experto (4.838 trayectorias de APIGen-MT-5k retail) con 2.819 filas de reflexión generadas por el modelo base. Es, por tanto, un artefacto de investigación reproducible más que un modelo listo para producción.

La relevancia de esta ficha es doble: por un lado documenta un experimento concreto de ajuste para agentes con memoria y reflexión; por otro, sirve como ejemplo de publicación de checkpoints intermedios con trazabilidad completa (hashes de dataset, commit de git y configuración de entrenamiento en el directorio `resume/`). El modelo tiene 3.606.752.256 parámetros reales según safetensors y un tamaño de repositorio de 7,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso max length 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible (heredados del modelo base Llama-3.2-3B-Instruct) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso de aproximadamente 3.600 millones de parámetros con atención causal estándar. El ajuste es un full fine-tune (no LoRA ni adaptadores) realizado con LlamaFactory SFT, learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 2.

El dataset de la etapa ILSR combina dos fuentes: 4.838 trayectorias de experto del benchmark APIGen-MT-5k retail (semilla 0), limpiadas y reproducidas en tau-bench, con una fila por respuesta del agente; y 2.819 filas de reflexión escritas por el modelo base Llama-3.2-3B-Instruct a partir de alternativas del propio modelo base y sus resultados MemoSim r2 obtenidos con un world model Qwen3.8-27B, filtradas como SR-self. En total son 7.657 filas, y el paso 500 equivale a 1,04 épocas sobre ese conjunto. El checkpoint publicado es una instantánea intermedia: el schedule completo tiene 958 pasos y el estado del optimizador permanece en la máquina de entrenamiento, no en el repositorio. El directorio `resume/` contiene la configuración exacta, los hashes de los datasets y el commit de git.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en el dominio retail: el modelo está entrenado para emitir respuestas de agente en el entorno tau-bench, con llamadas a herramientas y gestión de estado de la conversación.
- Soporte implícito de tool calling en el formato de tau-bench (APIs de retail: consulta de pedidos, devoluciones, cambios, cancelaciones).
- Razonamiento multi-paso en episodios de hasta 30 pasos de agente, según la configuración de evaluación declarada.
- Capacidad de reflexión entrenada: las filas de reflexión del dataset buscan que el modelo razone sobre alternativas y sus consecuencias antes de actuar.
- Capacidades multilingües: no documentadas específicamente para este ajuste; se heredan las del modelo base.
- No se documentan capacidades de visión, audio ni modo thinking explícito más allá del formato de reflexión del dataset.

## Casos de uso

- Investigación en agentes conversacionales para retail: el modelo sirve como punto de comparación reproducible en tau-bench retail, con un checkpoint y una configuración de entrenamiento documentados paso a paso.
- Reproducción de experimentos de ajuste con reflexión: el directorio `resume/` y los hashes de dataset permiten replicar el entrenamiento y comparar el efecto de las filas de reflexión frente a las de experto.
- Evaluación de checkpoints intermedios: al ser una instantánea en el paso 500 de 958, permite estudiar la curva de aprendizaje y el sobreajuste en tareas de agente.
- Prototipado de asistentes de atención al cliente en dominios acotados: con 3.600 millones de parámetros y contexto de 4.096 tokens, puede desplegarse en una GPU consumer para pruebas de flujo conversacional con herramientas simuladas.
- Generación de datos sintéticos de diálogo: el modelo puede producir trayectorias de agente que sirvan como material de entrenamiento o de evaluación para otros sistemas.
- Estudio de alineación y seguridad en agentes: permite analizar cómo un modelo pequeño se comporta cuando debe decidir entre alternativas con consecuencias simuladas (MemoSim r2).
- Base para ajustes posteriores en dominios específicos de comercio electrónico, partiendo de un modelo ya expuesto a formatos de tool calling y a la dinámica de tau-bench.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| tau-bench retail | 115 tareas de test, 4 trials, 30 pasos de agente, temperatura 0, cliente Qwen3.8-27B-FP8 | 23,9 de éxito (pass^1) en el paso 500 de 958 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de pass^4 para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 7,2 GB solo para los pesos, más overhead de activaciones y caché KV; presupuesto práctico de 10-12 GB.
- En cuantización de 8 bits: aproximadamente 4 GB de pesos, con margen para contexto de 4.096 tokens en GPUs de 8 GB.
- En cuantización de 4 bits: aproximadamente 2,5 GB de pesos; cabe en GPUs consumer de 6-8 GB.
- GPUs recomendadas: RTX 4090, RTX 3090, A100 40/80 GB o H100 para inferencia en precisión completa y mayor throughput; RTX 3060 12 GB o similar para cuantización 4-8 bits.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, especialmente con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; al ser un Llama 3.2 estándar, es compatible con el ecosistema habitual.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tauretail_Llama-3.2-3B_SRmemo (este) | 3,6 B | 4.096 tokens en entrenamiento | Agente retail (tau-bench) | llama3.2 | Hugging Face, 28 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K tokens (modelo base) | Instrucciones generales | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente retail de referencia en tau-bench | variable | variable | Agente retail | variable | Papers y repositorios de investigación |

No se dispone de datos de benchmarks comparables de otros modelos en la información proporcionada para establecer una comparación cuantitativa directa.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 500 de 958): no representa el modelo final del schedule y su rendimiento puede mejorar o degradar en los pasos restantes.
- El rendimiento declarado (23,9 de éxito en tau-bench retail) es bajo en términos absolutos y está medido con un cliente simulado concreto (Qwen3.8-27B-FP8); no debe extrapolarse a producción real.
- El ajuste está muy especializado en el dominio retail y en el formato de tau-bench; fuera de ese entorno las capacidades pueden degradarse respecto al modelo base.
- Riesgo de alucinación inherente a los modelos de 3.600 millones de parámetros, especialmente en tool calling y en la gestión de estados de conversación largos.
- La ventana de entrenamiento es de 4.096 tokens; no se documenta si el modelo conserva la ventana de 128 K del base ni cómo se comporta más allá de 4.096 tokens.
- Sesgos: no documentados por el autor; se heredan los del modelo base Llama-3.2-3B-Instruct, que no están auditados en esta ficha.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta para Llama 3.2, que incluyen restricciones y obligaciones de atribución; debe revisarse antes de cualquier despliegue.
- El estado del optimizador no está incluido, por lo que reanudar el entrenamiento exactamente desde este punto requiere reconstruir el estado o reiniciar el schedule.
- El repositorio tiene 28 descargas y 0 likes: no hay evidencia de validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/tauretail_Llama-3.2-3B_SRmemo_bs16-s2_ILSR.500.958
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Benchmark tau-bench: https://github.com/sierra-research/tau-bench
