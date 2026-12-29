# Xylolabs/Speed-2-Decider-Pro-MLX-3bit

## Resumen

Speed-2-Decider-Pro-MLX-3bit es una cuantizacion en 3 bits (group_size=64) para Apple Silicon mediante MLX del modelo sKT-Ai-Labs/Speed-2-Decider-Pro, un Mixture-of-Experts ligero entrenado desde cero por sKT Ai Labs para tomar decisiones tipadas: dado un estado y un conjunto de opciones, el modelo elige la opcion optima y devuelve probabilidades calibradas. Xylolabs publica esta conversion, mapeada de forma sin perdida desde la arquitectura original Speed2CausalLM a la clase estandar MixtralForCausalLM (PCC = 1.000000) para poder ejecutarla directamente en mlx-lm sobre hardware de Apple.

La relevancia de esta variante concreta radica en su huella: el repo ocupa 0,4 GB y los pesos cuantizados pesan 0,416 GB, lo que permite ejecutar el modelo en equipos con memoria unificada limitada. El coste de esa reduccion es medible: frente al build de 8 bits, el 3-bit pasa de una concordancia top-1 media del 89,43% a 81,77% y de 58/64 a 52/64 en la evaluacion de decisiones sobre 64 prompts.

El modelo esta pensado para routing, clasificacion de intenciones, enrutado de tickets, filtros de moderacion y cualquier tarea donde las salidas sean un conjunto discreto y predefinido de etiquetas, no para generacion abierta de texto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de tipo transformer, mapeada a MixtralForCausalLM; modelo base Speed2CausalLM |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere a partir del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit con group_size=64; embeddings atados y atencion en 8-bit; routers MoE en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con enrutadores por capa. La conversion de Xylolabs preserva la estructura original Speed2CausalLM mapeandola al formato MixtralForCausalLM, con PCC = 1.000000 (equivalencia practica exacta), y aplica cuantizacion de 3 bits (group_size=64) a los pesos de los expertos, manteniendo los embeddings atados y las proyecciones de atencion en 8 bits y los routers de los expertos en FP16. Este diseno protege las capas mas sensibles a la cuantizacion mientras comprime las matrices de expertos, que concentran la mayor parte de los parametros en un MoE.

El modelo base fue entrenado desde cero por sKT Ai Labs especificamente para decisiones tipadas, con una interfaz de prompt que presenta un estado junto a una lista de opciones con identificadores y descripciones, y pide al modelo que devuelva el identificador de la opcion elegida. No se dispone de informacion publica sobre volumen de tokens de entrenamiento, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Seleccion de opciones tipadas: dado un estado y una lista `Options:`, devuelve la opcion optima.
- Calculo de probabilidades calibradas sobre el conjunto de candidatos, mediante suma de log-probabilidades de los tokens de cada opcion y normalizacion softmax.
- Enrutado y clasificacion de textos breves en categorias predefinidas.
- Evaluacion de decisiones booleanas (tipo true/false) con umbral de confianza.
- Generacion de texto condicionada al formato de prompt específico del modelo (seccion User con instrucciones, estado y opciones; seccion Assistant como prefijo de respuesta).
- Ejecucion en Apple Silicon mediante mlx-lm.
- Tool calling, agentes multi-paso, vision, audio, modo de razonamiento extendido y capacidades multilingues: no disponibles o no documentadas.

## Casos de uso

- Enrutado de tickets de soporte: el modelo recibe el mensaje del cliente como estado y una lista de equipos (billing, shipping, technical) como opciones, y devuelve el equipo destino junto a la distribucion de probabilidad, util para umbralizar derivaciones a revision humana cuando la confianza es baja.
- Clasificacion de intenciones en asistentes conversacionales: ante cada turno del usuario, se pasa el mensaje y un conjunto cerrado de intenciones como opciones, y la salida selecciona la rama de dialogo a activar.
- Filtros de moderacion: con opciones booleanas o un conjunto de etiquetas de politica, el modelo decide si un contenido se publica, se revisa o se bloquea, devolviendo el nivel de confianza para ajustar el umbral de automatizacion.
- Decisiones de negocio sobre reglas: integralo en un pipeline donde no conviene un motor de reglas estatico, por ejemplo decidir si reembolsar en funcion del texto de la reclamacion, con probabilidades calibradas para auditar cada decision.
- Routing de herramientas en un orquestador de agentes: dado el ultimo mensaje y una lista de herramientas disponibles, el modelo elige cual invocar; su tamano pequeno permite ejecutarlo en el mismo Mac donde corre el agente sin coste de API.
- Clasificacion de documentos cortos en lotes: correos, asuntos o titulares etiquetados contra un catalogo fijo; con 0,416 GB de pesos se puede procesar en portatiles Apple sin GPU dedicada.
- Control de calidad en pipelines de datos: elegir entre keep, dedupe, flag o reject para cada registro antes de entrenar un modelo mayor.

