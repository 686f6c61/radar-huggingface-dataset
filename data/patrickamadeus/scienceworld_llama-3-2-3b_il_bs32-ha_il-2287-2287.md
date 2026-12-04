# patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.2287.2287

## Resumen

scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.2287.2287 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio indica que se trata de un entrenamiento orientado a ScienceWorld, un entorno de simulacion de tareas cientificas de texto usado habitualmente en investigacion de agentes y aprendizaje por refuerzo. El sufijo "IL" sugiere imitation learning (aprendizaje por imitacion) y "bs32" apunta a un tamano de batch de 32.

El modelo conserva la arquitectura y el tamano del Llama-3.2-3B-Instruct original: 3.606.752.256 parametros en formato safetensors y un repositorio de 7,2 GB. No se trata de un modelo nuevo, sino de una instantanea de pesos en el paso 2.287 de un schedule de 2.287 pasos, es decir, el estado final del entrenamiento segun la model card. El autor indica explicitamente que solo se publican los pesos y que el estado del optimizador permanece en la maquina de entrenamiento.

La relevancia de esta ficha es limitada: el modelo tiene cero descargas y cero likes, no incluye pipeline declarado ni idiomas, y la model card es minima. Se trata de un artefacto de investigacion reproducibilidad-oriented, no de un modelo listo para produccion. Aun asi, resulta util para quien quiera reproducir o inspeccionar un fine-tune de Llama-3.2-3B sobre ScienceWorld con imitation learning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 2.287 de 2.287 (estado final del schedule) |
| Tamano del repositorio | 7,2 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only denso con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). Al ser un fine-tune, no se introducen cambios arquitectonicos respecto al modelo base; los pesos publicados son una actualizacion de los pesos preentrenados.

El entrenamiento se describe en la model card como un schedule de 2.287 pasos con batch size 32, ejecutado en la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience, con identificador de run NR_RUN=srrswAil y brazo "IL". El nombre del modelo y el contexto del repositorio apuntan a imitation learning sobre el entorno ScienceWorld. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. El repositorio incluye un directorio resume/ con la configuracion exacta de entrenamiento, hashes del dataset y commit de git, lo que facilita la reproducibilidad, pero esos detalles no se han publicado en la model card.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Llama-3.2-3B-Instruct.
- Razonamiento multi-paso y seguimiento de instrucciones, presumiblemente reforzado por el fine-tune orientado a tareas de ScienceWorld.
- Ejecucion de acciones en entornos simulados de texto (el entrenamiento apunta a este tipo de tarea).
- Soporte de conversacion multi-turno (chat), dado que el modelo base es la variante Instruct.
- Capacidades multilingues: no confirmadas para este fine-tune; el modelo base soporta varios idiomas, pero no se documenta aqui.
- Tool calling / function calling: no documentado en la informacion disponible.
- Vision o audio: no soportado (el modelo base es solo texto).
- Modo thinking explicito: no documentado.

## Casos de uso

- Investigacion en agentes sobre ScienceWorld: el modelo puede usarse como politica de imitacion para resolver tareas cientificas simuladas (medir, mezclar sustancias, usar instrumentos) y comparar contra el modelo base.
- Reproduccion de experimentos: gracias al directorio resume/ con configuracion, hashes y commit, sirve para replicar el entrenamiento y verificar resultados.
- Baseline en aprendizaje por imitacion: util como punto de partida para comparar tecnicas de IL frente a RL en entornos de texto.
- Evaluacion de fine-tunes de Llama-3.2-3B: permite medir cuanto mejora (o empeora) un fine-tune corto sobre el Instruct original en tareas de razonamiento y accion.
- Generacion de trayectorias sinteticas: puede emplearse para producir secuencias de acciones en entornos simulados que alimenten otros entrenamientos.
- Prototipado de asistentes de laboratorio en texto: para demos internas de asistencia paso a paso en tareas experimentales, siempre con supervision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 8-10 GB para contextos cortos.
- Cuantizacion a 8 bits: alrededor de 4 GB de pesos; a 4 bits: alrededor de 2 GB, aunque no se han publicado versiones GGUF ni cuantizadas de este fine-tune.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia a gran escala; RTX 4090, RTX 3090 o RTX 4080 suficientes para inferencia en FP16 con contextos moderados.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con holgura en FP16; en GPUs de 8-12 GB requeriria cuantizacion, no publicada.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se conviertan los pesos safetensors a los formatos correspondientes; no hay artefactos listos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_IL (este) | 3,6 B | No disponible | llama3.2 | Hugging Face, 0 descargas | Fine-tune de investigacion, solo pesos |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, documentado y con benchmarks publicados |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (128K en variantes) | Apache 2.0 | Hugging Face | Alternativa abierta con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face | Alternativa con licencia MIT y buen rendimiento en razonamiento |

La comparativa se limita a datos publicos de los modelos alternativos; no hay benchmarks de este fine-tune que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Model card minima: no se documentan datos de entrenamiento, composicion del dataset ni evaluaciones, lo que impide valorar su calidad.
- Riesgo de sobreajuste al entorno ScienceWorld: el fine-tune puede degradar capacidades generales del modelo base fuera de ese dominio.
- Riesgo de alucinacion: inherente a los modelos de 3B y agravado por la falta de evaluacion.
- Idiomas no documentados: no se garantiza un comportamiento multilingue correcto.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos de la Llama 3.2 Community License antes de cualquier despliegue.
- Sin cuantizaciones publicadas: no hay GGUF ni versiones 4/8 bits listas, lo que limita el despliegue en hardware modesto.
- Cero descargas y likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Solo se publican pesos: el estado del optimizador no esta disponible, lo que impide reanudar el entrenamiento exactamente desde este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.2287.2287
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento citado en la model card: https://github.com/patrickamadeus/imagined-experience
