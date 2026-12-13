# patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.3000.5234

## Resumen

El modelo `alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.3000.5234` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus. Se trata de un checkpoint intermedio de un entrenamiento mas largo: concretamente, los pesos corresponden al paso 3.000 de una programacion de 5.234 pasos, dentro de una ejecucion experimental identificada como `srralfabmemo` con brazo `IWM` sobre la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. Por tanto, no es un modelo final pulido sino una instantanea intermedia de un experimento de investigacion.

El nombre del modelo sugiere que el ajuste fino se ha realizado sobre el entorno ALFWorld (un benchmark de tareas de manipulacion de objetos en texto) y que la metodologia empleada guarda relacion con "imagined experience" o "world models" (de ahi las siglas IWM y WM), posiblemente entrenando al modelo para simular transiciones de estado o experiencias imaginadas dentro de dicho entorno. El repositorio solo contiene pesos y una carpeta `resume/` con la configuracion exacta de entrenamiento, hashes de dataset y commit de git.

La relevancia de esta ficha es limitada para produccion: es un artefacto de investigacion con cero descargas y cero "likes" en el momento de la consulta, sin model card sustantiva ni evaluacion publicada. Resulta util, eso si, para quien quiera reproducir o inspeccionar el experimento de ajuste fino sobre Llama 3.2 3B Instruct en tareas de agente textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base soporta hasta 128.000 tokens, pero el autor no lo confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se ofrecen variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion causal, normalizacion RMSNorm, activaciones SwiGLU y embeddings rotatorios (RoPE), con aproximadamente 3.600 millones de parametros. El autor no documenta cambios estructurales sobre el modelo base, por lo que se asume que el ajuste fino es de tipo SFT (supervised fine-tuning) sobre los pesos existentes.

El entrenamiento se describe de forma muy escueta: se trata del paso 3.000 de un schedule de 5.234 pasos, con nombre de ejecucion `NR_RUN=srralfabmemo`, brazo `IWM` y rama `repro/srreal` del repositorio `imagined-experience`. El identificador del modelo incluye `bs16` (batch size 16), `IWMmemosim` (probablemente "imagined world model with memory simulation") y dos rangos numericos `WM.3719.3719` e `IL.3000.5234`, que podrian corresponder a pasos de entrenamiento de un world model y de un imitation learner respectivamente. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o cualquier otra etapa de alineamiento adicional. La carpeta `resume/` del repositorio contiene la configuracion exacta, hashes de dataset y commit de git, pero esa informacion no se ha incluido en la model card.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento basico y respuesta a instrucciones, presumiblemente reforzados para tareas de agente textual en ALFWorld.
- Soporte de tool calling / function calling: no confirmado explicitamente para este fine-tune (el modelo base lo soporta de forma parcial).
- Soporte de agentes y razonamiento multi-paso: plausible dado el dominio de entrenamiento (ALFWorld), pero no verificado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en agentes textuales: el modelo puede emplearse como punto de partida para reproducir o comparar experimentos de ajuste fino sobre ALFWorld, dado que el checkpoint y la configuracion de entrenamiento estan documentados en el repositorio.
- Estudio de "imagined experience" y world models: util para investigadores que quieran analizar como un LLM pequeno internaliza transiciones de estado simuladas en entornos de manipulacion de objetos.
- Baseline en experimentos de imitation learning: al ser un checkpoint intermedio (paso 3.000 de 5.234), sirve como referencia para medir el efecto del numero de pasos de entrenamiento en tareas de agente.
- Generacion de texto general: puede usarse como modelo de chat ligero en prototipos, aunque sin garantias de calidad al no haber evaluacion publicada.
- Fine-tuning posterior: al estar en safetensors y con licencia llama3.2, puede servir como inicializacion para nuevos ajustes en dominios de agente.
- Analisis de reproducibilidad: la carpeta `resume/` permite auditar hashes de dataset y commit de git, lo que resulta util en estudios de reproducibilidad de experimentos de RL/SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa: 9-11 GB en funcion de la longitud de contexto).
- VRAM estimada en cuantizacion de 8 bits: en torno a 4 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 2,5-3 GB para pesos (requiere convertir los safetensors a GGUF/AWQ/GPTQ, ya que el autor no publica variantes cuantizadas).
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa; RTX 4090, RTX 3090 o RTX 4080 para FP16 con contexto moderado.
- Cabe en GPU de consumo: si, en GPUs con 12 GB o mas en FP16, y en GPUs con 6-8 GB si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversion a GGUF), Ollama (previa conversion), transformers con `AutoModelForCausalLM`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IWMmemosim (este) | 3,6 B | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigacion |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face (ampliamente usado) | Modelo base oficial, con evaluacion publicada |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (hasta 128K en variantes) | Apache 2.0 | Hugging Face | Alternativa abierta con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face | Alternativa pequena con licencia permisiva |

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.000 de 5.234), no un modelo final; su calidad puede ser inferior a la de un ajuste completo.
- No hay evaluacion publicada ni benchmarks, por lo que se desconoce su rendimiento real en tareas de agente o de chat.
- La model card es minima: no documenta dataset, composicion, numero de tokens ni etapas de alineamiento.
- Idiomas soportados no declarados; se asume herencia del modelo base, pero sin confirmacion.
- Riesgo de alucinacion y sesgos: no evaluados para este fine-tune; se heredan los del modelo base Llama 3.2 3B Instruct.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial (politica de uso aceptable de Meta, obligacion de atribucion y limites para empresas con mas de 700 millones de usuarios mensuales).
- No se ofrecen variantes cuantizadas ni formatos GGUF, lo que anade trabajo de conversion para despliegue en GPU de consumo.
- Cero descargas y cero "likes" en el momento de la consulta: no hay evidencia de uso o validacion por parte de la comunidad.
- El nombre del modelo incluye parametros experimentales (IWM, WM, IL) que no se explican en la model card; la interpretacion de los mismos es inferencia del editor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.3000.5234
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
