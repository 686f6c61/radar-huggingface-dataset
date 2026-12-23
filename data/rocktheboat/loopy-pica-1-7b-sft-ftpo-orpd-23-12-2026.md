# RockTheBoat/loopy-pica-1.7B-SFT-FTPO-ORPD-23-12-2026

## Resumen

Loopy Pica 1.7B SFT FTPO ORPD 23-12-2026 es un ajuste fino de tipo *reasoning-only* del modelo base LFM3-1.7B-Base de LiquidAI, publicado por el usuario RockTheBoat en Hugging Face. El modelo se entrena en aproximadamente 3,43 mil millones de tokens, con una mezcla mayoritariamente en ingles y una porcion significativa probablemente en chino, segun la propia model card del autor.

La ficha tecnica combina tres fases de entrenamiento: 2,5 mil millones de tokens unicos de SFT, tres epocas de FTPO (0,292 millones de tokens) y una epoca de ORPD usando como profesor a LiquidAI/LFM3-1.7B sobre unos 70 millones de tokens. La propuesta es un modelo pequeno (1.728.801.536 parametros) orientado a generar cadenas de razonamiento antes de responder, con resultados destacados en IFEval y ARC en la evaluacion publicada por el autor.

Su relevancia practica radica en que demuestra que un modelo de menos de 2.000 millones de parametros puede alcanzar puntuaciones altas en tareas de instruccion y razonamiento cuando se somete a un pipeline de SFT + FTPO + destilacion ORPD, con un coste de inferencia muy bajo y compatible con GPU de consumo. La licencia no esta declarada en la informacion disponible, lo que supone una advertencia importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (familia LiquidAI LFM3, tag `lfm3`, con `custom_code` en el Hub) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 3,5 GB) |
| Idiomas soportados | principalmente ingles; porcion significativa probablemente en chino |
| Licencia | no disponible |
| Formato de pesos | safetensors (requiere `trust_remote_code` por `custom_code`) |

## Arquitectura y entrenamiento

El modelo parte de LFM3-1.7B-Base de LiquidAI. La etiqueta `lfm3` del Hub y la dependencia de `custom_code` indican que se trata de una arquitectura propia de la familia LFM3, no de un transformer estandar, aunque la informacion disponible no detalla la composicion interna exacta (atencion, capas hibridas, etc.). El pipeline de ajuste consta de tres etapas segun la model card: un SFT sobre 2,5 mil millones de tokens unicos, tres epocas de FTPO sobre 0,292 millones de tokens y una epoca de ORPD con el modelo LiquidAI/LFM3-1.7B como profesor sobre unos 70 millones de tokens. El total de tokens de entrenamiento ronda los 3,43 mil millones.

ORPD (On-policy Reasoning Preference Distillation, segun la nomenclatura del autor) se presenta como una senal de entrenamiento muy densa: en lugar de recompensas dispersas, se destila el comportamiento del modelo profesor en la propia distribucion de politicas del estudiante. El resultado es un modelo *reasoning-only*, es decir, disenado para producir cadenas de razonamiento antes de la respuesta final, con ajustes de muestreo recomendados por el autor (temperatura 0,7, top-p 0,95, top-k 40, penalizacion por repeticion 1,05, hasta 40.000 tokens de generacion y un presupuesto de razonamiento de 38.975 tokens para GPQA).

## Capacidades

- Generacion de texto en ingles con soporte parcial de chino.
- Razonamiento explicito en modo *thinking*: el modelo genera una cadena de razonamiento antes de la respuesta final, con presupuestos de tokens configurables.
- Seguimiento de instrucciones complejas (IFEval Prompt e Instruction, en variantes Strict y Loose).
- Razonamiento cientifico y de sentido comun (ARC-C, ARC-E, GPQA).
- Evaluacion directa por log-likelihood sin generacion de razonamiento (Fabryka.ai CodeSOTA, segun la model card).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- **Asistentes de razonamiento en local**: el modelo cabe en GPU de consumo y puede ejecutarse con presupuestos de razonamiento ajustables, lo que permite desplegar un asistente que explica su razonamiento paso a paso sin depender de la nube.
- **Evaluacion de instrucciones en pipelines internos**: con puntuaciones IFEval superiores al 90 % en Strict y casi el 94 % en Loose, es adecuado para validar o filtrar respuestas generadas por otros modelos en tareas de seguimiento de instrucciones.
- **Razonamiento cientifico de nivel medio**: GPQA en torno al 51 % lo situa como candidato para asistencia en preguntas de fisica, quimica y biologia de nivel universitario cuando no se requiere maxima precision.
- **Generacion de cadenas de razonamiento para destilacion**: al ser *reasoning-only*, puede usarse como generador de trazas de razonamiento para entrenar modelos mas pequenos o para construir datasets de preferencias.
- **Prototipado de agentes con presupuesto de tokens**: el control explicito del presupuesto de razonamiento (hasta casi 39.000 tokens en GPQA) permite disenar agentes que gasten mas computo en problemas dificiles y menos en los faciles.
- **Investigacion en tecnicas ORPD y FTPO**: el modelo sirve como referencia reproducible de un pipeline SFT + FTPO + destilacion on-policy sobre un modelo de ~1,7B, util para comparar tecnicas de alineacion en modelos pequenos.
- **Clasificacion y respuesta con log-likelihood**: la evaluacion directa sin generacion de razonamiento (CodeSOTA) sugiere que el modelo puede usarse para scoring de candidatos en tareas de seleccion multiple.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, con razonamiento activado y los ajustes de muestreo indicados (temperatura 0,7, top-p 0,95, top-k 40, penalizacion 1,05, maximo 40.000 tokens, una muestra por pregunta):

