# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4

## Resumen

NemoChonk-Flash-422B-A24B-Preview-NVFP4 es una version cuantizada en NVFP4 de mistralai/NemoChonk-Flash-422B-A24B-Preview, un modelo de lenguaje multimodal (entrada de texto e imagen, salida de texto) de arquitectura Mixture-of-Experts (MoE) con 422,1 mil millones de parametros totales y 24,1 mil millones de parametros activos por token, desarrollado por Xylolabs sobre el checkpoint base de Mistral AI y NVIDIA. El modelo original forma parte de la familia Mistral 5 Preview y esta disenado para cargas de trabajo agenticas y de programacion de nivel frontera, con una ventana de contexto de 1 millon de tokens.

Xylolabs aplica cuantizacion NVFP4 (formato de punto flotante de 4 bits de NVIDIA) mediante `compressed-tensors`, manteniendo en BF16 la torre de vision, los embeddings, la cabeza de salida, los bloques de atencion, los routers, las layer norms y los expertos compartidos. El resultado es un checkpoint de 269,85 GB repartido en 13 shards de safetensors que ocupa aproximadamente un 35% menos que un checkpoint equivalente en FP8 y que esta pensado para servirse con el fork de vLLM de Mistral sobre 4 GPU B200 o H200.

Es relevante ahora porque combina tres tendencias: modelos MoE de escala frontera con un alto ratio de activacion (el 5,7% de los parametros por token), cuantizacion de 4 bits de grano fino con escalas FP8 E4M3 por bloque de 16, y despliegue optimizado para infraestructura de datacenter NVIDIA. La ficha acompana una evaluacion de fidelidad numérica frente al checkpoint upstream en MXFP4 + BF16, con divergencia KL media de 0,0033 en la variante W4A16 y 0,0302 en la variante W4A4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con atencion GDP y DSA, torre de vision y capa MTP (multi-token prediction) |
| Parametros totales | 422,1 B |
| Parametros activos | 24,1 B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), pesos FP4 E2M1 con escalas FP8 E4M3 por bloque de 16 y escalas globales de peso y activacion; resto del modelo en BF16 |
| Idiomas soportados | no disponible (el checkpoint upstream evalua texto en ingles y coreano, pero no se publica una lista cerrada de idiomas soportados) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors en 13 shards (`compressed-tensors` `nvfp4-pack-quantized`), 269,85 GB |

Datos adicionales: tokenizador n4-v6 con vocabulario de aproximadamente 262.000 tokens; modalidades texto e imagen de entrada y texto de salida; niveles de esfuerzo de razonamiento low, high y max (por defecto high); 36 capas MoE de tronco y 512 expertos por capa.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 36 capas MoE en el tronco, cada una con 512 expertos enrutados, mas 4 bloques FFN densos y una capa MTP (multi-token prediction) que tambien contiene 512 expertos. Los mecanismos de atencion emplean dos variantes, GDP y DSA, que permanecen en BF16 tras la cuantizacion, al igual que las proyecciones latentes, los routers, los expertos compartidos y las layer norms. El modelo original fue preentrenado de forma conjunta entre Mistral AI y NVIDIA en el marco de la Nemotron Coalition, y su card descrive un foco explicito en tareas agenticas y de codigo con horizontes largos, con una ventana de contexto de 1 millon de tokens y niveles configurables de esfuerzo de razonamiento (low, high, max).

