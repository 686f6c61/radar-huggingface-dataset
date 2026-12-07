# staccs/DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF es una cuantizacion vectorial (VQ) del modelo DeepSeek-V4.1-Flash-1017, publicado por el usuario staccs en Hugging Face. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) de DeepSeek con 763.000 millones de parametros declarados en la model card, de los cuales el repositorio safetensors reporta 102.247.695.722 parametros totales. La cuantizacion reduce los pesos de 307,2 GB a 99,1 GB mediante VQ de 12 bits en las capas 0-13 y de 10 bits en las capas 14-39, manteniendo intactas las tablas Engram (203,1 GB) y el drafter MTP.

El objetivo del autor es hacer que un modelo de la clase de 763B quepa en una unica maquina de 128 GB de memoria unificada, en concreto un Ryzen AI Max+ 395 con 96 GB de memoria grafica variable, o en una GPU con al menos 104 GB (probado en una H200 NVL). Se trata, por tanto, de una build orientada a despliegue local en hardware de gama alta de consumo profesional, no a servidores multi-GPU.

La relevancia de esta ficha radica en que documenta un compromiso explicito entre tamano y fidelidad: la perplejidad en WikiText-2 sube de 1,838 a 3,615 y la coincidencia de siguiente palabra con el original cae al 74,5 %. El autor advierte que no se han medido aun puntuaciones en tareas reales de codigo o QA, por lo que cualquier evaluacion de produccion debe hacerse por cuenta del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con tablas Engram y drafter MTP; cuantizacion vectorial (VQ) |
| Parametros totales | 102.247.695.722 (safetensors); la model card declara 763B para el modelo base |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (valor de `-c` en el ejemplo de `llama-server`; no confirmado como maximo oficial) |
| Tipos de cuantizacion | VQ 12-bit (capas 0-13) y VQ 10-bit (capas 14-39); fichero `q4k` de 92,31 GiB reportado en la tabla del autor |
| Idiomas soportados | ingles (campo `language: en` en la model card) |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero `DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-q4k-mtpnative.gguf`, 99.116.576.416 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek con 384 expertos enrutados por capa, segun la propia model card, acompanado de tablas Engram de n-gramas (203,1 GB) y un drafter MTP (multi-token prediction) para decodificacion especulativa. La build de staccs no entrena ni ajusta nada: aplica cuantizacion vectorial sobre los pesos del modelo original, manteniendo las tablas Engram sin modificar a partir de los shards de DeepSeek y conservando el drafter MTP. El autor afirma que no se modifica ningun bit base (`0` base bits modified).

La innovacion tecnica de esta ficha no esta en el entrenamiento sino en la compresion: frente a la build de Baekpica (VQ 13-bit en capas 0-13 y 12-bit en 14-39, 113,6 GB), esta usa 12 y 10 bits respectivamente, lo que ahorra 15 GB a costa de unos 4 puntos de coincidencia de siguiente palabra. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO. Tampoco se detalla el algoritmo exacto de cuantizacion vectorial mas alla de la profundidad de bits por capa.

## Capacidades

- Generacion de texto en ingles: respuestas conversacionales y de conocimiento factual, verificado con el ejemplo de Canberra en la model card.
- Generacion de codigo: el autor verifica una funcion Python `nth_prime` con doctests correctos (`nth_prime(1) == 2`, `nth_prime(10) == 29`).
- Razonamiento de varios pasos: heredado del modelo base, aunque el autor advierte de un razonamiento largo "mas inestable" tras la cuantizacion.
- Modo thinking: la model card menciona ejecucion con "thinking off"; se asume soporte de etiquetas think en el modelo base, no confirmado en esta build.
- Decodificacion especulativa mediante el drafter MTP incluido.
- Soporte de API compatible con OpenAI `/v1` a traves del runtime `qwencoin`.
- Capacidades multilingues: limitadas al ingles segun el campo `language` de la model card.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Vision y audio: no disponible.

## Casos de uso

- Despliegue local de un modelo de clase 763B en una sola maquina de 128 GB: el caso central de la build. Un investigador con un Ryzen AI Max+ 395 o una GPU de 104 GB o mas puede cargar el modelo completo sin infraestructura multi-GPU, a costa de aceptar la perdida de fidelidad documentada.
- Prototipado de asistentes conversacionales en ingles: con 46-54 tok/s de decodificacion en una H200 NVL y 0,24-0,31 s hasta el primer token, es viable para demos interactivas y pruebas de concepto de chat multi-turno.
- Generacion de codigo asistida en entornos aislados: el modelo produce funciones Python con doctests correctos, adecuado para experimentacion offline donde no se requiera la precision del modelo original.
- Evaluacion comparativa de tecnicas de cuantizacion: util para investigadores que quieran medir el impacto de VQ de 10/12 bits frente a 12/13 bits sobre la perplejidad y la coincidencia de siguiente palabra, con cifras de referencia ya publicadas (3,615 frente a 1,838 de perplejidad).
- Pruebas de pipelines con API compatible OpenAI: el runtime `qwencoin` expone `/v1`, lo que permite integrar el modelo en herramientas que ya hablan el protocolo de OpenAI sin cambiar el codigo cliente.
- Investigacion sobre tablas Engram y decodificacion MTP: al conservar ambas intactas, sirve para estudiar el comportamiento de estas componentes en un entorno de recursos limitados.
- Educacion y divulgacion: permite demostrar en una sola maquina el funcionamiento interno de un MoE de gran escala con expertos enrutados y drafter especulativo.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son metricas de fidelidad respecto al modelo original y velocidad de inferencia, no benchmarks de tareas estandar.

