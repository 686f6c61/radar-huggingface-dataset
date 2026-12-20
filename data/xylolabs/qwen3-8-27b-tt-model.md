# Xylolabs/Qwen3.8-27B-tt-model

## Resumen

Qwen3.8-27B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo base Qwen/Qwen3.8-27B sobre hardware Tenstorrent Blackhole, en concreto una unica chip P150 con 32 GB de GDDR6. No se trata de un modelo entrenado desde cero, sino de un bundle de scripts, servidor compatible con la API de OpenAI y pesos cuantizados en formato bfp4-packed (19,41 GB) que se cargan desde el repositorio Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix.

El interes de esta ficha radica en que demuestra la viabilidad de servir un modelo de 27.000 millones de parametros en aceleradores no-GPU (ASIC Tensix de Tenstorrent) con un consumo contenido: 77,8 W en una chip P150 y hasta 231,6 W en configuracion de cuatro chips p300x2. El rendimiento medido alcanza 21,26 tokens/s en una chip y 51,56 tokens/s en cuatro chips, con un TTFT de 508,1 ms y 229,5 ms respectivamente para ISL 512 y OSL 128.

La relevancia actual es doble: por un lado, amplia el ecosistema de inferencia mas alla de NVIDIA y AMD; por otro, ofrece una alternativa de bajo consumo para despliegues en el borde o en entornos con restricciones termicas y de espacio, siempre que se acepten las limitaciones de un unico usuario concurrente y un contexto por defecto de 4.224 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B; detalles de capas no disponibles en la informacion proporcionada) |
| Parametros totales | 27.000 millones (segun el nombre del modelo base Qwen3.8-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.224 tokens por defecto en este bundle (contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | bfp4-packed (formato block floating point de 4 bits empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y servidor); pesos con licencia upstream Apache-2.0 |
| Formato de pesos | bfp4-packed (19,41 GB); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un transformer de 27.000 millones de parametros desarrollado por el equipo Qwen. La informacion disponible no detalla el numero de capas, la dimension oculta, el mecanismo de atencion ni el proceso de entrenamiento (tokens, composicion del dataset, RLHF o DPO) del modelo original. Lo que si se documenta es el proceso de adaptacion a hardware Tenstorrent: los pesos se cuantizan a bfp4-packed mediante la herramienta tensix-bfp-gptq de Xylolabs, lo que reduce el peso en disco a 19,41 GB y permite cargarlos en la memoria de una chip Blackhole P150 de 32 GB.

La ejecucion se realiza con tensix-runner y tensix-kernels sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI. La decodificacion es autoregresiva estandar (plain decode, sin MTP, es decir, sin multi-token prediction), y el primer arranque compila kernels TT-NN por longitud de prompt en el directorio .tt-cache. No se mencionan innovaciones como decodificacion especulativa, atencion lineal ni arquitecturas hibridas SSM en la informacion proporcionada.

## Capacidades

- Generacion de texto en modo conversacional y completado, con servidor compatible con OpenAI.
- Soporte de tool calling / function calling: el bundle incluye el comando `tt-model check --tools` para verificar esta capacidad.
- Razonamiento multi-turno dentro de la ventana de 4.224 tokens por defecto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision y audio: el modelo base Qwen3.8-27B podria soportarlas, pero este bundle es text-only y no enruta imagenes ni audio por el endpoint HTTP.
- Modo thinking: no disponible en la informacion proporcionada.
- Ejecucion en hardware Tenstorrent Blackhole (P150, p300, p300x2) con telemetria de potencia a 4 Hz.

## Casos de uso

- Asistente conversacional en el borde: el modelo cabe en una unica chip Blackhole P150 de 32 GB y consume 77,8 W, lo que lo hace adecuado para estaciones de trabajo o dispositivos con restricciones termicas que necesitan un asistente de texto local sin depender de la nube.
- Generacion de codigo asistida en IDE: con 27.000 millones de parametros y soporte de tool calling, puede integrarse en un plugin de editor que invoque herramientas locales (compiladores, linters) mediante function calling, siempre que las peticiones se mantengan por debajo de 4.224 tokens.
- Automatizacion de tareas administrativas: clasificacion y redaccion de correos, resumenes de documentos cortos y extraccion de campos estructurados en un unico hilo de conversacion, aprovechando el bajo consumo y la ausencia de coste por token.
- Evaluacion de hardware Tenstorrent en laboratorio: el bundle sirve como banco de pruebas para medir TTFT, throughput y potencia en configuraciones de 1, 2 y 4 chips antes de escalar a despliegues mayores.
- Prototipado de agentes de un solo paso: con `max_num_seqs: 1` y tool calling verificado, es util para validar flujos de agente simples (una llamada a herramienta por turno) en entornos de desarrollo sin GPU.
- Servicio de inferencia en entornos air-gapped: al ejecutarse completamente en local con pesos descargados via `tt-model pull`, encaja en instalaciones sin acceso a internet donde no se permite enviar datos a APIs externas.
- Investigacion sobre cuantizacion bfp4: el formato bfp4-packed y la comparativa de rendimiento entre 1, 2 y 4 chips permiten estudiar el impacto de la cuantizacion de 4 bits en la calidad de salida y en el throughput.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son los del bundle sobre Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, plain decode sin MTP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 508,1 | 1.007,7 | 21,26 | 77,8 | 3,550 | 1 chip bfp4-packed (d4096: 18,08) |
| p300 | 512 | 128 | 1 | 319,8 | 1.600,9 | 31,92 | 142,9 | 4,251 | 2 chips bfp4-packed (d4096: 31,42) |
| p300x2 | 512 | 128 | 1 | 229,5 | 2.231,0 | 51,56 | 231,6 | 4,781 | 4 chips bfp4-packed (d4096: 48,89) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: 19,41 GB de pesos en bfp4-packed; la chip Blackhole P150 dispone de 32 GB de GDDR6, por lo que los pesos caben con margen para cache KV y buffers.
- GPU recomendadas: no aplica; el bundle esta disenado para aceleradores Tenstorrent Blackhole (P150, p300, p300x2). No se documenta soporte para NVIDIA, AMD ni otras GPU.
- Cabe en consumer GPU: no disponible; el formato bfp4-packed y los kernels TT-NN son especificos de Tenstorrent, no de CUDA o ROCm.
- Opciones de despliegue: servidor HTTP compatible con OpenAI incluido en el bundle, gestionado con tt-model (tt-model-manager). No se mencionan vLLM, llama.cpp, Ollama ni TGI como alternativas funcionales para estos pesos, aunque la etiqueta vllm aparece en los tags del repositorio sin mas detalle.
- Requisitos de sistema: Linux x86_64, una chip Tenstorrent Blackhole (32 GB GDDR6), TT-KMD >= 2.11, SFPI 7.96.0 (instalado por install.sh en el venv del bundle) y ttnn 0.83.0.
- Latencia y throughput: TTFT de 508,1 ms (p150) a 229,5 ms (p300x2); generacion de 21,26 a 51,56 tokens/s segun configuracion; consumo de 77,8 a 231,6 W y 3,550 a 4,781 J/token.
- Primer arranque: compila kernels TT-NN por longitud de prompt en .tt-cache, lo que anade latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-tt-model | 27.000 M | 4.224 tokens (por defecto en el bundle) | Tenstorrent Blackhole P150 / p300 / p300x2 | 21,26-51,56 tok/s segun chips; TTFT 229,5-508,1 ms | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3.8-27B (modelo base) | 27.000 M | no disponible | GPU generica (no especificado) | no disponible | Apache-2.0 | Hugging Face |
| Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix | 27.000 M | no disponible | Tenstorrent Blackhole | no disponible | Apache-2.0 (upstream) | Hugging Face (repositorio de pesos) |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes de aceleradores (GPU NVIDIA, AMD, Apple Silicon) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: el bundle no enruta imagenes ni audio por el endpoint HTTP, aunque el modelo base pueda tener esas capacidades.
- Un unico usuario concurrente: `max_num_seqs: 1`, lo que impide servir peticiones en paralelo y limita el throughput agregado.
- Contexto reducido por defecto: 4.224 tokens, muy por debajo de lo habitual en modelos de 27.000 millones de parametros; las tareas que requieran ventanas mayores no son viables sin reconfiguracion no documentada.
- Dependencia de hardware especifico: requiere Linux x86_64, una chip Tenstorrent Blackhole, TT-KMD >= 2.11 y SFPI 7.96.0; no es portable a GPU convencionales.
- Latencia de primer arranque: la compilacion de kernels TT-NN por longitud de prompt en .tt-cache anade tiempo de inicio y ocupa espacio en disco.
- Riesgo de alucinacion: no se documentan evaluaciones de calidad ni de fidelidad; al ser un bundle de cuantizacion bfp4 sobre un modelo base, no hay datos publicados sobre la degradacion introducida por la cuantizacion.
- Sesgos e idiomas: no se especifican sesgos conocidos ni lista de idiomas soportados; la ausencia de esta informacion impide valorar el comportamiento multilingue.
- Licencia: Apache-2.0 en scripts y servidor (Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.) y Apache-2.0 en los pesos upstream; permite uso comercial, pero conviene verificar los terminos del modelo base Qwen3.8-27B.
- Proyecto comunitario: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un proyecto reciente o poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pesos cuantizados: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
