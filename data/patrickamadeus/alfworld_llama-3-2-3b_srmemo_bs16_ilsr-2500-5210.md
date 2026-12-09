# patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.2500.5210

## Resumen

`patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.2500.5210` es un ajuste fino completo (full fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` orientado a la resolucion de tareas de hogar en el entorno ALFWorld (tareas TextWorld). Lo publica el usuario patrickamadeus como parte de su proyecto `imagined-experience`, un repositorio de investigacion sobre aprendizaje por experiencia imaginada y reflexion.

El modelo no es un modelo base de proposito general, sino un checkpoint de investigacion: se trata de las pesas en el paso 2.500 de un calendario de 5.210 pasos de entrenamiento supervisado (SFT), con un batch efectivo de 16 filas y una mezcla de filas expertas y filas de reflexion generadas por el propio modelo base. Su relevancia es acotada: sirve para reproducir y evaluar una receta concreta de entrenamiento sobre ALFWorld, no como modelo de chat generalista.

Arquitectura transformer decoder-only heredada de Llama 3.2 3B Instruct, con 3.212.749.824 parametros totales y un contexto de entrenamiento de 4.096 tokens. El checkpoint esta a mitad de calendario (2.500 de 5.210 pasos), lo que implica que las pesas son una instantanea intermedia, no el resultado final del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct, ajuste fino completo) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16/fp32) |
| Idiomas soportados | no disponible (heredados del modelo base, sin declaracion explicita) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso del checkpoint | 2.500 de 5.210 (instantanea intermedia) |
| Tamano del repo | 12,9 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Llama-3.2-3B-Instruct, un transformer decoder-only denso con 3.212.749.824 parametros. El entrenamiento se realizo con LlamaFactory en modo SFT, con learning rate 1e-5, calendario cosine con un 3 % de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0. No se menciona RLHF ni DPO; es SFT puro sobre una mezcla de datos.

La etapa 1 (`ILSR`) combina 21.335 filas expertas liberadas del dataset `osunlp/early-experience` (`alfworld/expert_sft.jsonl`) con 20.331 filas de reflexion escritas por el propio Llama-3.2-3B-Instruct a partir de resultados de MemoSim r2, usando un modelo del mundo Qwen3.8-27B, remuestreadas y filtradas segun la decision D-108 del proyecto. En total, 41.666 filas barajadas conjuntamente; el paso 2.500 equivale a 0,96 epocas sobre ese conjunto. El checkpoint publicado es una instantanea a mitad de calendario, con el estado del optimizador retenido en la maquina de entrenamiento y no incluido en el repo.

## Capacidades

- Generacion de texto y razonamiento paso a paso en el dominio de tareas de hogar de ALFWorld (TextWorld): localizar objetos, abrir contenedores, encender aparatos, desplazarse entre habitaciones.
- Planificacion multi-paso con reflexion: el entrenamiento incluye filas de reflexion, por lo que el modelo esta expuesto a trazas de autoanalisis tras acciones fallidas.
- Seguimiento de instrucciones en formato de dialogo (heredado de Llama 3.2 Instruct).
- Capacidades generales de Llama 3.2 3B Instruct (generacion, codigo basico, matematicas elementales) potencialmente degradadas por el ajuste fino especifico de dominio.
- Soporte de tool calling / function calling: no disponible de forma explicita en este checkpoint; el modelo base lo soporta, pero el ajuste no lo garantiza.
- Capacidades multilingues: no disponibles de forma declarada; se heredan las del modelo base sin verificacion.
- Modo thinking con etiquetas think: no documentado en la model card.

## Casos de uso

- Investigacion en aprendizaje por experiencia: reproducir la receta SRmemo y comparar el checkpoint intermedio (paso 2.500) con el final del calendario para estudiar la curva de aprendizaje en ALFWorld.
- Evaluacion de agentes en ALFWorld: usar el modelo como politica para 128 episodios del split seen con 50 pasos y temperatura 0,4, replicando la configuracion reportada (exito 76,6).
- Ablaciones sobre datos de reflexion: comparar el efecto de mezclar filas expertas con filas de reflexion generadas por el propio modelo, aislando la contribucion de cada fuente.
- Estudio de filtrado de datos (D-108): analizar como el remuestreo y filtrado de las filas de reflexion afecta al rendimiento del agente.
- Baseline para agentes en entornos TextWorld: servir como referencia de 3B parametros frente a modelos mayores en tareas de manipulacion de objetos y navegacion.
- Analisis de robustez a mitad de entrenamiento: evaluar si un checkpoint intermedio ya captura la mayor parte de la habilidad o si el rendimiento sigue creciendo hasta el paso 5.210.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split seen) | 128 episodios, 50 pasos, temperatura 0,4, semillas 1000+ | 76,6 % de exito (paso 2.500 de 5.210) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 8-10 GB para secuencias de hasta 4.096 tokens.
- VRAM estimada en cuantizacion 8 bits: unos 3,5 GB de pesos; en 4 bits, unos 2 GB.
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento o evaluacion a gran escala; RTX 4090, RTX 3090, A10G y L4 son suficientes para inferencia.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 con cuantizacion 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversion a GGUF), transformers con `device_map="auto"`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (seen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRmemo (este) | 3,21 B | 4.096 | 76,6 % (paso 2.500) | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128 K | no disponible | llama3.2 | Hugging Face |
| Alternativas especificas de ALFWorld | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados comparables de otros ajustes finos de ALFWorld en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: las pesas corresponden al paso 2.500 de 5.210, no al modelo final; el rendimiento puede no ser representativo del resultado completo del entrenamiento.
- Dominio muy restringido: entrenado exclusivamente para tareas de hogar de ALFWorld; el rendimiento fuera de ese entorno sera previsiblemente pobre.
- Sin estado del optimizador: el repo no incluye el optimizador, por lo que no se puede reanudar el entrenamiento exactamente desde este punto sin reconstruirlo.
- Licencia llama3.2: uso comercial permitido bajo los terminos de la Llama 3.2 Community License, con obligaciones de atribucion ("Built with Llama") y restricciones de uso aceptable.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar acciones o estados del entorno no observados; en ALFWorld esto se traduce en comandos invalidos.
- Idiomas: no se declara soporte multilingue especifico; el ajuste se realizo sobre datos en ingles.
- Sesgos: no documentados en la model card; se heredan los del modelo base sin evaluacion adicional.
- Sin datos de benchmarks generales: no hay evidencia publicada de rendimiento en MMLU, HumanEval u otras tareas fuera de ALFWorld.
- Reproducibilidad: la model card referencia el repositorio `imagined-experience` y los documentos `report/DESIGN.md`, `report/DECISIONS.md` (D-107, D-108) y `HF_UPLOAD.md` para los detalles completos de la receta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.2500.5210
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de experiencias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
