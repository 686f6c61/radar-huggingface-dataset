# patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.500.5248

## Resumen

`webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.500.5248` es un checkpoint intermedio de ajuste fino (fine-tuning) publicado por el usuario `patrickamadeus` sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta. Se trata de un modelo derivado de 3.606.752.256 parametros (3,6 mil millones) que conserva la arquitectura y la licencia Llama 3.2 del original, y que se distribuye exclusivamente en formato `safetensors` con un tamano de repositorio de 7,2 GB.

El nombre del repositorio codifica el contexto experimental: `webshop` apunta a WebShop, un entorno de benchmark para agentes que navegan por tiendas online; `IWM` y `WM` sugieren variantes de "world model"; `bs4` indica batch size de 4; `IL.500` apunta a 500 pasos de imitation learning; y `4728.4728` y `5248` describen la programacion de entrenamiento. La model card confirma que son los pesos en el paso 500 de un schedule de 5.248 pasos, perteneciente a la ejecucion `NR_RUN=srrwsabreal`, brazo `IWM`, rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`.

Es relevante para investigadores que trabajan en agentes basados en modelos de lenguaje, en entornos de compra simulada (WebShop) y en tecnicas de imagined experience o world models aplicadas al razonamiento multi-paso. No es un modelo de proposito general listo para produccion: es un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precision original) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 7,2 GB |
| Paso de entrenamiento | 500 de 5.248 |
| Batch size | 4 (`bs4`) |
| Ejecucion | `NR_RUN=srrwsabreal`, brazo `IWM`, rama `repro/srreal` |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion causal, normalizacion RMSNorm, activaciones SwiGLU y embeddings rotatorios (RoPE), con 3.606.752.256 parametros totales. El checkpoint no modifica la topologia del modelo base; lo que cambia son los pesos tras un proceso de ajuste fino orientado a tareas de agente en el entorno WebShop.

Segun la model card, el entrenamiento corresponde al paso 500 de un schedule de 5.248 pasos, con batch size 4, dentro de la ejecucion `srrwsabreal`, brazo `IWM`, rama `repro/srreal` del repositorio `patrickamadeus/imagined-experience`. El autor indica que solo se publican los pesos: el estado del optimizador permanece en la maquina de entrenamiento. El directorio `resume/` del repositorio contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reproducibilidad parcial. No se detalla en la informacion disponible el numero de tokens vistos, la composicion del dataset, ni si hubo RLHF, DPO o alguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.). El prefijo `IL.500` sugiere 500 pasos de imitation learning, y `IWM`/`WM` apuntan a un componente de world model o imagined world model, pero estos detalles no se desarrollan en la model card.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento multi-paso y planificacion secuencial, presumiblemente reforzados por el ajuste fino en WebShop (entorno de navegacion y compra).
- Seguimiento de instrucciones en formato chat, ya que el modelo base es la variante Instruct.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para este checkpoint concreto (el modelo base Llama 3.2 3B Instruct si lo soporta).
- Capacidades de agente: el nombre del repositorio y el entorno WebShop sugieren entrenamiento para interaccion con acciones discretas en un entorno simulado, aunque no se documenta el formato exacto de accion.
- Capacidades multilingues: no disponibles; el modelo base soporta oficialmente ocho idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes), pero no se confirma que se conserven tras el ajuste fino.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; Llama 3.2 3B es un modelo solo de texto.

## Casos de uso

- Investigacion en agentes para WebShop: el checkpoint sirve para reproducir o continuar experimentos de navegacion y compra en el entorno WebShop, comparando el paso 500 con checkpoints posteriores del mismo schedule.
- Estudio de world models en agentes: dado el brazo `IWM`/`WM`, el modelo puede emplearse para evaluar como un world model aprendido mejora la planificacion en entornos simulados.
- Reproduccion de experimentos: el directorio `resume/` con configuracion, hashes de dataset y commit de git permite reanudar el entrenamiento o auditar el pipeline desde el paso 500.
- Baseline para imitation learning: util como punto de comparacion frente a modelos entrenados con mas pasos o con otras tecnicas (RL, DPO) en tareas de agente.
- Evaluacion de olvido catastrofico: al ser un fine-tune de un Instruct, permite medir cuanto se degradan las capacidades generales (chat, codigo, matematicas) tras 500 pasos de entrenamiento especifico.
- Prototipado de pipelines de agente en local: con 3,6 mil millones de parametros, se puede ejecutar en una GPU de consumo para iterar rapidamente sobre prompts y formatos de accion antes de escalar a modelos mayores.
- Analisis de checkpoints intermedios: util para estudiar la dinamica de aprendizaje (curvas de perdida, emergencia de habilidades) a lo largo del schedule de 5.248 pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision original (fp16/bf16): aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada con cuantizacion: al no publicarse versiones cuantizadas, habria que generarlas. En 8 bits rondaria los 4 GB; en 4 bits (GGUF Q4_K_M) alrededor de 2,2-2,5 GB.
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento o inferencia a gran escala; RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB) y RTX 4070 Ti (12 GB) son suficientes para inferencia en fp16 con contextos moderados.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 y modelos con 12 GB o mas en fp16; en GPUs de 8 GB requeriria cuantizacion a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con `AutoModelForCausalLM`. Al no haber GGUF publicado, habria que convertirlo con `llama.cpp` o `convert_hf_to_gguf.py`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia orientativa del modelo base de 3B, en una RTX 4090 en fp16 se suelen obtener decenas de tokens por segundo, pero no se confirma para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWM... (este) | 3,6 B | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigacion en WebShop |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128k tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, proposito general, multilingue |
| meta-llama/Llama-3.2-1B-Instruct | 1,2 B | 128k tokens | llama3.2 | Hugging Face | Alternativa mas ligera para entornos con poca VRAM |
| Qwen2.5-3B-Instruct | 3,1 B | 32k tokens | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y buen rendimiento en codigo y matematicas |

La comparacion con Qwen2.5-3B-Instruct es relevante por tamano y por licencia mas permisiva (Apache 2.0 frente a llama3.2), aunque este checkpoint no esta pensado para uso general. No se dispone de benchmarks propios para comparar rendimiento real en WebShop.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 500 de 5.248): no representa el modelo final del schedule y su rendimiento puede ser sustancialmente inferior al de un modelo completamente entrenado.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.
- No se especifican idiomas soportados; el ajuste fino en WebShop (en ingles) podria haber degradado capacidades multilingues del modelo base.
- Riesgo de alucinacion y de sobreajuste al formato de acciones de WebShop, lo que puede reducir su utilidad fuera de ese entorno.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribucion ("Built with Llama"); es necesario revisar los terminos de la licencia Llama 3.2 antes de cualquier despliegue en produccion.
- No se publican datos de sesgos, evaluaciones de seguridad ni filtros de contenido especificos para este checkpoint.
- El estado del optimizador no esta incluido, por lo que la reanudacion exacta del entrenamiento requiere reconstruirlo a partir de la configuracion en `resume/`.
- No hay versiones cuantizadas (GGUF, AWQ, GPTQ) publicadas, lo que anade un paso de conversion antes de desplegar en llama.cpp u Ollama.
- La model card es extremadamente escueta: no documenta formato de prompt, plantilla de chat ni esquema de acciones del agente, lo que dificulta su uso directo sin consultar el repositorio de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
