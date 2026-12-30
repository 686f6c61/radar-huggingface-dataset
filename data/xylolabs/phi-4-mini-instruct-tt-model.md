# Xylolabs/Phi-4-mini-instruct-tt-model

## Resumen

Phi-4-mini-instruct-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo `microsoft/Phi-4-mini-instruct` sobre aceleradores Tenstorrent Blackhole `P150` (un chip) y configuraciones multichip (`p300`, `p300x2`) mediante el stack `ttnn==0.83.0`. No se trata de un modelo nuevo: los pesos se cargan desde `Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix` en formato `bfp4-packed/` (4,69 GB), una cuantizacion de 4 bits propia de la plataforma Tensix. El bundle incluye manifiesto, scripts de instalacion y un servidor HTTP compatible con la API de OpenAI.

Su relevancia es practica: ofrece una via reproducible para servir un modelo instructivo de 3,8 mil millones de parametros en hardware Tenstorrent sin GPU convencional, con metricas de rendimiento publicadas (TTFT de 94,8 ms y 114,34 tokens/s en un chip `P150` para entrada de 512 y salida de 128 tokens) y un flujo de gestion basado en `tt-model-manager`. El contexto efectivo del servidor esta limitado a `max_model_len = 4224` y el servicio admite una sola peticion concurrente (`max_num_seqs = 1`), lo que lo orienta a entornos de desarrollo, evaluacion y despliegue de baja concurrencia.

La licencia del bundle de scripts es Apache-2.0, mientras que los pesos heredan la licencia MIT del modelo base de Microsoft. El proyecto se declara independiente y no afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Phi-4-mini-instruct de Microsoft; el bundle no describe la arquitectura interna) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens (`max_model_len` del servidor) |
| Tipos de cuantizacion | bfp4-packed (formato Tensix de 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); Apache-2.0 (scripts y manifiesto del bundle) |
| Formato de pesos | bfp4-packed (carpeta `bfp4-packed/`, 4,69 GB) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura ni el entrenamiento del modelo subyacente: describe un pipeline de inferencia para Tenstorrent Blackhole que ejecuta `microsoft/Phi-4-mini-instruct` a traves de `tensix-runner` y `tensix-kernels`, con commits fijados en `install.sh` y soporte sobre `ttnn==0.83.0`. La cuantizacion aplicada es `bfp4-packed`, un formato de pesos de 4 bits empaquetados que reduce el peso del artefacto a 4,69 GB.

Tampoco se detallan datos de entrenamiento, composicion del dataset ni tecnicas de ajuste como RLHF o DPO. La innovacion tecnica destacable del bundle es operativa: compilacion de kernels TT-NN por longitud de prompt en el directorio `.tt-cache` en el primer arranque, servidor HTTP compatible con OpenAI con `max_num_seqs = 1`, y soporte de tool calling que conserva los tipos de argumentos (actualizado el 30 de diciembre de 2026).

## Capacidades

- Generacion de texto en modo instructivo, heredada del modelo base Phi-4-mini-instruct.
- Soporte de tool calling: la ultima version del bundle conserva los tipos de argumento en las llamadas a herramientas.
- Servicio mediante API HTTP compatible con OpenAI, lo que permite integraciones con clientes estandar.
- Streaming de respuestas, con gestion de listas y ocultacion de cadenas de parada (segun el changelog).
- Ejecucion sobre hardware Tenstorrent Blackhole `P150`, `p300` y `p300x2`.
- No se documentan capacidades multimodales, de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Prototipado en hardware Tenstorrent: ejecutar un modelo instructivo de referencia sobre un chip Blackhole `P150` para validar el stack `ttnn` y `tensix-runner` antes de portar modelos propios.
- Asistentes de codigo en local: el soporte de tool calling con tipos de argumentos permite conectar el endpoint a agentes de programacion que invocan herramientas externas.
- Evaluacion comparativa de kernels: las metricas publicadas (TTFT, `pp`, `tg`, W y J/tok para `p150`, `p300` y `p300x2`) permiten medir el efecto de escalar de 1 a 4 chips con el mismo modelo y cuantizacion.
- Servicio de generacion de baja concurrencia: con `max_num_seqs = 1`, es adecuado para demos, cuadernos de pruebas y entornos de un solo usuario.
- Resumen y reescritura de texto con prompts de hasta 4224 tokens: el servidor impone ese limite, suficiente para documentos breves o conversaciones cortas.
- Validacion de cuantizacion bfp4: usar el modelo como caso de prueba para medir divergencia KL y exactitud frente al modelo original, tal como referencia la model card al repositorio de pesos.

