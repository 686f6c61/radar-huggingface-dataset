# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.500.5308

## Resumen

`alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.500.5308` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` orientado a tareas de agente en entornos de texto. Lo publica el usuario de Hugging Face `patrickamadeus` como parte de un experimento de investigacion sobre aprendizaje por experiencia imaginada (arm MemoSim) dentro del repositorio `github.com/patrickamadeus/imagined-experience`. No es un modelo generalista nuevo ni un lanzamiento de producto: es un checkpoint intermedio de un entrenamiento en curso, subido para reproducibilidad.

El modelo esta entrenado sobre ALFWorld, el benchmark de tareas domesticas en TextWorld, y su nombre codifica toda la procedencia: benchmark (`alfworld`), modelo base (`Llama-3.2-3B`), brazo experimental (`MemoSim`), tamano de batch efectivo (`bs16`) y el bloque de etapa `ILSR.500.5308`, que indica que los pesos corresponden al paso 500 de un schedule de 5.308 pasos (aproximadamente 0,19 epocas sobre 42.461 filas). Es, por tanto, un snapshot a un 9,4 % del entrenamiento previsto.

Su relevancia es acotada pero concreta: sirve como referencia para estudiar como evoluciona la competencia agentica de un Llama-3.2-3B durante el SFT con datos de experto y de reflexion, y para reproducir el pipeline de entrenamiento descrito en el repositorio del autor. No debe confundirse con un modelo listo para produccion: la propia model card lo presenta como pesos intermedios sin estado del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo del base |
| Parametros totales | 3.606.752.256 (3,61 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usa max length 4.096 tokens |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles (heredados del base Llama-3.2, sin evaluacion especifica) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repo | 7,2 GB |
| Paso del checkpoint | 500 de 5.308 (0,19 epocas sobre 42.461 filas) |
| Batch efectivo | 16 filas por paso |
| Fecha de creacion | 2026-12-03 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama-3.2-3B-Instruct sin modificaciones estructurales: un transformer decoder-only denso con atencion causal estandar, ajustado mediante full fine-tune (no LoRA ni adaptadores). El entrenamiento se realizo con LlamaFactory SFT, learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0.

La etapa 1, etiquetada `ILSR`, combina dos fuentes de datos mezcladas y barajadas: 21.335 filas de experto liberadas por `osunlp/early-experience` (fichero `alfworld/expert_sft.jsonl`) y 21.126 filas de reflexion generadas por `Qwen3.8-27B-FP8` a partir de las alternativas del propio modelo base y de sus resultados simulados con MemoSim (variante r2), filtradas despues con el modelo base segun las decisiones D-108 y D-128 del repositorio. En total, 42.461 filas. La innovacion tecnica declarada es precisamente el brazo MemoSim: el uso de experiencias imaginadas y simuladas para construir datos de reflexion, en lugar de depender solo de trayectorias reales de experto. No se documentan RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento en el dominio de tareas domesticas de ALFWorld (TextWorld): interpretar observaciones, elegir acciones y encadenar pasos.
- Razonamiento multi-paso orientado a agentes: el entrenamiento con filas de reflexion busca mejorar la planificacion y la correccion de errores.
- Aprendizaje por experiencia simulada (MemoSim): el modelo ha visto durante el SFT alternativas y resultados simulados, no solo trayectorias optimas.
- Capacidades generales heredadas de Llama-3.2-3B-Instruct: generacion de texto, codigo basico y matematicas elementales, sin evaluacion especifica en este checkpoint.
- Soporte de tool calling y function calling: heredado del base Instruct, no verificado en este ajuste.
- Capacidades multilingues: heredadas del base, no evaluadas.
- Capacidades especiales: no se documentan modo thinking, vision ni audio.

## Casos de uso

- Investigacion en aprendizaje por refuerzo con experiencia imaginada: usar este checkpoint como punto de comparacion frente a otros brazos del mismo experimento (por ejemplo, entrenamiento solo con datos de experto) para medir el efecto de las filas de reflexion simuladas.
- Reproducibilidad de experimentos: el directorio `resume/` del repo contiene la configuracion exacta, los hashes del dataset y el commit de git, lo que permite reanudar o auditar el entrenamiento paso a paso.
- Evaluacion de agentes en ALFWorld: el checkpoint alcanza 77,3 de exito en 128 episodios del split seen, por lo que sirve como baseline intermedio para comparar con el modelo final del schedule.
- Estudio de la dinamica de entrenamiento: al ser un snapshot al paso 500 de 5.308, permite trazar curvas de aprendizaje y detectar saturacion o degradacion temprana.
- Generacion de datos sinteticos de reflexion: el modelo puede emplearse para producir alternativas y evaluaciones dentro del pipeline MemoSim, alimentando etapas posteriores del mismo experimento.
- Prototipado de agentes conversacionales de tareas domesticas en entornos simulados: con 4.096 tokens de contexto de entrenamiento, es adecuado para episodios de TextWorld de longitud moderada, no para dialogos largos de produccion.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ALFWorld (split seen, 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4) | Tasa de exito | 77,3 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar, ni comparaciones numericas con modelos alternativos. El unico dato de rendimiento es el 77,3 de exito en ALFWorld correspondiente a los pesos del paso 500.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 9 y 12 GB para contextos de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (no se publican GGUF oficiales, habria que generarlos).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090 o L40S para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bf16; en tarjetas de 12 GB (RTX 3060, RTX 4070) solo con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama tras convertir los pesos a GGUF; el formato publicado es safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (seen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Llama-3.2-3B fine-tune, paso 500/5.308) | 3,61 B | 4.096 en entrenamiento | 77,3 | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,21 B | 128 K | no disponible | llama3.2 | Hugging Face, ampliamente usado |
| Modelos de agente ALFWorld de `osunlp/early-experience` | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparacion con el base es la mas informativa: este checkpoint anade 0,4 B de parametros efectivos respecto al Instruct original (3,61 B frente a 3,21 B), lo que sugiere que el ajuste no fue un simple SFT sobre los mismos pesos, sino que incorporo componentes adicionales; la model card no detalla cuales. No se dispone de cifras de ALFWorld para el base ni para los modelos de `osunlp/early-experience`, por lo que no es posible cuantificar la mejora atribuible al brazo MemoSim.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 500 de 5.308, es decir, a un 9,4 % del schedule; no representan el modelo final y su rendimiento puede mejorar o degradarse en pasos posteriores.
- Sin estado del optimizador: el repo solo contiene pesos; el estado del optimizador queda en la maquina de entrenamiento, lo que limita la reanudacion exacta desde este artefacto.
- Dominio estrecho: el ajuste esta especializado en ALFWorld y tareas domesticas de TextWorld; el rendimiento en tareas generales puede haberse degradado respecto al base.
- Riesgo de alucinacion: no evaluado en este checkpoint; como todo modelo de 3 B, es propenso a inventar acciones u observaciones en entornos no vistos.
- Sesgos: no documentados por el autor; se heredan los del base Llama-3.2 sin mitigacion adicional.
- Idiomas: no se declara evaluacion multilingue; el entrenamiento se realizo presumiblemente en ingles (ALFWorld y los datos de experto estan en ingles).
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial y requisitos de atribucion ("Built with Llama"); revisar los terminos antes de cualquier despliegue productivo.
- Cero adopcion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso independiente ni validacion externa.
- Fecha de creacion futura (2026-12-03): conviene verificar la integridad y procedencia del artefacto antes de confiar en el.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.500.5308
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experto: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
