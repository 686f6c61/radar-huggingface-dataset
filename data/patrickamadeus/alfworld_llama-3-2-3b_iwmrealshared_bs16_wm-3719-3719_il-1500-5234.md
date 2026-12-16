# patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.1500.5234

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` sobre el entorno ALFWorld (tareas domésticas de TextWorld), publicado por el usuario `patrickamadeus`. El modelo forma parte de un experimento de investigación sobre "imagined experience" (IWM, *imagined world model*): primero se entrena al modelo como modelo del mundo para predecir la siguiente observación a partir de un estado y una acción, y después se ajusta con filas expertas de ALFWorld para resolver las tareas del benchmark.

El checkpoint publicado corresponde al paso 1.500 de un plan de 5.234 pasos de la segunda etapa (IL, *imitation learning*), por lo que los pesos son una instantánea a mitad del entrenamiento y no un modelo final. Su interés es de investigación: sirve para reproducir el experimento y para evaluar el efecto de la etapa de world model sobre el rendimiento agéntico en ALFWorld, donde el autor reporta un 77,3 % de éxito en 128 episodios del split *seen*.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 (aproximadamente 3,6 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizables a GGUF/AWQ por el usuario) |
| Idiomas soportados | no disponibles (heredados del modelo base Llama 3.2, sin documentar en la model card) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de aproximadamente 3,6 mil millones de parámetros. El entrenamiento se realizó con LlamaFactory en modo SFT, con tasa de aprendizaje 1e-5, planificador coseno con un 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El proceso consta de dos etapas secuenciales. La primera (WM, *world model*) entrena al modelo para predecir la siguiente observación a partir de un estado y una acción, usando 59.495 filas compartidas del experimento de ablación IWM: transiciones expertas con la observación real siguiente y alternativas propuestas por el propio Llama-3.2-3B-Instruct con el resultado que devolvió el entorno real. Esta etapa se completó en 3.719 pasos (1,00 época). La segunda etapa (IL) entrena con 21.335 filas expertas liberadas de ALFWorld (`osunlp/early-experience`, `alfworld/expert_sft.jsonl`); el checkpoint publicado corresponde al paso 1.500 de 5.234 (1,12 épocas). El nombre del repositorio codifica benchmark, modelo, brazo experimental, tamaño de lote efectivo (16 filas por paso) y los pasos de cada etapa.

## Capacidades

- Generación de texto y razonamiento en el dominio de tareas domésticas de ALFWorld (TextWorld).
- Planificación agéntica multi-paso: el modelo actúa en entornos de texto con observaciones, acciones y recompensas.
- Predicción de transiciones (capacidad de world model adquirida en la primera etapa: estado + acción -> siguiente observación).
- Seguimiento de instrucciones heredado de Llama-3.2-3B-Instruct.
- Soporte multilingüe heredado del modelo base, aunque no documentado en esta ficha.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Investigación en agentes basados en LLM: el checkpoint permite reproducir el experimento de "imagined experience" y medir la contribución de la etapa world model frente a un ajuste fino directo sobre filas expertas.
- Evaluación en ALFWorld: ejecutar los 128 episodios del split *seen* con las semillas y parámetros del autor (50 pasos, temperatura 0,4) para contrastar el 77,3 % de éxito reportado.
- Estudio de currículos de entrenamiento: comparar checkpoints intermedios (paso 1.500 frente a pasos posteriores) para analizar la curva de aprendizaje en tareas de manipulación doméstica en texto.
- Generación de datos sintéticos de transiciones: usar la capacidad de world model para proponer observaciones siguientes y filtrarlas contra el entorno real, como en la etapa WM.
- Línea base en benchmarks de planificación textual: emplear el modelo como referencia de un ajuste fino específico de dominio frente a modelos generalistas.
- Análisis de degradación de capacidades: evaluar cuánto retiene el modelo de las capacidades instructivas originales tras el ajuste fino en un dominio estrecho.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split seen) | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4 | 77,3 % de éxito (pesos en el paso 1.500 de 5.234) |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 7,2 GB solo para pesos, más caché KV y activaciones; en la práctica se recomienda al menos 10-12 GB.
- En cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits: aproximadamente 2 GB.
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o RTX A6000 para inferencia cómoda en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en bf16 y en GPUs de 8 GB con cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (ALFWorld, Llama-3.2-3B) | 3,6 B | 4.096 | 77,3 % en ALFWorld seen (128 episodios) | llama3.2 | Hugging Face, 27 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | No evaluado en ALFWorld en la información disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de la familia Llama 3.2 (1B, 3B, 11B vision) | 1-11 B | 128.000 | No disponible para ALFWorld | llama3.2 | Hugging Face |

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.500 de 5.234): no es un modelo final y su rendimiento puede mejorar o degradarse en pasos posteriores.
- El ajuste fino está restringido a ALFWorld; es probable la degradación de capacidades generales de instrucción y conversación del modelo base.
- Riesgo de alucinación en observaciones y acciones: el modelo puede inventar objetos o transiciones inexistentes en el entorno.
- El resultado de 77,3 % se obtuvo en el split *seen* con una configuración concreta; no hay datos del split *unseen* ni de otras condiciones.
- Licencia Llama 3.2 Community License: uso comercial permitido con condiciones (atribución, política de uso aceptable y umbral de 700 millones de usuarios mensuales para licencia adicional).
- El estado del optimizador no se publica; solo se incluyen pesos y la carpeta `resume/` con configuración, hashes de dataset y commit.
- No hay información sobre sesgos, idiomas efectivos tras el ajuste fino ni evaluación de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.1500.5234
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience
