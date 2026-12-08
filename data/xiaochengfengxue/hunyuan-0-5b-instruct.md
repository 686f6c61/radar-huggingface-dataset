# xiaochengfengxue/Hunyuan-0.5B-Instruct

## Resumen

Hunyuan-0.5B-Instruct es la variante de instrucciones del modelo denso mas pequeno de la familia Hunyuan de Tencent, con 539 millones de parametros totales. Forma parte de una serie de modelos densos (0.5B, 1.8B, 4B y 7B) publicada por Tencent en julio de 2025, disenada para cubrir desde despliegues en dispositivos de borde hasta sistemas de produccion de alta concurrencia. El modelo se distribuye como un fine-tune del checkpoint base `tencent/Hunyuan-0.5B-Pretrain` y emplea la arquitectura `hunyuan_v1_dense` implementada en la libreria Transformers.

La propuesta de valor de esta variante radica en combinar un tamano muy reducido con capacidades que en modelos de su escala son poco habituales: soporte de razonamiento hibrido (modos de pensamiento rapido y lento), una ventana de contexto nativa de 256K tokens, optimizacion para tareas de agente y compatibilidad con multiples formatos de cuantizacion. Segun la model card, estos modelos adoptan estrategias de entrenamiento similares a las de Hunyuan-A13B, heredando sus caracteristicas de rendimiento.

