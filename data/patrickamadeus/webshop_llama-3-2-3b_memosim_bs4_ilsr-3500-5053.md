# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.3500.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.3500.5053 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio indica que se trata de un experimento de entrenamiento por imitacion sobre el entorno WebShop (un benchmark de compra web simulada), con una configuracion concreta: brazo "MemoSim", tamano de batch 4, variante ILSR y parada en el paso 3500 de un total de 5053. No es un modelo nuevo ni una arquitectura distinta, sino un conjunto de pesos derivados del Llama 3.2 3B Instruct de Meta.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B, con 3.212.749.824 parametros reales segun los tensores safetensors del repositorio. El contexto maximo y el resto de especificaciones coinciden con los del modelo base, aunque la model card no las detalla. La relevancia de esta publicacion es limitada: se trata de un artefacto de investigacion reproducible (el autor conserva la configuracion exacta, los hashes del dataset y el commit de git en la carpeta `resume/`) mas que de un modelo listo para produccion.

El interes practico esta en el contexto de investigacion sobre agentes que aprenden a operar en entornos web simulados, no en su uso como asistente general. Con cero descargas y cero likes en el momento de la consulta, y un README de apenas unas lineas, la documentacion es minima y no se han publicado evaluaciones de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base soporta 128k tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 12,9 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 3500 de 5053 |
| Run / brazo | NR_RUN=srrwsmemoq, arm MemoSim, branch repro/srreal |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA) y normalizacion RMSNorm, sin mezcla de expertos. El checkpoint no modifica la topologia del modelo base; solo actualiza los pesos mediante un proceso de ajuste fino supervisado por imitacion sobre trayectorias del entorno WebShop. El nombre del repositorio sugiere un entrenamiento por imitacion de politicas expertas (ILSR) con un mecanismo de memoria o simulacion de memoria (MemoSim) y un tamano de batch de 4.

Segun la model card, el entrenamiento se detuvo en el paso 3500 de un total de 5053, por lo que los pesos representan un checkpoint intermedio, no el modelo final de la ejecucion. El autor solo publica los pesos: el estado del optimizador permanece en la maquina de entrenamiento. La carpeta `resume/` del repositorio contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reproducir el experimento. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Llama 3.2 3B Instruct.
- Seguimiento de instrucciones conversacionales y multi-turno, propio del ajuste instruct original.
- Capacidad especifica (esperada, no documentada) para tareas de navegacion y compra en entornos web simulados al estilo WebShop, fruto del ajuste fino por imitacion.
- Soporte de tool calling y function calling: no documentado para este checkpoint; el modelo base Llama 3.2 3B Instruct lo soporta de forma nativa, pero no se confirma que el ajuste fino lo preserve.
- Capacidades de agente y razonamiento multi-paso: el entrenamiento apunta a este tipo de tarea, pero no hay evaluacion publicada.
- Capacidades multilingues: no documentadas; el modelo base es principalmente ingles con soporte limitado de otros idiomas.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion en agentes web: el checkpoint sirve como punto de partida o referencia para reproducir experimentos de aprendizaje por imitacion en WebShop, comparando el brazo MemoSim con otras variantes del mismo autor.
- Reproduccion de experimentos: gracias a la carpeta `resume/` con configuracion, hashes de dataset y commit de git, un investigador puede reanudar el entrenamiento desde el paso 3500 y verificar resultados.
- Evaluacion de politicas de compra simulada: util para medir la tasa de exito de un agente de 3B parametros en tareas de navegacion de catalogo y seleccion de productos dentro del entorno WebShop.
- Base para ablaciones: al ser un checkpoint intermedio de una ejecucion concreta, permite estudiar el efecto del numero de pasos de entrenamiento sobre el rendimiento en la tarea.
- Prototipado de agentes ligeros: un modelo de 3B puede desplegarse en una sola GPU consumer para experimentar con politicas de navegacion antes de escalar a modelos mayores.
- Docencia y formacion: ejemplo practico de como se publica un artefacto de investigacion reproducible con pesos, configuracion y trazabilidad de dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 6,4 GB solo para pesos, mas memoria para el contexto y el estado de activaciones; en la practica, unos 8-10 GB.
- Cuantizacion a 8 bits: alrededor de 3,5-4 GB de pesos, viable en GPUs consumer de gama media.
- Cuantizacion a 4 bits: alrededor de 2 GB de pesos, cabe en GPUs con 4-6 GB de VRAM.
- GPUs recomendadas: A100 o H100 para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16; RTX 3060 12 GB o superiores para cuantizacion.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con 8 GB o mas en fp16 y con 4-6 GB en cuantizacion de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate. Al no publicarse versiones GGUF, habria que generarlas a partir de los safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.3500.5053 | 3,21B | No disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigacion, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128k tokens | llama3.2 | Hugging Face (ampliamente usado) | Modelo base, instruct general, con evaluaciones publicas |
| Qwen2.5-3B-Instruct | 3,09B | 32k tokens | Apache 2.0 | Hugging Face | Alternativa de tamano similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128k tokens | MIT | Hugging Face | Alternativa de tamano similar con licencia permisiva |

La comparacion directa con los modelos de la tabla no es del todo justa: este checkpoint esta especializado en una tarea de agente web concreta y no se ha evaluado en benchmarks generales. Frente al modelo base, la diferencia esta en el ajuste fino por imitacion; frente a Qwen2.5-3B o Phi-3.5-mini, la diferencia principal es la licencia (llama3.2 impone restricciones adicionales) y la ausencia de evaluaciones publicas.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 3500 de 5053, por lo que no representan el modelo final de la ejecucion y su rendimiento puede ser inferior al del checkpoint completo.
- Documentacion minima: la model card no detalla dataset, numero de tokens, hiperparametros ni evaluaciones; la informacion disponible es insuficiente para valorar su calidad.
- Sin benchmarks: no hay resultados publicados de MMLU, HumanEval, GSM8K ni de la propia tarea WebShop, lo que impide comparar su rendimiento de forma objetiva.
- Riesgo de alucinacion: como cualquier modelo de 3B ajustado, puede generar acciones o respuestas plausibles pero incorrectas, especialmente fuera del dominio de entrenamiento.
- Sesgos: no documentados; hereda los sesgos del modelo base Llama 3.2 3B Instruct, entrenado principalmente con datos en ingles.
- Limitaciones de idioma: no se confirma soporte multilingue; el ajuste fino probablemente se realizo en ingles (entorno WebShop).
- Restricciones de licencia: la licencia llama3.2 exige el cumplimiento de la Llama 3.2 Community License, con obligaciones de atribucion ("Built with Llama") y restricciones para uso comercial a gran escala; conviene revisar los terminos antes de cualquier despliegue en produccion.
- Uso en produccion: no recomendado sin una evaluacion previa en la tarea objetivo; el modelo esta pensado para investigacion y reproduccion de experimentos.
- Repositorio con cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.3500.5053
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de codigo del autor (mencionado en la model card): https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
