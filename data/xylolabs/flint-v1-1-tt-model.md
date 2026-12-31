# Xylolabs/flint-v1.1-tt-model

## Resumen

Xylolabs/flint-v1.1-tt-model es un bundle de despliegue, más que un modelo nuevo, que empaqueta el modelo base RecursiveSI/flint-v1.1 para ejecutarlo sobre hardware Tenstorrent Blackhole P150 mediante el runtime tensix-runner y TT-NN 0.83.0. Lo desarrolla Xylolabs Inc., con autoría de scripts y manifiesto atribuida a Jiyong Youn (hletrd), y se publica bajo licencia Apache-2.0 tanto para el bundle como para los pesos heredados del modelo base.

El paquete resuelve un problema de infraestructura: permite levantar un servidor HTTP compatible con la API de OpenAI sobre una única tarjeta Blackhole P150, cargando los pesos cuantizados en formato bfp4 desde el repositorio Xylolabs/flint-v1.1-Tenstorrent-Tensix (commit 026ef7f01e34, directorio bfp4-packed/, 23,33 GB). Se integra con el ecosistema tt-model-manager de Tenstorrent y con herramientas propias como tensix-runner.

Es relevante ahora porque habilita inferencia de un modelo de generación de texto de forma reproducible en aceleradores Tensix, con soporte de tool calling y un flujo de instalación automatizado vía tt-model. La model card no documenta parámetros totales, arquitectura interna ni longitud de contexto nativa del modelo base; sí indica que el servidor se configura con max_model_len = 4224 y max_num_seqs = 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base RecursiveSI/flint-v1.1; runtime tensix-runner sobre TT-NN 0.83.0) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (max_model_len del servidor OpenAI compatible) |
| Tipos de cuantizacion | bfp4 (pesos empaquetados en bfp4-packed/, 23,33 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (bundle y pesos del modelo base) |
| Formato de pesos | bfp4 empaquetado (bfp4-packed/) cargado por TT-NN; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura del modelo base RecursiveSI/flint-v1.1 ni su proceso de entrenamiento: no se especifican número de tokens, composición del dataset, ni uso de RLHF o DPO. Tampoco se indica si el modelo es un transformer denso, un MoE o una arquitectura híbrida.

Lo que sí documenta el bundle es la capa de ejecución: los pesos se almacenan en formato bfp4 empaquetado (23,33 GB en el repositorio Tenstorrent-Tensix) y se ejecutan sobre un único chip Blackhole P150 mediante tensix-runner sobre TT-NN 0.83.0. El bundle incluye scripts y manifiesto Apache-2.0, provisión automática de SFPI 7.96.0 en el entorno virtual del bundle si es necesario y compilación de kernels TT-NN en el primer arranque (el segundo arranque tardó 3 minutos en 4 núcleos de un Ryzen 9 9950X). El repositorio de XylolabsInc/tensix-bfp-gptq sugiere un pipeline de cuantización GPTQ hacia bfp4, aunque la model card no describe el procedimiento.

## Capacidades

- Generación de texto en inglés mediante pipeline text-generation, servida a través de un endpoint HTTP compatible con OpenAI.
- Tool calling y function calling: el flujo `tt-model check --tools` valida esta capacidad; el changelog del 30 de diciembre de 2026 indica que las llamadas a herramientas conservan los tipos de los argumentos.
- Streaming de respuestas: los streams mantienen listas y ocultan las cadenas de parada (stop strings) según el changelog.
- Razonamiento y agentes: la model card propone usar el bundle desde agentes de programación mediante un prompt de arranque, pero no detalla capacidades de razonamiento multi-paso del modelo base.
- Multilingüismo: no disponible; el campo de idiomas de Hugging Face figura como no disponible.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Inferencia local en aceleradores Tenstorrent: desplegar el modelo sobre una tarjeta Blackhole P150 con un solo comando (`tt-model pull` y `tt-model serve`), útil para equipos que quieren evaluar modelos en hardware Tensix sin montar un stack CUDA.
- Servidor compatible con OpenAI para prototipos: el endpoint HTTP expuesto en el puerto 20000 permite conectar clientes existentes de la API de OpenAI sin reescribir la integración, con la restricción de una sola petición concurrente.
- Agentes de programación automatizados: el prompt de quickstart permite que un agente instale y arranque el bundle de forma autónoma, lo que facilita entornos de pruebas reproducibles en CI o laboratorios.
- Evaluación de cuantización bfp4: los pesos empaquetados en bfp4 permiten medir precisión y rendimiento de esta cuantización sobre Blackhole frente a los pesos originales del modelo base.
- Investigación en tool calling sobre TT-NN: la validación `--tools` y la preservación de tipos de argumentos hacen del bundle un banco de pruebas para flujos de herramientas en hardware Tenstorrent.
- Benchmarking de despliegue: la card remite a los informes de rendimiento y precisión publicados en el repositorio de pesos, útil para comparar latencias de arranque y ejecución entre versiones de TT-NN.
- Educación y demostraciones: el flujo "Slowstart for humans" (Linux x86_64, Blackhole P150, TT-KMD ≥ 2.11) sirve para demostraciones guiadas de inferencia en hardware no NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las mediciones de benchmark y los informes de precisión se publican en el repositorio Xylolabs/flint-v1.1-Tenstorrent-Tensix, pero no incluye cifras concretas.

Únicos datos de rendimiento disponibles en la card: `max_num_seqs = 1`, `max_model_len = 4224`, y un tiempo de segundo arranque de 3 minutos en 4 núcleos de un Ryzen 9 9950X tras la compilación inicial de kernels TT-NN.

## Requisitos de hardware

- VRAM: no aplica; el bundle está diseñado para memoria de un chip Blackhole P150, con pesos bfp4 empaquetados de 23,33 GB.
- Hardware obligatorio: tarjeta Tenstorrent Blackhole P150 (un chip), sobre Linux x86_64, con TT-KMD >= 2.11.
- GPU consumer: no compatible con GPUs NVIDIA, AMD ni consumer de otro tipo; no hay soporte CUDA indicado.
- Software: tt-model-manager (`tt-model`), tensix-runner, TT-NN 0.83.0; SFPI 7.96.0 se provisiona automáticamente si falta.
- Opciones de despliegue: servidor HTTP compatible con OpenAI de tensix-runner en el puerto 20000; el tag `vllm` aparece en los metadatos, pero la card solo describe el servidor de tensix-runner.
- Latencia y throughput: no disponible; solo se documenta el tiempo de arranque de 3 minutos tras la compilación inicial de kernels.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/flint-v1.1-tt-model | no disponible | 4224 tokens (servidor) | Blackhole P150, 1 chip | Apache-2.0 | Hugging Face, 0 descargas, 0 likes (2026-12-31) |
| RecursiveSI/flint-v1.1 (modelo base) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Xylolabs/flint-v1.1-Tenstorrent-Tensix (pesos bfp4) | no disponible | no disponible | Tensix / Blackhole | Apache-2.0 (hereda del base) | Hugging Face |

No se dispone de datos de rendimiento ni de parámetros para comparar frente a alternativas de la misma categoría; la comparativa queda limitada a los tres artefactos de la misma familia.

## Limitaciones y advertencias

- El servidor está limitado a una sola petición concurrente (`max_num_seqs = 1`) y a 4224 tokens de contexto; no es adecuado para cargas de alto tráfico ni conversaciones muy largas.
- Requiere hardware muy específico (Blackhole P150) y Linux x86_64; no hay soporte para GPUs convencionales.
- El primer arranque compila kernels TT-NN, con tiempos de espera significativos; el segundo arranque medido fue de 3 minutos.
- El changelog del 30 de diciembre de 2026 recomienda volver a descargar el bundle para obtener las correcciones de tool calls y streaming; versiones anteriores pueden presentar esos fallos.
- Sesgos conocidos, riesgo de alucinación y comportamiento multilingüe: no documentados en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero los pesos dependen de la licencia del modelo base RecursiveSI/flint-v1.1; el proyecto es comunitario y no está afiliado ni respaldado por Tenstorrent Inc.
- Las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/flint-v1.1-tt-model
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Pesos Tenstorrent Tensix (bfp4): https://huggingface.co/Xylolabs/flint-v1.1-Tenstorrent-Tensix
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/flint-v1.1-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