| Benchmark | Puntuacion |
|---|---:|
| IFEval Prompt Strict | 90,20 % |
| IFEval Instruction Strict | 92,93 % |
| IFEval Prompt Loose | 91,31 % |
| IFEval Instruction Loose | 93,88 % |
| ARC-C Strict Accuracy | 71,67 % |
| ARC-C Accuracy | 89,68 % |
| ARC-E Strict Accuracy | 83,54 % |
| ARC-E Accuracy | 95,16 % |
| GPQA | 51,01 % |

La model card menciona tambien evaluaciones sin razonamiento mediante evaluacion directa de log-likelihood con Fabryka.ai CodeSOTA, pero no se incluyen puntuaciones numericas para esas evaluaciones en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: con 1.728.801.536 parametros, en FP16/BF16 se necesitan aproximadamente 3,5 GB solo para pesos, mas overhead de activaciones y KV cache; en cuantizacion de 8 bits, alrededor de 1,8 GB; en 4 bits, en torno a 1 GB. Los tipos de cuantizacion soportados no estan documentados.
- **GPU recomendadas**: cualquier GPU con al menos 8 GB de VRAM puede ejecutar el modelo en BF16 con contexto moderado; una RTX 4090 o A100/H100 permiten contextos largos y mayor concurrencia.
- **GPU de consumo**: si, cabe en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares en BF16; en GPUs de 6-8 GB sera necesario cuantizar.
- **Opciones de despliegue**: al requerir `custom_code` y la arquitectura LFM3, el soporte en vLLM, llama.cpp, Ollama o TGI no esta confirmado en la informacion disponible; la via segura es `transformers` con `trust_remote_code=True`.
- **Latencia y throughput**: no disponibles. La model card indica que las evaluaciones se ejecutaron con concurrencia 198 y hasta 40.000 tokens de generacion, lo que sugiere despliegues con batching alto, pero no se publican cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loopy Pica 1.7B SFT FTPO ORPD | 1,73B | no disponible | Si (thinking) | no disponible | Hugging Face, `custom_code` |
| LiquidAI/LFM3-1.7B (profesor) | ~1,7B | no disponible | no disponible | no disponible | Hugging Face |
| LFM3-1.7B-Base | ~1,7B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa. La unica referencia directa es que el modelo se destilo a partir de LiquidAI/LFM3-1.7B, que actua como profesor en la fase ORPD.

## Limitaciones y advertencias

- **Licencia no declarada**: la model card y los metadatos del Hub no especifican licencia, lo que impide asumir permisos de uso comercial. Es imprescindible contactar con el autor antes de cualquier despliegue en produccion.
- **Idiomas**: el entrenamiento es principalmente en ingles, con una porcion significativa probablemente en chino; el rendimiento en castellano no esta evaluado y previsiblemente sera inferior.
- **Riesgo de alucinacion**: como todo modelo de razonamiento, puede generar cadenas plausibles pero incorrectas; GPQA al 51 % indica que en preguntas cientificas de alta dificultad aun comete errores sustanciales.
- **Modo reasoning-only**: el modelo esta disenado para razonar antes de responder; usarlo sin razonamiento puede degradar el rendimiento, y usarlo con razonamiento implica coste de generacion elevado (hasta 40.000 tokens).
- **Sesgos**: no se documentan analisis de sesgo; la mezcla de datos en ingles y chino puede introducir sesgos culturales y linguisticos.
- **Dependencia de `custom_code`**: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor y anade riesgo de seguridad en entornos de produccion.
- **Soporte de ecosistema incierto**: no hay confirmacion de integracion con vLLM, llama.cpp, Ollama o TGI, lo que limita las opciones de despliegue optimizado.
- **Contexto no documentado**: no se indica la longitud maxima de contexto, un dato critico para planificar aplicaciones con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/loopy-pica-1.7B-SFT-FTPO-ORPD-23-12-2026
- Modelo profesor: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/RockTheBoat/po_ptokach_2b
- Dataset de entrenamiento: https://huggingface.co/datasets/RockTheBoat/po_ptokach_500m
- Fabryka.ai CodeSOTA (mencionado en la model card, sin URL en la informacion disponible)
