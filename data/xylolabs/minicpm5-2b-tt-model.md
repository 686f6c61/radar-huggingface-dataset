# Xylolabs/MiniCPM5-2B-tt-model

## Resumen

MiniCPM5-2B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de texto openbmb/MiniCPM5-2B (2.000 millones de parametros) sobre un chip Tenstorrent Blackhole P150 mediante los runtimes tensix-runner y tensix-kernels, sobre la pila ttnn==0.83.0. No es un modelo entrenado desde cero: es un port de inferencia con pesos preconvertidos a formato bfp8 (3,19 GB) alojados en el repositorio hermano Xylolabs/MiniCPM5-2B-Tenstorrent-Tensix.

El paquete expone un servidor HTTP compatible con la API de OpenAI a traves de tt-model-manager (comandos `tt-model pull`, `serve`, `check` y `stop`), orientado a pruebas de concepto y desarrollo en aceleradores Tenstorrent de gama edge. Su relevancia radica en que amplia el ecosistema de inferencia de MiniCPM fuera de GPU convencionales, ofreciendo una alternativa de bajo consumo (medido en un QuietBox 2 con TDP de 180 W).

La ficha se centra en lo que documenta el autor; los datos de arquitectura, entrenamiento y benchmarks del modelo base no aparecen en la informacion disponible y se marcan como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base openbmb/MiniCPM5-2B; detalles de atencion y capas no disponibles) |
| Parametros totales | 2B (2.000 millones, segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.224 tokens (limite configurado: `max_model_len = 4224`) |
| Tipos de cuantizacion | bfp8 (Block Floating Point 8 bits, formato nativo de Tenstorrent) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto); pesos bajo licencia del modelo base openbmb/MiniCPM5-2B (Apache-2.0) |
| Formato de pesos | bfp8 en directorio `bfp8/` (3,19 GB); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo ni su proceso de entrenamiento. Lo unico verificable es que se trata de un port de inferencia del modelo base openbmb/MiniCPM5-2B, con pesos transformados a bfp8 para ejecutarse en el chip Blackhole P150 a traves de kernels Tensix y de la libreria ttnn 0.83.0. El servidor se apoya en tensix-runner y tensix-kernels con commits fijados en `install.sh`.

La innovacion tecnica del paquete es de despliegue, no de modelado: compilacion JIT de kernels TT-NN por longitud de prompt hacia el directorio `.tt-cache` en el primer arranque, conversion a bfp8 con GPTQ (segun la referencia al proyecto tensix-bfp-gptq en los assets), y servidor HTTP compatible con OpenAI con `max_num_seqs = 1`. No hay informacion sobre datos de entrenamiento, tokens vistos, composicion del dataset ni tecnicas de alineacion (RLHF/DPO).

## Capacidades

- Generacion de texto en un servidor HTTP compatible con OpenAI (endpoint de chat/completions).
- Soporte de tool calling / function calling, verificado mediante `tt-model check --tools`.
- Razonamiento multi-turno dentro del limite de contexto de 4.224 tokens.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades de vision o audio: no disponibles; la pipeline declarada es text-generation.
- Modo thinking o decodificacion especulativa: no disponible en la documentacion.

## Casos de uso

