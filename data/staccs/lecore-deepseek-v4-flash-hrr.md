# staccs/lecore-deepseek-v4-flash-hrr

## Resumen

lecore-deepseek-v4-flash-hrr es un overlay de pesos publicado por el usuario staccs sobre el modelo base deepseek-ai/DeepSeek-V4-Flash-0731. No se trata de un modelo nuevo ni de un reentrenamiento: el repositorio contiene un unico shard parcheado (model-00001-of-00048.safetensors, correspondiente a embed.weight) con 64 filas de embedding previamente sin usar (indices 128000-128063), mas un fichero de configuracion lecore.json. Los otros 47 shards permanecen intactos respecto al modelo base con licencia MIT.

El valor anadido no esta en los pesos, sino en el gateway leCore que el autor expone como API compatible con OpenAI en https://lecore-front.fly.dev/v1, con identificador de modelo deepseek-v4-flash. Ese gateway implementa un sidecar de memoria basado en representaciones holograficas (HRR/VSA) y en recuperacion lexica Okapi BM25 sobre fragmentos de unos 600 caracteres, que permite "vincular" corpus externos y consultarlos sin que el transformer atienda esos tokens. La atencion del modelo, segun la propia model card, no esta modificada.

Es relevante ahora porque ejemplifica un patron de despliegue (memoria externa tipo sidecar sobre un modelo abierto) que reduce el coste por consulta en cargas de corpus grandes, aunque las cifras publicadas por el autor son dificiles de verificar de forma independiente y el repositorio tiene un uso muy bajo (69 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (DeepSeek V4 Flash) con atencion sin modificar; overlay de embeddings y sidecar HRR/BM25 externo en el gateway |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no disponible |
| Longitud de contexto | 131072 tokens en vLLM (max_model_len); 32768 tokens en el despliegue citado en la model card; 128000000 tokens declarados por GET /v1/models como contexto usable del cliente via spill y bind |
| Tipos de cuantizacion | fp8 (etiqueta del repo); resto no disponible |
| Idiomas soportados | en (ingles) segun la model card; no se listan otros |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 1 parcheado) + lecore.json; transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia DeepSeek V4 en variante Flash. El overlay no introduce cambios en la atencion ni en el resto de la red: sustituye un unico shard de embeddings y anade metadatos de configuracion. No hay evidencia en la informacion disponible de entrenamiento adicional, RLHF, DPO ni ampliacion de contexto mediante fine-tuning.

La innovacion declarada es externa al modelo. El gateway leCore implementa un sidecar que combina: (1) recuperacion lexica Okapi BM25 sobre fragmentos de aproximadamente 600 caracteres, que es la ruta activa en produccion desde la correccion del 2026-08-15; (2) un codificador VSA/HRR con dimension 1024, IDF por hoja y k <= 0.1*D, que actua como brazo de reserva ("dead dense-VSA arm" segun el codigo del servidor) cuando BM25 no esta disponible o el corpus excede el limite; y (3) una etapa densa con bge cuantizado (SEMANTIC_STAGE) que esta desactivada por defecto y tambien en produccion. El flujo consiste en vincular un corpus (POST /v1/hrr/bind), recuperar el fragmento relevante y inyectarlo en el prompt, de modo que el transformer solo procesa la porcion recuperada.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base DeepSeek V4 Flash.
- Memoria persistente entre turnos mediante el sidecar: la model card reporta 5/5 recuperaciones de un nonce frente a 0/5 del modelo base sin contexto pegado, y 3/3 frente a 0/3 en pruebas de tres hechos a lo largo de un hilo.
- Recuperacion sobre corpus externos de gran tamano: el autor cita un caso de 99 millones de palabras (Wikipedia) con 33 items y un consumo de 938 gpu_tokens en 9,6 s.
- Spill automatico de prompts largos: un prompt de unos 98k tokens se deriva al sidecar y vLLM procesa 2090 tokens, recuperando un needle colocado mas alla de los 32k.
- Compatibilidad con clientes OpenAI (Cursor y cualquier SDK con Base URL configurable).
- Aislamiento de sesiones mediante cabeceras opcionales X-HRR-Context y X-HRR-Thread.
- Capacidades de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Multilingue: solo se declara ingles.

## Casos de uso

- Atencion al cliente con memoria de conversacion: el sidecar conserva hechos mencionados en turnos anteriores y los reinyecta sin reenviar el historial completo, lo que reduce el coste por turno en conversaciones largas.
- Analisis de documentacion corporativa extensa: se vincula un conjunto de manuales o politicas internas una sola vez y cada consulta factura unicamente el fragmento recuperado, en lugar de cargar el corpus entero en el prompt.
- Asistentes sobre base de conocimiento tipo enciclopedia: el caso citado de 99 millones de palabras con 33 items encaja en busquedas factuales sobre corpus que no caben en ninguna ventana de contexto convencional.
- Procesamiento de expedientes o contratos largos: el spill automatico permite enviar prompts de decenas de miles de tokens a un despliegue con max_model_len de 32768 sin que el cliente tenga que trocear manualmente.
- Integracion en IDE o editor de codigo: al ser compatible con la API de OpenAI, puede configurarse como endpoint en Cursor u otros clientes que ya hablan ese protocolo.
- Evaluacion de arquitecturas de memoria externa: util como banco de pruebas para comparar recuperacion lexica (BM25) frente a aproximaciones vectoriales en cargas de recuperacion aumentada.
- Prototipado de agentes con estado entre pasos: la cabecera X-HRR-Thread permite aislar ejecuciones de laboratorio y mantener contexto entre llamadas sucesivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las tarjetas de agente (SWE, Terminal-Bench, DeepSWE) no se volvieron a ejecutar y que la comparacion de capacidad usa temperaturas y configuraciones distintas entre brazos, por lo que no constituye una comparacion controlada. Los unicos datos citados son de memoria y coste:

