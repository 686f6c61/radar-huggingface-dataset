# stisiTT/gemma-4-12b-it-p150

## Resumen

gemma-4-12b-it-p150 es un paquete de despliegue publicado por el usuario stisiTT que adapta el modelo Google Gemma-4-12B-it para ejecutarse en un acelerador Tenstorrent Blackhole P150 (y P100) mediante el plugin vLLM de Tenstorrent. No se trata de un modelo nuevo ni de un ajuste fino: el repositorio contiene el manifiesto, el codigo de servicio y los perfiles de ejecucion necesarios para servir los pesos oficiales de Google en hardware no GPU, con un servidor compatible con la API de OpenAI en el puerto 20000.

La relevancia del artefacto es fundamentalmente de infraestructura: demuestra el funcionamiento de un modelo de 12B parametros en modo thinking sobre una unica die Blackhole con tensor parallelism 1 y muestreo en host, lo que obliga a desactivar el scheduling asincrono. El autor reporta un 71,7% en GPQA Diamond (thinking, exact_match) sobre 99 de los 198 documentos, frente al 78,8% que Google declara sobre el conjunto completo, una cifra que no es directamente comparable por la diferencia de cobertura.

El paquete se genero con tt-model-manager 0.1.0 (esquema de manifiesto 5.1) y esta pensado como bring-up experimental de la comunidad. El repositorio pesa 1,9 GB porque no incluye los pesos: estos se descargan aparte desde el repositorio oficial de Google en una revision concreta. La licencia, los idiomas y el pipeline no estan declarados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Google Gemma-4-12B-it); el paquete anade stack de servicio vLLM + vllm-tt-plugin sobre tt-metal |
| Parametros totales | 12B (segun el nombre del modelo base; no se detalla en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65536 tokens en los perfiles p150-eval y p100; 4096 en p150-smoke |
| Tipos de cuantizacion | no disponible (la model card no declara cuantizacion de los pesos) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos originales de google/gemma-4-12B-it descargados en la revision 707f0a3b8a3c7ad586ed01e27eafbad8a27dd0f7; el repo distribuye manifiesto e imagen, no pesos |

## Arquitectura y entrenamiento

El modelo subyacente es Google Gemma-4-12B-it, un transformer decoder-only de 12B parametros en su variante instruction-tuned, del que esta ficha no aporta detalles de composicion del dataset ni de las etapas de alineacion (RLHF/DPO), por lo que esos datos deben consultarse en la model card oficial de Google. La contribucion de este repositorio es el empaquetado de inferencia: una imagen construida sobre tt-metal en el commit 7d54a363f0cb5ccb0fc0ff8a63fb35398a4ba0b4 (arbol sucio, con cambios no commiteados incluidos en la imagen), vLLM v0.26.0 y vllm-tt-plugin en el commit bef89e429e202caa38d3e3c8a24da4e8cc02405a, con digest del codigo 3bed9dc451aa0fb8 y fecha de build 2026-09-12.

La configuracion de servicio es deliberadamente conservadora: TP=1, max_num_seqs=1, muestreo en host y scheduling asincrono desactivado, lo que limita el despliegue a un unico usuario concurrente. El bundle apunta a una sola die Blackhole P150 en malla 1x1 con fabric deshabilitado; en una p300c (dos dies P150 unidas por ethernet) es obligatorio GEMMA4_FABRIC=off, valor ya incluido en el entorno por defecto. El primer arranque compila kernels para el dispositivo y tarda varios minutos; el servidor esta listo cuando registra "Application startup complete".

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con etiquetas think gestionadas por el stack de servicio.
- Respuesta a instrucciones (variante -it del modelo base).
- Servidor compatible con la API de OpenAI en el puerto 20000 (o el siguiente libre si esta ocupado), lo que permite reutilizar clientes y SDK existentes.
- Ventana de contexto de hasta 65536 tokens en los perfiles de evaluacion y de 4096 en el perfil de smoke.
- Soporte de tool calling, agentes o capacidades multimodales: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de hardware alternativo: servir Gemma-4-12B-it en una Blackhole P150 o P100 para medir latencia y calidad frente a una GPU equivalente, usando el perfil p150-eval con 65536 tokens de contexto.
- Pruebas de humo de integracion: el perfil p150-smoke con max_model_len 4096 permite validar el pipeline completo (descarga de pesos, compilacion de kernels, arranque del servidor) antes de lanzar una evaluacion larga.
- Desarrollo de aplicaciones contra una API compatible con OpenAI: al exponer el endpoint en el puerto 20000, los equipos pueden apuntar sus clientes existentes sin cambiar codigo y comparar respuestas con las de un backend GPU.
- Benchmarking interno de razonamiento: replicar la medicion de GPQA Diamond en modo thinking con exact_match para comparar el resultado local con el 78,8% declarado por Google sobre los 198 documentos completos.
- Laboratorios de investigacion con hardware Tenstorrent: validar el plugin vLLM y la pila tt-metal en un caso real de 12B parametros antes de invertir en despliegues mayores.
- Demostraciones de un solo usuario: dado que max_num_seqs=1 y el scheduling asincrono esta desactivado, encaja en sesiones interactivas o demos controladas donde la concurrencia no es un requisito.
- Reproducibilidad de builds: el repositorio fija commits de tt-metal, vLLM y vllm-tt-plugin, lo que permite reconstruir el entorno exacto para auditar resultados.

## Benchmarks y rendimiento

| Benchmark | Este paquete | Google (referencia) | Notas |
|---|---|---|---|
| GPQA Diamond (thinking, exact_match) | 71,7% | 78,8% | 99 de 198 documentos frente al conjunto completo; no directamente comparable |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- Acelerador: una die Tenstorrent Blackhole P150 (perfil por defecto p150-eval y perfil p150-smoke) o P100 (perfil p100); malla 1x1 y fabric deshabilitado.
- En p300c (dos dies P150 por ethernet) es necesario GEMMA4_FABRIC=off, ya incluido en el entorno por defecto.
- VRAM: no aplica en el sentido habitual; el modelo se ejecuta en memoria del acelerador Tenstorrent, no en GPU. No se especifica el consumo de memoria del dispositivo.
- GPU: no se soportan GPU en este paquete; el stack es especifico de tt-metal y vllm-tt-plugin.
- Despliegue: tt-model pull con --with-weights y tt-model serve con --profile; servidor OpenAI-compatible en el puerto 20000. No se mencionan vLLM estandar, llama.cpp, Ollama ni TGI para este artefacto.
- Concurrencia: max_num_seqs=1, un solo usuario; no hay datos de throughput ni de latencia por token.
- El primer arranque compila kernels y tarda varios minutos.
- Apagado: usar tt-model stop; un docker kill o docker rm -f deja la tarjeta incapaz de cargar modelos hasta reiniciar el host, y un reset de la tarjeta no es suficiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-12b-it-p150 (este paquete) | 12B | 65536 (4096 en smoke) | Blackhole P150 / P100 | no disponible | Hugging Face, 0 descargas |
| google/gemma-4-12B-it | 12B | no disponible en esta ficha | GPU convencional | no disponible en esta ficha | Hugging Face (oficial) |
| Despliegues vLLM estandar de modelos 12B | ~12B | variable | GPU NVIDIA/AMD | segun modelo | amplia |

La comparacion con alternativas de la misma categoria en hardware Tenstorrent no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Bring-up experimental de la comunidad: no es un artefacto oficial de Google ni de Tenstorrent, y el arbol de tt-metal usado esta sucio, con cambios no commiteados incluidos en la imagen.
- Un solo usuario concurrente (max_num_seqs=1) y scheduling asincrono desactivado por el muestreo en host; no apto para produccion con carga concurrente.
- El resultado de GPQA Diamond (71,7%) se obtuvo sobre 99 de 198 documentos, por lo que no es comparable con el 78,8% de Google sobre el conjunto completo.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; deben evaluarse sobre el modelo base.
- Licencia no declarada en la ficha de Hugging Face: verificar los terminos de Gemma antes de cualquier uso comercial.
- Idiomas soportados no declarados.
- El repositorio no contiene los pesos; requiere descargarlos desde el repositorio oficial de Google en la revision indicada.
- Un apagado brusco del contenedor inutiliza la tarjeta hasta reiniciar el host.
- Repositorio sin descargas ni likes en el momento de la consulta: sin validacion externa de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stisiTT/gemma-4-12b-it-p150
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Commit de tt-metal: https://github.com/tenstorrent/tt-metal/commit/7d54a363f0cb5ccb0fc0ff8a63fb35398a4ba0b4
- Release de vLLM v0.26.0: https://github.com/vllm-project/vllm/releases/tag/v0.26.0
- Commit de vllm-tt-plugin: https://github.com/tenstorrent/vllm-tt-plugin/commit/bef89e429e202caa38d3e3c8a24da4e8cc02405a
