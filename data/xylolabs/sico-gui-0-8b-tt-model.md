# Xylolabs/Sico-GUI-0.8B-tt-model

## Resumen

Sico-GUI-0.8B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo base microsoft/Sico-GUI-0.8B (0,8B de parametros, familia Qwen3) sobre aceleradores Tenstorrent Blackhole P150 mediante el stack tensix-runner y tensix-kernels. No se trata de un modelo entrenado desde cero: es un捆绑 (bundle) de scripts, manifiesto e infraestructura de ejecucion que expone los pesos en formato bfp8 a traves de un servidor HTTP compatible con la API de OpenAI.

El problema que resuelve es acercar la inferencia de modelos pequenos de la familia Qwen3 al hardware de Tenstorrent sin exigir al usuario recompilar el stack: `tt-model` descarga, compila kernels TT-NN y levanta el endpoint automaticamente. Es relevante en el momento actual porque el soporte de vLLM/ttnn sobre Blackhole sigue siendo experimental y este tipo de bundles facilita la evaluacion de modelos de 0,8B en kits de desarrollo de bajo consumo (180 W TDP).

La licencia del codigo del bundle es Apache-2.0 y los pesos heredan la licencia MIT del modelo base. El contexto maximo servido esta limitado a 4224 tokens y la atencion es de una sola peticion simultanea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tag), sin detalle de capas ni atencion |
| Parametros totales | 0,8B (segun el identificador del modelo) |
| Parametros activos | no disponible (no es MoE por tamano) |
| Longitud de contexto | 4224 tokens (`max_model_len`) |
| Tipos de cuantizacion | bfp8 (block floating point de 8 bits, formato nativo de Tenstorrent) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); Apache-2.0 (scripts y manifiesto del bundle) |
| Formato de pesos | bfp8 (`bfp8/`, 1,73 GB en Xylolabs/Sico-GUI-0.8B-Tenstorrent-Tensix) |

## Arquitectura y entrenamiento

El modelo subyacente, microsoft/Sico-GUI-0.8B, es un modelo de generacion de texto de aproximadamente 0,8B de parametros de la familia Qwen3, etiquetado como `text-generation`. La informacion disponible no detalla numero de capas, dimension del modelo ni dimension de la atencion; solo aparece la referencia "d4096" en la columna de notas de la tabla de rendimiento, que podria corresponder a una dimension de contexto o de estado interno expresada en 4096 posiciones, sin confirmacion en la model card.

El bundle no aporta datos de entrenamiento propios: no consta el numero de tokens vistos, la composicion del dataset ni si hubo fases de RLHF, DPO o SFT. La innovacion tecnica que si esta documentada es la cuantizacion bfp8 para Tensix, aplicada probablemente mediante GPTQ (referenciado en la URL del repositorio `tensix-bfp-gptq`), y la compilacion JIT de kernels TT-NN por longitud de prompt en el directorio `.tt-cache`, que evita recompilar en arranques posteriores. El servidor se ejecuta sobre `ttnn==0.83.0` con commits de `tensix-runner` y `tensix-kernels` fijados en `install.sh`.

## Capacidades

- Generacion de texto en ingles y otros idiomas (idiomas exactos no disponibles).
- Soporte de tool calling / function calling verificado con `tt-model check --tools`; los resultados de herramienta se devuelven en el formato propio del modelo y las etiquetas de herramienta se conservan en la respuesta.
- Servidor HTTP compatible con la API de OpenAI para integracion directa en clientes existentes.
- Modo de pensamiento (etiquetas think): el tag `thin` y la familia Qwen3 sugieren soporte, aunque la model card no lo documenta explicitamente.
- Capacidades de vision y audio declaradas en la informacion: la model card indica que el bundle sirve unicamente texto y que las entradas de imagen y audio no se enrutan a traves del endpoint HTTP.
- Ejecucion monousuario: `max_num_seqs = 1`, sin batching concurrente real.

## Casos de uso

