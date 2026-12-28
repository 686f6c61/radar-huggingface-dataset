# Pi-y/DuetQ-N-Qwen3-14B-Base-W2A16

## Resumen

DuetQ-N · Qwen3-14B-Base · W2A16 es una versión cuantizada a 2 bits del modelo base Qwen3-14B-Base, publicada por el autor Pi-y dentro de la familia de métodos DuetQ. El modelo reduce el peso de los 27,508 GiB en FP16 originales a 5,990 GiB, una compresión de 4,59×, manteniendo las activaciones en FP16 (esquema W2A16) y empleando un codebook no uniforme por cada canal de salida. Cuantiza 280 proyecciones de atención y MLP; embeddings, parámetros de normalización y cabeza de modelado del lenguaje permanecen en FP16.

Su relevancia radica en que demuestra que la cuantización a 2 bits con codebooks aprendidos por canal y rotaciones SpinQuant mantiene un rendimiento utilizable en tareas zero-shot: obtiene una media de 71,97 % en seis tareas frente al 77,62 % del FP16 original, mientras que enfoques como GPTQ colapsan a 36,44 % en el mismo régimen. El modelo está pensado para completado de texto (text completion), no como modelo instruct, y se distribuye bajo licencia Apache 2.0 con el tokenizer, los pesos de inferencia y un loader de referencia incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-14B-Base) con pesos cuantizados W2A16 por canal |
| Parametros totales | 14B (modelo base); 280 proyecciones de atencion y MLP cuantizadas a 2 bits |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | W2A16 por canal (2 bits en pesos, FP16 en activaciones); variantes G128 y W3A16 G128 disponibles por separado |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo `duetq.safetensors`, 6.432.317.416 bytes); exportacion opcional a FP16 en 8 shards densos |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-14B-Base, un transformer denso de 14.000 millones de parámetros. Sobre ese base, DuetQ-N aplica cuantizacion W2A16: cada proyeccion de atencion y MLP se representa con pesos de 2 bits indexados contra un codebook no uniforme asignado a cada canal de salida, mientras que las activaciones se mantienen en FP16. Las rotaciones SpinQuant aprendidas ya estan plegadas en los pesos, y el loader incluido aplica una transformada de Hadamard residual antes de cada proyeccion down del MLP. Este paso es imprescindible: un cargador estandar de Transformers lo omitiria y produciria resultados incorrectos.

No se informa de un entrenamiento desde cero, sino de un proceso de calibracion y cuantizacion post-entrenamiento. Segun la model card, todos los metodos comparados usaron las mismas 128 secuencias de calibracion de C4 de 2.048 tokens. DuetQ-N optimiza los niveles del codebook de forma independiente por canal, a diferencia de DuetQ-A, que emplea niveles equiespaciados. No se detallan volumen total de tokens de entrenamiento original del base, composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo Qwen3-14B-Base original y no se incluyen en la informacion disponible.

## Capacidades

- Generacion de texto y completado de texto (text completion); el modelo no es una variante instruct.
- Razonamiento y conocimiento general evaluado en tareas zero-shot: ARC-Easy, ARC-Challenge, HellaSwag, PIQA, WinoGrande y BoolQ.
- Evaluacion de perplejidad en dominios de texto general (WikiText-2 y C4).
- No se declara soporte de tool calling ni function calling en la informacion disponible.
- No se declara soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se declaran capacidades de vision, audio ni modo thinking.

## Casos de uso

- Completado de texto en produccion con presupuesto de memoria reducido: el modelo ocupa 5,99 GiB en lugar de 27,5 GiB, lo que permite desplegarlo en GPUs de 24 GiB o en configuraciones multi-GPU modestas para tareas de autocompletado y generacion de texto general.
- Evaluacion de tecnicas de cuantizacion extrema: sirve como referencia reproducible para investigar el impacto de W2A16 frente a W3A16 o esquemas G128, con scripts de evaluacion incluidos (`evaluate_qwen.py`) y ventanas C4 fijas documentadas.
- Investigacion academica sobre compresion de modelos: permite comparar codebooks no uniformes por canal (DuetQ-N) con niveles equiespaciados (DuetQ-A) y con metodos como GPTQ, SignRound, ResComp o ADMM-Q bajo el mismo protocolo de calibracion.
- Prototipado en entornos con VRAM limitada: el loader `unpack.load_model` con `device="auto"` reparte bloques entre dos GPUs de 24 GiB (18 y 22 bloques respectivamente), facilitando pruebas en estaciones de trabajo sin aceleradores de 80 GiB.
- Generacion de texto en pipelines offline o batch: al ser un modelo de completado, encaja en tareas de generacion masiva de texto, aumento de datos o scoring de perplejidad sin necesidad de plantillas de chat.
- Exportacion a FP16 para analisis posterior: `unpack.py` permite expandir los pesos a 8 shards densos en disco (29 GiB libres) para inspeccionar los valores cuantizados o integrarlos en herramientas que no soporten el formato empaquetado.

## Benchmarks y rendimiento

| Setting | Pesos (GiB) | Compresion | WikiText-2 PPL ↓ | C4 PPL ↓ | Media seis tareas (%) ↑ |
|:--|--:|--:|--:|--:|--:|
| Original FP16 | 27,508 | 1,00× | 6,381 | 9,784 | 77,62 |
| W2A16 por canal (incluido) | 5,990 | 4,59× | 9,218 | 13,120 | 71,97 |
| W2A16 G128 | 6,744 | 4,08× | 8,670 | 12,552 | 72,42 |
| W3A16 G128 | 9,051 | 3,04× | 6,701 | 10,161 | 77,62 |

Precision individual por tarea (%, zero-shot):

