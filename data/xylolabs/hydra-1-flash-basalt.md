# Xylolabs/hydra-1-flash-Basalt

## Resumen

Hydra-1-Flash es un modelo de lenguaje multimodal (texto e imagen) de tipo mezcla de expertos (MoE) con 321.000 millones de parámetros totales, de los cuales 8 de 288 expertos se activan por token. Lo desarrolla Perplexity AI a partir de GLM-5.3-Flash de zai-org, mediante un post-entrenamiento de refuerzo puro a gran escala orientado a investigación web en modo agente único y multiagente.

La versión Basalt, publicada por Xylolabs el 18 de diciembre de 2026, es un empaquetado cuantizado del checkpoint FP8-GPTQ original pensado para GPUs NVIDIA Blackwell. Ofrece tres paquetes con distintos niveles de compresión (IQ2_XXS, IQ3_XXS y NVFP4) y una imagen de divergencia KL respecto al checkpoint FP8 de origen.

Su relevancia radica en que combina pesos abiertos con licencia MIT, soporte de visión, decodificación especulativa mediante un drafter MTP y un arnés de agentes (harness) en Rust con Code Mode en JavaScript, lo que permite desplegar pipelines de investigación autónoma en infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, 288 expertos por capa, 8 activos por token; cuantizacion GPTQ FP8 en el checkpoint original y paquetes NVFP4/IQ2_XXS/IQ3_XXS en Basalt |
| Parametros totales | 321.000 millones |
| Parametros activos | 8 de 288 expertos por token (el numero absoluto de parametros activos no esta disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (186,35 GB), IQ3_XXS (126,17 GB), IQ2_XXS (107,66 GB); checkpoint base en FP8-GPTQ |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquetes `.basalt` (formato propio, libreria `basalt`); el modelo base usa pesos FP8-GPTQ fusionados |
| Tamano del repositorio | 420,2 GB |
| Pipeline | image-text-to-text (texto e imagen) |
| Modelo base | perplexity-ai/hydra-1-flash (relacion: cuantizado) |

## Arquitectura y entrenamiento

El modelo parte de zai-org/GLM-5.3-Flash, un MoE de 321.000 millones de parámetros con 288 expertos por capa y 8 activos por token. El post-entrenamiento se hizo con refuerzo puro (pure RL) sin supervisión sobre los mensajes entre agentes: se empleó LoRA de rango 32, CISPO con centrado top-k de puntuaciones, entrenamiento de esfuerzo mixto y modelado de latencia de ruta crítica junto con el coste de herramientas. El entrenamiento consumió aproximadamente 212.000 millones de tokens en 12.000 sandboxes distribuidos sobre 1.000 GPUs NVIDIA GB300 durante unos 5 días.

La innovación principal es el escalado multiagente: varios peers comparten los mismos pesos de política, ejecutan búsquedas web y código en un sandbox de JavaScript y se coordinan de forma asíncrona mediante un tablón de mensajes compartido. La versión Basalt añade cuantización adicional sobre el checkpoint FP8-GPTQ: NVFP4 para GPUs Blackwell y formatos de baja precisión (por debajo de 4,5 bits por peso) para entornos con memoria limitada. La divergencia KL media frente al checkpoint FP8 de origen es de 0,1326 para NVFP4, 0,3283 para IQ3_XXS y 0,4435 para IQ2_XXS.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con entrada de imagen activada mediante `--vision dynamic` en el paquete IQ2_XXS.
- Ejecucion de codigo en sandbox de JavaScript (Code Mode) y busqueda web como herramientas.
- Soporte de agentes multi-paso y coordinacion multiagente asincrona mediante tablon de mensajes compartido, con escalado de K=1 a K=4, K=8 y K=16 peers.
- Inferencia compatible con OpenAI Chat Completions a traves del CLI de Perplexity.
- Decodificacion especulativa con drafter MTP (`--spec 2`).
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion legal automatizada: con 55,77 % de precision en Legal Research Bench v2 a 0,09 USD por tarea, el modelo puede usarse para revisar jurisprudencia y construir informes citados con coste por debajo de los modelos cerrados de frontera.
- Analisis financiero de agentes: en Finance Agent v2.1 obtiene 63,52 % a 0,06 USD, adecuado para pipelines de extraccion de datos de mercado y sintesis de informes recurrentes.
- Investigacion web multiagente: el arnes `perplexityai/hydra` permiten lanzar sesiones con 4 peers (`hydra chat --peers 4`) que dividen la busqueda, comparten hallazgos en el tablon y reducen la latencia modelada de 97 a 69,3 minutos al pasar de K=1 a K=4.
- Automatizacion de tareas de codigo en produccion: Code Mode en JavaScript permiten que el agente ejecute scripts de analisis y transformacion de datos dentro de un sandbox controlado, integrallo en pipelines CI/CD con el CLI en Rust.
- Analisis documental con imagenes: al aceptar entrada de imagen, el modelo sirve para extraer informacion de capturas, graficos y escaneos dentro de flujos de investigacion.
- Despliegue en infraestructura propia con GPUs Blackwell: los paquetes NVFP4 permiten servir el modelo con vLLM o SGLang en modo compatible con OpenAI y apuntar el CLI de Hydra al endpoint local.
- Entornos con memoria limitada: las variantes IQ2_XXS (107,66 GB) e IQ3_XXS (126,17 GB) permiten ejecutar el modelo donde no caben los pesos FP8, sacrificando precision de forma medida (KL media 0,4435 y 0,3283).

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| WANDR, recompensa media a K=1, esfuerzo alto | 65,5 % | Escala a 80,6 % con K=4 |
| WANDR, latencia modelada K=1 vs K=4 | 97 vs 69,3 minutos | Mejora al escalar peers |
| WANDR, mejora sobre GLM-5.3-Flash a igual esfuerzo | +35 puntos porcentuales | Modelo base |
| Vals AI Legal Research Bench v2 | 55,77 % a 0,09 USD; #1 open-weight (16 dic 2026) | GLM-5.3-Flash: 47,60 % a 0,23 USD |
| Vals AI Finance Agent v2.1 | 63,52 % a 0,06 USD | GLM-5.3-Flash: 60,59 % a 0,07 USD |

Divergencia KL de los paquetes Basalt frente al checkpoint FP8 de origen (menor es mejor):

| Archivo | Tamano | Wiki KL | Chat KL | Held KL | Mean KL |
|---|---:|---:|---:|---:|---:|
| Hydra-1-Flash-IQ2_XXS.basalt | 107,66 GB | 0,4475 | 0,6084 | 0,2744 | 0,4435 |
| Hydra-1-Flash-IQ3_XXS.basalt | 126,17 GB | 0,2830 | 0,5268 | 0,1752 | 0,3283 |
| Hydra-1-Flash-NVFP4.basalt | 186,35 GB | 0,0719 | 0,2706 | 0,0554 | 0,1326 |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 186,35 GB para el paquete NVFP4, 126,17 GB para IQ3_XXS y 107,66 GB para IQ2_XXS, mas el margen de KV cache y estado del servidor.
- GPU recomendadas: NVIDIA Blackwell (GB300, mencionado en el entrenamiento); el paquete NVFP4 esta explicitamente dirigido a GPUs Blackwell.
- GPU de consumo: no cabe en ninguna GPU consumer actual por tamano del modelo (107,66 GB en el formato mas comprimido).
- Opciones de despliegue: `basalt serve` (formato `.basalt`), vLLM o SGLang para los pesos FP8-GPTQ con API compatible con OpenAI, y el CLI `perplexityai/hydra` como arnes de agentes.
- Latencia y throughput: la model card reporta latencia modelada de 97 minutos (K=1) y 69,3 minutos (K=4) en WANDR a esfuerzo alto; no se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hydra-1-Flash (y Basalt) | 321B MoE, 8/288 activos | no disponible | Legal Research Bench v2: 55,77 %; Finance Agent v2.1: 63,52 % | MIT | Pesos abiertos en HF |
| GLM-5.3-Flash | 321B MoE (misma arquitectura base) | no disponible | Legal Research Bench v2: 47,60 %; Finance Agent v2.1: 60,59 % | no disponible en la informacion | Pesos abiertos en HF |
| Claude Sonnet 5.5 | no disponible | no disponible | Superado por Hydra en WANDR a igual esfuerzo | Propietaria | API |
| Claude Opus 5.5 | no disponible | no disponible | Igualado por Hydra a menor coste por tarea | Propietaria | API |
| GPT-6.2 Sol | no disponible | no disponible | Incluido en las fronteras Pareto de Vals AI | Propietaria | API |

## Limitaciones y advertencias

- Los paquetes IQ2_XXS e IQ3_XXS estan por debajo de 4,5 bits por peso y su divergencia KL es notablemente mayor (0,4435 y 0,3283 frente a 0,1326 de NVFP4); estan pensados solo para setups con memoria limitada y pueden degradar tareas sensibles a la precision.
- El formato `.basalt` requiere el servidor `basalt`; no es directamente consumible por llama.cpp, Ollama o TGI.
- La inferencia solo esta documentada para GPUs NVIDIA Blackwell en el caso de los paquetes cuantizados; no hay constancia de soporte en otras familias.
- El modelo es un MoE de 321.000 millones de parametros: el despliegue local requiere hardware de centro de datos, no es viable en GPUs de consumo.
- No se informa de la longitud de contexto, de los idiomas soportados ni de posibles sesgos; deben validarse por caso de uso antes de produccion.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; en tareas de investigacion web el modelo depende de herramientas externas de busqueda y recuperacion, lo que traslada el riesgo a la calidad del retrieval.
- El entrenamiento con RL puro sin supervisacion en los mensajes entre agentes implica que el comportamiento multiagente puede ser dificil de auditar y de predecir.
- La licencia MIT permite uso comercial sin restricciones conocidas; debe revisarse el archivo NOTICE del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/hydra-1-flash-Basalt
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/hydra-1-flash-basalt/
- Repositorio del servidor basalt: https://github.com/jesdga95/basalt
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Arnés y CLI de Perplexity Hydra: https://github.com/perplexityai/hydra
- Informe tecnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Benchmark Vals AI Legal Research Bench v2: https://www.vals.ai/benchmarks/legal_research
- Benchmark Vals AI Finance Agent v2.1: https://www.vals.ai/benchmarks/fabv2-1
