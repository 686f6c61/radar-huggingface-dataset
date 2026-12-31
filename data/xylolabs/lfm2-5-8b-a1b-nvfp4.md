# Xylolabs/LFM2.5-8B-A1B-NVFP4

## Resumen
LFM2.5-8B-A1B-NVFP4 es una cuantizacion en NVFP4 (W4A16) del modelo LiquidAI/LFM2.5-8B-A1B, publicada por Xylolabs para su despliegue en vLLM. El modelo base es un MoE hibrido de la familia LFM2.5, disenado por Liquid AI para ejecucion on-device y orientado a asistentes personales con encadenamiento de tool calls. El checkpoint cuantizado reduce el peso de 2.178 matrices de atencion, convolucion, MLP y expertos a 4 bits, manteniendo en BF16 los embeddings (que actuan tambien como capa de salida), las convoluciones depthwise y los 22 routers de expertos.

La relevancia de esta version es practica: el modelo original ocupa 8.3B parametros totales con 1.5B activos, y la cuantizacion NVFP4 lo comprime a 5.14 GB de pesos, de modo que puede servirse en una GPU de 12 GB (el autor lo valida en una NVIDIA DGX Spark con vLLM 0.34.0). El compromiso de precision medido frente a BF16 es una divergencia KL media de 0.13217 y un 83.99% de acuerdo top-1 sobre ventanas de 512 tokens.

