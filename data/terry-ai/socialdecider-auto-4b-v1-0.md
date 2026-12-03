# terry-ai/SocialDecider-Auto-4B-v1.0

## Resumen

SocialDecider-Auto-4B v1.0 es un modelo de pesos abiertos especializado en clasificación y decision sobre texto del sector automocion, desarrollado por terry-ai. Parte del backbone Qwen3.5-4B y anade una cabeza de decision entrenada en FP32 que devuelve decisiones categoricas (choice), juicios booleanos (noul) y puntuaciones ordenadas (score) con distribuciones de probabilidad asociadas. No es un modelo de chat: esta disenado para recibir texto o un estado JSON junto con preguntas y criterios definidos por el usuario, y emitir decisiones estructuradas.

El modelo cubre tareas como relevancia de contenido, sentimiento hacia un objetivo concreto, categorizacion de contenido y seleccion de vehiculos, con foco en texto automovilistico en chino y evaluacion sobre traducciones emparejadas al ingles. Su relevancia actual radica en ofrecer un artefacto empaquetado (backbone BF16 fusionado, cabeza de esquema conjunto, tokenizador exacto y calibracion por tipo de decision) que se sirve directamente en vLLM mediante un endpoint propio, sin necesidad de servidores de inferencia adicionales ni de procesos externos para la cabeza de decision.

La integracion requiere vLLM 0.34.0 mas una capa de compatibilidad incluida en el repositorio; una version estandar sin parchear de vLLM no esta cualificada. El contexto cualificado es de 8.192 tokens para la evidencia de calidad y de 16.384 tokens como capacidad de servicio probada. Los pesos se distribuyen bajo licencia Apache-2.0, aunque los componentes del runtime tienen licencias distintas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (base Qwen3.5-4B) con cabeza de decision de esquema conjunto entrenada en FP32 |
| Parametros totales | 4.659.865.088 (4.66B, incluye backbone y cabeza de decision) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens (evidencia de calidad); 16.384 tokens (capacidad de servicio probada) |
| Tipos de cuantizacion | no disponible (artefacto publicado en BF16 para backbone y FP32 para la cabeza) |
| Idiomas soportados | zh, en (el ingles se evalua sobre traducciones emparejadas del chino) |
| Licencia | Apache-2.0 (los componentes del runtime tienen licencias distintas) |
| Formato de pesos | safetensors (backbone BF16 fusionado y cabeza FP32) |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone Qwen3.5-4B, un transformer decoder de aproximadamente 4B parametros. Sobre el se anade una cabeza de decision de esquema conjunto entrenada en FP32 que produce tres tipos de salida: eleccion categorica, juicio booleano y puntuacion ordenada, cada uno con su distribucion de probabilidad. El artefacto publicado es un backbone BF16 fusionado de forma independiente, con tokenizador exacto y calibracion por tipo de decision, de modo que no requiere descargar el modelo base por separado ni fusionar adaptadores.

El checkpoint seleccionado es el 50 tras una reparacion revisada, segun el fichero de procedencia de exportacion incluido. El entrenamiento se orienta a texto automovilistico en chino y se evalua tambien sobre traducciones emparejadas al ingles. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es la integracion nativa en el motor de pooling de vLLM mediante el endpoint `/v1/systemone`, que evita un servidor de inferencia separado o un proceso externo para la cabeza de decision. El modelo es solo texto; la inferencia de imagen, audio y video no esta cualificada.

## Capacidades

- Clasificacion de texto con decisiones categoricas (choice) sobre contenido automovilistico.
- Juicios booleanos (noul) para preguntas de si/no definidas por el usuario.
- Puntuaciones ordenadas (score) con distribuciones de probabilidad.
- Evaluacion de relevancia de contenido, sentimiento hacia un objetivo concreto, categorizacion de contenido y seleccion de vehiculos.
- Entrada de texto libre o estado JSON junto con preguntas y criterios suministrados por el usuario.
- Calibracion por tipo de decision, con probabilidades asociadas a cada salida.
- Soporte de contexto de hasta 8.192 tokens para calidad y 16.384 tokens para capacidad de servicio.
- Capacidades multilingues limitadas a chino e ingles (el ingles sobre traducciones emparejadas del chino).
- No soporta tool calling, function calling ni razonamiento agente multi-paso: no es un modelo de chat-completion.
- No soporta vision, audio ni video.

## Casos de uso

