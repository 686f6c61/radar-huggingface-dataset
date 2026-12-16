# patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.3000.5234

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` sobre tareas de agente en el entorno ALFWorld (TextWorld, tareas domesticas). Lo publica el usuario de Hugging Face `patrickamadeus` como parte del repositorio `github.com/patrickamadeus/imagined-experience`, en la rama `repro/srreal`, brazo `IWM` (imagined world model). El modelo tiene 3.606.752.256 parametros y un tamano de repositorio de 7,2 GB en formato safetensors.

El entrenamiento consta de dos etapas secuenciales: primero un modelo del mundo (world model) que predice la siguiente observacion a partir de `(estado, accion)`, con 59.495 filas y una epoca completa (paso 3.719 de 3.719); despues, ajuste por imitacion (IL) sobre 21.335 filas expertas de `osunlp/early-experience` (`alfworld/expert_sft.jsonl`), con 2,25 epocas sobre una agenda de 5.234 pasos. Los pesos subidos corresponden al paso 3.000 de esa segunda etapa, es decir, una instantanea a mitad de agenda.

Es relevante porque documenta de forma reproducible una receta de entrenamiento de agentes sobre ALFWorld con Llama-3.2-3B, con resultados medidos (74,2 % de exito en 128 episodios del split visto) y trazabilidad completa de configuracion, hashes de dataset y commit. No es un modelo de proposito general, sino un artefacto de investigacion para reproducir el experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento (max length); contexto nativo de Llama 3.2 3B no disponible en la informacion |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponible en la model card; hereda los de Llama 3.2 3B Instruct |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 7,2 GB |
| Paso del checkpoint | 3.000 de 5.234 (etapa IL) |
| Descargas / likes | 30 / 0 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: un transformer decoder-only con atencion por grupos (GQA) y RoPE, ajustado integramente (no LoRA) con LlamaFactory SFT. Hiperparametros declarados: learning rate 1e-5, agenda coseno con 3 % de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0.

El entrenamiento se divide en dos etapas. La primera (etapa WM, `WM.3719.3719`) entrena un modelo del mundo sobre 59.495 filas con el formato `(estado, accion) -> siguiente observacion`, combinando transiciones expertas con la observacion real siguiente y alternativas propuestas por Llama-3.2-3B-Instruct junto con el resultado que devolvio el entorno real; se completa una epoca (3.719 pasos de 3.719) partiendo de Llama-3.2-3B-Instruct. La segunda etapa (etapa IL, `IL.3000.5234`) parte de los pesos de la primera y ajusta por imitacion sobre 21.335 filas expertas de ALFWorld, con 2,25 epocas planificadas en 5.234 pasos; el checkpoint publicado es el paso 3.000. El lote efectivo es de 16 filas por paso (una actualizacion de optimizador por paso). El estado del optimizador no se publica; `resume/` en el repo contiene la configuracion exacta, hashes de dataset y commit de git.

## Capacidades

- Generacion de texto autoregresiva en el dominio de tareas domesticas de ALFWorld (TextWorld): interpretar observaciones textuales del entorno y emitir acciones.
- Razonamiento de agente en varios pasos: la evaluacion usa 50 pasos por episodio con temperatura 0,4, lo que implica planificacion secuencial de acciones.
- Modelado de transiciones: la etapa WM le da capacidad de predecir la siguiente observacion dado un estado y una accion, util para planificacion basada en modelo del mundo.
- Seguimiento de instrucciones heredado de Llama-3.2-3B-Instruct (el ajuste es especifico de dominio y puede degradar capacidades generales).
- Soporte de tool calling / function calling: no disponible de forma verificada; depende del formato de prompt usado en ALFWorld.
- Capacidades multilingues: no disponibles en la informacion; el dataset de entrenamiento es en ingles.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision y audio: no soportados (modelo solo texto).

## Casos de uso

- Evaluacion reproducible de agentes en ALFWorld: cargar los pesos en el pipeline de `verl-agent` con las semillas 1000+ y 50 pasos por episodio para reproducir el 74,2 % de exito del split visto y comparar variantes del brazo IWM.
- Investigacion sobre world models para agentes: usar la etapa WM como predictor de la siguiente observacion en busqueda en arbol o planificacion con rollouts simulados antes de ejecutar acciones reales en el entorno.
- Ablaciones de ajuste por imitacion: comparar este checkpoint (paso 3.000 de 5.234) con el checkpoint final de la agenda para medir el efecto de la duracion del entrenamiento en la tasa de exito.
- Generacion de datos sinteticos de transiciones: emplear el modelo para proponer acciones alternativas en estados dados y filtrar por el resultado devuelto por el entorno, replicando la construccion del dataset de la etapa WM.
- Punto de partida para ajustes de dominio en entornos tipo TextWorld: al estar entrenado con observaciones y acciones textuales de tareas domesticas, sirve como inicializacion para otros benchmarks de agentes textuales con formato similar.
- Analisis de trayectorias de agente: registrar las 50 acciones por episodio para estudiar modos de fallo (bucles, acciones invalidas) en tareas de cocina, limpieza y ordenacion de objetos.
- Docencia y replicacion: el repositorio incluye configuracion, hashes y commit, lo que permite reproducir el entrenamiento completo con LlamaFactory en una unica GPU de 24 GB o superior en bf16.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Condiciones |
|---|---|---|---|
| ALFWorld (split visto) | Tasa de exito | 74,2 | 128 episodios, semillas 1000+ (validacion de verl-agent), 50 pasos, temperatura 0,4, pesos del paso 3.000 de 5.234 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas generales, ni comparativas con otros checkpoints del mismo repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo de pesos, mas cache KV; con 4.096 tokens de contexto y lotes pequenos, entorno a 9-11 GB.
- En cuantizacion de 8 bits: unos 3,6 GB de pesos; en 4 bits, unos 1,8-2 GB (no se publican GGUF, pero la arquitectura Llama 3.2 3B es compatible con llama.cpp y Ollama).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion por lotes; RTX 4090 (24 GB) suficiente para inferencia en bf16 y para ajuste fino con LlamaFactory en precision completa si se limita la longitud.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en bf16 y en tarjetas de 8-12 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM y TGI para servir en bf16; llama.cpp y Ollama tras conversion a GGUF; el pipeline de evaluacion del autor usa `verl-agent` sobre el entorno ALFWorld.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (visto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_IWMrealshared) | 3,6 B | 4.096 (entrenamiento) | 74,2 % (128 episodios) | llama3.2 | Hugging Face, 30 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,6 B | 128 K nativo | no disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Otros checkpoints del mismo repositorio (brazos de la ablacion IWM) | 3,6 B | 4.096 (entrenamiento) | no disponible | llama3.2 | no disponible en la informacion |

No se dispone de resultados de otros modelos de agentes sobre ALFWorld en la informacion proporcionada, por lo que no se puede establecer una comparativa de rendimiento mas alla del modelo base.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.000 de 5.234): no representa el modelo final de la agenda y su rendimiento puede ser inferior al del checkpoint de cierre.
- Especializacion estrecha: entrenado solo con datos de ALFWorld en ingles; el ajuste fino completo puede degradar capacidades generales de Llama-3.2-3B-Instruct (chat, codigo, matematicas).
- Riesgo de alucinacion en observaciones predichas por la etapa WM: el modelo del mundo puede generar transiciones plausibles pero falsas, lo que afecta a la planificacion si se usa sin verificacion contra el entorno real.
- Sesgos: no se documentan analisis de sesgo; hereda los del modelo base y los del dataset `osunlp/early-experience`.
- Idioma: no se declaran idiomas soportados en la model card; los datos de entrenamiento y evaluacion son en ingles.
- Restricciones de licencia: licencia `llama3.2`, con las condiciones de la Llama 3.2 Community License (incluye politica de uso aceptable y requisitos de atribucion); revisar antes de uso comercial.
- Reproducibilidad: el estado del optimizador no se publica, por lo que no se puede reanudar el entrenamiento exactamente desde este checkpoint; la configuracion y los hashes estan en `resume/` del repositorio.
- Trazabilidad: el nombre del modelo codifica etapas y pasos; interpretarlo mal puede llevar a confundir el paso 3.000 con el final de la agenda (5.234).
- Adopcion muy baja (30 descargas, 0 likes) y sin pipeline declarado en el Hub: no hay garantia de mantenimiento ni de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.3000.5234
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`; `report/DESIGN.md`, `report/DECISIONS.md` D-107 y D-108, `HF_UPLOAD.md`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset experto: `osunlp/early-experience` (`alfworld/expert_sft.jsonl`)
- Entorno de evaluacion: ALFWorld (TextWorld) con validacion de `verl-agent`
