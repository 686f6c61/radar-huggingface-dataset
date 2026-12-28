# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-tt-model

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-tt-model es un bundle autocontenido de `tt-model-manager` publicado por Xylolabs que empaqueta los pesos cuantizados en formato `bfp4-packed` (19,55 GB) del modelo Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix, derivado a su vez del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B. El objetivo no es entrenar un modelo nuevo, sino ofrecer una ruta de despliegue reproducible sobre un unico chip Tenstorrent Blackhole (P150 / p300c, 1 chip) mediante el runtime `tensix-runner` y los kernels `tensix-kernels`.

El modelo subyacente es de tipo Nemotron H (etiqueta `nemotron_h`), con 30B parametros totales y 3B activos segun la nomenclatura A3B, lo que indica una arquitectura Mixture-of-Experts dispersa. El bundle expone un endpoint HTTP compatible con la API de OpenAI (`/health`, `/v1/models`, `/v1/chat/completions`) y soporta modo de razonamiento opcional mediante `enable_thinking` en `chat_template_kwargs`, desactivado por defecto.

Su relevancia es practica para evaluar hardware no-NVIDIA: permite ejecutar un modelo MoE de 30B en un solo chip Blackhole con un throughput medido de 92,14 tok/s en generacion a batch 1 y 890,19 tok/s en prefill de 512 tokens. La licencia de los pesos es OpenMDW-1.1 y los scripts y el manifiesto del bundle son Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (etiqueta `nemotron_h`); tipo Mixture-of-Experts segun nomenclatura A3B |
| Parametros totales | 30B (segun nomenclatura del ID) |
| Parametros activos | 3B (segun nomenclatura A3B del ID) |
| Longitud de contexto | `max_seq=4224` en la configuracion del bundle para 1 chip Blackhole |
| Tipos de cuantizacion | `bfp4-packed` (formato `bfloat4_b` / bfp4 empaquetado, 19,55 GB) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 para los pesos; Apache 2.0 para scripts y manifiesto del bundle |
| Formato de pesos | Bundle `tt-model-manager` con carpeta `bfp4-packed/` (pesos cuantizados para Tenstorrent) |
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B |
| Modelo intermedio | Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix (commit `f8bdc3e482`) |
| Hardware objetivo | Tenstorrent Blackhole, 1 chip (P150 / p300c), TDP 180 W |
| Runtime | `tensix-runner` + `tensix-kernels`, decodificacion trazada (`traced decode`) |
| Interfaz | API HTTP compatible con OpenAI (`/v1/chat/completions`) |

## Arquitectura y entrenamiento

El modelo subyacente corresponde a la familia Nemotron H de NVIDIA, identificada en la model card mediante la etiqueta `nemotron_h`. La nomenclatura del identificador (30B-A3B) indica 30 mil millones de parametros totales con 3 mil millones activos por token, patron propio de una arquitectura Mixture-of-Experts con enrutado disperso. No se dispone en la informacion proporcionada de detalles sobre el numero de expertos, la dimension del hidden state, el numero de capas ni el mecanismo de enrutado.

Tampoco se dispone de datos sobre el corpus de entrenamiento (numero de tokens, composicion del dataset) ni sobre si se aplicaron fases de RLHF, DPO u otras tecnicas de alineacion. La innovacion tecnica destacable de este bundle no es de entrenamiento sino de despliegue: la cuantizacion a `bfloat4_b` empaquetado (`bfp4-packed`) reduce el peso a 19,55 GB y permite ejecutar el modelo en un unico chip Tenstorrent Blackhole con decodificacion trazada, manteniendo paridad funcional entre ejecucion eager y trazada (32/32 comprobaciones). El bundle incluye soporte de modo de razonamiento activable por peticion y un formato propio para resultados de herramientas.

## Capacidades

- Generacion de texto autoregresiva con pipeline `text-generation` y endpoint compatible con OpenAI.
- Modo de razonamiento opcional: desactivado por defecto, se activa con `"chat_template_kwargs": {"enable_thinking": true}` en la peticion.
- Soporte de tool calling: la model card menciona resultados de herramientas en el formato propio del modelo y la conservacion de etiquetas de herramienta en las respuestas.
- Uso en flujos de agentes: el quickstart esta disenado para que un agente de codigo ejecute el bundle mediante una instruccion en texto.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Capacidades de vision o audio: no disponibles.
- Razonamiento multi-paso: no documentado de forma explicita, aunque el modo de razonamiento y el soporte de herramientas apuntan a ese uso.

## Casos de uso