El modelo base es conversacional, de solo texto, con 24 capas (18 convoluciones de doble compuerta y 6 capas de atencion GQA), ventana de contexto de 128.000 tokens y entrenado con 38 billones de tokens. Esta ficha describe tanto la cuantizacion como las caracteristicas heredadas del modelo base, indicando cuando un dato procede solo de uno de los dos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida sobre `lfm2_moe`: 24 capas (18 convoluciones de doble compuerta + 6 GQA), 22 routers de expertos |
| Parametros totales | 8,3B (modelo base; recuento del repo sin verificar) |
| Parametros activos | 1,5B (modelo base) |
| Longitud de contexto | 128.000 tokens (modelo base); la cache KV para 32K ocupa 0,4 GB con esta cuantizacion |
| Tipos de cuantizacion | NVFP4 W4A16 (4 bits de pesos, 16 bits de activaciones); 2.178 matrices en 4 bits; embeddings, convoluciones depthwise y routers en BF16 |
| Idiomas soportados | Ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues y espanol (segun el modelo base) |
| Licencia | LFM Open License v1.0 (`other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors (transformers), compatible con vLLM mediante `--quantization modelopt_fp4` |

## Arquitectura y entrenamiento
El modelo base LFM2.5-8B-A1B es un transformer hibrido con mezcla de expertos: 24 capas en las que 18 son convoluciones de doble compuerta y 6 son capas de atencion con GQA (Grouped Query Attention). El checkpoint cuantizado conserva los 22 routers de expertos y las convoluciones depthwise en BF16, mientras que las matrices lineales de atencion, convolucion, MLP y expertos se almacenan en 4 bits. Segun el autor, usar tambien activaciones de 4 bits empeora la fidelidad (KL medio de 0.27155 frente a 0.13217, y perplejidad held-out de 34.4 frente a 31.9) a cambio de leer prompts largos 1,6 veces mas rapido (26.966 frente a 17.115 tokens por segundo) y generar un 11% mas despacio, por lo que se publica la variante weights-only.

El entrenamiento del modelo base comprende un presupuesto de 38 billones de tokens y una fase de aprendizaje por refuerzo tras el preentrenamiento; la model card original lo describe como "reasoning-tuned general-purpose model" y menciona encadenamiento de tool calls y seguimiento de instrucciones complejas. No se detalla en la informacion disponible la composicion del dataset, ni si se empleo RLHF o DPO, ni la naturaleza concreta del entrenamiento por refuerzo (por ejemplo, si fue con recompensas verificables). El vocabulario es de 128.000 tokens y los parametros de generacion recomendados son `temperature: 0.2`, `top_k: 80` y `repetition_penalty: 1.05`.

## Capacidades
- Generacion de texto conversacional en 10 idiomas, con espanol incluido.
- Modelo orientado a instrucciones: la familia LFM2.5 se presenta como apta para seguir instrucciones complejas.
- Encadenamiento de tool calls y flujos agenticos de varios pasos, segun la descripcion del modelo base.
- Ventana de contexto de 128.000 tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Razonamiento ajustado explicitamente en el modelo base ("reasoning-tuned"); no se detalla en la informacion disponible un modo thinking formal ni etiquetas de razonamiento especificas.
- Solo texto: no se declaran capacidades de vision ni audio.
- Inferencia rapida en CPU y GPU segun el autor, con soporte declarado en llama.cpp, MLX, vLLM y SGLang para el modelo base; esta cuantizacion concreta esta pensada y validada para vLLM.

## Casos de uso
- Asistente personal on-device: con 8,3B parametros totales, 1,5B activos y 5,14 GB de pesos, el modelo puede ejecutarse en una GPU de 12 GB o en hardware de escritorio, gestionando conversaciones multi-turno de hasta 128.000 tokens de contexto sin depender de la nube.
- Agente con encadenamiento de tool calls: el modelo base esta ajustado para encadenar llamadas a herramientas y seguir instrucciones complejas, por lo que encaja en asistentes que consultan APIs, ejecutan calculos o consultan bases de datos en varios pasos.
- Atendimiento de documentacion larga: la ventana de 128K permite resumir, extraer informacion estructurada o responder preguntas sobre contratos, manuales o expedientes completos en una sola pasada; la cache KV de 32K de contexto solo consume 0,4 GB.
- Servicio de chat multilingue: al cubrir 10 idiomas, incluido el espanol, puede desplegarse como backend conversacional unico para soporte en varios mercados sin modelos separados por idioma.
- Generacion de codigo asistida en IDE: con tool calling y contexto largo, permite mantener el fichero en edicion, la documentacion y el historial de la sesion dentro del contexto, y con 1,5B parametros activos reduce el coste por token frente a modelos densos equivalentes.
- Despliegue en clústeres con vLLM: la cuantizacion NVFP4 esta lista para `vllm serve Xylolabs/LFM2.5-8B-A1B-NVFP4 --quantization modelopt_fp4`, lo que permite integrarla en infraestructura ya existente de vLLM con endpoints compatibles.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye ficheros de divergencia KL y acuerdo top-1 por tamano (`accuracy-by-size.csv`), utiles para decidir el punto de equilibrio precision/velocidad antes de llevar el modelo a produccion.

## Benchmarks y rendimiento
El autor publica metricas de fidelidad frente al checkpoint BF16 en PyTorch, usando las escalas de peso que aplica vLLM, sobre 80 ventanas WikiText-2, 39 ventanas de chat y 40 ventanas held-out de 512 tokens:

| Cuantizacion | Tamano | KL WikiText-2 | KL chat | KL held-out | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 5,14 GB | 0,14029 | 0,13072 | 0,12551 | 0,13217 | 83,99% |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos (W4A16) | 45,0 | 31,9 |
| BF16, NVIDIA DGX Spark | no aplica | 43,7 | 30,3 |

Perplejidad calculada sobre 16 ventanas de 512 tokens por texto en vLLM 0.34.0. Con activaciones tambien en 4 bits, el KL medio sube a 0,27155 y la perplejidad held-out a 34,4. En una DGX Spark, las activaciones de 4 bits leen prompts largos 1,6 veces mas rapido (26.966 frente a 17.115 tokens por segundo) y generan un 11% mas despacio.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; la model card del modelo base unicamente menciona el indice AA-Omniscience de Artificial Analysis como grafica, sin cifras en el texto.

## Requisitos de hardware
- Pesos: 5,14 GB en disco y 5,1 GB en memoria para la variante NVFP4 W4A16.
- Cache KV: 0,4 GB para un contexto de 32K tokens.
- VRAM total recomendada por el autor: unos 12 GB, ya que vLLM consumio 3,3 GB adicionales en su prueba.
- GPU validadas: NVIDIA DGX Spark con vLLM 0.34.0. No se han publicado pruebas en A100, H100 ni RTX 4090, aunque por su huella de memoria cabria esperar ejecucion en GPUs consumer de 12 GB o mas; la compatibilidad efectiva con NVFP4 depende del soporte hardware de ese formato.
- Despliegue: `vllm serve Xylolabs/LFM2.5-8B-A1B-NVFP4 --quantization modelopt_fp4 --gpu-memory-utilization 0.8`. El modelo base dispone de soporte declarado en llama.cpp, MLX, vLLM y SGLang; esta cuantizacion concreta se publica para vLLM.
- Rendimiento de lectura de prompt medido en DGX Spark: 26.966 tokens por segundo con activaciones 4 bits y 17.115 con activaciones 16 bits. No se publica la tasa de generacion absoluta en tokens por segundo, solo que con activaciones 4 bits se genera un 11% mas despacio.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/LFM2.5-8B-A1B-NVFP4 | 8,3B totales / 1,5B activos | 128.000 | NVFP4 W4A16, safetensors | LFM Open License v1.0 | 5,14 GB; KL medio 0,13217 frente a BF16; validado en vLLM sobre DGX Spark |
| LiquidAI/LFM2.5-8B-A1B | 8,3B totales / 1,5B activos | 128.000 | BF16 nativo, safetensors | LFM Open License v1.0 | Modelo original, mejor para fine-tuning; perplejidad WikiText-2 de 43,7 en la misma prueba |
| LiquidAI/LFM2.5-8B-A1B-Base | 8,3B totales / 1,5B activos | 128.000 | BF16 nativo, safetensors | LFM Open License v1.0 | Version preentrenada sin ajuste de razonamiento, pensada para fine-tuning |

No se dispone en la informacion proporcionada de datos de otros modelos comparables de la misma clase (MoE de ~8B con ~1,5B activos cuantizados en 4 bits) ni de sus cifras de rendimiento, por lo que la comparativa se limita a las variantes de la propia familia.

## Limitaciones y advertencias
- Licencia restrictiva: LFM Open License v1.0 no cubre el uso comercial por parte de una entidad legal, incluidas sus afiliadas, con ingresos anuales de 10 millones de dolares o mas. Cualquier uso comercial debe revisarse contra `LICENSE` y `NOTICE`.
- La cuantizacion introduce degradacion medible: frente a BF16, la perplejidad en WikiText-2 sube de 43,7 a 45,0 y el acuerdo top-1 con el modelo original es del 83,99%. Las tareas sensibles a precision numerica deben validarse caso por caso.
- El autor publica solo la variante con activaciones en 16 bits, a pesar de que la de 4 bits es mas rapida leyendo prompts largos (26.966 frente a 17.115 tokens por segundo), porque la fidelidad empeora de forma notable; no debe asumirse que ambas variantes sean intercambiables.
- Modelo solo de texto: no hay capacidades de vision ni audio.
- Riesgo de alucinacion: la propia model card del base destaca que el indice AA-Omniscience penaliza las respuestas incorrectas, lo que implica un comportamiento no exento de invenciones; en tareas factuales conviene aplicar verificacion o tool calling.
- Los parametros de generacion recomendados (`temperature: 0.2`, `top_k: 80`, `repetition_penalty: 1.05`) son parte del comportamiento esperado del modelo; desviarse de ellos puede degradar la coherencia en conversaciones largas.
- La cuantizacion esta validada unicamente en vLLM 0.34.0 y sobre NVIDIA DGX Spark; el soporte de NVFP4 en otras versiones de vLLM o en hardware sin soporte nativo para ese formato no esta documentado.
- La ficha de Hugging Face no incluye datos de idiomas en sus etiquetas (la lista de idiomas procede de la model card del base) ni un recuento verificado de parametros para este checkpoint.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-8B-A1B-NVFP4
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Modelo base preentrenado: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-Base
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/lfm2.5-8b-a1b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de herramientas de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Liquid AI sobre LFM2.5-8B-A1B: https://www.liquid.ai/blog/lfm2-5-8b-a1b
- Documentacion de LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground de Liquid AI: https://playground.liquid.ai/
- Programa LEAP: https://leap.liquid.ai/
- Discord de Liquid AI: https://discord.com/invite/liquid-ai
- Evaluacion AA-Omniscience: https://artificialanalysis.ai/evaluations/omniscience
- Papers citados en las etiquetas: arXiv:2511.23404 y arXiv:2607.15232 (sin detalle en la informacion disponible)
- Ficheros de evaluacion del repositorio: `BENCHMARKS.md`, `accuracy-by-size.csv`, `LICENSE`, `NOTICE`
