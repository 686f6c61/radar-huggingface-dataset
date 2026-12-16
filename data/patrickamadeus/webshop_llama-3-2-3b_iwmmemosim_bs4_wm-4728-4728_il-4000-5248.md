# patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.4000.5248

## Resumen

`webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.4000.5248` es un ajuste fino completo (full fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario de Hugging Face patrickamadeus. El modelo está especializado en la tarea de compra online simulada WebShop, un entorno de referencia para agentes que deben navegar por un catálogo de productos, interpretar observaciones textuales y ejecutar acciones (búsquedas, selección de producto, compra) para satisfacer un objetivo descrito en lenguaje natural.

El entrenamiento se organiza en dos etapas secuenciales: una primera etapa de modelado del mundo (world model) con 18.911 filas que aprenden transiciones `(estado, acción) -> siguiente observación`, y una segunda etapa de imitación de experto (IL) sobre 15.678 filas del conjunto `early-experience` de WebShop. Los pesos publicados corresponden al paso 4.000 de un calendario de 5.248 pasos en la segunda etapa, es decir, un snapshot intermedio y no el checkpoint final.

El modelo es relevante como ejemplo reproducible de entrenamiento de agentes con datos sintéticos y de modelado del entorno, con una convención de nombres y una trazabilidad de experimentos poco habituales en el ecosistema de Hugging Face. Su tamaño (3,6 mil millones de parámetros) permite ejecutarlo en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo del modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible en la información proporcionada (pesos en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamaño del repositorio | 7,2 GB |
| Descargas / likes | 30 / 0 |
| Fecha de creación | 2026-12-12 |
| Fecha de actualización | 2026-12-12 |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3,6 mil millones de parámetros con atención causal estándar, y se somete a un ajuste fino completo (no LoRA ni adaptadores) mediante LlamaFactory SFT. La configuración de entrenamiento indicada es: learning rate 1e-5, calendario coseno con un 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El tamaño de lote efectivo es de 4 filas por paso, donde un paso equivale a una actualización del optimizador.

El entrenamiento se divide en dos etapas. La primera, etiquetada como `WM.4728.4728`, cubre 18.911 filas de modelado del mundo (transiciones de estado y acción a la siguiente observación), combinando transiciones reales del experto con alternativas generadas por el propio Llama-3.2-3B-Instruct mediante un procedimiento denominado MemoSim r2, descrito en la model card como un modelo Qwen3.8-27B-FP8 con memoria completa. Esta etapa se completó (4.728 de 4.728 pasos, 1,00 épocas). La segunda etapa, `IL.4000.5248`, entrena sobre 15.678 filas expertas del conjunto `osunlp/early-experience` (`webshop/expert_sft.jsonl`) y se detiene en el paso 4.000 de 5.248 (1,02 épocas sobre 15.678 filas), de modo que los pesos publicados son un snapshot intermedio. El estado del optimizador no se publica; solo los pesos y la carpeta `resume/` con configuración, hashes del dataset y commit de git.

## Capacidades

- Generación de texto en el dominio de interacción con entornos WebShop: interpretar observaciones de la tienda, generar acciones válidas y mantener el estado de la tarea a lo largo de varios pasos.
- Razonamiento multi-paso para agentes: la etapa de modelado del mundo le permite anticipar la siguiente observación dada una acción, lo que facilita la planificación.
- Seguimiento de instrucciones heredado del modelo base `Llama-3.2-3B-Instruct`.
- Capacidad multilingüe: no disponible en la información proporcionada; el modelo base soporta varios idiomas, pero no se documenta el comportamiento tras el ajuste.
- Tool calling / function calling: no disponible explícitamente; el ajuste está orientado a acciones textuales del entorno WebShop, no a APIs genéricas.
- Modo de razonamiento (etiquetas think): no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigación en agentes de compra simulada: el modelo actúa como política dentro del entorno WebShop para evaluar estrategias de búsqueda, selección y compra, con métricas de éxito y puntuación directamente comparables con la literatura del benchmark.
- Entrenamiento de modelado del mundo para planificación: la primera etapa del ajuste lo hace útil como modelo de transición `(estado, acción) -> siguiente observación`, empleable en búsqueda en árbol o rollout de políticas.
- Generación de datos sintéticos de interacción: al haber sido entrenado parcialmente con alternativas generadas por el propio modelo base, puede utilizarse para producir trayectorias adicionales en el dominio de compra online.
- Evaluación de reproducibilidad de pipelines de ajuste fino: la convención de nombres y la carpeta `resume/` con hashes y commit permiten reproducir el experimento y auditar cada etapa.
- Prototipado de asistentes de compra con contexto de 4.096 tokens: suficiente para mantener el historial de una sesión de compra con varias búsquedas y observaciones.
- Investigación sobre imitación de experto frente a modelado del mundo: el modelo sirve como punto de comparación en ablaciones que separan el efecto de cada etapa de entrenamiento.
- Despliegue en entornos con recursos limitados: al tratarse de un modelo de 3,6 mil millones de parámetros, puede ejecutarse en una GPU de consumo para experimentos de bajo coste.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| WebShop (256 episodios, seeds 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0,4) | Success rate | 44,9 |
| WebShop (mismas condiciones) | Score | 71,9 |

Los resultados corresponden a los pesos del paso 4.000 de 5.248. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales, ni comparaciones con modelos alternativos en el mismo entorno.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 10-12 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2,5 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para servir en producción con vLLM o TGI; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en bf16 sin problemas.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantización de 4 u 8 bits, en GPUs de 8-12 GB como RTX 3060 Ti o RTX 4070.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (previa conversión), Transformers con `device_map="auto"`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMmemosim (este modelo) | 3,6 B | 4.096 | Agente WebShop (WM + IL) | llama3.2 | Hugging Face, 30 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (modelo base) | Instrucciones generales | llama3.2 | Hugging Face, ampliamente usado |
| Modelos de agente WebShop de la literatura (p. ej. políticas basadas en LLM de 7 B) | 7 B o superior | variable | Agente WebShop | variable | no disponible en esta ficha |

La comparación directa con alternativas entrenadas específicamente para WebShop no está disponible en la información proporcionada. Frente al modelo base, este ajuste sacrifica generalidad a cambio de especialización en el dominio de compra online y reduce la ventana de contexto efectiva de 128 K a 4.096 tokens.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Llama 3.2, hereda los sesgos del modelo base.
- Riesgo de alucinación: el modelo está entrenado para generar acciones y observaciones en el dominio WebShop; fuera de ese dominio puede producir salidas incoherentes o inventar productos y precios.
- Limitaciones de contexto: la longitud máxima de entrenamiento es de 4.096 tokens, muy inferior a la ventana nativa de 128 K del modelo base; no se garantiza el comportamiento más allá de ese límite.
- Limitaciones de idioma: no se documenta el comportamiento multilingüe tras el ajuste; los datos de entrenamiento son presumiblemente en inglés.
- Restricciones de licencia: la licencia `llama3.2` impone condiciones de uso (incluida la política de uso aceptable de Meta y requisitos de atribución); es necesario revisar los términos antes de un uso comercial.
- Checkpoint intermedio: los pesos corresponden al paso 4.000 de 5.248, no al final del calendario; el rendimiento puede mejorar con el checkpoint final, que no está publicado.
- Estado del optimizador no publicado: no es posible reanudar el entrenamiento exactamente desde este repositorio sin reconstruir el estado.
- Ausencia de benchmarks generales: no hay datos de MMLU, HumanEval ni similares, por lo que no se puede evaluar la degradación de capacidades generales tras el ajuste.
- Uso en producción: el modelo está orientado a investigación en agentes simulados; no se recomienda su despliegue directo en atención al cliente real sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.4000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de experto citado: `osunlp/early-experience` (archivo `webshop/expert_sft.jsonl`)
- Documentación de la convención de nombres: `HF_UPLOAD.md` en el repositorio del proyecto
