# Yuukitake/Fukidashi-Gemma4-E4B-VI

## Resumen
Fukidashi-Gemma4-E4B-VI es un ajuste fino de tipo LoRA sobre `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic`, un derivado sin censura de Gemma 4 E4B de Google. Lo publica Yuukitake en Hugging Face y esta orientado a una tarea muy concreta: la traduccion EN/JA a vietnamita de dialogos de manga y doujinshi, incluyendo registro explicito R18 y jerga natural de scanlation. Se distribuye fundamentalmente como un GGUF `Q4_K_M` de 4.94 GiB listo para `llama.cpp`.

El modelo parte de un transformer de la familia Gemma 4 con aproximadamente 7.463 millones de parametros totales segun los metadatos del Hub, y ha sido entrenado con 4.438 pares de dialogo curados con QLoRA de 4 bits (`r=16`, `alpha=32`). El caso de uso principal es la integracion dentro de Fukidashi, un MCP de localizacion de manga, por lo que la ficha resulta relevante para desarrolladores que construyen herramientas de traduccion asistida con requisitos especificos de registro, uso de pronombres y robustez frente a ruido de OCR, SFX y tartamudeo.

El punto diferenciador es la especializacion: un modelo pequeno que cabe en GPUs de 6 GB y que resuelve de forma fiable un nicho concreto (traduccion de bongos de dialogo con control de pronombres mediante etiquetas `Lore:`), en lugar de ofrecer cobertura generalista. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 4 (base Gemma 4 E4B) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M`; adaptador LoRA PEFT en `tar.gz` |
| Idiomas soportados | vietnamita (vi), ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`llama.cpp`) y adaptador PEFT LoRA separado |

## Arquitectura y entrenamiento
El modelo parte de `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic`, derivado de `google/gemma-4-E4B-it`. No se publican detalles sobre la arquitectura interna del base mas alla de su pertenencia a la familia Gemma 4, ni sobre el numero total de tokens de preentrenamiento o el proceso de alineacion del modelo original (RLHF, DPO, etc.).

El ajuste fino se realizo con QLoRA de 4 bits con los hiperparametros `r=16`, `alpha=32`, `lr=1.2e-4`, 1 epoca y 278 pasos, sin ningun `nan_skip`. La perdida se calculo solo sobre el turno del asistente, en `fp32` y con mascara. El conjunto de entrenamiento consta de 4.438 pares curados de dialogo EN/JA a VI, con jerga natural de scanlation vietnamita, registro R18 explicito, etiquetas `Lore:` que fijan el par de pronombres, resiliencia frente a tartamudeos, SFX y ruido de OCR, y deduplicacion frente a los conjuntos de validacion y evaluacion. La perdida de validacion bajo de 2,5254 a 0,8820. Como resultado del pipeline se publican un GGUF fusionado y cuantizado (`Q4_K_M`, 5.302.285.408 bytes) y un adaptador LoRA PEFT independiente (134.783.781 bytes).

## Capacidades
- Traduccion de texto de ingles y japones a vietnamita en el dominio del manga y el doujinshi.
- Generacion de dialogos cortos con longitud adecuada para bongos de conversacion.
- Control de registro y pronombres mediante etiquetas `Lore:` en el prompt (por ejemplo, pares `chị/em`, `anh/em`, `mày/tao`).
- Tolerancia a ruido tipico de OCR, efectos de sonido y tartamudeos en la longitud de entrada.
- Modelo sin censura: genera contenido sexual explicito cuando el prompt lo pide, con lexico R18 natural en vietnamita.
- Conversacional y compatible con `llama-server` y endpoints.
- Razonamiento extendido disponible mediante etiquetas think, aunque el autor recomienda desactivarlo (`enable_thinking=false`) para la tarea de traduccion.

## Casos de uso
- Localizacion automatizada de manga y doujinshi: el modelo se invoca con el prompt de sistema en vietnamita y una linea de dialogo por peticion, devolviendo traducciones listas para el bongo. La especializacion en jerga de scanlation y la robustez frene a ruido de OCR lo hacen adecuado para pipelines de localizacion en produccion.
- Integracion en Fukidashi u otras herramientas MCP: el repositorio incluye un adaptador LoRA y un GGUF listo para `llama-server`, de modo que el modelo se expone como endpoint HTTP y se consume desde un orquestador de localizacion.
- Traduccion de titulos japoneses con control de pronombres: mediante la etiqueta `Lore:` se fijan pares `anh/em`, `chị/em`, `mày/tao`, etc., lo que evita ambiguedades tipicas del japones en lenguas sin sistema honorifico equivalente.
- Curaduria de dialogos R18: el modelo genera sin autocensura, por lo que es util en flujos editoriales que necesitan traduccion literal con vocabulario explicito sin rodear de filtros.
- Procesamiento por lotes en GPU de gama baja: con unos 3,2 GB de VRAM en `llama.cpp` con offload puede ejecutarse en tarjetas de 6 GB como la GTX 1060 6GB y procesar capitulos completos.
- Fallback CPU sin GPU: en una CPU de 8 nucleos de Colab entrega entre 1,7 y 5,4 segundos por linea, lo que permite procesar volumen reducido sin infraestructura dedicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si aporta tres pruebas de humo cualitativas en `Q4_K_M` con `llama-server`:

| Prueba | Entrada | Salida | Tiempo CPU |
|---|---|---|---|
| EN, par `chị/em` | Linea en ingles con registro explicito | Traduccion en vietnamita natural | 5,4 s |
| JA, par `anh/em` | `中じゃなくて、お腹に出して…！` | `Đừng bắn vào trong nữa, bắn lên bụng đi...!` | 1,7 s |
| JA, par `mày/tao` | `ちっ…うるせぇな、いいから黙ってしゃぶれよ。` | `Chậc... Ồn ào quá, im mồm mà bú đi.` | 2,1 s |

La unica metrica cuantitativa disponible es la perdida de validacion durante el entrenamiento, que bajo de 2,5254 a 0,8820.

## Requisitos de hardware
- VRAM estimada: aproximadamente 3,2 GB con offload de GPU en `llama.cpp` para el GGUF `Q4_K_M`.
- GPU recomendadas: funciona en tarjetas consumer de 6 GB, como la GTX 1060 6GB. Para mayor rendimiento son razonables GPUs con 8-24 GB (RTX 3060, RTX 4090), aunque el cuello de botella es el tamano del modelo, no la capacidad de computo.
- Cabe en GPU consumer: si, especificamente en GPUs con 6 GB o mas.
- Opciones de despliegue: `llama.cpp` y `llama-server`, con la opcion `--jinja`; el GGUF es compatible con endpoints. Tambien se puede cargar el adaptador PEFT LoRA sobre el modelo base si se dispone de transformers con el base en formato PyTorch.
- Latencia y throughput: entre 1,7 y 5,4 segundos por linea en CPU de 8 nucleos (Colab). No hay mediciones publicadas en GPU.
- Ajustes recomendados por el autor: `temperature=0.3`, `top_p=0.9`, `repeat_penalty=1.12`, `--jinja` y `enable_thinking=false`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| Fukidashi-Gemma4-E4B-VI | 7.463.013.674 | no disponible | Apache 2.0 | Traduccion manga EN/JA a VI | GGUF y LoRA en HF |
| Gemma 4 E4B-it (Google) | misma familia, tamano equivalente | no disponible | no disponible en la informacion | Generalista multilingue | no disponible en la informacion |
| llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic | misma familia, tamano equivalente | no disponible | Apache 2.0 | Base sin censura, generalista | HF |
| No disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion disponible otros modelos de traduccion especializada JA/EN a vietnamita para manga con los que establecer una comparativa numerica.

## Limitaciones y advertencias
- El modelo esta especializado en traduccion de dialogos de manga; no se ha evaluado para generacion general, codigo, matematicas ni otras tareas, y el ajuste LoRA sobre 4.438 pares puede degradar capacidades heredadas del base.
- Riesgo de alucinacion: como cualquier modelo de lenguajes pequeno, puede inventar contenido o glosario fuera de su dominio. Conviene revisar el resultado en localizacion profesional.
- Contexto: no se especifica la longitud de contexto soportada. El entrenamiento se centra en dialogos cortos para bongos, por lo que no hay garantia de buen rendimiento con entradas muy largas.
- Sesgos: no hay informacion sobre evaluaciones de sesgo. El modelo hereda los sesgos del base y ademas ha sido ajustado con registro R18 y lexico explicito.
- Contenido explicito y sin censura: la model card solicita explicitamente `NO kiểm duyệt` y produce lenguaje sexual explicito. No es adecuado en entornos con politicas de contenido estrictas ni en atencion al usuario generalista.
- Licencia: se declara Apache 2.0 en la model card y en los metadatos del Hub, pero el modelo deriva de Gemma de Google; conviene verificar si los terminos del base imponen condiciones adicionales antes de uso comercial.
- Idiomas: aunque la tarjeta lista vi, en y ja, la salida y el ajuste estan orientados a vietnamita. Es probable que el rendimiento en otros pares linguisticos sea muy limitado.
- Estado del repositorio: el modelo tiene 0 descargas y 0 likes en el momento de redactar la ficha y fue creado el 25 de diciembre de 2026. Conviene validar la calidad de forma independiente antes de adoptarlo en produccion.
- Entrenamiento minimo: 1 epoca y 278 pasos; puede existir sobreajuste al estilo del conjunto de entrenamiento (jerga muy concreta) y dificultad para generalizar a estilos de traduccion formales.
- El GGUF y el adaptador LoRA se publican por separado; hay que asegurarse de que version se esta cargando para evitar mezclar pesos no correspondientes.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Yuukitake/Fukidashi-Gemma4-E4B-VI
- Modelo base: https://huggingface.co/llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic
- Herramienta Fukidashi MCP: https://github.com/Yuukitake/fukidashi-mcp
