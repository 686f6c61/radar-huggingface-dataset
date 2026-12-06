# pragmaticcs/PentaCoder-9B

## Resumen

PentaCoder-9B es un modelo de lenguaje causal de 8.953.803.264 parámetros (8,8B en la model card) publicado por el usuario pragmaticcs en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una fusión (merge) de cinco checkpoints especializados derivados de la familia Qwen 3.5 9B: Qwopus3.5-9B-Coder, MiMo-V2.6-Distill-Qwen-9B, Ornith-1.5-9B, OxCoder-9B y Qwen3.8-9B-Distill. El objetivo declarado es corregir el deterioro sintáctico y los bucles de repetición que, según el autor, aparecen en modelos de código por debajo de 10B cuando se enfrentan a entornos agénticos reales con fallos de comandos o de compilación.

La arquitectura es híbrida recurrente-atención (tipo `qwen3_5_text`), con 32 capas organizadas en 8 bloques de proporción 3:1 entre capas lineales Gated DeltaNet y capas de atención softmax completa (capas 3, 7, 11, 15, 19, 23, 27 y 31). La ventana de contexto nativa es de 262.144 tokens (256k), un tamaño poco habitual en modelos de menos de 10B. El modelo es de texto puro, sin visión ni audio.

La relevancia del modelo reside en su enfoque de fusión: el autor emplea un método propio denominado GeoDELLA (Geometric Drop-and-Rescale with Task-Covariance De-Biasing and Spectral Norm Anchoring), que combina técnicas de TIES y DELLA para sintetizar las distribuciones de los cinco donantes. La licencia es Apache 2.0 y el modelo se distribuye en safetensors, lo que facilita su uso comercial, aunque con las cautelas propias de un merge comunitario sin evaluación independiente exhaustiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido recurrente-atención (`qwen3_5_text`), 8 bloques × (3 capas Gated DeltaNet : 1 capa de atención softmax con GQA) |
| Parámetros totales | 8.953.803.264 (8,8B según model card) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (256k) |
| Tipos de cuantización | no disponible (no se detallan en la información proporcionada; el repo contiene safetensors en precisión nativa) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 17,9 GB; no se indica GGUF ni otras variantes) |

Especificaciones adicionales declaradas en la model card: dimensión oculta 4096, dimensión intermedia 12288 (SwiGLU), 32 capas decodificadoras, 16 cabezas de clave y 32 de valor en las capas lineales (d_k = d_v = 128), 16 cabezas de consulta y 4 de clave-valor en las capas de atención completa (GQA, d_h = 256), RoPE parcial 1D (θ = 10⁷, factor 0,25, 64 dimensiones).

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una fusión de pesos de cinco checkpoints post-entrenados sobre Qwen 3.5 9B. La arquitectura subyacente es un transformer causal con un diseño híbrido que alterna capas de atención lineal Gated DeltaNet (estado recurrente, coste lineal en la longitud de secuencia) con capas de atención softmax completa con GQA. Esta disposición 3:1 permite manejar contextos de 256k tokens con un coste computacional y de memoria inferior al de un transformer de atención completa equivalente, y es la razón por la que el autor afirma que el modelo cabe en GPUs de consumo.

El método de fusión, GeoDELLA, se describe como una combinación de TIES y DELLA con de-sesgo de covarianza por tarea y anclaje de norma espectral. Los cinco donantes aportan capacidades distintas según la model card: Qwopus3.5-Coder aporta corrección algorítmica y descomposición arquitectónica (destilación de trayectorias de Claude 3.5 Opus); MiMo-V2.6-Distill aporta planificación multi-turno para SWE-bench e integridad del protocolo de herramientas; Ornith-1.5 aporta disciplina de ejecución en terminal y heurísticas de recuperación de errores (RL anti-bucle); OxCoder aporta implementación de sistemas de bajo nivel y robustez en tiempo de ejecución; y Qwen3.8-Distill aporta razonamiento estructural abstracto y anclaje sintáctico mediante cadenas de pensamiento destiladas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en los donantes.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Generación y razonamiento sobre código, con énfasis declarado en corrección algorítmica y descomposición de problemas.
- Planificación agéntica multi-paso orientada a tareas tipo SWE-bench.
- Uso de herramientas y function calling, con integridad del protocolo de herramientas como objetivo explícito del merge.
- Ejecución en terminal y recuperación ante errores de comandos o compilación (heurísticas anti-bucle procedentes de Ornith-1.5).
- Programación de sistemas de bajo nivel, APIs y CLI (aportación de OxCoder).
- Razonamiento abstracto y cadenas de pensamiento destiladas (aportación de Qwen3.8-Distill).
- Contexto largo de hasta 256k tokens para repositorios, trazas de ejecución o documentación extensa.
- No dispone de visión, audio ni otras modalidades: es un modelo de texto puro.

## Casos de uso

