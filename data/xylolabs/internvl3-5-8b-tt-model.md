# Xylolabs/InternVL3.5-8B-tt-model

## Resumen

InternVL3.5-8B-tt-model es un paquete de despliegue que permite ejecutar el modelo multimodal OpenGVLab/InternVL3_5-8B de 8.000 millones de parametros sobre aceleradores Tenstorrent Blackhole. Lo publica Xylolabs, un proyecto comunitario independiente de Tenstorrent Inc., y no es un modelo entrenado desde cero: es una adaptacion de pesos y un conjunto de scripts, manifiestos y kernels para el stack TT-NN (ttnn 0.83.0) con un servidor HTTP compatible con la API de OpenAI.

Su relevancia es de infraestructura mas que de investigacion en IA: demuestra que un transformer de 8B puede servirse en una unica ficha Blackhole P150 con pesos cuantizados a BFP4 (6,41 GB en disco) y, segun la model card, alcanzar 77,74 tokens por segundo en generacion con un usuario y 4.176,8 tokens por segundo en prefill (ISL 512, OSL 128). El bundle soporta escalado a 2 y 4 chips (perfiles p300 y p300x2) en una QuietBox 2.

El paquete esta bajo Apache 2.0, igual que los pesos del modelo base. La etiqueta de pipeline es text-generation, aunque el modelo origen InternVL3.5 es multimodal; el bundle publicado se centra en la ruta de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (InternVL3_5-8B de OpenGVLab), compilado para TT-NN en Tenstorrent Blackhole |
| Parametros totales | 8.000 millones (heredados del modelo base InternVL3_5-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.224 tokens en el servidor HTTP (`max_model_len = 4224`); el modelo base soporta mas, pero el bundle lo limita |
| Tipos de cuantizacion | BFP4 (weights empaquetados en `text-bfp4-packed/`, 6,41 GB) |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | Apache-2.0 (scripts, manifiesto y pesos del modelo base) |
| Formato de pesos | Pesos empaquetados en `text-bfp4-packed/` del repositorio Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix (commit `4c58aa573325`); no hay safetensors ni GGUF en este bundle |

## Arquitectura y entrenamiento

El modelo no introduce arquitectura propia: es InternVL3_5-8B de OpenGVLab ejecutado sobre el runtime de Tenstorrent. La capa de ejecucion la forman `tensix-runner` y `tensix-kernels` (de XylolabsInc, con commits fijados en `install.sh`), sobre `ttnn==0.83.0`, expuestos como servidor HTTP compatible con OpenAI. Los pesos se cargan desde el repositorio Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix en formato BFP4 empaquetado, lo que reduce la huella a 6,41 GB.

No hay informacion en la documentacion disponible sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni sobre fases de RLHF o DPO del modelo base. La innovacion tecnica del paquete es de despliegue: compilacion de kernels TT-NN por longitud de prompt hacia `.tt-cache`, ejecucion en una o varias fichas Blackhole y perfiles medidos para p150 (1 chip), p300 (2 chips) y p300x2 (4 chips). La primera ejecucion compila kernels por cada longitud de prompt, lo que implica una latencia inicial alta.

## Capacidades

- Generacion de texto sobre InternVL3_5-8B con pesos en BFP4 y servidor HTTP compatible con OpenAI.
- API compatible con OpenAI (`tt-model serve --port 20000`), consumible por clientes estandar.
- Inferencia en Blackhole P150 con una sola ficha; escalado a 2 y 4 chips en QuietBox 2.
- Verificacion rapida de extremo a extremo via `tt-model check`.
- Gestion de ciclo de vida del modelo con `tt-model` (pull, serve, check, stop).
- Segun las etiquetas del repositorio, el modelo base InternVL3_5-8B es multimodal, pero la model card de este bundle solo describe la ruta de texto y el pipeline declarado es text-generation; no se documenta vision en el paquete.
- No se documentan tool calling, function calling, modo agente ni soporte multilingue explicito en la informacion disponible.

## Casos de uso

- Servicio de generacion de texto en hardware Tenstorrent: despliegue de un LLM de 8B en una P150 mediante servidor compatible con OpenAI, util para equipos que ya disponen de hardware Blackhole y quieren evitar GPUs NVIDIA.
- Prototipado de aplicaciones con API OpenAI: los clientes existentes apuntan al puerto 20000 del servidor `tt-model serve` sin cambios de codigo.
- Evaluacion de cuantizacion BFP4 en produccion: el bundle permite medir KL divergencia y exactitud de respuestas frente al modelo en BF16 usando los datos del repositorio de pesos.
- Benchmarking de escalado multi-chip: los perfiles p150, p300 y p300x2 permiten comparar TTFT, throughput y consumo energetico (83,0 W, 141,8 W y 228,6 W) con un mismo modelo.
- Inferencia de baja potencia en entornos de 180 W TDP: la QuietBox 2 con 4 fichas p300c ofrece hasta 114,95 tokens por segundo con un usuario, adecuada para despliegues con restricciones termicas o de consumo.
- Integracion en pipelines de evaluacion offline: el modelo servido via HTTP puede alimentar procesos de generacion masiva por lotes, siempre que se respete el limite de una peticion simultanea.
- Estudio de portabilidad de modelos open source a aceleradores alternativos: el bundle sirve como referencia reproducible para portar transformers a TT-NN.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (medidos en QuietBox 2, 4x Blackhole p300c, 180 W TDP, `ttnn==0.83.0`, ISL 512, OSL 128, 1 usuario):

| Perfil | ISL | OSL | Usuarios | TTFT | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 122,6 | 4.176,8 | 77,74 | 83,0 | 0,997 | 1 chip, text-bfp4-packed (d4096: 67,74) |
| p300 | 512 | 128 | 1 | 87,0 | 5.881,9 | 118,38 | 141,8 | 1,115 | 2 chips, text-bfp4-packed (d4096: 101,30) |
| p300x2 | 512 | 128 | 1 | 64,9 | 7.892,1 | 114,95 | 228,6 | 1,852 | 4 chips, text-bfp4-packed (d4096: 101,45) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de KL divergencia y exactitud de respuestas se remiten al repositorio Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix, sin cifras en la model card.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole P150 (1 chip) o configuraciones p300 (2 chips) y p300x2 (4 chips) en QuietBox 2; 180 W TDP por ficha p300c.
- Pesos: 6,41 GB en disco con cuantizacion BFP4 empaquetada (`text-bfp4-packed/`).
- Sistema operativo: Linux x86_64.
- Controlador: TT-KMD >= 2.11.
- Software: `ttnn==0.83.0`, SFPI 7.96.0 (instalado por `install.sh` en el venv del bundle), `tt-model-manager` de Tenstorrent.
- No aplica a GPUs convencionales: este bundle no incluye pesos en safetensors ni GGUF, por lo que no puede ejecutarse en RTX 4090, A100, H100 ni con llama.cpp u Ollama.
- Despliegue: servidor HTTP compatible con OpenAI a traves de `tt-model serve --port 20000`.
- Latencia y throughput: TTFT de 122,6 ms (p150) a 64,9 ms (p300x2); generacion de 77,74 a 118,38 tokens/s; consumo de 0,997 a 1,852 J/token, segun la tabla de rendimiento.
- La primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que incrementa la latencia de arranque.

## Comparativa con modelos similares

| Aspecto | InternVL3.5-8B-tt-model | OpenGVLab/InternVL3_5-8B | Modelos 8B en GPU (referencia generica) |
|---|---|---|---|
| Parametros | 8.000 millones | 8.000 millones | 7-9B tipico; datos concretos no disponibles en esta ficha |
| Contexto en despliegue | 4.224 tokens (`max_model_len`) | el del modelo base, no disponible | no disponible |
| Cuantizacion | BFP4 empaquetado (6,41 GB) | pesos originales | GGUF/FP16/BF16 en ecosistema llama.cpp/vLLM |
| Hardware | Blackhole P150 / QuietBox 2 | GPU (formato estandar) | GPU NVIDIA/AMD |
| Rendimiento | 77,74-118,38 tok/s, 0,997-1,852 J/tok | no disponible | no disponible |
| Licencia | Apache-2.0 | Apache-2.0 | variable |
| Disponibilidad | repositorio con 0 descargas y 0 likes; recien creado (20-12-2026) | repositorio de referencia | amplia |

No se dispone de datos para comparar con alternativas concretas de la misma categoria en hardware Tenstorrent, ya que la informacion proporcionada no incluye otros bundles comparables.

## Limitaciones y advertencias

- Servidor HTTP de una sola peticion simultanea (`max_num_seqs = 1`): no sirve para cargas concurrentes sin encolar peticiones.
- Longitud de contexto limitada a 4.224 tokens (`max_model_len = 4224`) en el servidor, por debajo de lo que puede soportar el modelo base.
- La primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`: arranque lento y consumo de disco adicional.
- El bundle esta limitado al texto segun la model card; no se documenta la ruta de vision del modelo base InternVL3.5.
- No se declaran idiomas soportados ni evaluaciones de sesgo; riesgo de alucinacion no cuantificado mas alla de la remision a las metricas de KL divergencia y exactitud del repositorio de pesos.
- La cuantizacion BFP4 reduce precision numerica frente a BF16; no hay tabla publicada de perdida de calidad en esta ficha.
- Proyecto comunitario independiente: no afiliado, avalado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Requisitos estrictos de plataforma: Linux x86_64, TT-KMD >= 2.11, ttnn 0.83.0 y SFPI 7.96.0; no ejecutable en GPU ni en CPU.
- Estado del repositorio: 0 descargas, 0 likes, creado el 20 de diciembre de 2026; validacion comunitaria practicamente inexistente.
- Licencia Apache-2.0 en scripts y manifiestos; los pesos heredan la licencia Apache-2.0 de OpenGVLab/InternVL3_5-8B, permitiendo uso comercial aunque sin garantias.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/InternVL3.5-8B-tt-model
- Repositorio de pesos: https://huggingface.co/Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