- Analisis de sentimiento en redes sociales automovilisticas: el modelo recibe publicaciones sobre un vehiculo concreto y devuelve el sentimiento hacia el objetivo y hacia el servicio del concesionario, con distribucion de probabilidad, aprovechando su entrenamiento especifico en texto automovilistico chino.
- Moderacion y filtrado de relevancia de contenido: dado un conjunto de publicaciones, clasifica cuales son relevantes para una marca o modelo mediante decisiones categoricas, con contexto suficiente para posts largos de hasta 8.192 tokens.
- Categorizacion de resenas y comentarios de clientes: asigna categorias de contenido definidas por el usuario (por ejemplo, queja de entrega, elogio de espacio interior, critica de servicio) para alimentar paneles de analitica.
- Seleccion de vehiculos en asistentes de recomendacion: con un estado JSON que describe preferencias y criterios, el modelo emite una eleccion ordenada entre candidatos, integrable en un flujo de recomendacion previo a un sistema de dialogo.
- Investigacion de mercado sobre marcas y modelos: procesa lotes de texto automovilistico en chino e ingles emparejado para medir sentimiento y relevancia por modelo, con calibracion de probabilidades que permite umbrales de confianza.
- Enrutamiento de tickets de soporte posventa: clasifica mensajes de clientes en categorias booleanas y ordenadas (por ejemplo, si requiere escalado) antes de derivarlos a un agente humano, reduciendo el volumen de revision manual.
- Evaluacion de campanas y opinion publica: analiza conversaciones sobre un lanzamiento de vehiculo y devuelve puntuaciones ordenadas por criterio, util para comparar la percepcion entre mercados de habla china e inglesa.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Precision en chino (1.817 decisiones) | 91,25 % |
| Precision en ingles (1.817 decisiones emparejadas) | 86,74 % |
| Precision combinada (3.634 decisiones) | 88,99 % |

Las puntuaciones miden la concordancia con referencias adjudicadas por IA; el conjunto en ingles incluye traducciones marcadas para revision. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 9,5 GB en BF16; se recomienda al menos 16 GB de VRAM para servir el modelo con contexto de 16.384 tokens y cache KV de 2 GiB.
- GPU recomendadas: la integracion se valido en NVIDIA A800; son adecuadas GPU con soporte de BF16 como A100, H100 y A800.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el despliegue cualificado exige NVIDIA con driver compatible y compilador C/C++.
- Opciones de despliegue: exclusivamente vLLM 0.34.0 con la capa de compatibilidad incluida y el endpoint `/v1/systemone`; no se cualifica vLLM estandar sin parchear. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la configuracion de servicio usa `--max-num-seqs 1` y `--enforce-eager`, lo que sugiere un enfoque de baja concurrencia.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. El modelo es un fine-tune especializado de Qwen3.5-4B con cabeza de decision propia, por lo que su comparacion directa con clasificadores genericos o con el modelo base requeriria datos que no se aportan.

## Limitaciones y advertencias

- No es un modelo de chat-completion; usarlo como generador de texto libre no esta soportado.
- La calidad en ingles nativo o en dominios distintos al automovilistico no esta establecida; el ingles se evalua solo sobre traducciones emparejadas del chino.
- Las puntuaciones de benchmark miden concordancia con referencias adjudicadas por IA, no con anotacion humana, y el conjunto ingles incluye traducciones marcadas para revision.
- El contexto cualificado para calidad es de 8.192 tokens; los 16.384 tokens son solo capacidad de servicio probada.
- Requiere vLLM 0.34.0 mas la capa de compatibilidad incluida; versiones estandar de vLLM no estan cualificadas y el release no promete compatibilidad con otras versiones.
- El instalador verifica hashes de fuentes y crea una copia aislada del paquete; no edita la instalacion de vLLM existente.
- Solo texto: inferencia de imagen, audio y video no cualificada.
- Licencia de pesos Apache-2.0, pero los componentes del runtime tienen licencias distintas que deben revisarse para uso comercial.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.
- El servidor se enlaza localmente por defecto; para despliegue en red hay que configurar autenticacion y control de acceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/terry-ai/SocialDecider-Auto-4B-v1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de evaluacion (ingles): https://huggingface.co/datasets/terry-ai/SocialDecider-Auto-Holdout-EN-v1.0
- Repositorio de uso, serving y benchmarks: https://github.com/terry-code-lab/SocialDecider-Auto
- Detalles de benchmark: https://github.com/terry-code-lab/SocialDecider-Auto/blob/main/docs/benchmark.md
- Playground en ZeroGPU: https://huggingface.co/spaces/terry-ai/SocialDecider-Auto-Playground
- Coleccion de la familia de modelos: https://huggingface.co/collections/terry-ai/socialdecider-auto-v10-6b0ec9ca770e58a601f7eba9