| Setting | ARC-E | ARC-C | HellaSwag | PIQA | WinoGrande | BoolQ |
|:--|--:|--:|--:|--:|--:|--:|
| Original FP16 | 81,99 | 59,22 | 81,45 | 81,99 | 74,35 | 86,76 |
| W2A16 por canal | 79,17 | 52,13 | 70,16 | 78,13 | 71,03 | 81,19 |
| W2A16 G128 | 80,13 | 53,33 | 71,70 | 79,00 | 72,61 | 77,77 |
| W3A16 G128 | 83,50 | 60,49 | 79,93 | 81,28 | 74,74 | 85,78 |

Comparativa de metodos en W2A16 por canal:

| Metodo | WikiText-2 PPL ↓ | C4 PPL ↓ | Media seis tareas (%) ↑ |
|:--|--:|--:|--:|
| GPTQ | 6908,690 | 1263,197 | 36,44 |
| ResComp | 13,113 | 15,676 | 63,84 |
| ADMM-Q | 11,020 | 13,879 | 65,93 |
| SignRound | 33,169 | 29,210 | 54,34 |
| DuetQ-A | 9,242 | 13,267 | 71,72 |
| GuidedQuant + LNQ | 10,076 | 13,976 | 68,70 |
| DuetQ-N | 9,218 | 13,120 | 71,97 |

## Requisitos de hardware

- VRAM estimada: 5,990 GiB de pesos en el formato empaquetado, mas buffers de runtime; el autor recomienda dos GPUs de 24 GiB o una GPU con espacio suficiente para el modelo en FP16 expandido en memoria (27,51 GiB de pesos mas buffers).
- GPUs recomendadas: dos RTX 3090/4090 de 24 GiB (reparto automatico de 18 y 22 bloques), o una A100/H100 de 40-80 GiB.
- Cabida en consumer GPU: si, en el formato empaquetado cabe en una unica GPU de 24 GiB con margen para buffers, aunque el loader de referencia expande en memoria; con dos GPUs de 24 GiB el reparto automatico esta soportado.
- Opciones de despliegue: loader de referencia `unpack.load_model` con PyTorch 2.5.1 + CUDA 12.4, Transformers 4.57.6, tokenizers 0.22.2, safetensors 0.4.5 y accelerate 1.10.1. La extension `fast-hadamard-transform` acelera la transformada en CUDA cuando esta disponible. No se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor advierte de que las diferencias de hardware y backend pueden afectar a los ultimos digitos de las metricas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (seis tareas / PPL) | Licencia | Disponibilidad |
|:--|:--|:--|:--|:--|:--|
| DuetQ-N Qwen3-14B-Base W2A16 | 14B (2 bits) | No disponible | 71,97 % / 9,218 WT-2 | Apache 2.0 | Hugging Face (Pi-y) |
| DuetQ-N Qwen3-14B-Base W3A16 G128 | 14B (3 bits, G128) | No disponible | 77,62 % / 6,701 WT-2 | Apache 2.0 | Hugging Face (Pi-y) |
| DuetQ-A Qwen3-14B-Base W2A16 | 14B (2 bits) | No disponible | 71,72 % / 9,242 WT-2 | No disponible | Solo datos de la tabla comparativa |
| Qwen3-14B-Base FP16 | 14B | No disponible | 77,62 % / 6,381 WT-2 | Apache 2.0 | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Degradacion medible frente a FP16: la media de seis tareas cae de 77,62 % a 71,97 % y la perplejidad en C4 sube de 9,784 a 13,120; HellaSwag es la tarea mas afectada (81,45 % a 70,16 %).
- No es un modelo instruct: es una variante de Qwen3-14B-Base pensada para completado de texto, sin ajuste conversacional declarado, pese a la etiqueta `conversational` en los metadatos.
- El loader de referencia es obligatorio: usar un cargador estandar de Transformers omite la transformada de Hadamard residual antes de las proyecciones down del MLP y produce resultados incorrectos. Las rotaciones SpinQuant ya estan plegadas y no deben aplicarse de nuevo.
- La expansion a FP16 preserva los valores cuantizados y no recupera los pesos originales del modelo pre-entrenado.
- No se documentan sesgos conocidos, capacidades multilingues ni riesgos de alucinacion especificos en la informacion disponible; al tratarse de un modelo de completado, el riesgo de generacion de texto no fiable es consustancial al uso.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3-14B-Base y conviene verificar las condiciones del modelo base.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; se trata de una publicacion reciente (28 de diciembre de 2026) sin validacion externa de la comunidad.
- El repositorio ocupa 6,4 GB; la carga en memoria con el loader de referencia expande los pesos y requiere planificar la VRAM en consecuencia.

## Enlaces

- [Hugging Face: Pi-y/DuetQ-N-Qwen3-14B-Base-W2A16](https://huggingface.co/Pi-y/DuetQ-N-Qwen3-14B-Base-W2A16)
- [Modelo base: Qwen/Qwen3-14B-Base](https://huggingface.co/Qwen/Qwen3-14B-Base/tree/0b0bd3732e2c374d483664439ea334928b65f304)
- [Variante W3A16 G128: Pi-y/DuetQ-N-Qwen3-14B-Base-W3A16-G128](https://huggingface.co/Pi-y/DuetQ-N-Qwen3-14B-Base-W3A16-G128)
- [SpinQuant (rotaciones aprendidas)](https://github.com/facebookresearch/SpinQuant)
- [fast-hadamard-transform (Dao-AILab)](https://github.com/Dao-AILab/fast-hadamard-transform)
- [EleutherAI LM Evaluation Harness](https://github.com/EleutherAI/lm-evaluation-harness)
