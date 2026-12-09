# webbrain-one/WebBrain-LingLoop-8B-A1.3B-GGUF

## Resumen

WebBrain-LingLoop-8B-A1.3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por webbrain-one, orientado especificamente a tareas de tool calling y automatizacion de navegador. Parte de la base Ling-3.0-tiny y anade una innovacion estructural denominada looped transformer: las capas centrales del modelo se ejecutan dos veces e intercambian estado a traves de un adaptador de 12,63 millones de parametros, mientras los pesos base permanecen congelados. El resultado es un modelo de 7.906.024.864 parametros totales con aproximadamente 1.300 millones de parametros activos por token.

La version aqui descrita es la cuantizacion GGUF publicada en Hugging Face, con soporte para la arquitectura `bailingmoe3_loop`. El autor mantiene los tensores de bucle (reader/gate) en FP32 y solo cuantiza los pesos base congelados, lo que preserva la fidelidad del mecanismo de bucle incluso en cuantizaciones agresivas.

El modelo resulta relevante porque demuestra que un MoE de ~8B con ~1,3B activos puede acercarse a modelos mucho mayores en tool calling: segun los datos del autor, alcanza un 61,25% en la media BFCL, a 6,25 puntos de Qwen3.8-27B y por encima de Qwen3.6-35B-A3B. Su destino principal es el agente de navegador WebBrain, pero el checkpoint GGUF es utilizable de forma general con el motor LingLoop Engine.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con looped transformer (`bailingmoe3_loop`), basada en Ling-3.0-tiny |
| Parametros totales | 7.906.024.864 |
| Parametros activos | ~1.300 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q6_K, Q4_K_M, Q4_K_M con salida BF16, IQ4_XS mixto con salida BF16, IQ3_M mixto con salida BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); checkpoint original en safetensors |
| Tamano del repo | 43,2 GB |
| Adaptador de bucle | 12,63 M de parametros (FP32 en GGUF) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con una modificacion estructural clave: un subconjunto de capas centrales se ejecuta dos veces, de modo que la segunda pasada recibe el estado de la primera a traves de un adaptador ligero de 12,63 millones de parametros. Los pesos base de Ling-3.0-tiny se mantienen congelados durante el entrenamiento de dicho adaptador, lo que abarata el ajuste y concentra la capacidad nueva en el mecanismo de bucle. El prefijo `A1.3B` indica los parametros activos por token, coherente con un MoE de ~8B totales.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La model card si documenta que la evaluacion se realizo con prompts y limites de tokens emparejados entre builds, y que las cuantizaciones GGUF mantienen los tensores de bucle en FP32, una decision tecnica que evita la degradacion del adaptador bajo cuantizacion. El modelo requiere el motor LingLoop Engine (soporte `bailingmoe3_loop`); los comandos genericos de llama.cpp y Ollama no son la configuracion soportada.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Tool calling y function calling, con evaluacion especifica en BFCL de un turno y multi-turno.
- Razonamiento multi-paso orientado a agentes, con mejora notable en multi-turno respecto al modelo base (de 2/20 a 6/20 en la evaluacion del autor).
- Automatizacion de navegador: el modelo se disena para el agente WebBrain (chat con paginas y PDF, tareas de navegador).
- Seguimiento de instrucciones, medido con IFEval estricto (77/120 en Q4_K_M).
- Capacidades de vision: las suites de evaluacion incluyen pruebas no visuales y el autor menciona suites no visuales en su media; no se confirma soporte de vision en el checkpoint GGUF.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de navegador autonomo: integrado en WebBrain, el modelo puede interpretar el DOM textual de una pagina (MiniWoB++ con observaciones de DOM de texto) y emitir acciones de navegacion, aprovechando su entrenamiento especifico en tool calling.
- Automatizacion de tareas web repetitivas: rellenar formularios, extraer datos de paginas y encadenar pasos multi-turno, gracias a la mejora en BFCL multi-turno frente al modelo base.
- Asistente de chat sobre documentos y PDF: el agente WebBrain permite conversar con paginas y PDF; el modelo actua como motor de razonamiento local sin enviar datos a la nube.
- Ejecucion local en hardware de consumo: con builds de 4,34 a 5,62 GB, cabe en GPU de gama media y permite despliegues de privacidad estricta en portatiles o estaciones de trabajo.
- Integracion en pipelines de agentes con function calling: su formato conversacional y su soporte de herramientas lo hacen apto para orquestadores que necesiten un modelo pequeno que decida que funcion invocar y con que argumentos.
- Prototipado de asistentes con contexto de navegador: util para desarrolladores que quieran construir extensiones o automatizaciones web sin depender de APIs externas, usando LingLoop Engine como runtime.
- Evaluacion de cuantizaciones en produccion: el repo incluye builds comparados con la misma bateria de 700 casos, lo que facilita elegir el equilibrio tamano/calidad para un despliegue concreto.

## Benchmarks y rendimiento

Datos publicados por el autor (evaluacion propia, no verificacion independiente):

