# Xylolabs/Phi-4-mini-instruct-tt-model

## Resumen

Phi-4-mini-instruct-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo microsoft/Phi-4-mini-instruct sobre aceleradores Tenstorrent Blackhole, en concreto sobre un chip P150, mediante el stack tensix-runner y tensix-kernels sobre ttnn 0.83.0. No es un modelo nuevo: es un empaquetado listo para usar (bundle con scripts, manifiesto y servidor HTTP compatible con OpenAI) que carga los pesos ya convertidos y cuantizados del repositorio Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix.

El interés de esta ficha radica en que ofrece una via de inferencia sobre hardware no NVIDIA con pesos en formato bfp4-packed (4,69 GB), con metricas de rendimiento publicadas para 1, 2 y 4 chips Blackhole (perfiles p150, p300 y p300x2). El modelo base Phi-4-mini-instruct es un transformer de 3.800 millones de parametros orientado a razonamiento, codigo y function calling, con ventana de contexto de 128.000 tokens en su version original; el bundle limita la longitud de modelo a 4.224 tokens.

La relevancia actual es acotada pero clara: sirve como referencia para quien quiera evaluar inferencia de LLM en silicio Tenstorrent con un flujo de trabajo reproducible (tt-model pull/serve/check) y con datos de throughput y consumo energetico medidos en un QuietBox 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base microsoft/Phi-4-mini-instruct); bundle de despliegue sobre Tenstorrent Blackhole con ttnn 0.83.0 |
| Parametros totales | 3.800 millones (modelo base Phi-4-mini-instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.224 tokens en el servidor del bundle (max_model_len = 4224); el modelo base soporta 128.000 tokens |
| Tipos de cuantizacion | bfp4-packed (formato propio de Tenstorrent, pesos de 4,69 GB) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT para los pesos del modelo; scripts y manifiesto del bundle bajo Apache-2.0 |
| Formato de pesos | bfp4-packed (directorio bfp4-packed/, commit 51fb27653719); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo subyacente es microsoft/Phi-4-mini-instruct, un transformer decoder-only de 3.800 millones de parametros. La informacion proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card del modelo base, no a este repositorio.

La innovacion tecnica de este paquete no esta en la arquitectura del modelo sino en el stack de ejecucion: tensix-runner y tensix-kernels sobre ttnn 0.83.0, con pesos cuantizados en bfp4-packed y un servidor HTTP compatible con la API de OpenAI. El bundle requiere Linux x86_64, un chip Blackhole P150, TT-KMD >= 2.11 y tt-model-manager; install.sh aprovisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario. En el primer arranque se compilan los kernels TT-NN por longitud de prompt en el directorio .tt-cache.

## Capacidades

- Generacion de texto en un servidor HTTP compatible con OpenAI (endpoint de chat/completions).
- Soporte de tool calling, verificable con el comando tt-model check --tools.
- Razonamiento y generacion de codigo heredados del modelo base Phi-4-mini-instruct.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.
- Ejecucion en 1, 2 o 4 chips Blackhole segun el perfil seleccionado (p150, p300, p300x2).

## Casos de uso

- Evaluacion de hardware Tenstorrent en laboratorio: desplegar el bundle con tt-model pull --with-weights y tt-model serve para medir TTFT, tokens por segundo y consumo energetico reales en un P150 o un QuietBox 2 antes de comprometer una arquitectura de produccion.
- Prototipado de asistentes conversacionales con tool calling: el servidor expone una API compatible con OpenAI y el modelo base soporta function calling, lo que permite integrarlo con clientes existentes (por ejemplo, librerias de agentes) sin reescribir el codigo de aplicacion.
- Generacion de codigo en entornos con requisitos de eficiencia energetica: con 0,629 J/token en el perfil p150 y 75,6 W de consumo, el bundle es adecuado para tareas de autocompletado o generacion de fragmentos cortos donde el consumo importa mas que la concurrencia.
- Inferencia de un solo usuario en escritorio o laboratorio: dado que el servidor admite max_num_seqs = 1, encaja en escenarios de un unico operador que envia prompts de hasta 4.224 tokens y espera respuestas de hasta 128 tokens con TTFT de 94,8 ms en p150.
- Comparativa de cuantizacion bfp4 frente a precision completa: el repositorio de pesos asociado publica divergencia KL y precision de answer-check, por lo que sirve para validar la perdida de calidad de la cuantizacion bfp4 en tareas concretas antes de adoptarla.
- Demostraciones y formacion sobre aceleradores Tensix: el flujo tt-model pull/serve/check/stop es reproducible y esta documentado, lo que lo hace util en talleres o articulos tecnicos sobre inferencia en hardware no NVIDIA.
- Escalado horizontal controlado: los perfiles p300 (2 chips) y p300x2 (4 chips) permiten caracterizar como escala el throughput (de 114,34 a 153,60 tokens/s en tg) y el consumo (de 75,6 W a 202,8 W) al anadir chips.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (medidos en QuietBox 2, 4x Blackhole p300c, 180 W TDP, ttnn 0.83.0, ISL 512, OSL 128, 1 usuario):

| Perfil | Chips | TTFT (ms) | pp (tok/s) | tg (tok/s) | Consumo (W) | J/token | d4096 |
|---|---:|---:|---:|---:|---:|---:|---:|
| p150 | 1 | 94,8 | 5.399,7 | 114,34 | 75,6 | 0,629 | 95,85 |
| p300 | 2 | 68,2 | 7.505,5 | 148,35 | 123,0 | 0,796 | 121,82 |
| p300x2 | 4 | 54,8 | 9.339,2 | 153,60 | 202,8 | 1,278 | 132,57 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card remite al repositorio Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix para datos de divergencia KL y precision de answer-check, pero esos valores no se incluyen en el material proporcionado.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta sobre memoria y SRAM de los chips Tenstorrent Blackhole. Los pesos en bfp4-packed ocupan 4,69 GB.
- GPU: no se usa GPU NVIDIA. El hardware requerido es un chip Blackhole P150 (perfil p150) o configuraciones de 2 y 4 chips (p300, p300x2), como un QuietBox 2 con 4x Blackhole p300c y 180 W TDP.
- Cabe en GPU de consumo: no aplica, al no ser un despliegue CUDA.
- Sistema operativo y software: Linux x86_64, TT-KMD >= 2.11, ttnn 0.83.0, tt-model-manager y SFPI 7.96.0 (aprovisionado por install.sh).
- Opciones de despliegue: tt-model pull/serve/check/stop con servidor HTTP compatible con OpenAI en el puerto 20000; el bundle referencia vllm entre sus tags, pero el flujo documentado es el de tt-model.
- Latencia y throughput: TTFT de 94,8 ms (p150), 68,2 ms (p300) y 54,8 ms (p300x2); generacion de 114,34, 148,35 y 153,60 tokens/s respectivamente, con 1 usuario y OSL de 128 tokens.
- Primer arranque: compila kernels TT-NN por longitud de prompt en .tt-cache, lo que anade latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-instruct-tt-model | 3.800 M | 4.224 tokens (bundle) | Tenstorrent Blackhole P150 / p300 | bfp4-packed | MIT (pesos) / Apache-2.0 (scripts) | Hugging Face, 0 descargas, 0 likes |
| microsoft/Phi-4-mini-instruct | 3.800 M | 128.000 tokens | GPU NVIDIA/AMD, CPU | safetensors, GGUF y otras | MIT | Hugging Face, modelo base oficial |
| Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix | 3.800 M | No disponible | Tenstorrent Blackhole | bfp4-packed | MIT (pesos) | Hugging Face, repositorio de pesos referenciado |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento del bundle frente a otras alternativas; la unica comparativa cuantitativa disponible es la de los tres perfiles de chips dentro del propio bundle.

## Limitaciones y advertencias

- Servidor de una sola peticion: max_num_seqs = 1, por lo que no soporta concurrencia real; no es adecuado para cargas de produccion multiusuario sin una capa de encolado externa.
- Contexto recortado: max_model_len = 4224 tokens en el bundle, muy por debajo de los 128.000 tokens del modelo base; los prompts largos fallaran o se truncaran.
- Latencia de arranque: la primera ejecucion compila kernels TT-NN por longitud de prompt en .tt-cache, lo que incrementa el tiempo hasta la primera respuesta.
- Dependencia de hardware especifico: requiere Linux x86_64, chip Blackhole P150, TT-KMD >= 2.11 y ttnn 0.83.0; no es portable a GPU ni a CPU.
- Calidad de la cuantizacion: los pesos estan en bfp4-packed; la model card remite a otro repositorio para los datos de divergencia KL y answer-check, que no se incluyen aqui, por lo que la perdida de calidad frente a bf16 no esta cuantificada en este material.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni de tasas de alucinacion en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Idiomas: no se especifica la cobertura linguistica del bundle.
- Licencia: los pesos siguen la licencia MIT del modelo base; los scripts y el manifiesto del bundle son Apache-2.0. El proyecto es independiente y no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Madurez: el repositorio registra 0 descargas y 0 likes, con fecha de creacion y actualizacion en diciembre de 2026; no hay evidencia de adopcion en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-tt-model
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Pesos en formato Tenstorrent Tensix: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix
- tensix-runner (commit eabf478dc37db5707bebb437646cad58eba2d7b6): https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels (commit be7b4e29f02362d2dd1900a6bf79036f4742c750): https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (recursos graficos y proyecto): https://github.com/XylolabsInc/tensix-bfp-gptq
