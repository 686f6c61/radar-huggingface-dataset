# patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.3000.5234

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` sobre el entorno ALFWorld (tareas domésticas en texto de TextWorld). Lo publica el usuario `patrickamadeus` como parte del proyecto `imagined-experience`, un experimento de ablation sobre modelos del mundo (world models) e imitacion de experto en el marco IWM (`IWMmemosim`). El modelo tiene 3.606.752.256 parametros y un repositorio de 7,2 GB en safetensors.

El entrenamiento se divide en dos etapas: una primera de 3.719 pasos sobre 59.495 filas de world model —transiciones (estado, accion) -> siguiente observacion, mezclando transiciones expertas reales con alternativas generadas por el propio Llama-3.2-3B-Instruct con MemoSim r2— y una segunda etapa de imitacion de experto (IL) sobre 21.335 filas expertas de `osunlp/early-experience` (`alfworld/expert_sft.jsonl`). Los pesos publicados son una instantanea del paso 3.000 de una agenda de 5.234 pasos, es decir, la segunda etapa no esta completada.

Su relevancia es acotada y muy especifica: no es un modelo generalista, sino un artefacto de investigacion reproducible (incluye `resume/` con configuracion, hashes de dataset y commit de git) que reporta un 75,0 % de exito en 128 episodios del split *seen* de ALFWorld. Sirve como referencia para quien investigue agentes sobre entornos textuales y para reproducir la ablation IWM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, derivado de `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento; contexto nativo del modelo base no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (solo pesos en safetensors; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (heredados del modelo base; no se documentan en la model card) |
| Licencia | `llama3.2` (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | `meta-llama/Llama-3.2-3B-Instruct` |
| Metodo de ajuste | SFT con LlamaFactory, full fine-tune, lr 1e-5, cosine con 3 % de warmup por etapa, bf16, paged AdamW 8-bit, seed 0 |
| Etapas | Etapa 1 (WM): 3.719/3.719 pasos, 1,00 epoca sobre 59.495 filas. Etapa 2 (IL): 3.000/5.234 pasos, 2,25 epocas sobre 21.335 filas |
| Batch efectivo | 16 filas por paso (una actualizacion de optimizador) |
| Descargas / likes en el Hub | 28 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-13 / 2026-12-13 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: un transformer decoder-only denso con atencion causal, ajustado a pesos completos (no LoRA ni adaptadores). El ajuste se hizo con LlamaFactory en precision bf16, con optimizador paged AdamW de 8 bits, tasa de aprendizaje 1e-5, agenda coseno con un 3 % de warmup en cada etapa y longitud maxima de secuencia de 4.096 tokens.

El entrenamiento tiene dos fases encadenadas. La etapa 1 (world model, `WM.3719.3719`) entrena al modelo para predecir la siguiente observacion a partir de un estado y una accion, usando 59.495 filas compartidas de la ablation IWM: transiciones expertas con la observacion real siguiente y alternativas propuestas por Llama-3.2-3B-Instruct con MemoSim r2 (descrito en la model card como Qwen3.8-27B-FP8 con memoria completa). La etapa 2 (imitacion de experto, `IL.3000.5234`) parte de los pesos de la etapa 1 y entrena sobre 21.335 filas expertas publicadas en `osunlp/early-experience` (`alfworld/expert_sft.jsonl`). Los pesos subidos corresponden al paso 3.000 de los 5.234 programados, por lo que la segunda etapa esta incompleta. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento de agente en entornos textuales tipo ALFWorld (tareas domesticas de TextWorld).
- Prediccion de la siguiente observacion dado un estado y una accion (comportamiento de world model aprendido en la etapa 1).
- Ejecucion de politicas de imitacion de experto para tareas de manipulacion y navegacion en texto (etapa 2, parcialmente entrenada).
- Razonamiento multi-paso dentro de episodios de hasta 50 pasos, segun el protocolo de evaluacion reportado.
- Capacidades heredadas del modelo base Llama-3.2-3B-Instruct (generacion de texto, codigo, matematicas, tool calling, multilingue) no verificadas ni documentadas en esta model card.
- No se documenta soporte de vision, audio, modo thinking ni function calling especifico tras el ajuste.

## Casos de uso

- Investigacion en agentes para entornos textuales: usar el checkpoint como politica base en ALFWorld para comparar estrategias de planificacion (reAct, reflexion, busqueda) manteniendo fijo el modelo y variando solo el bucle de control.
- Reproduccion de la ablation IWM: el repositorio incluye `resume/` con configuracion exacta, hashes de dataset y commit de git, lo que permite reanudar el entrenamiento desde el paso 3.000 hasta 5.234 y validar el 75,0 % de exito reportado.
- Estudio de world models para planificacion: la etapa 1 permite evaluar la calidad de las predicciones (estado, accion) -> siguiente observacion como componente de un planificador basado en simulacion interna.
- Generacion de datos sinteticos de transiciones: el modelo puede proponer observaciones alternativas para aumentar datasets de imitacion de experto, replicando el procedimiento de MemoSim r2 descrito en la model card.
- Benchmarking de agentes en hardware consumer: con 3,6B parametros y cuantizacion de 8 o 4 bits cabe en GPUs de 8-24 GB, lo que facilita iterar rapidamente sobre episodios de ALFWorld sin depender de clústeres.
- Analisis de sensibilidad a la etapa de entrenamiento: al ser una instantanea intermedia (paso 3.000 de 5.234), permite medir como evoluciona la tasa de exito con el numero de actualizaciones de la etapa de imitacion.
- Docencia y formacion: ejemplo reproducible de pipeline SFT con LlamaFactory sobre un entorno de agentes, con nombres de checkpoint autoexplicativos y trazabilidad completa.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld, split *seen* | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, validacion estilo verl-agent | 75,0 % de exito (pesos en la actualizacion 3.000 de 5.234) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se reportan comparaciones con el modelo base sin ajustar ni con otros checkpoints de la misma run.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo de pesos, mas cache KV; en la practica, 10-12 GB para secuencias de 4.096 tokens con batch pequeno.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (no se publican versiones cuantizadas oficiales, habria que generarlas).
- GPU recomendadas para produccion o evaluacion a gran escala: A100 40/80 GB, H100, L40S; para evaluacion de 128 episodios de ALFWorld, una RTX 4090 o A10G es suficiente.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 con cuantizacion de 8 o 4 bits; en bf16 completo, en GPUs de 12 GB o mas con batch reducido.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (estos dos ultimos tras convertir a GGUF), y transformers con `AutoModelForCausalLM` para scripts de evaluacion.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia estructural, un modelo denso de 3,6B en bf16 sobre una RTX 4090 suele superar ampliamente los 50 tokens/s en generacion, pero no hay mediciones publicadas para este checkpoint.
- Entrenamiento: el ajuste completo en bf16 con paged AdamW 8-bit requiere del orden de 20-30 GB de VRAM con batch 16 y secuencias de 4.096 (estimacion orientativa; no se documenta el hardware usado en la run).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.3000.5234`) | 3,6B | 4.096 (entrenamiento) | 75,0 % exito, split *seen*, 128 episodios | llama3.2 | Hugging Face, 28 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (modelo base) | 3,2B | 128K (nativo) | No disponible en la informacion proporcionada | llama3.2 | Hugging Face, ampliamente disponible |
| Otros checkpoints de la misma run (`imagined-experience`) | 3,6B | 4.096 (entrenamiento) | No disponible | llama3.2 | No disponible en la informacion proporcionada |
| Modelos de agente para ALFWorld de mayor tamano (p. ej. familias 7B-70B) | 7B-70B | Variable | No disponible en la informacion proporcionada | Variable | No disponible |

La comparativa cuantitativa con alternativas de la misma categoria no esta disponible: la model card solo reporta el resultado de este checkpoint y no incluye lineas base del modelo sin ajustar ni de otros brazos de la ablation.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 3.000 de una agenda de 5.234 en la segunda etapa; el rendimiento final del modelo completamente entrenado no se conoce.
- Dominio muy restringido: el ajuste se hizo exclusivamente sobre ALFWorld (tareas domesticas en texto) y filas de world model derivadas del mismo entorno; el comportamiento fuera de ese dominio puede degradarse respecto al modelo base.
- Riesgo de alucinacion en las predicciones de world model: la etapa 1 se entreno en parte con observaciones alternativas generadas por otro modelo (MemoSim r2), lo que puede introducir transiciones no fieles al entorno real.
- Evaluacion limitada: un unico resultado (75,0 %) sobre 128 episodios del split *seen*; no hay datos del split *unseen*, ni intervalos de confianza, ni evaluacion multi-semilla mas alla de las semillas 1000+.
- Longitud de contexto efectiva de 4.096 tokens en entrenamiento, muy inferior al contexto nativo de Llama 3.2 3B Instruct; episodios largos de ALFWorld pueden truncarse.
- Licencia `llama3.2`: uso comercial sujeto a la Llama 3.2 Community License (umbral de 700 millones de usuarios mensuales activos, requisitos de atribucion y politica de uso aceptable); no es una licencia permisiva tipo Apache 2.0 o MIT.
- Sin versiones cuantizadas oficiales: quien quiera desplegarlo en consumer GPU debe generar el GGUF o la cuantizacion por su cuenta y validar que no se degrada el 75,0 % reportado.
- Sin datos de idiomas ni de rendimiento multilingue tras el ajuste; el entrenamiento en ALFWorld es en ingles.
- Repositorio de investigacion con 28 descargas y 0 likes: no hay evidencia de uso en produccion ni de mantenimiento continuado.
- El estado del optimizador no se publica, por lo que reanudar el entrenamiento exige reconstruirlo desde `resume/`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.3000.5234
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`; documentos `report/DESIGN.md`, `report/DECISIONS.md` con D-107 y D-108, y `HF_UPLOAD.md` con la convencion de nombres)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: `osunlp/early-experience`, fichero `alfworld/expert_sft.jsonl`
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- No se han encontrado en la informacion proporcionada papers, blogs, demos ni Spaces asociados a este checkpoint.