| Build GGUF | Tamano | Media ocho suites | Media BFCL |
|---|---:|---:|---:|
| Q4_K_M con salida BF16 | 5,13 GB | 57,51% | 59,38% |
| Q4_K_M publicado | 5,62 GB | 57,00% | 59,38% |
| IQ3_M mixto con salida BF16 | 4,34 GB | 55,66% | 57,50% |
| BF16 | 15,85 GB | 54,31% | 52,50% |
| IQ4_XS mixto con salida BF16 | 4,95 GB | 53,65% | 58,12% |

Comparativa BFCL (media de dos suites, 80 casos de un turno y 20 multi-turno):

| Modelo | Media BFCL |
|---|---:|
| Qwen3.8-27B | 67,50% |
| WebBrain-LingLoop-8B-A1.3B | 61,25% |
| Qwen3.6-35B-A3B | 53,13% |
| Ling-3.0-tiny | 50,63% |
| Inkling-2-Mini | 40,63% |
| SenseNova-Loop-9B | 11,88% |

Comparativa emparejada con Ternary Bonsai 2.5 27B PTQ1_0:

| Benchmark | LingLoop Q4_K_M | Bonsai PTQ1_0 |
|---|---:|---:|
| BFCL un turno | 75/80 (93,75%) | 72/80 (90,00%) |
| BFCL multi-turno | 5/20 (25,00%) | 5/20 (25,00%) |
| IFEval estricto | 77/120 (64,17%) | 73/120 (60,83%) |

Todas las pruebas se ejecutaron en una RTX 5090 con la misma build de llama.cpp y los mismos 700 casos. La media de ocho suites pondera igual las suites no visuales; la media BFCL pondera igual un turno y multi-turno.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,6 GB para Q4_K_M, ~5,1 GB para Q4_K_M con salida BF16, ~4,3 GB para IQ3_M mixto y ~15,9 GB para BF16 (sin contar overhead de contexto y KV cache).
- GPU recomendadas: RTX 5090 (usada por el autor en las pruebas), RTX 4090, RTX 4080, RTX 3090; A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para las cuantizaciones IQ3_M/IQ4_XS y Q4_K_M; 16 GB o mas para BF16.
- Opciones de despliegue: LingLoop Engine es el runtime soportado (requiere `bailingmoe3_loop`); llama.cpp y Ollama genericos no estan soportados segun el autor.
- Latencia y throughput: no disponibles; solo se documenta que las pruebas se hicieron en RTX 5090 sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WebBrain-LingLoop-8B-A1.3B | 7,9B totales / ~1,3B activos | no disponible | 61,25% | no disponible | GGUF y safetensors en HF |
| Qwen3.8-27B | 27B | no disponible | 67,50% | no disponible | no disponible en la informacion |
| Qwen3.6-35B-A3B | 35B totales / 3B activos | no disponible | 53,13% | no disponible | no disponible en la informacion |
| Ling-3.0-tiny | no disponible | no disponible | 50,63% | no disponible | no disponible en la informacion |
| Ternary Bonsai 2.5 27B PTQ1_0 | 27B | no disponible | 57,50% (Q4_K_M equivalente) | no disponible | GGUF en HF |

El modelo destaca por ofrecer una media BFCL superior a modelos con muchos mas parametros totales (Qwen3.6-35B-A3B, Bonsai 27B) manteniendo un tamano de archivo de 4-6 GB en cuantizacion.

## Limitaciones y advertencias

- Los benchmarks son autoevaluados por el autor con 700 casos y prompts propios; no hay verificacion independiente.
- El multi-turno en BFCL sigue siendo debil: 5/20 o 6/20 segun la build, muy por debajo del un turno (75/80); no es fiable para cadenas largas de herramientas sin supervision.
- Requiere LingLoop Engine; no funciona con llama.cpp u Ollama estandar, lo que limita el ecosistema de herramientas disponible.
- Licencia no especificada: no se puede confirmar el uso comercial; hay que contactar con el autor antes de integrarlo en produccion.
- Idiomas soportados no documentados; no se recomienda asumir buen rendimiento fuera del ingles sin evaluacion propia.
- Longitud de contexto no publicada: planificar el contexto del agente a ciegas es arriesgado.
- Riesgo de alucinacion y sesgos: no hay informacion sobre evaluaciones de seguridad, sesgo o tasas de alucinacion.
- La evaluacion de vision es ambigua: la media de ocho suites excluye suites visuales, por lo que no se debe asumir soporte multimodal en el GGUF.
- El checkpoint base esta congelado y solo se entrena el adaptador de bucle; puede tener menor plasticidad que un ajuste completo para dominios muy alejados del original.

## Enlaces

- Modelo GGUF: https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B-GGUF
- Modelo base (safetensors): https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B
- LingLoop Engine: https://github.com/esokullu/lingloop-engine#run
- WebBrain: https://webbrain.one/
- Repositorio WebBrain en GitHub: https://github.com/webbrain-one/webbrain
- Ternary Bonsai 2.5 27B PTQ1_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