Este repositorio concreto (`xiaochengfengxue/Hunyuan-0.5B-Instruct`) es una redistribucion del modelo oficial de Tencent, con cero descargas y cero likes en el momento de la consulta, lo que sugiere que se trata de una copia no oficial. Para uso en produccion conviene acudir al repositorio oficial de Tencent, ya que la licencia de esta copia no esta declarada de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`hunyuan_v1_dense`), con Grouped Query Attention (GQA) |
| Parametros totales | 539.010.048 (~0.54B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256K tokens (nativo, segun model card) |
| Tipos de cuantizacion | Multiples formatos soportados segun model card; no se detallan los esquemas concretos |
| Idiomas soportados | no disponible (la model card menciona evaluaciones en chino e ingles, sin lista oficial) |
| Licencia | no disponible en este repositorio (la model card enlaza a la licencia del repo oficial de Tencent) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 1.1 GB |
| Modelo base | tencent/Hunyuan-0.5B-Pretrain |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer denso con atencion de tipo Grouped Query Attention (GQA), una eleccion que reduce el coste de memoria de la cache KV y mejora el throughput en inferencia. La model card indica que la familia Hunyuan densa se entreno con estrategias similares a las de Hunyuan-A13B, aunque no se detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en esta variante de 0.5B.

Entre las innovaciones tecnicas declaradas destacan el soporte de razonamiento hibrido (pensamiento rapido y lento seleccionable), la ventana de contexto nativa de 256K tokens y la optimizacion especifica para tareas de agente. No se especifica en la informacion disponible si emplea decodificacion especulativa, atencion lineal u otras tecnicas de aceleracion mas alla de GQA. Los benchmarks publicados por Tencent se evaluaron con backend TRT-LLM.

## Capacidades

- Generacion de texto conversacional y respuesta a instrucciones en modo chat.
- Razonamiento hibrido: modos de pensamiento rapido y lento seleccionables por el usuario.
- Razonamiento matematico (AIME, MATH) y cientifico (GPQA-Diamond, OlympiadBench).
- Generacion de codigo (LiveCodeBench, FullStackBench) y tareas de completado.
- Razonamiento logico y multi-paso (BBH, DROP, ZebraLogic).
- Seguimiento de instrucciones (IF-Eval, SysBench).
- Capacidades de agente: tool calling y function calling, evaluadas en BFCL v3, tau-Bench, ComplexFuncBench y C3-Bench.
- Comprension de contexto ultralargo gracias a la ventana de 256K tokens.
- Capacidades multilingues: la model card reporta evaluaciones en chino (Chinese SimpleQA) e ingles, sin lista oficial de idiomas.

## Casos de uso

- Clasificacion y enrutamiento de intenciones en produccion: con 0.5B parametros puede ejecutarse en CPU o GPU de gama baja para tareas de etiquetado y triaje de tickets, liberando modelos mayores para consultas complejas.
- Atencion al cliente automatizada en dispositivos de borde: su tamano permite desplegarlo en entornos con recursos limitados manteniendo conversaciones multi-turno, aunque la calidad conversacional sera inferior a la de variantes mayores de la familia.
- Extraccion de informacion de documentos largos: la ventana de 256K tokens permite procesar contratos, informes o expedientes extensos en una sola pasada sin fragmentacion.
- Agentes con tool calling en pipelines ligeros: su soporte de function calling (evaluado en BFCL v3 con 49.8) lo hace util para orquestar APIs en flujos automatizados donde el coste por token es critico.
- Generacion de codigo asistida en entornos con restricciones de memoria: adecuado para autocompletado o generacion de snippets en IDE, no para tareas de ingenieria compleja dado su rendimiento en LiveCodeBench (11.1).
- Filtrado y preprocesado de datos a gran escala: util como modelo de primera etapa para deduplicacion semantica, resumen o clasificacion antes de pasar a modelos mayores.
- Prototipado rapido y experimentacion: su reducido peso (1.1 GB en safetensors) permite iterar en portatiles y estaciones de trabajo sin GPU dedicada de gama alta.

## Benchmarks y rendimiento

Resultados publicados en la model card para la variante Instruct de 0.5B, comparada con las variantes mayores de la misma familia:

| Benchmark | 0.5B-Instruct | 1.8B-Instruct | 4B-Instruct | 7B-Instruct |
|---|---|---|---|---|
| AIME 2024 | 17.2 | 56.7 | 78.3 | 81.1 |
| AIME 2025 | 20 | 53.9 | 66.5 | 75.3 |
| MATH | 48.5 | 86 | 92.6 | 93.7 |
| GPQA-Diamond | 23.3 | 47.2 | 61.1 | 60.1 |
| OlympiadBench | 29.6 | 63.4 | 73.1 | 76.5 |
| LiveCodeBench | 11.1 | 31.5 | 49.4 | 57 |
| FullStackBench | 20.9 | 42 | 54.6 | 56.3 |
| BBH | 40.3 | 64.6 | 83 | 87.8 |
| DROP | 52.8 | 76.7 | 78.2 | 85.9 |
| ZebraLogic | 34.5 | 74.6 | 83.5 | 85.1 |
| IF-Eval | 49.7 | 67.6 | 76.6 | 79.3 |
| SysBench | 28.1 | 55.5 | 68 | 72.7 |
| BFCL v3 | 49.8 | 58.3 | 67.9 | no disponible |
| tau-Bench | 14.4 | 18.2 | 30.1 | no disponible |
| ComplexFuncBench | 13.9 | 22.3 | no disponible | no disponible |
| C3-Bench | 45.3 | 54.6 | no disponible | no disponible |

Ademas, la model card incluye resultados de los checkpoints base (Pretrain) para contexto:

| Benchmark | 0.5B-Pretrain | 1.8B-Pretrain | 4B-Pretrain | 7B-Pretrain |
|---|---|---|---|---|
| MMLU | 54.02 | 64.62 | 74.01 | 79.82 |
| MMLU-Pro | 31.15 | 38.65 | 51.91 | 57.79 |
| GSM8K | 55.64 | 77.26 | 87.49 | 88.25 |
| MATH | 42.95 | 62.85 | 72.25 | 74.85 |
| MBPP | 43.38 | 66.14 | 76.46 | 76.19 |
| EvalPlus | 39.71 | 60.67 | 67.76 | 66.96 |
| BBH | 45.92 | 74.32 | 75.17 | 82.95 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1.1 GB solo para pesos, mas cache KV y overhead del runtime; en la practica, entre 2 y 3 GB para secuencias cortas.
- En cuantizacion de 8 bits: en torno a 0.6 GB de pesos; en 4 bits: aproximadamente 0.3 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4060, RTX 4090) e incluso puede ejecutarse en CPU con llama.cpp u Ollama.
- La ventana de 256K tokens incrementa significativamente el consumo de memoria de la cache KV; para contextos muy largos se recomienda GQA-aware KV cache o cuantizacion de la cache.
- Opciones de despliegue: Transformers (libreria nativa), vLLM, TensorRT-LLM (backend usado para los benchmarks), llama.cpp, Ollama y TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hunyuan-0.5B-Instruct | 0.54B | 256K | no disponible en este repo | Hugging Face, ModelScope |
| Qwen2.5-0.5B-Instruct | ~0.49B | 32K (128K con RoPE scaling) | Apache 2.0 | Hugging Face, ModelScope |
| SmolLM2-360M-Instruct | ~0.36B | 32K | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | ~1.24B | 128K | Llama 3.2 Community License | Hugging Face |