La cuantizacion realizada por Xylolabs no es una cuantizacion uniforme: aplica FP4 E2M1 a todos los expertos MoE enrutados (las 36 capas de tronco, los expertos de la capa MTP y 4 bloques FFN densos) con escalas FP8 E4M3 de tamano de grupo 16 y escalas globales calibradas para pesos y activaciones. El resto de componentes se mantiene en BF16, lo que protege los modulos sensibles a la precision como routers, atencion, embeddings y cabeza de salida. Se ofrecen dos variantes, W4A16 (solo pesos cuantizados a 4 bits, activaciones en 16) y W4A4 (pesos y activaciones a 4 bits); ambas ocupan 269,85 GB, lo que implica que la ganancia de la W4A4 no es de tamano sino de velocidad de ejecucion en hardware con soporte NVFP4 nativo. La card no detalla la composicion del dataset de preentrenamiento ni los detalles de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto en conversacion multiturno con ventana de contexto de 1 millon de tokens.
- Entrada multimodal: acepta imagenes y texto, y genera texto.
- Razonamiento configurable con tres niveles de esfuerzo (low, high, max) por peticion, para intercambiar latencia por precision.
- Programacion de nivel frontera, segun la card upstream.
- Soporte de tool calling y uso multi-paso de herramientas, orientado a agentes con horizontes largos.
- Razonamiento multicapa y tareas agenticas de larga duracion.
- Multilingue: no se publica una lista formal de idiomas; los datos de evaluacion del checkpoint cuantizado incluyen texto en ingles y coreano.
- Capa de prediccion multi-token (MTP) que puede acelerar la decodificacion especulativa en el fork de vLLM de Mistral.
- Multiplicidad de cuantizaciones alternativas publicadas por el mismo autor: GGUF, MLX 4-bit y Tenstorrent Strata.

## Casos de uso

- Copilotos de programacion en produccion: el modelo soporta tool calling y tareas agenticas multi-paso, por lo que puede integrarse en entornos de edicion de codigo y ejecucion de comandos con ventanas de contexto muy largas que absorben repositorios completos de miles de lineas.
- Agentes autonomos de larga duracion: con 1M de tokens de contexto y nivel de esfuerzo max, es adecuado para sesiones agenticas extendidas que requieren mantener el estado de multiples subtareas, ficheros abiertos y resultados intermedios sin recompresion.
- Analisis de documentos extensos con componente visual: al aceptar imagenes y texto, permite procesar informes con figuras, capturas de pantalla y tablas junto a texto narrativo en una misma peticion.
- Automatizacion de flujos con herramientas (function calling): su modulo MoE con 24,1B de parametros activos permite servir peticiones en paralelo para clasificacion, extraccion y enrutamiento de llamadas a APIs internas.
- Revision de codigo en pipelines de CI/CD: mediante la API de vLLM y tool calling, el modelo puede invocarse como paso de revision de pull requests con contexto de repositorio completo.
- Validacion de calidad de modelos cuantizados: la publicacion de la variante NVFP4 con metricas KL frente al checkpoint upstream permite a investigadores comparar fidelidad numerica de cuantizacion de 4 bits en modelos MoE de gran escala.
- Investigacion en despliegue multimodal: como punto de partida para estudios de rendimiento de NVFP4 en hardware NVIDIA Blackwell y Hopper, con una configuracion de referencia de 4 GPUs indicada por el autor.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de la cuantizacion frente al checkpoint upstream native MXFP4 + BF16, medidas en NVIDIA H200 sobre WikiText-2, Mistral v15 chat y texto reservado en ingles y coreano, con ventanas de 512 tokens.

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs W4A16_NVFP4 | 269,85 GB | 0,003742 | 0,002165 | 0,003993 | 0,003300 | 97,43% | 97,87% | 7/7 |
| Xylolabs W4A4_NVFP4 | 269,85 GB | 0,040011 | 0,013878 | 0,036830 | 0,030240 | 92,61% | 93,90% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; la card referencia BENCHMARKS.md y accuracy-by-size.csv del repositorio del autor para desgloses completos.

## Requisitos de hardware

