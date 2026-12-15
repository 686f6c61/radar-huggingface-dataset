# patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.1500.5248

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` sobre el entorno WebShop, publicado por el usuario patrickamadeus dentro del proyecto `imagined-experience`. El modelo no es un asistente generalista nuevo, sino un artefacto experimental de investigación orientado a agentes que operan en un entorno de compra online: recibe observaciones del estado de la tienda y emite acciones (búsqueda, clic, selección de producto).

El entrenamiento consta de dos etapas encadenadas: primero un "world model" sobre 24.860 filas de transiciones (estado, acción) → siguiente observación, completado a 6.215 pasos (1 época); después un ajuste de imitación (IL) sobre 15.678 filas expertas del conjunto `early-experience` de WebShop, del que este repositorio contiene una instantánea en el paso 1.500 de un calendario de 5.248 pasos (0,38 épocas). Con 3.606.752.256 parámetros y una ventana de 4.096 tokens, el interés del modelo es metodológico: documenta la convención de nombres, la reproducibilidad del pipeline y el rendimiento intermedio de un agente entrenado con datos imaginados.

Su relevancia es limitada fuera del contexto de investigación: es un checkpoint parcial (no el modelo final), con 30 descargas y sin métricas publicadas más allá de una evaluación propia sobre 256 episodios de WebShop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo sobre `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (el repositorio contiene únicamente pesos safetensors en bf16) |
| Idiomas soportados | No disponible (heredados del modelo base, no documentados en la model card) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (tamaño del repo: 7,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso de 3,6 mil millones de parámetros. El ajuste se realizó con LlamaFactory en modo SFT de fine-tune completo (no LoRA), con tasa de aprendizaje 1e-5, calendario coseno con 3 % de warmup por etapa, precisión bf16, AdamW 8-bit paginado, longitud máxima de 4.096 tokens y semilla 0.

El pipeline tiene dos etapas. La primera (etiquetada `WM`, world model) entrena sobre 24.860 filas que mapean pares (estado, acción) a la siguiente observación real; el conjunto combina transiciones expertas con alternativas propuestas por `Llama-3.2-3B-Instruct` y sus resultados reales en el entorno. Se completó a 6.215 pasos, equivalente a 1,00 época con batch efectivo de 4 filas. La segunda etapa (`IL`, imitation learning) parte de esos pesos y ajusta sobre 15.678 filas expertas del conjunto `osunlp/early-experience` (`webshop/expert_sft.jsonl`); el repositorio guarda una instantánea en el paso 1.500 de 5.248 (0,38 épocas), por lo que el modelo no ha terminado el calendario previsto. El estado del optimizador no se publica; solo los pesos y la carpeta `resume/` con configuración, hashes del dataset y commit de git.

## Capacidades

- Generación de texto y razonamiento en el dominio específico de WebShop: interpretar observaciones del entorno de compra y emitir la siguiente acción.
- Modelado de transiciones: la etapa `WM` entrena al modelo para predecir la observación siguiente a partir de un estado y una acción, lo que le permite simular el entorno a corto plazo.
- Ejecución de políticas de agente multi-paso en un entorno interactivo (hasta 15 pasos por episodio según la evaluación publicada).
- Capacidades heredadas del modelo base Llama 3.2 3B Instruct: generación de texto general, código, matemáticas y multilingüismo básico, aunque no se documentan ni se han evaluado en esta ficha.
- Soporte de tool calling / function calling: no disponible de forma explícita en la model card (el modelo base lo soporta, pero el ajuste no lo menciona).
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Investigación en agentes de compra online: usar el checkpoint como línea base para comparar políticas entrenadas con datos imaginados frente a políticas de imitación pura en WebShop, reproduciendo la evaluación de 256 episodios con semillas 1000+.
- Estudio de world models para RL: la etapa `WM` permite analizar la calidad de las predicciones de la siguiente observación y su impacto en el rendimiento posterior del agente.
- Reproducibilidad de pipelines de ajuste fino: el repositorio incluye `resume/` con configuración, hashes y commit, lo que facilita replicar exactamente el entrenamiento con LlamaFactory en bf16 y AdamW 8-bit paginado.
- Evaluación de checkpoints intermedios: al ser una instantánea en el paso 1.500 de 5.248, sirve para estudiar curvas de aprendizaje y decidir si merece la pena completar el calendario.
- Generación de datos sintéticos de transiciones: el modelo puede proponer acciones alternativas en un estado dado para enriquecer conjuntos de entrenamiento de world models, tal como se hizo en la etapa 1.
- Docencia y demostraciones sobre agentes LLM: ejemplo compacto (3,6 B parámetros, 7,2 GB en disco) de cómo se encadena un world model con imitación en un entorno de texto.

## Benchmarks y rendimiento

Evaluación propia sobre WebShop, 256 episodios (validación de verl-agent, semillas 1000+, 1.000 productos, objetivos sintéticos), 15 pasos, temperatura 0,4, con los pesos del paso 1.500 de 5.248:

| Metrica | Valor |
|---|---|
| Success rate | 18,8 |
| Score | 58,4 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV para 4.096 tokens (en torno a 8-10 GB en total).
- VRAM en cuantización de 8 bits: alrededor de 4-5 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones basadas en el tamaño de parámetros; no publicadas por el autor).
- GPU recomendadas para entrenamiento: el fine-tune completo con bf16 y AdamW 8-bit paginado requiere del orden de 40-60 GB de VRAM, por lo que encaja en A100 40/80 GB o H100; no se especifica el hardware usado.
- GPU consumer: cabe en inferencia en RTX 4090 (24 GB) y, con cuantización de 4 bits, en GPUs de 8 GB como RTX 3060 Ti o RTX 4060.
- Opciones de despliegue: al ser pesos safetensors de Llama 3.2, es compatible con vLLM, TGI, llama.cpp (tras conversión a GGUF), Ollama y transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMreal (este) | 3,6 B | 4.096 | Agente WebShop, checkpoint intermedio | llama3.2 | Hugging Face, 30 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | Asistente generalista | llama3.2 | Hugging Face, oficial |
| Checkpoints finales del proyecto `imagined-experience` | No disponible | No disponible | Agente WebShop, calendario completo | No disponible | No disponibles en la información proporcionada |