- Pruebas de concepto de inferencia en aceleradores Tenstorrent: desplegar el modelo con `tt-model serve` para validar flujos de trabajo en Blackhole P150 antes de llevar cargas mayores al hardware.
- Asistentes conversacionales de bajo consumo: el modelo corre en un chip con 180 W de TDP en un QuietBox 2, adecuado para prototipos en entornos con restricciones energeticas.
- Automatizacion de tool calling en agentes ligeros: `tt-model check --tools` confirma soporte de llamadas a funciones, util para pipelines donde el modelo decide que herramienta invocar.
- Generacion de codigo asistida en entornos de desarrollo local: con 2B de parametros y contexto de 4.224 tokens, sirve para autocompletado y explicacion de fragmentos en un unico usuario.
- Evaluacion comparativa de precision bfp8 frente a fp16: el repositorio enlaza metricas de divergencia KL y exactitud de respuestas en el paquete hermano, util para validar perdida de calidad en cuantizacion de bajo bit-width.
- Educacion y demos sobre hardware abierto: el servidor OpenAI-compatible permite conectar clientes estandar (SDK de OpenAI, agentes) sin adaptaciones.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (medidos en QuietBox 2, 4x Blackhole p300c, 180 W TDP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 | 512 | 128 | 1 | 70,7 | 7.245,7 | 124,49 | 66,8 | 0,504 |

Nota adicional: con d4096, TTFT reportado de 104,76 ms. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Acelerador: Tenstorrent Blackhole P150 (1 chip), o QuietBox 2 (4x Blackhole p300c).
- Memoria de pesos: 3,19 GB en bfp8.
- VRAM/ memoria de GPU convencional: no aplica; no se ejecuta en A100, H100 ni RTX 4090 con este paquete.
- Software: Linux x86_64, TT-KMD >= 2.11, tt-model-manager, ttnn==0.83.0, SFPI 7.96.0 (instalado por `install.sh` si falta).
- Despliegue: `tt-model pull` + `tt-model serve --port 20000`; servidor HTTP OpenAI-compatible. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete (el tag `vllm` figura en la lista de tags del repositorio, pero no se detalla su uso).
- Rendimiento: 124,49 tok/s de generacion (tg) y TTFT de 70,7 ms con ISL 512 y OSL 128 para un usuario.
- Carga maxima: un solo request concurrente (`max_num_seqs = 1`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-tt-model (este) | 2B | 4.224 | Apache-2.0 | Blackhole P150 / QuietBox 2 (bfp8) | Hugging Face, 0 descargas |
| openbmb/MiniCPM5-2B | 2B | no disponible | Apache-2.0 | GPU estandar | Hugging Face (modelo base) |
| Xylolabs/MiniCPM5-2B-Tenstorrent-Tensix | 2B | no disponible | Apache-2.0 | Blackhole P150 | Hugging Face (pesos bfp8) |

Otras alternativas de 2B en el ecosistema (por ejemplo, Gemma 2 2B, Qwen2.5-1.5B o Llama 3.2 1B) no estan documentadas en la informacion proporcionada para este ficha; rendimiento comparativo no disponible.

## Limitaciones y advertencias

- Servidor de inferencia de una sola peticion concurrente (`max_num_seqs = 1`), no apto para produccion multiusuario.
- Longitud de contexto maxima configurada en 4.224 tokens, menor que muchos modelos de la misma familia.
- Primer arranque lento: se compilan kernels TT-NN por longitud de prompt hacia `.tt-cache`.
- Solo funciona en hardware Tenstorrent Blackhole; no portable a GPU NVIDIA/AMD con este formato bfp8.
- Riesgo de alucinacion propio de un modelo de 2B: no hay benchmarks de calidad publicados en esta ficha para cuantificarlo.
- Sesgos conocidos e idiomas soportados: no disponibles.
- Licencia Apache-2.0 permite uso comercial, pero se debe respetar la atribucion de Xylolabs y del modelo base; el autor declara ser un proyecto independiente no afiliado a Tenstorrent Inc.
- Requisito de compatibilidad fija: commits pinnados de tensix-runner, tensix-kernels y ttnn==0.83.0; actualizaciones fuera de esa version no estan garantizadas.

## Enlaces

- Repositorio principal: https://huggingface.co/Xylolabs/MiniCPM5-2B-tt-model
- Pesos bfp8: https://huggingface.co/Xylolabs/MiniCPM5-2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Tensix runner: https://github.com/XylolabsInc/tensix-runner
- Tensix kernels: https://github.com/XylolabsInc/tensix-kernels
- Proyecto tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