- Tamano del checkpoint: 269,85 GB en 13 shards de safetensors, por lo que la carga completa exige infraestructura multi-GPU con al menos 270 GB de VRAM agregada mas margen para KV cache.
- Hardware recomendado por el autor para el modelo upstream: 8xH100, 4xH200, 2xB200 o 2xB300.
- Configuracion de arranque indicada en la card: fork de vLLM de Mistral (`mistral/Mistral5-NemoChonk-Preview`) sobre 4 GPU B200 o H200, con `--tensor-parallel-size 4`, `--tokenizer-mode mistral` y `--moe-backend humming`, sin flag `--quantization`.
- Cabe en GPU de consumo: no. El tamano de pesos (269,85 GB) supera con holgura la VRAM de cualquier GPU de consumo individual (RTX 4090 con 24 GB); solo seria viable con un pool de varias GPU de 48 GB o 80 GB en configuracion tensa y con cuantizacion adicional.
- Opciones de despliegue conocidas: fork de vLLM de Mistral para NVFP4; el mismo autor publica variantes GGUF (compatible con llama.cpp y Ollama), MLX 4-bit (Apple Silicon) y Tenstorrent Strata.
- Latencia y throughput: no disponibles en la informacion proporcionada. La fidelidad se midio en H200, pero no se publican cifras de tokens por segundo.
- El autor indica que en una carga en seco sin GPU el fork de vLLM llena todos los pesos del modelo a partir de estos ficheros, lo que sirve como comprobacion de integridad del checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs NemoChonk-Flash-422B-A24B-Preview-NVFP4 | 422,1 B / 24,1 B | 1M tokens | Texto e imagen a texto | Mistral 5 Ecosystem Open-Weight License | Hugging Face (este repo) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (upstream, MXFP4 + BF16) | 422,1 B / 24,1 B | 1M tokens | Texto e imagen a texto | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| Xylolabs NemoChonk-Flash-422B-A24B-Preview-GGUF | 422,1 B / 24,1 B | 1M tokens | Texto e imagen a texto | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| Xylolabs NemoChonk-Flash-422B-A24B-Preview-MLX-4bit | 422,1 B / 24,1 B | 1M tokens | Texto e imagen a texto | Mistral 5 Ecosystem Open-Weight License | Hugging Face |

No se han proporcionado datos de otros modelos comparables de terceros en la informacion disponible; la comparativa se limita a las variantes publicadas por el mismo autor y al checkpoint upstream, todas con igual arquitectura y difiriendo solo en el esquema de cuantizacion y el runtime objetivo.

## Limitaciones y advertencias

- La card upstream declara explicitamente que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de escala frontera; la llegada de datos sin verificar en tareas agenticas puede propagarse a llamadas a herramientas.
- Licencia Mistral 5 Ecosystem Open-Weight License: no es una licencia abierta estandar (no es Apache 2.0 ni MIT); exige leer LICENSE.md y respetar los terminos de atribucion en NOTICE. El uso comercial esta sujeto a esas condiciones.
- El checkpoint esta cuantizado en NVFP4 y depende de hardware compatible (preferiblemente NVIDIA Hopper o Blackwell) y de un fork especifico de vLLM; ejecutarlo en otros runtimes exige usar las variantes GGUF o MLX publicadas aparte.
- Advertencia del autor: proyecto comunitario independiente, sin afiliacion, respaldo ni patrocinio de Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Los datos de fidelidad de cuantizacion se midieron con ventanas de 512 tokens en ingles y coreano; el comportamiento en ventanas de 1M de tokens o en dominios distintos no esta cubierto por esos numeros.
- El modelo es un preview ("Preview" en el nombre) y su comportamiento final puede variar respecto a versiones futuras.
- El nivel de esfuerzo de razonamiento high por defecto puede incrementar significativamente la latencia y el coste de tokens frente a modos low; conviene configurar segun requisitos de servicio.
- No se dispone de informacion sobre sesgos conocidos, cobertura linguistica completa ni limitaciones especificas de la torre de vision en la documentacion proporcionada.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4
- Modelo base upstream: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Variante GGUF: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit
- Variante Tenstorrent Strata: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model
- Repositorio del fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Repositorio del stack de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks del repo: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4/blob/main/LICENSE.md
- Perfil de autor en Hugging Face: https://huggingface.co/Xylolabs
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
