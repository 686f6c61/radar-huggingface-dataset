# patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.2000.5248

## Resumen

`webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.2000.5248` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario de Hugging Face `patrickamadeus`, orientado a tareas de compra online dentro del entorno WebShop. El modelo forma parte de un experimento de investigación sobre "experiencia imaginada" (imagined experience) en el que se entrena primero con transiciones de mundo (world-model rows) y después con trayectorias expertas de instrucción (IL, imitation learning).

El checkpoint subido corresponde al paso 2.000 de un plan de 5.248 pasos de la segunda etapa, por lo que no es un modelo finalizado sino una instantánea intermedia. Con 3.606.752.256 parámetros y una ventana de contexto de 4.096 tokens durante el entrenamiento, es un modelo pequeño de la familia Llama 3.2 pensado para investigación en agentes y planificación secuencial, no para uso general en producción.

Su relevancia es acotada: se trata de un artefacto de laboratorio con 24 descargas y 0 likes, cuya utilidad principal es reproducir o auditar un pipeline experimental concreto (el repositorio `github.com/patrickamadeus/imagined-experience`). No debe confundirse con una versión oficial de Llama 3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 (3,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima durante el entrenamiento; no se especifica la del modelo base) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (heredados del modelo base, no documentados en esta ficha) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 3,6 B parámetros, sin mezcla de expertos ni mecanismos de atención lineal. El entrenamiento se realizó con LlamaFactory en modo SFT y ajuste fino completo, con learning rate 1e-5, scheduler coseno con un 3 % de warmup por etapa, precisión bf16, AdamW 8-bit paginado, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo fue de 4 filas por paso de optimización.

El proceso consta de dos etapas secuenciales. La primera (`WM.4728.4728`) entrena con 18.911 filas de "world model" que modelan transiciones (estado, acción) → siguiente observación, combinando transiciones expertas con observaciones reales y alternativas generadas por un Llama-3.2-3B-Instruct mediante "MemoSim r2" (que el autor describe como un Qwen3.8-27B-FP8 con memoria completa). Esta etapa completó una época (4.728 de 4.728 pasos). La segunda (`IL.2000.5248`) parte de los pesos de la primera y entrena con 15.678 filas expertas liberadas del benchmark WebShop (`osunlp/early-experience`, fichero `webshop/expert_sft.jsonl`); el checkpoint publicado es una instantánea en el paso 2.000 de 5.248 (0,51 épocas). El estado del optimizador no se publica, solo los pesos, y la configuración exacta, hashes de dataset y commit de git se guardan en el directorio `resume/` del repo.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados de Llama-3.2-3B-Instruct, aunque degradados por el ajuste fino específico de dominio.
- Planificación secuencial y selección de acciones dentro del entorno WebShop (búsqueda de productos, selección de opciones, finalización de compra).
- Modelado de transiciones de entorno: predicción de la siguiente observación a partir de estado y acción (capacidad entrenada en la etapa WM).
- Seguimiento de instrucciones en formato de trayectoria experta (etapa IL).
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Capacidades de agente multi-paso: sí, en el dominio WebShop, con hasta 15 pasos por episodio en la evaluación del autor.
- Capacidades multilingües: no documentadas.
- Modo "thinking", visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes de compra online: el modelo se puede evaluar en WebShop con el mismo protocolo del autor (256 episodios, semillas 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0,4) para reproducir o comparar resultados.
- Estudio de "experiencia imaginada" y world models: sirve como referencia para analizar cómo el preentrenamiento con transiciones sintéticas (MemoSim) afecta al aprendizaje por imitación posterior.
- Auditoría de pipelines de ajuste fino: el directorio `resume/` con configuración, hashes y commit permite reproducir el entrenamiento con LlamaFactory y verificar la trazabilidad de datos.
- Baseline para ablaciones: al ser un checkpoint intermedio (paso 2.000 de 5.248), es útil como punto de comparación frente al modelo final y frente al Llama-3.2-3B-Instruct original en tareas de planificación.
- Generación de trayectorias sintéticas de compra: el modelo puede proponer secuencias de acciones sobre el catálogo de WebShop para aumentar datos de entrenamiento de otros agentes.
- Evaluación de robustez a cambios de observación: al haber sido entrenado con transiciones alternativas generadas, puede emplearse para medir la sensibilidad del agente ante observaciones no expertas.
- Docencia y experimentación académica: su tamaño (3,6 B) permite ejecutarlo en una única GPU de consumo para prácticas de ajuste fino y evaluación de agentes.

## Benchmarks y rendimiento

El autor reporta una única evaluación en WebShop (256 episodios, semillas 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0,4) con los pesos del paso 2.000 de 5.248:

| Metrica | Valor |
|---|---|
| Success rate | 6,2 |
| Score | 13,3 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo de pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 12-16 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (no documentado por el autor, estimación basada en el tamaño de parámetros).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para inferencia cómoda en bf16; RTX 3090/4080 con cuantización 8 o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 sin cuantizar y en GPUs de 8-12 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers (el formato publicado es safetensors, por lo que para llama.cpp u Ollama habría que convertir a GGUF).
- Latencia y throughput: no disponible; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`webshop_Llama-3.2-3B_IWMmemosim...`) | 3,6 B | 4.096 (entrenamiento) | Success 6,2 / Score 13,3 | llama3.2 | Hugging Face, 24 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,2 B (aproximado, familia 3B) | no disponible en esta ficha | no evaluado en WebShop por el autor | llama3.2 | Hugging Face, modelo oficial |
| `Qwen3.8-27B-FP8` (usado como generador MemoSim r2) | 27 B (aproximado) | no disponible | no aplica (se usa como generador de datos) | no disponible | no disponible |

No se dispone de comparativas publicadas con otros agentes WebShop en la información proporcionada; el resto de alternativas de la misma categoría (agentes de compra ajustados) no están documentadas.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 2.000 de 5.248 de la segunda etapa, por lo que el rendimiento puede mejorar o cambiar en el modelo final; no es una versión terminada.
- Dominio muy restringido: entrenado exclusivamente para WebShop; su uso fuera de ese entorno degrada las capacidades generales de Llama-3.2-3B-Instruct.
- Riesgo de alucinación en observaciones y acciones: el modelo predice transiciones y puede generar productos, precios o estados inexistentes en el catálogo.
- Sesgos: no documentados; hereda los del modelo base y los del dataset `osunlp/early-experience`.
- Idiomas: no documentados; el entrenamiento se realizó con datos en inglés de WebShop.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); es necesario revisar los términos antes de cualquier despliegue productivo.
- Estado del optimizador no publicado: no se puede reanudar el entrenamiento exactamente desde este checkpoint sin reconstruir el estado, aunque el directorio `resume/` contiene la configuración.
- Repositorio de bajo uso (24 descargas, 0 likes) y sin pipeline declarado: no hay garantías de mantenimiento ni soporte.
- La evaluación reportada (256 episodios, un único checkpoint) es de alcance limitado y no incluye intervalos de confianza ni comparación con baselines.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.2000.5248
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Benchmark WebShop: https://webshop-pnlp.github.io/