- Evaluacion de hardware Tenstorrent Blackhole: el bundle permite medir un modelo MoE de 30B en un solo chip con cifras reproducibles (890,19 tok/s en pp512, 92,14 tok/s en tg128 a distancia 0 y 90,06 tok/s a distancia 4096), util para comparar frente a GPUs NVIDIA en el mismo rango de TDP (180 W).
- Despliegue de bajo consumo en edge o entornos con restriccion termica: al ejecutarse en un chip Blackhole con limite de 180 W y pesos de 19,55 GB, encaja en escenarios donde el consumo y la densidad de memoria importan mas que el pico de throughput.
- Asistente conversacional con tool calling: el endpoint `/v1/chat/completions` y el soporte de resultados de herramientas en formato propio permiten integrar el modelo en aplicaciones que consultan APIs externas o bases de datos.
- Agente de codigo automatizado: el quickstart con prompt para agentes de programacion y la API compatible con OpenAI facilitan su integracion en pipelines donde un agente instala, arranca y consulta el servidor local.
- Razonamiento con modo thinking bajo demanda: activando `enable_thinking` solo en las peticiones que lo requieren, se puede reservar el coste adicional de razonamiento para tareas complejas y mantener respuestas rapidas en el resto.
- Prototipado de inferencia en contexto medio: con `max_seq=4224` tokens, es adecuado para tareas de resumen, extraccion o clasificacion sobre documentos de longitud moderada, no para contextos muy largos.
- Banco de pruebas de cuantizacion bfp4: el bundle sirve para estudiar la perdida de calidad de `bfloat4_b` frente a precisiones mayores en un modelo MoE de 30B.

## Benchmarks y rendimiento

Rendimiento medido en un chip Blackhole `p300c` (limite TDP 180 W, batch 1, decodificacion trazada simple, MTP desactivado, con `--kernels`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Paridad |
|---|---:|---:|---:|---:|---|
| `bfp4-packed/` | 1 | 890,19 | 92,14 | 90,06 | eager==traced 32/32 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: los pesos `bfp4-packed` ocupan 19,55 GB; el bundle esta pensado para memoria del chip Blackhole, no para VRAM de GPU.
- GPU recomendadas: no aplica; el hardware objetivo es un chip Tenstorrent Blackhole (P150 / p300c) en configuracion de 1 chip.
- Compatibilidad con GPU consumer: no disponible; el bundle no documenta ejecucion en GPUs NVIDIA o AMD.
- Opciones de despliegue: `tt-model-manager` (`tt-model info`, `tt-model pull`, `tt-model serve --port 8000`) sobre `tensix-runner` y `tensix-kernels`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este bundle.
- Latencia y throughput: 890,19 tok/s en prefill de 512 tokens y 92,14 tok/s en generacion de 128 tokens a distancia 0, con caida minima a 90,06 tok/s a distancia 4096, en batch 1 y con TDP limitado a 180 W.
- Longitud maxima de secuencia en la configuracion del bundle: 4224 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-tt-model | 30B totales / 3B activos | 4224 (`max_seq`) | 890,19 tok/s pp512; 92,14 tok/s tg128 en 1 chip Blackhole | OpenMDW-1.1 (pesos) + Apache 2.0 (bundle) | Hugging Face, 0 descargas |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 30B totales / 3B activos | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face (modelo base) |
| Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix | 30B totales / 3B activos | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face (pesos referenciados) |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado: la configuracion del bundle fija `max_seq=4224` tokens, muy por debajo de los 32K-128K habituales en modelos de su tamano; no sirve para tareas que requieran ventanas largas.
- Cuantizacion agresiva: los pesos estan en `bfloat4_b` empaquetado; no se han publicado evaluaciones de calidad que cuantifiquen la degradacion frente al modelo base en precision completa.
- Sin datos de benchmarks de calidad: no hay MMLU, HumanEval ni GSM8K publicados para este bundle, por lo que no se puede comparar su rendimiento cognitivo con alternativas.
- Idiomas no informados: el campo de idiomas no esta disponible, por lo que no se garantiza un soporte multilingue solido.
- Dependencia de hardware especifico: solo funciona sobre Tenstorrent Blackhole con `tensix-runner` y `tensix-kernels`; no hay ruta documentada para GPU.
- Licencia: los pesos estan bajo OpenMDW-1.1, que impone condiciones propias distintas de Apache 2.0 o MIT; conviene revisar el texto antes de uso comercial. Los scripts del bundle son Apache 2.0.
- Proyecto comunitario: la propia model card indica que es un proyecto independiente no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el changelog registra correcciones recientes (formato de resultados de herramientas, errores en peticiones invalidas), lo que sugiere un estado temprano.
- Modo de razonamiento desactivado por defecto: si se espera comportamiento de razonamiento, hay que activarlo explicitamente en cada peticion.
- Riesgo de alucinacion: no disponible (no hay evaluaciones publicadas).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-tt-model
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Pesos Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/nemotron-labs-cascade-3-30b-a3b-tt-model/
- `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
