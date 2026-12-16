# patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.4000.5234

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` sobre tareas de agente en el entorno ALFWorld (TextWorld, tareas del hogar). Lo publica el usuario `patrickamadeus` como parte del proyecto `imagined-experience`, un estudio sobre modelos del mundo (*world models*) aplicados a planificación de agentes. El modelo está pensado para actuar como policy entrenada específicamente para ALFWorld, no como un asistente conversacional general.

El entrenamiento se divide en dos etapas secuenciales: una primera etapa de *world model* (IWMrealshared) con 59.495 filas de transiciones (estado, acción) → siguiente observación, y una segunda etapa de *imitation learning* con 21.335 filas expertas de `osunlp/early-experience` (ALFWorld). El checkpoint publicado corresponde al paso 4.000 de una agenda de 5.234 pasos en la segunda etapa, es decir, un snapshot a mitad de entrenamiento y no el modelo final.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible (incluye `resume/` con configuración, hashes de dataset y commit de git) que reporta una tasa de éxito de 74,2 sobre 128 episodios del split *seen* de ALFWorld. No aporta innovaciones de arquitectura propias; hereda íntegramente la de Llama 3.2 3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct, full fine-tune) |
| Parametros totales | 3.606.752.256 (≈ 3,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens durante entrenamiento; contexto nativo de Llama 3.2 3B Instruct: 128.000 tokens (no verificado en la model card) |
| Tipos de cuantizacion | no disponible en la model card (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible (heredados de Llama 3.2 3B Instruct: inglés principalmente, con soporte multilingüe oficial de Meta) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Pipeline declarado | no disponible |
| Descargas / likes | 33 / 0 |
| Fecha de creacion | 2026-12-12 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: transformer decoder-only con RoPE, GQA y atención estándar. El autor no introduce cambios de arquitectura; el interés del experimento está en el procedimiento de entrenamiento, no en el modelo en sí.

El ajuste se realizó con LlamaFactory en modo SFT y full fine-tune (no LoRA), con learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, AdamW 8-bit con *paged optimizer*, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 16 filas por paso (un paso = una actualización de optimizador). La etapa 1 (`WM.3719.3719`) cubre 1,00 época sobre 59.495 filas de modelo del mundo: transiciones experto→observación real más alternativas generadas por Llama-3.2-3B-Instruct con el resultado devuelto por el entorno real. La etapa 2 (`IL.4000.5234`) arranca desde los pesos de la etapa 1 y entrena 3,00 épocas sobre 21.335 filas expertas de `osunlp/early-experience` (`alfworld/expert_sft.jsonl`); el checkpoint publicado es el paso 4.000 de 5.234, por lo que quedan 1.234 pasos sin ejecutar en los pesos publicados.

No se mencionan RLHF, DPO ni decodificación especulativa. El estado del optimizador no se publica; solo los pesos, junto con la carpeta `resume/` que contiene configuración exacta, hashes de dataset y commit de git del repositorio `patrickamadeus/imagined-experience`.

## Capacidades

- Generación de texto autoregresiva en el dominio de instrucciones y observaciones de ALFWorld (tareas del hogar en TextWorld).
- Ejecución de políticas de agente de un solo paso: dado un historial de observaciones y acciones, predice la siguiente acción válida del entorno.
- Modelado de transiciones (capacidad de *world model* residual de la etapa 1): predecir la siguiente observación dado un estado y una acción.
- Soporte de razonamiento multi-paso dentro de un episodio de ALFWorld de hasta 50 pasos (configuración de evaluación reportada).
- Capacidades conversacionales generales heredadas de Llama 3.2 3B Instruct, presumiblemente degradadas por el ajuste específico (no evaluadas en la model card).
- Tool calling / function calling: no disponible en la model card; el modelo base lo soporta, pero no hay evidencia de que se conserve tras el fine-tune.
- Capacidades multilingües: no disponibles; el ajuste se hizo sobre datos en inglés de ALFWorld.
- Modo *thinking* explícito: no disponible (no se mencionan etiquetas think).

## Casos de uso

- Agentes de planificación en entornos TextWorld/ALFWorld: el modelo está entrenado para predecir la siguiente acción dada una observación textual del hogar, con una tasa de éxito reportada del 74,2 en el split *seen*. Es su uso principal y el único validado.
- Investigación en *world models* para agentes: la etapa 1 lo capacita para predecir la siguiente observación a partir de (estado, acción), útil para estudiar planificación con modelos aprendidos del entorno.
- Reproducción de experimentos de *imitation learning*: el checkpoint intermedio (paso 4.000/5.234) permite analizar curvas de aprendizaje y comparar con el checkpoint final del mismo run.
- Evaluación de ablaciones IWM: el nombre del experimento (`IWMrealshared`) indica que forma parte de una ablación sobre *imagined world models*; sirve como punto de comparación frente a otras ramas del mismo estudio.
- Generación sintética de transiciones en ALFWorld: usar la capacidad de world model para proponer observaciones alternativas y aumentar datos de entrenamiento de otros agentes.
- Baseline para ajustes finos de agentes sobre Llama 3.2 3B: al ser un full fine-tune con hiperparámetros documentados (lr 1e-5, bs 16, 4.096 tokens), sirve como referencia reproducible para comparar técnicas de SFT en entornos TextWorld.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| ALFWorld (split seen) | Tasa de exito | 74,2 | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4, pesos del paso 4.000/5.234 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No hay comparación numérica con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: ≈ 7,2 GB solo de pesos, más KV cache; con 4.096 tokens de contexto y batch 1, del orden de 8-10 GB.
- VRAM estimada en cuantización de 8 bits: ≈ 4 GB de pesos; en 4 bits (GGUF Q4_K_M), ≈ 2,2-2,5 GB.
- GPU recomendadas para bf16: A100 40 GB, H100, L40S, RTX 4090 (24 GB) con holgura para batch pequeño.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y, en cuantización 4 bits, en GPUs de 6-8 GB como RTX 3060 o RTX 4060.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (requiere conversión a GGUF), transformers con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: el checkpoint está pensado para inferencia de agente con generaciones cortas (acciones), por lo que la latencia por paso es baja; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IWMrealshared (este) | 3,6 B | 4.096 en entrenamiento | 74,2 (seen, 128 eps) | llama3.2 | Hugging Face (33 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,6 B | 128.000 | no disponible en la informacion | llama3.2 | Hugging Face (oficial) |
| Agentes ALFWorld basados en Llama-3.2-3B sin fine-tune específico | 3,6 B | 128.000 | no disponible en la informacion | llama3.2 | no disponible |
| Otros checkpoints del proyecto imagined-experience (otras ramas/ablaciones) | 3,6 B | 4.096 | no disponible en la informacion | llama3.2 | Hugging Face (mismo autor) |

No se dispone de datos comparativos publicados frente a alternativas de la misma categoría (por ejemplo, agentes ALFWorld basados en modelos de 3-7 B). La comparativa se limita al modelo base y a otras ramas del mismo proyecto.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 4.000 de 5.234, por lo que no representan el modelo final del run; el rendimiento puede diferir del checkpoint completo.
- Dominio muy restringido: entrenado exclusivamente sobre ALFWorld (TextWorld); el comportamiento fuera de ese entorno no está evaluado y probablemente sea degradado respecto al modelo base.
- Riesgo de alucinación de acciones: en la generación de acciones de agente, el modelo puede producir acciones no válidas para el estado actual; el entorno debe validar y filtrar.
- Evaluación limitada: solo se reporta el split *seen* con 128 episodios y una única configuración de decodificación (temperatura 0,4, 50 pasos); no hay resultados en *unseen* ni intervalos de confianza.
- Idiomas: no hay datos de evaluación multilingüe; el entrenamiento usa datos en inglés.
- Licencia Llama 3.2 Community License: permite uso comercial con condiciones (atribución "Built with Llama", umbral de 700 millones de usuarios mensuales, política de uso aceptable); es necesario revisar los términos antes de producción.
- Sin pipeline declarado ni demo: el uso requiere cargar manualmente los pesos con transformers o convertirlos a GGUF.
- Reproducibilidad parcial: el estado del optimizador no se publica; la carpeta `resume/` contiene configuración, hashes y commit, pero no los estados intermedios del optimizador.
- Ausencia de datos sobre sesgos: no se ha realizado evaluación de sesgos ni de seguridad en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.4000.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de filas expertas: `osunlp/early-experience` (`alfworld/expert_sft.jsonl`)
- Documentación de la convención de nombres y campos: `HF_UPLOAD.md` en https://github.com/patrickamadeus/imagined-experience
- Referencia de evaluación mencionada: verl-agent (validación de ALFWorld)