| Metrica | Modelo base (sticky off) | Overlay (sticky on) |
|---|---|---|
| Recuperacion de nonce sin pegar contexto | 0/5 | 5/5 |
| Tres hechos en un hilo sin historial en messages | 0/3 | 3/3 |
| Prompt de 98k tokens con needle mas alla de 32k | error 400 / rechazo | recuperado (2090 tokens vistos por vLLM) |
| Corpus de 99M palabras, 33 items | no aplica | hecho recuperado, 938 gpu_tokens, 9,6 s |
| Corpus de 1000M palabras | no aplica | no completado (fallo alrededor de 12M palabras) |

## Requisitos de hardware

- VRAM estimada: la model card menciona una carga de aproximadamente 156 GB para el worker en frio, coherente con un modelo en fp8 sobre 2 GPU.
- GPU recomendadas segun el autor: 2x H200 o 2x RTX PRO 6000 Blackwell, con el worker en scale-to-zero y volumen fijado a la region CA-MTL-3.
- GPU de consumo: no hay indicacion de que quepa en una sola GPU consumer; el repositorio de 1,1 GB solo contiene el overlay, no los pesos completos.
- Opciones de despliegue: transformers y vLLM para el modelo base; el acceso practico es la API compatible con OpenAI del gateway leCore. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: arranque en frio de varios minutos tras inactividad; el caso de 99M palabras reporta 9,6 s por consulta. No hay datos de throughput sostenido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria externa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lecore-deepseek-v4-flash-hrr | no disponible (base V4 Flash) | 32768-131072 en atencion; 128M declarados via sidecar | Si (BM25 + HRR) | MIT | Repo HF + API propia |
| deepseek-ai/DeepSeek-V4-Flash-0731 | no disponible | no disponible | No | MIT | Pesos abiertos |
| Otros modelos con RAG externo (soluciones genericas) | variable | limitado a la ventana del modelo | Si, mediante recuperacion vectorial | variable | variable |

La comparacion con alternativas concretas de la misma categoria no esta disponible en la informacion proporcionada; el unico contraste documentado es contra el propio modelo base.

## Limitaciones y advertencias

- La recuperacion en produccion es lexica (BM25), no semantica: consultas parafraseadas o con vocabulario distinto al del corpus pueden fallar donde un recuperador denso acertaria.
- El brazo VSA/HRR esta descrito en el propio codigo del servidor como "dead dense-VSA arm" y solo se activa como reserva; la etapa densa con bge esta desactivada.
- El limite practico del corpus vinculado esta alrededor de 12 millones de palabras; el caso de 1000 millones de palabras no se completo y el autor pide no citarlo.
- El contexto de 128 millones de tokens es un dato del cliente (spill y bind), no de la atencion; el transformer sigue limitado a 32768 o 131072 tokens segun despliegue.
- No hay evidencia de reentrenamiento ni de mejora en razonamiento, codigo o tareas de agente; las tarjetas SWE, Terminal-Bench y DeepSWE no se volvieron a ejecutar.
- El repositorio solo contiene el overlay de embeddings, no los pesos completos: descargarlo no proporciona un modelo funcional por si solo.
- El servicio depende de un worker scale-to-zero en una region concreta; si no hay GPU disponibles, las peticiones esperan o fallan, lo que el autor atribuye a colocacion y no a autenticacion.
- Riesgo de alucinacion: no se documenta evaluacion especifica; al inyectar fragmentos recuperados, un fallo de recuperacion puede producir respuestas confiadas sin respaldo en el corpus.
- Idiomas: solo se declara ingles; el comportamiento en castellano no esta verificado.
- Licencia MIT en los pesos del overlay, pero el uso del gateway implica dependencia de un servicio externo operado por el autor, con las implicaciones de disponibilidad y privacidad que ello conlleva.
- Cifras de rendimiento y memoria proceden del propio autor y no se han verificado de forma independiente; el repositorio tiene un uso muy bajo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/lecore-deepseek-v4-flash-hrr
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- API publica leCore: https://lecore-front.fly.dev/v1
- Prueba de chat para usuario final: https://huggingface.co/staccs/lecore-deepseek-v4-flash-hrr/blob/main/hf-user-test.md
- Pull request citado en la model card: https://github.com/staccDOTsol/leCore/pull/4
