# scratchery/gpt-oss-120b-2bit

## Resumen

gpt-oss-120b-2bit es una cuantizacion de 2 bits del modelo openai/gpt-oss-120b, publicada por el usuario scratchery bajo el formato MLX. Su objetivo es hacer viable la inferencia de un modelo de 116.800 millones de parametros en un Mac con 64 GB de memoria unificada, algo que la version de 3 bits (51,4 GB) no consigue porque supera el limite de memoria que admiten los motores de inferencia y el limite por defecto de Metal para la cache KV. El resultado es un artefacto de 40,9 GB distribuido en 10 shards.

La receta de cuantizacion es mixta y por capas: los expertos de las capas 4 a 31 se cuantizan a 2 bits con grupo de 64 y busqueda de cuantizacion, las capas 0 a 3 y 32 a 35 mantienen sus expertos a 3 bits, la atencion va a 4 bits, los embeddings y la lm_head a 8 bits y los routers permanecen en bf16. Esta politica de "banda profunda" preserva la calidad en las capas de entrada y salida, donde una cuantizacion agresiva degrada mas el rendimiento.

La relevancia del modelo es practica: permite ejecutar un modelo de escala 120B en hardware de consumo Apple Silicon, con una perdida de calidad medida de 2,9 puntos en GSM8K respecto a la cuantizacion de 3 bits y una ventaja de 1,1 puntos sobre la variante con todos los expertos a 2 bits. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de openai/gpt-oss-120b |
| Parametros totales | 116.829.156.672 (116,8 mil millones) |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 2 bits (expertos, capas 4-31), 3 bits (expertos, capas 0-3 y 32-35), 4 bits (atencion), 8 bits (embed y lm_head), bf16 (routers); grupo de 64 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX, 10 shards, 40,9 GB (38 GiB) |

## Arquitectura y entrenamiento

El modelo base openai/gpt-oss-120b es un transformer con mezcla de expertos. Esta publicacion no entrena el modelo desde cero ni aplica fine-tuning: es una cuantizacion post-entrenamiento del checkpoint original, por lo que los datos de entrenamiento, el numero de tokens y el proceso de alineacion (RLHF/DPO) corresponden integramente al modelo de OpenAI y no se detallan en esta model card.

La innovacion tecnica esta en la receta de cuantizacion, construida con componentes de mlx-optiq 0.8.7 (`quantize_best` y `ShardWriter`) mediante una politica de banda por capas. Los expertos de las capas intermedias (4 a 31) se cuantizan a 2 bits con busqueda de cuantizacion y grupo de 64, mientras que las cuatro primeras y las cuatro ultimas capas conservan sus expertos a 3 bits. La atencion se mantiene a 4 bits, los embeddings y la cabeza de salida a 8 bits y los routers en bf16, lo que evita degradar la senal de enrutamiento. El autor senala que gpt-oss-120b no dispone de cabeza MTP (multi-token prediction), por lo que no se aplica decodificacion especulativa nativa.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base openai/gpt-oss-120b.
- Razonamiento matematico: la evaluacion GSM8K con 1000 muestras y 3 ejemplos alcanza el 88,1 por ciento, lo que confirma que la cuantizacion preserva buena parte de la capacidad aritmetica del original.
- Generacion de codigo: capacidad esperable por herencia del modelo base, aunque no se aportan metricas especificas en la informacion disponible.
- Soporte de tool calling y function calling: no confirmado explicitamente en la model card de esta cuantizacion; debe verificarse contra la documentacion del modelo base.
- Modo de razonamiento con etiquetas think: no detallado en esta model card; corresponde al modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision o audio: no disponibles en la informacion proporcionada para esta variante.
- Ejecucion local en Apple Silicon mediante MLX, que es la capacidad diferencial de esta publicacion.

## Casos de uso