## Benchmarks y rendimiento

Los datos publicados en la model card son los de cuantizacion y concordancia con el modelo base, no benchmarks academicos como MMLU o HumanEval:

| Variante | Pesos (GB) | Mean KL | Mean top-1 | Decisiones (64 prompts) |
|---|---:|---:|---:|---:|
| MLX 3-bit (este modelo) | 0,416 | 0,047158 | 81,77% | 52/64 (81,2%) |
| MLX 4-bit | 0,491 | 0,027540 | 86,58% | 57/64 (89,1%) |
| MLX 6-bit | 0,642 | 0,017639 | 89,24% | 58/64 (90,6%) |
| MLX 8-bit | 0,793 | 0,017214 | 89,43% | 58/64 (90,6%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 0,5-0,8 GB en memoria unificada para pesos en 3-bit (0,416 GB) mas KV cache, que depende de la longitud de contexto no publicada; con contexto corto el pico real es inferior a 1 GB.
- Dispositivos recomendados: Apple Silicon (M1 o superior) con al menos 8 GB de memoria unificada; es el entorno objetivo al estar empaquetado para MLX.
- GPU dedicadas: no aplicable para este build; el modelo esta en formato MLX, por lo que no se ejecuta en CUDA sin conversion. Para x86/CUDA existen los formatos GGUF y NVFP4 publicados por el mismo autor.
- Despliegue: mlx-lm es la via documentada (comando `mlx_lm.generate --model Xylolabs/Speed-2-Decider-Pro-MLX-3bit --prompt ...`). Para otras rutas de ejecucion se pueden usar los otros formatos del mismo autor.
- Latencia y throughput: no disponibles; el repo no publica mediciones.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en la misma categoria (decisores MoE tipados) en la informacion suministrada. La comparativa natural es contra las otras cuantizaciones del propio modelo:

| Variante | Pesos (GB) | Mean top-1 | Decisiones | Licencia |
|---|---:|---:|---:|---|
| MLX 3-bit | 0,416 | 81,77% | 52/64 (81,2%) | Apache-2.0 |
| MLX 4-bit | 0,491 | 86,58% | 57/64 (89,1%) | Apache-2.0 |
| MLX 6-bit | 0,642 | 89,24% | 58/64 (90,6%) | Apache-2.0 |
| MLX 8-bit | 0,793 | 89,43% | 58/64 (90,6%) | Apache-2.0 |
| GGUF / NVFP4 | no disponible | no disponible | no disponible | Apache-2.0 |

## Limitaciones y advertencias

- El 3-bit es el build de menor calidad de la familia: pierde unos 8 puntos de concordancia top-1 y pasa de 58 a 52 aciertos sobre 64 frente al 8-bit. El propio autor lo marca como destinado a entornos con memoria muy limitada; si la precision importa, el 4-bit o el 6-bit son opciones mas seguras.
- No hay informacion publica sobre datos de entrenamiento, sesgos conocidos ni composicion linguistica; no se puede asumir comportamiento correcto fuera del formato de prompt documentado.
- El modelo esta entrenado para salidas discretas: su uso para generacion abierta o conversaciones generales no esta soportado por la documentacion y aumenta el riesgo de alucinacion.
- El helper de probabilidades calibradas requiere acceso a los logits; en MLX no se documenta la implementacion equivalente, habria que reproducirla con la API de mlx-lm.
- Este repo es solo MLX: no es directamente desplegable con vLLM, TGI o llama.cpp en CUDA. Para ese caso hay que recurrir a los builds GGUF o NVFP4.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base conserva su propia atribucion y hay que revisar si el autor original anade condiciones adicionales en su model card.
- La longitud de contexto y el numero de parametros no estan publicados; conviene medir el consumo real antes de fijar un presupuesto de memoria en produccion.
- La libreria exige `mlx-lm`; el prompt debe respetar exactamente el formato `### User:` / `### Assistant:` para que las salidas sean comparables con los resultados publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-3bit
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Variante 4-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-8bit
- Formato GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-GGUF
- Formato NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-NVFP4
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/speed-2-decider-pro-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