- Evaluacion de hardware Tenstorrent en un entorno de desarrollo: el bundle permite levantar un endpoint de inferencia sobre una placa Blackhole P150 en pocos comandos (`tt-model pull` + `tt-model serve`), lo que sirve para validar el stack TT-NN y medir throughput real sin escribir kernels propios.
- Prototipado de agentes con llamadas a herramientas: al soportar tool calling y conservar las etiquetas de herramienta en la respuesta, es util para pruebas de integracion de frameworks de agentes que consumen la API de OpenAI contra el endpoint local.
- Asistentes de bajo consumo energetico: con 52,9 W medidos y 187,41 tokens/s de generacion, encaja en escenarios edge donde el presupuesto termico es restrictivo y el modelo de 0,8B es suficiente.
- Generacion de texto on-premise con requisitos de confidencialidad: el despliegue es local, sin llamadas a servicios externos, y los pesos se cargan desde una cache local (`tt-model-cache`).
- Pruebas de regresion de rendimiento del propio stack: la tabla de performance publicada (TTFT 57,6 ms, pp 8,889.2 tok/s, tg 187,41 tok/s, J/tok 0,260) sirve como referencia para detectar regresiones al actualizar `ttnn` o los kernels.
- Backend de demostracion en ferias y presentaciones: el arranque automatico de `tt-model` y el servidor compatible con OpenAI permiten mostrar un modelo de lenguaje funcional en hardware Tenstorrent sin configuracion extensa.
- Base para fine-tuning posterior (fuera de este bundle): el modelo base microsoft/Sico-GUI-0.8B con 0,8B y licencia MIT es candidato a ajustes especificos, aunque la ejecucion del resultado sobre Blackhole requeriria repetir el flujo de cuantizacion bfp8.

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 57,6 | 8.889,2 | 187,41 | 52,9 | 0,260 | 1 chip bfp8 (d4096: 179,42) |

Medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, `ttnn==0.83.0`). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card remite a Xylolabs/Sico-GUI-0.8B-Tenstorrent-Tensix para divergencia KL y precision de answer-check.

## Requisitos de hardware

- Hardware obligatorio: una placa Tenstorrent Blackhole P150 (1 chip), Linux x86_64 y TT-KMD >= 2.11.
- Memoria: los pesos bfp8 ocupan 1,73 GB; no se publica una cifra de VRAM/HBM adicional para activaciones y cache KV, aunque con `max_model_len = 4224` y un unico sequence (`max_num_seqs = 1`) el consumo adicional es reducido.
- No cabe en GPU consumer: el bundle esta disenado exclusivamente para aceleradores Tensix y no documenta ejecucion alternativa sobre CUDA, ROCm ni CPU.
- Opciones de despliegue: `tt-model` (tt-model-manager) como frontera principal, con servidor HTTP compatible OpenAI; no se indican soportes para llama.cpp, Ollama, vLLM nativo ni TGI.
- Consumo y throughput medidos: 52,9 W y 187,41 tokens/s en generacion para ISL 512 / OSL 128 con un usuario; 0,260 J/tok. El primer arranque compila kernels TT-NN por longitud de prompt, lo que anade latencia inicial.

## Comparativa con modelos similares

No se dispone de comparativas publicadas contra modelos equivalentes en la misma placa. Como referencia cualitativa, se podrian contrastar:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Sico-GUI-0.8B-tt-model | 0,8B | 4224 | MIT (pesos) | Bundle para Blackhole P150 |
| microsoft/Sico-GUI-0.8B (base) | 0,8B | no disponible | MIT | Hugging Face, sin cuantizacion bfp8 ni bundle Tenstorrent |
| Otros modelos 0,8B de la familia Qwen3 | 0,8B | no disponible | no disponible | Google/CPU/GPU, no optimizados para Tensix |

No disponible mas detalle comparativo.

## Limitaciones y advertencias

- Servidor de una sola peticion: `max_num_seqs = 1`, por lo que no escala bajo carga concurrente y no es apto como backend multiagente compartido.
- Contexto corto: `max_model_len = 4224` tokens; no valido para tareas que requieran ventanas largas.
- Solo texto: vision y audio no se enrutan a traves del endpoint HTTP, aunque el modelo base pueda tener esas capacidades.
- Primera ejecucion lenta por compilacion JIT de kernels TT-NN por longitud de prompt; no sirve un benchmark de latencia fria sin pre-calentamiento.
- Dependencia fuerte de versiones: `ttnn==0.83.0`, TT-KMD >= 2.11 y commits fijados de `tensix-runner` y `tensix-kernels`; actualizaciones fuera de estas combinaciones no estan garantizadas.
- Riesgo de alucinacion propio de un modelo de 0,8B: no se publican metricas de answer-check en esta card, por lo que conviene validar en cada dominio.
- Sesgos: no se documenta analisis de sesgo ni composicion del dataset de entrenamiento.
- Idiomas: no se especifican; el rendimiento fuera de ingles no esta garantizado.
- Licencia: pesos MIT (permite uso comercial con atribucion); scripts y manifiesto Apache-2.0. El proyecto es comunitario e independiente, sin afiliacion con Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-tt-model
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq
