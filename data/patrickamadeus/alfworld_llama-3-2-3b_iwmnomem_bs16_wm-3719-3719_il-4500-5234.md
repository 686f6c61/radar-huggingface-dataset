# patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.4500.5234

## Resumen

`alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.4500.5234` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario patrickamadeus, orientado a tareas de agente en el entorno ALFWorld (TextWorld, tareas domesticas en texto). El modelo forma parte del proyecto `imagined-experience` y corresponde a la variante "IWMnomem" (world model sin memoria) de una ablacion sobre el uso de transiciones imaginadas.

El entrenamiento se estructuro en dos etapas: primero un world model de 59.495 filas `(estado, accion) -> siguiente observacion` durante 3.719 pasos (1 epoca completa), y despues un ajuste de imitacion supervisada sobre 21.335 filas expertas de ALFWorld (`osunlp/early-experience alfworld/expert_sft.jsonl`), detenido en el paso 4.500 de una agenda de 5.234. El checkpoint publicado reporta una tasa de exito de 76,6 sobre 128 episodios del split *seen* de ALFWorld.

Es relevante porque documenta de forma reproducible (config, hashes de dataset y commit en `resume/`) un experimento de investigacion sobre world models en agentes LLM, con un modelo pequeno de 3B parametros que cabe en GPU de consumo y sirve como referencia para estudiar el efecto de datos sinteticos/imaginados en el rendimiento de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), full fine-tune de `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | no disponible en la model card (heredados del modelo base Llama 3.2) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y se ajusta por completo (full fine-tune, no LoRA) mediante SFT con LlamaFactory. La configuracion es: learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precision bf16, AdamW 8-bit con paginacion, longitud maxima de 4.096 tokens y semilla 0. El repositorio ocupa 7,2 GB e incluye una carpeta `resume/` con la configuracion exacta, los hashes de los datasets y el commit de git.

El entrenamiento consta de dos etapas secuenciales. La etapa 1 (world model) entrena sobre 59.495 filas de tipo `(estado, accion) -> siguiente observacion`, compuestas por transiciones expertas con observacion real y por alternativas generadas con el propio Llama-3.2-3B-Instruct usando el simulador sin memoria (`MEMOSIM_MEMORY=none`); se ejecutan 3.719 pasos, equivalentes a 1,00 epoca. La etapa 2 (imitation learning) entrena sobre 21.335 filas expertas de ALFWorld y se detiene en el paso 4.500 de una agenda de 5.234 (3,37 epocas), por lo que los pesos publicados son una instantanea intermedia. El batch efectivo es de 16 filas por actualizacion del optimizador.

## Capacidades

- Generacion de texto y toma de decisiones secuencial en entornos de texto (ALFWorld / TextWorld).
- Prediccion de la siguiente observacion a partir de estado y accion (etapa world model).
- Razonamiento multi-paso dentro de un episodio de agente, con horizonte de hasta 50 pasos en evaluacion.
- Hereda del modelo base las capacidades generales de Llama 3.2 3B Instruct (generacion, codigo, matematicas basicas, seguimiento de instrucciones), aunque el ajuste esta especializado en ALFWorld.
- Soporte multilingue: no disponible de forma especifica; depende del modelo base.
- No se documenta soporte de tool calling, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Investigacion en agentes con world models: el modelo permite reproducir y comparar la ablacion "IWMnomem" frente a variantes con memoria, usando el checkpoint y la configuracion publicados en `resume/`.
- Evaluacion de entornos ALFWorld: sirve como politica de referencia para medir tasa de exito en el split *seen* (76,6 en 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4).
- Generacion de datos sinteticos de transiciones: la etapa world model puede emplearse para producir pares `(estado, accion) -> siguiente observacion` que alimenten otros ajustes de agentes.
- Entrenamiento de politicas por imitacion: las filas expertas de ALFWorld permiten estudiar el efecto de la SFT sobre modelos pequenos en tareas domesticas simuladas.
- Despliegue en entornos con recursos limitados: con 3,6B parametros y contexto de 4.096, cabe en GPU de consumo para inferencia de agentes de bajo coste.
- Docencia y experimentacion reproducible: el repositorio incluye configuracion, hashes y commit, lo que lo hace adecuado para replicar experimentos en cursos o laboratorios.
- Base para ajustes posteriores: al ser un full fine-tune de Llama-3.2-3B-Instruct, puede servir como punto de partida para otras tareas de agente en texto.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Condiciones |
|---|---|---|---|
| ALFWorld (split seen) | Tasa de exito | 76,6 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, checkpoint paso 4.500/5.234 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Tampoco se ofrecen cifras de comparacion con otras variantes del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo de 3,6B parametros, la inferencia en bf16 requiere del orden de 7-8 GB de VRAM, y en cuantizacion de 4 bits del orden de 2-3 GB; estos valores son estimaciones generales y no estan confirmados por el autor.
- GPU recomendadas: no disponible. Por tamano, el modelo es compatible con GPU de consumo como RTX 4090, RTX 3090 o RTX 4080 en bf16, y con GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU de consumo: si, previsiblemente en GPUs con 8 GB o mas en bf16 y en GPUs con 4 GB o mas con cuantizacion de 4 bits (estimacion no confirmada).
- Opciones de despliegue: no disponible en la model card. Al ser un modelo Llama con pesos safetensors, es compatible con frameworks estandar como vLLM, TGI, llama.cpp u Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.4500.5234` | 3,6B | 4.096 | 76,6 (seen, 128 episodios) | llama3.2 | Hugging Face (29 descargas) |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3,2B | 128K (modelo base) | no disponible | llama3.2 | Hugging Face |
| Otras variantes del proyecto `imagined-experience` | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa de rendimiento queda limitada al resultado publicado por el autor.

## Limitaciones y advertencias

- El checkpoint publicado es una instantanea intermedia (paso 4.500 de 5.234), no el modelo final de la agenda de entrenamiento.
- El ajuste esta especializado en ALFWorld; su rendimiento fuera de ese entorno no esta documentado y probablemente degrade las capacidades generales del modelo base.
- No se documentan sesgos conocidos, pero al derivar de Llama 3.2 hereda los sesgos y riesgos de alucinacion del modelo base.
- La licencia `llama3.2` impone restricciones de uso comercial y requiere cumplir la politica de uso aceptable de Llama; conviene revisar los terminos antes de produccion.
- El contexto de entrenamiento es de 4.096 tokens, inferior al contexto nativo del modelo base (128K), lo que puede limitar tareas que requieran ventanas largas.
- Los datos de la etapa world model incluyen transiciones generadas por el propio modelo base sin memoria, lo que puede introducir sesgos o errores sistematicos en las observaciones sinteticas.
- No hay informacion sobre idiomas soportados tras el ajuste ni sobre evaluaciones multilingues.
- El numero de descargas (29) y likes (0) indica un modelo de investigacion con validacion externa limitada.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.4500.5234
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: `osunlp/early-experience` (archivo `alfworld/expert_sft.jsonl`)
- Referencia de evaluacion: `verl-agent` (validacion con semillas 1000+)