- Inferencia local de un modelo de escala 120B en un Mac de 64 GB: es el escenario para el que se construyo la cuantizacion; el modelo cabe en memoria unificada junto con la cache KV, algo que la variante de 3 bits no permite.
- Prototipado y evaluacion de agentes en estaciones de trabajo Apple: permite probar flujos multi-paso y tool calling de un modelo grande sin depender de GPUs dedicadas ni de APIs externas.
- Desarrollo y depuracion de pipelines de razonamiento: util para comparar el comportamiento de un modelo 120B cuantizado frente a alternativas mas pequenas antes de decidir un despliegue en produccion.
- Investigacion sobre cuantizacion: la receta por bandas y los resultados de GSM8K publicados la convierten en una referencia para estudiar el impacto de la cuantizacion mixta en modelos MoE.
- Generacion de codigo en local para tareas de asistencia al programador, aprovechando la ventana de contexto del modelo base y la ausencia de coste por token.
- Procesamiento por lotes de documentos y resumenes en una maquina de sobremesa, donde el throughput no es critico pero si la privacidad de los datos, que no salen del equipo.
- Educacion y experimentacion sin conexion: ejecucion de un modelo de gran escala en entornos con conectividad limitada o con requisitos de confidencialidad.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden a GSM8K con 1000 muestras y 3 ejemplos, comparando variantes de cuantizacion del mismo modelo:

| Variante | Tamano | GSM8K (1000) |
|---|---|---|
| 3 bits (referencia) | 51,4 GB | 91,0 % |
| Esta (banda 2 bits en capas 4-31) | 40,9 GB | 88,1 % |
| Banda 2 bits en capas 8-27 | 44,1 GB | 88,5 % |
| Todos los expertos a 2 bits | 37,7 GB | 87,0 % |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 40,9 GB de pesos mas la cache KV; el autor indica que encaja en un Mac de 64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con 64 GB o mas de memoria unificada (familias M1/M2/M3/M4 Max y Ultra). No esta pensado para GPUs NVIDIA, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 64 GB; no en GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: MLX y mlx-optiq; el autor menciona el motor oMLX, cuyo guardia de memoria rechaza la variante de 3 bits pero admite esta. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scratchery/gpt-oss-120b-2bit | 116,8 B | no disponible | 88,1 % | Apache 2.0 | MLX, 40,9 GB |
| gpt-oss-120b 3 bits (misma familia) | 116,8 B | no disponible | 91,0 % | Apache 2.0 | MLX, 51,4 GB |
| gpt-oss-120b todos los expertos 2 bits | 116,8 B | no disponible | 87,0 % | Apache 2.0 | MLX, 37,7 GB |
| openai/gpt-oss-120b (original) | 116,8 B | no disponible | no disponible | Apache 2.0 | safetensors, sin cuantizar |

Las tres variantes cuantizadas proceden del mismo modelo base y comparten licencia; la diferencia esta en el equilibrio entre tamano y calidad. No se dispone de datos comparativos frente a modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2 bits introduce una perdida de calidad medible: 2,9 puntos porcentuales en GSM8K respecto a la variante de 3 bits. Otros dominios pueden degradarse de forma distinta y no han sido evaluados.
- Solo se ha publicado una metrica (GSM8K); no hay evidencia sobre codigo, multilingue, tool calling ni razonamiento de largo alcance en esta variante.
- El formato es exclusivamente MLX, por lo que no es desplegable en ecosistemas CUDA, ROCm ni en servidores x86 convencionales.
- Requiere 64 GB de memoria unificada; en Mac de 48 GB o menos no es viable segun el propio autor.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Sesgos: no documentados en la informacion disponible; deben asumirse los del modelo base.
- Idiomas soportados: no disponibles; conviene verificar el comportamiento en castellano antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base openai/gpt-oss-120b, que es la referencia normativa.
- El repositorio tiene un uso muy bajo (75 descargas, 0 likes) y fue publicado recientemente, por lo que carece de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scratchery/gpt-oss-120b-2bit
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Herramienta de cuantizacion mlx-optiq: https://github.com/mmx-lm/optiq