## Benchmarks y rendimiento

La model card publica metricas de rendimiento de inferencia, no de calidad tipo MMLU o HumanEval:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 94,8 | 5.399,7 | 114,34 | 75,6 | 0,629 | 1 chip bfp4-packed (d4096: 95,85) |
| p300 | 512 | 128 | 1 | 68,2 | 7.505,5 | 148,35 | 123,0 | 0,796 | 2 chips bfp4-packed (d4096: 121,82) |
| p300x2 | 512 | 128 | 1 | 54,8 | 9.339,2 | 153,60 | 202,8 | 1,278 | 4 chips bfp4-packed (d4096: 132,57) |

Medidas sobre QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole `P150` como minimo (1 chip); configuraciones `p300` (2 chips) y `p300x2` (4 chips) para mayor rendimiento.
- Sistema operativo Linux x86_64 con TT-KMD >= 2.11.
- Software: `tt-model-manager`, `ttnn==0.83.0`, SFPI 7.96.0 (provisionado por `install.sh` en el entorno virtual del bundle).
- Peso de los pesos cuantizados: 4,69 GB en `bfp4-packed/`.
- Consumo medido: 75,6 W en `p150`, 123,0 W en `p300` y 202,8 W en `p300x2` (perfil de 512/128 tokens, 1 usuario).
- No cabe en GPU consumer convencional: el formato y los kernels son especificos de Tensix.
- Despliegue: servidor HTTP compatible con OpenAI mediante `tt-model serve` en el puerto 20000; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en este bundle, pese a la etiqueta `vllm`.
- Latencia: TTFT de 94,8 ms (1 chip) a 54,8 ms (4 chips); generacion de 114,34 a 153,60 tokens/s.
- Primer arranque: compilacion de kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Cuantizacion | Licencia |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-tt-model (Xylolabs) | no disponible | 4224 tokens | Blackhole P150 / p300 / p300x2 | bfp4-packed | MIT (pesos), Apache-2.0 (bundle) |
| microsoft/Phi-4-mini-instruct | no disponible | no disponible en la informacion proporcionada | GPU convencional | no disponible | MIT |
| Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix | no disponible | no disponible | Blackhole | bfp4-packed | MIT (pesos) |

No se dispone de datos de rendimiento ni de benchmarks de calidad en la informacion proporcionada para comparar frente a alternativas de la misma categoria; comparativa no disponible mas alla de la relacion con el modelo base.

## Limitaciones y advertencias

- Concurrencia limitada: el servidor usa `max_num_seqs = 1`, por lo que solo atiende una peticion a la vez.
- Contexto maximo de 4224 tokens, inferior a lo que suele soportar el modelo base en otras plataformas.
- Dependencia de hardware especifico (Blackhole) y de versiones concretas de `ttnn` y TT-KMD; no es portable a GPU.
- La cuantizacion bfp4 introduce perdida de precision respecto al modelo original; la model card remite a divergencia KL y exactitud en el repositorio de pesos, no incluidas aqui.
- Primer arranque lento por compilacion de kernels por longitud de prompt.
- Sin datos de idiomas soportados ni de sesgos conocidos en la informacion proporcionada.
- Riesgo de alucinacion propio de los modelos de lenguaje instrutivos; no se documentan evaluaciones de fiabilidad.
- Licencias: los scripts del bundle son Apache-2.0 y los pesos MIT, pero se deben respetar ambas condiciones por separado.
- El proyecto es independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas mencionadas pertenecen a sus titulares.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-tt-model
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Pesos cuantizados: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/phi-4-mini-instruct-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