| Metrica | Original (DeepSeek) | Baekpica VQ GGUF | Esta build |
|---|---|---|---|
| Perplejidad WikiText-2 | 1,838 | no publicada | 3,615 |
| Coincidencia de siguiente palabra (WikiText-2) | 100 % (referencia) | 78,5 %* | 74,5 % |
| KL medio frente al original (WikiText-2) | 0 (referencia) | 0,694* | 0,797 |
| Velocidad de decodificacion (un stream) | no disponible | 54-66 tok/s (DGX Spark) | 46-54 tok/s (1x H200 NVL, medido) |
| Time to first token | no disponible | no disponible | 0,24-0,31 s |
| Peso en disco | 307,2 GB | 113,6 GB | 99,1 GB |

\* Cifras de Baekpica medidas por YoungAi sobre el modelo base sin cuantizar y con una ventana de texto distinta, segun la model card; no son estrictamente comparables con las de esta build. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 111 GiB o mas segun la tabla del autor para el fichero `q4k` de 92,31 GiB; el objetivo declarado es una maquina de 128 GB de memoria unificada.
- GPU recomendadas: 1x H200 NVL (probado, CUDA 13, sm_90); cualquier GPU con 104 GB o mas de VRAM. El autor indica que un Strix Halo con Linux nativo no esta probado.
- Consumer GPU: no cabe en ninguna GPU de consumo convencional (RTX 4090 con 24 GB, etc.). El caso "consumer" que contempla el autor es el Ryzen AI Max+ 395 con 96 GB de memoria grafica variable, no probado en esta build.
- Opciones de despliegue: runtime propietario `ds4-dfm-rs` con un parche pequeno (`ds4-server`); el autor afirma explicitamente que llama.cpp, vLLM y Ollama no pueden cargarlo. La model card incluye un comando `llama-server` como "raw GGUF preview", lo que contradice parcialmente esa afirmacion y debe tratarse con cautela.
- Descarga total: aproximadamente 302,2 GB en disco, de los cuales 203,1 GB son las tablas Engram sin modificar.
- Latencia y throughput: 5,2 s para copiar los pesos a la GPU, servidor listo en 10 s, 46-54 tok/s en respuestas de 400 tokens y 0,24-0,31 s hasta el primer token, medidos en 1x H200 NVL con greedy y thinking off.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peso en disco | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 (original) | 763B declarados | no disponible | 307,2 GB (510,3 GB con Engram) | 1,838 | MIT (base) | Hugging Face, requiere servidor multi-GPU |
| Baekpica VQ GGUF | 763B declarados | no disponible | 113,6 GB (~318 GB total) | no publicada | no disponible | Hugging Face, DGX Spark |
| Esta build (lecore vq10sh12) | 763B declarados | 65.536 tokens (segun ejemplo) | 99,1 GB (302,2 GB total) | 3,615 | MIT | Hugging Face, GPU de 104 GB o maquina de 128 GB |

No se dispone de datos de benchmarks de tareas que permitan comparar calidad funcional con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Perdida de calidad documentada: perplejidad de 3,615 frente a 1,838 del original y solo 74,5 % de coincidencia de siguiente palabra, con errores claros en algunas predicciones.
- No se han medido puntuaciones en tareas reales (codigo, QA); el autor solo aporta fidelidad de siguiente palabra y unas pocas pruebas puntuales.
- Runtime restringido: requiere `ds4-dfm-rs` con parche; llama.cpp, vLLM y Ollama no pueden cargarlo segun el autor, aunque la model card incluye un ejemplo con `llama-server` que conviene verificar.
- Descarga de aproximadamente 302 GB por las tablas Engram, aunque el fichero principal sea de 99 GB.
- Idiomas: solo ingles declarado; no hay soporte multilingue confirmado.
- Sin calibracion ni sidecar de correccion, a diferencia de otras builds; el autor lo senala como debilidad frente a la version de 113,6 GB.
- Riesgo de alucinacion incrementado respecto al original: el propio autor advierte de "mas fallos facticos y razonamiento largo mas inestable".
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia MIT permite uso comercial, pero la calidad degradada y la dependencia de un runtime no estandar deben evaluarse antes de produccion.
- El campo `language` y la ficha no documentan limites de contexto oficiales; el valor de 65.536 tokens proviene de un ejemplo de linea de comandos, no de una especificacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Build de referencia Baekpica: https://huggingface.co/Baekpica/DeepSeek-V4.1-Flash-1017-VQ-GGUF
- Chat en navegador: https://aichat.fyi/?model=staccs/DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF
- Plugin de un clic: https://aichat.fyi/buzz?model=staccs/DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF
- Script de arranque: https://aichat.fyi/run.sh