La ventaja diferencial de Hunyuan-0.5B-Instruct frente a sus competidores directos es la ventana de contexto de 256K tokens y el soporte de razonamiento hibrido, capacidades poco frecuentes en modelos de menos de 1B parametros. En contrapartida, su licencia no esta claramente declarada en este repositorio y sus resultados en tareas de codigo y matematicas complejas quedan por debajo de modelos de mayor tamano.

## Limitaciones y advertencias

- Rendimiento limitado en tareas de razonamiento complejo: AIME 2024 de 17.2 y LiveCodeBench de 11.1 indican que no es adecuado para problemas matematicos o de codigo de alta dificultad.
- Riesgo de alucinacion elevado en preguntas factuales: simpleQA de 2.38 en el modelo base y Chinese SimpleQA de 12.51 reflejan una fiabilidad baja en conocimiento factual.
- La ventana de 256K tokens, aunque declarada como nativa, puede degradar la calidad en el extremo superior del contexto; conviene validar en el caso de uso concreto.
- Licencia no declarada en este repositorio: para uso comercial debe consultarse la licencia del repositorio oficial de Tencent antes de desplegar.
- Este repositorio parece una redistribucion no oficial (cero descargas, cero likes, autor distinto de Tencent); se recomienda usar el checkpoint oficial `tencent/Hunyuan-0.5B-Instruct`.
- Idiomas soportados no documentados oficialmente; las evaluaciones se centran en chino e ingles.
- Capacidad de agente limitada en comparacion con modelos mayores: tau-Bench de 14.4 y ComplexFuncBench de 13.9 sugieren dificultades en flujos multi-paso complejos.
- No se dispone de informacion sobre sesgos especificos ni sobre el proceso de alineacion aplicado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xiaochengfengxue/Hunyuan-0.5B-Instruct
- Modelo base: https://huggingface.co/tencent/Hunyuan-0.5B-Pretrain
- Repositorio oficial en ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hunyuan-0.5B-Instruct
- GitHub oficial: https://github.com/Tencent-Hunyuan/Hunyuan-0.5B-Instruct
- Licencia (repo oficial): https://github.com/Tencent-Hunyuan/Hunyuan-0.5B-Instruct/blob/main/LICENSE
- AngelSlim (herramientas de cuantizacion): https://github.com/Tencent/AngelSlim/tree/main
- Web oficial de Hunyuan: https://hunyuan.tencent.com
- API de Hunyuan: https://cloud.tencent.com/product/hunyuan
- Demo: https://hunyuan.tencent.com/
- Discord: https://discord.gg/bsPcMEtV7v
- cnb.cool: https://cnb.cool/tencent/hunyuan/Hunyuan-0.5B-Instruct