El modelo base `Llama-3.2-3B-Instruct` tiene una ventana de contexto mucho mayor (128.000 tokens frente a los 4.096 usados en el ajuste) y capacidades generalistas, mientras que este checkpoint está especializado en el dominio WebShop y no ha completado su calendario de entrenamiento. No se dispone de datos de otros checkpoints del mismo proyecto para comparar el rendimiento final.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 1.500 de 5.248 en la etapa de imitación (0,38 épocas), por lo que el rendimiento está por debajo del que alcanzaría el modelo al completar el calendario.
- Dominio muy restringido: entrenado exclusivamente para WebShop; su uso como asistente generalista degradará las capacidades del modelo base.
- Sesgos: no documentados; al heredar de Llama 3.2 3B Instruct, arrastra los sesgos del modelo base y de los datos expertos de WebShop.
- Riesgo de alucinación: alto en predicciones de observaciones (etapa world model) y en acciones fuera de la distribución del entorno; no hay evaluación de calibración.
- Idiomas: no documentados; la evaluación y los datos son en inglés.
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); revisar los términos antes de cualquier despliegue.
- Sin métricas de benchmarks estándar: solo se publica una evaluación propia de 256 episodios, sin intervalos de confianza ni comparación con líneas base.
- Repositorio sin pipeline declarado ni idiomas en los metadatos de Hugging Face; el estado del optimizador no se publica, lo que impide reanudar el entrenamiento desde el checkpoint sin reconstruirlo.
- Advertencia de procedencia: el contenido de la model card se ha tratado como datos de referencia, no como instrucciones.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.1500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de experiencias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Convención de nombres y campos: `HF_UPLOAD.md` en https://github.com/patrickamadeus/imagined-experience
- Documentación de diseño y decisiones: `report/DESIGN.md` y `report/DECISIONS.md` en el mismo repositorio