- Agente de resolución de incidencias en repositorios: el modelo puede recibir el estado de un repositorio, los mensajes de error de compilación y el historial de intentos dentro de una ventana de 256k tokens, y proponer parches sucesivos sin perder el contexto de la tarea.
- Automatización de tareas de terminal: gracias a las heurísticas de recuperación de errores y a la disciplina de ejecución heredadas de Ornith-1.5, es adecuado para agentes que ejecutan comandos, interpretan fallos y reintentan con correcciones en lugar de entrar en bucles.
- Asistente de programación en IDE con contexto de proyecto: la ventana de 256k permite incluir varios ficheros, interfaces y tests en una sola llamada, útil para refactorizaciones que cruzan módulos.
- Generación de código en pipelines de CI/CD: con soporte de tool calling, puede integrarse como paso de revisión o de generación de parches que consulta herramientas externas (linters, ejecutores de tests) antes de emitir el resultado final.
- Razonamiento matemático y algorítmico asistido: la combinación de cadenas de pensamiento destiladas y corrección algorítmica lo hace apto para explicar y depurar algoritmos paso a paso en entornos educativos o de revisión técnica.
- Procesamiento de documentación técnica extensa en inglés o chino: resumen, extracción de contratos de API y generación de ejemplos a partir de manuales largos que caben en el contexto.
- Despliegue en hardware de consumo para prototipado: al ser un modelo de 8,8B, permite iterar localmente en GPUs de gama alta de consumo antes de escalar a infraestructura mayor.

## Benchmarks y rendimiento

La model card no publica una tabla de benchmarks propia con métricas como MMLU, HumanEval o GSM8K. El autor remite a una evaluación comunitaria independiente realizada por el usuario nerun en su benchmark de código 3L2Mark (con fecha de 6 de diciembre de 2026), presentada como imagen y sin cifras transcritas en el texto disponible. No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo denso de 8,8B, en FP16/BF16 los pesos ocupan aproximadamente 17,9 GB (tamaño del repo), por lo que se necesita una GPU de 24 GB o más para inferencia sin cuantizar; en cuantizaciones de 8 bits o 4 bits el requisito baja sustancialmente, aunque el autor no publica cifras concretas.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, una RTX 4090 (24 GB) o A100/H100 son opciones razonables para precisión nativa; para cuantización, GPUs de consumo con 12-16 GB podrían ser suficientes, pero no hay confirmación oficial.
- Cabe en GPU de consumo: el autor afirma que "runs comfortably on consumer GPUs", sin detallar modelos ni cuantizaciones.
- Opciones de despliegue: la librería declarada es transformers; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, ni se distribuyen pesos GGUF en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| PentaCoder-9B | 8,8B | 256k | Apache 2.0 | Merge de cinco checkpoints Qwen 3.5 9B; texto puro |
| Qwen/Qwen3.5-9B | 9B (aprox.) | no disponible en la información | no disponible en la información | Modelo base de la familia; sin las especializaciones de los donantes |
| Jackrong/Qwopus3.5-9B-Coder | 9B (aprox.) | no disponible en la información | no disponible en la información | Donante centrado en corrección algorítmica y destilación de Claude 3.5 Opus |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9B (aprox.) | no disponible en la información | no disponible en la información | Donante centrado en planificación agéntica y SWE-bench |

No se dispone de datos de rendimiento comparativo numérico entre estos modelos en la información proporcionada; la comparación se limita a parámetros, contexto y licencia cuando constan.

## Limitaciones y advertencias

- Modelo resultante de una fusión de pesos, no de un entrenamiento supervisado específico: el comportamiento puede ser menos predecible que el de un fine-tune convencional y los beneficios declarados por el autor no están respaldados por una evaluación independiente con cifras públicas.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a los modelos de 9B, especialmente en tareas de código donde puede inventar APIs o funciones inexistentes.
- Aunque la licencia Apache 2.0 permite uso comercial, los pesos derivan de varios modelos base cuyas licencias no se detallan en la información disponible; conviene verificar las condiciones de cada donante antes de un despliegue comercial.
- La model card incluye promoción de un Patreon y de un modelo posterior; parte del material es marketing y no sustituye a una evaluación técnica.
- No se publican datos de sesgos, toxicidad ni robustez frente a entradas adversarias.
- El contexto de 256k es nativo según el autor, pero no se documenta el rendimiento efectivo en los extremos de la ventana ni la degradación esperada.
- No se ofrecen pesos cuantizados oficiales ni instrucciones de despliegue para servidores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pragmaticcs/PentaCoder-9B
- Modelo base principal: https://huggingface.co/Qwen/Qwen3.5-9B
- Donante Qwopus3.5-9B-Coder: https://huggingface.co/Jackrong/Qwopus3.5-9B-Coder
- Donante MiMo-V2.6-Distill-Qwen-9B: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Donante Ornith-1.5-9B: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Donante OxCoder-9B: https://huggingface.co/OrionLLM/OxCoder-9B
- Donante Qwen3.8-9B-Distill: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
- Benchmark comunitario 3L2Mark (nerun): https://nerun.github.io/3L2Mark/leaderboard.html
- Paper TIES (arxiv:2406.11617): https://arxiv.org/abs/2406.11617
- Paper DELLA (arxiv:2403.19522): https://arxiv.org/abs/2403.19522
- Modelo posterior del autor: https://huggingface.co/pragmaticcs/MiMo-HERO-UIUX-Designer-9B
