# paulccg/Neutrino-2-GGUF

## Resumen

Neutrino-2-GGUF es una conversión independiente a formato GGUF del modelo Neutrino-2 de Fermion Research, publicada por el usuario paulccg para su uso con llama.cpp en CPU y con offload parcial a GPU. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 26.065.933.824 parámetros totales según los metadatos del Hub, y esta conversión concreta se distribuye en cuantización Q5_0 con un tamaño de archivo de 18,65 GB (17,37 GiB en disco). La arquitectura de Neutrino-2 emplea un esquema de reutilización de bloques: almacena 24 bloques y reutiliza los 12 intermedios tres veces, lo que da lugar a 48 pasadas de cómputo.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño en equipos sin GPU de gama alta, mediante llama.cpp con soporte de CPU y reparto de pesos entre RAM y VRAM. El autor documenta planes de memoria para contextos de 2K a 128K posiciones, una calculadora de RAM/VRAM y scripts de conversión reproducibles. La licencia es la Fermion Community License 1.1, una licencia "other" con términos propios que deben revisarse antes de cualquier uso comercial.

Es importante señalar que esta publicación es una conversión de terceros, no la versión oficial: no incluye cabeza especulativa, runtime de Fermion ni Fermion-KV, y el autor advierte de que no ha probado CUDA ni la calidad en contextos largos. Las puntuaciones de benchmarks publicadas por Fermion corresponden a la versión original, no a esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con reutilización de bloques (24 bloques almacenados, 12 intermedios reutilizados 3 veces, 48 pasadas) |
| Parametros totales | 26.065.933.824 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el autor documenta planes de memoria para 2K, 8K y hasta 128K posiciones |
| Tipos de cuantizacion | Q5_0 (expertos), Q8_0 (atención y vocabulario), F32 (tensores pequeños); caché KV en F16 |
| Idiomas soportados | no disponible |
| Licencia | fermion-community-license-1.1 (etiqueta "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Neutrino-2 es un modelo de mezcla de expertos (MoE) desarrollado por Fermion Research. La particularidad estructural documentada en esta conversión es que el modelo almacena 24 bloques y reutiliza los 12 intermedios tres veces, lo que resulta en 48 pasadas de cómputo por token. Esta economía de memoria explica que un modelo de 26.065.933.824 parámetros totales pueda ejecutarse con 18,65 GB de pesos en Q5_0. El autor menciona además la etiqueta "inkling2-loop" asociada al modelo, aunque no detalla su significado técnico.

La conversión a GGUF se realizó con el decodificador de Daniel Oliveira y los pesos de servidor de Fermion. Los expertos se convirtieron a Q5_0, las matrices de atención y vocabulario a Q8_0, y los tensores más pequeños a F32, conservando el tokenizador y la plantilla de chat originales. No se incluye cabeza especulativa, runtime de Fermion ni Fermion-KV. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en modo chat, con plantilla de chat propia del modelo base.
- Razonamiento: el modelo base está etiquetado como "reasoning" y la model card menciona un modo de pensamiento controlable mediante la opción `--reasoning off` de llama.cpp (etiquetas think en la plantilla).
- Razonamiento aritmético básico verificado en la conversión: el autor reporta la respuesta correcta a "What is 17 + 25?" con temperatura 0.
- Ejecución en CPU pura y con offload parcial a GPU (`-ngl`), con reparto configurable de capas MoE entre RAM y VRAM.
- Compatible con `llama-cli` y `llama-server` de llama.cpp (versión b13638), incluyendo streaming.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Inferencia local en servidores Linux sin GPU: el modelo puede desplegarse con llama.cpp en CPU usando `-ngl 0 --device none`, con un consumo estimado de 18.239 MiB para modelo, contexto y buffers de cómputo a 2.048 posiciones. Es adecuado para entornos donde no hay acelerador disponible pero sí 24 GB o más de RAM.
- Chat conversacional de un solo turno en estaciones de trabajo: con la plantilla de chat y los parámetros documentados (`--reasoning off` y `add_generation_prompt: false`), el modelo responde de forma determinista con temperatura 0, lo que sirve para asistentes internos de consulta puntual.
- Servidor HTTP local para prototipado: `bash run.sh --server` expone el modelo en `127.0.0.1:8080` mediante llama-server, útil para integrar el modelo en aplicaciones internas durante desarrollo sin depender de APIs externas.
- Planificación de recursos antes del despliegue: la herramienta `neutrino-fit.pyz` permite calcular el reparto óptimo de capas entre CPU y GPU (`--n-cpu-moe 0..24`) sin ejecutar inferencia, lo que facilita dimensionar máquinas antes de descargar los 18,65 GB de pesos.
- Evaluación de cuantizaciones en pipelines de investigación: al ser una conversión reproducible con scripts públicos, sirve para comparar calidad y memoria frente a la versión original de Fermion o a la conversión Trellis de 5,23 GB.
- Verificación de integridad y reproducibilidad en entornos regulados: el script `run.sh --verify` comprueba el digest del archivo, lo que permite auditar la procedencia de los pesos en despliegues con requisitos de trazabilidad.
- Ejecución en Mac de 16 GB: aunque no es el caso de esta cuantización Q5_0 (18,65 GB), el autor recomienda para ese hardware el archivo oficial de Fermion de 4,84 GB; esta ficha sirve como referencia comparativa de requisitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que las puntuaciones de benchmarks de Fermion corresponden a la versión original del modelo y no a esta conversión. Las únicas comprobaciones reportadas son de interfaz: con `--reasoning off` y `--chat-template-kwargs '{"add_generation_prompt":false}'` se obtuvieron ocho coincidencias exactas en ocho preguntas cortas, incluyendo streaming; sin el segundo flag, siete respuestas incluyeron un marcador de fin literal y el stream quedó vacío.

## Requisitos de hardware

- VRAM/RAM para inferencia: el archivo Q5_0 ocupa 17,37 GiB en disco (18,65 GB). Con caché F16 y contexto de 8K, el autor estima 18,00 GiB para los buffers de texto. A 2.048 posiciones, `llama-fit-params` estimó 18.239 MiB para modelo, contexto y buffers de cómputo en CPU.
- GPU recomendadas: no se documentan GPU concretas; el autor no ha probado CUDA. Se menciona un plan para Apple M3 con Metal (b13368), donde `-ngl 24` y `-ngl 25` colocan 467 MiB de pesos en Metal y `-ngl 26` sube a 1.164 MiB.
- Cabe en GPU de consumo: no disponible como dato verificado; con 18,65 GB de pesos en Q5_0 no cabe en GPUs de 16 GB o menos sin offload a RAM.
- Opciones de despliegue: llama.cpp b13638 (`llama-cli`, `llama-server`), con `--load-mode mmap`, `-fa on`, caché `f16`, `-np 1`, `-c 2048`, `-b 512`, `-ub 128`. El autor menciona alternativas: archivo oficial de Fermion de 4,80 GB (servidor) y 4,84 GB (Mac), conversión Trellis de 5,23 GB con build AVX2 personalizado, y port Vulkan de Daniel Oliveira.
- Latencia y throughput: no disponibles. El autor advierte de que el memory mapping puede ser muy lento cuando los pesos se expulsan continuamente de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| paulccg/Neutrino-2-GGUF (Q5_0) | 26.065.933.824 totales | no disponible (planes hasta 128K) | GGUF | Fermion Community License 1.1 | Conversión independiente, 18,65 GB, sin runtime de Fermion |
| FermionResearch/Neutrino-2 (original) | 26.065.933.824 totales | no disponible | pesos de servidor (4,80 GB) y Mac (4,84 GB) | Fermion Community License 1.1 | Versión oficial con compresión propia de Fermion; benchmarks oficiales |
| paulccg/Neutrino-2-Trellis | no disponible | no disponible | Trellis (5,23 GB) | Fermion Community License 1.1 | Requiere build AVX2 personalizado en CPU |
| Port Vulkan de Daniel Oliveira | no disponible | no disponible | Vulkan | no disponible | Alternativa de ejecución en GPU vía Vulkan |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de terceros: no incluye cabeza especulativa, runtime de Fermion ni Fermion-KV, por lo que el rendimiento puede diferir del modelo original.
- El autor no ha probado CUDA ni la calidad en contextos largos; solo verificó CPU en Linux con llama.cpp b13638.
- Sin los flags `--reasoning off` y `--chat-template-kwargs '{"add_generation_prompt":false}'`, las respuestas cortas pueden salir vacías o incluir un marcador de fin literal; es un comportamiento de la interfaz de chat en esa versión de llama.cpp.
- El memory mapping puede volverse muy lento si los pesos se expulsan de memoria; se recomienda dejar margen adicional de RAM sobre las estimaciones.
- Licencia Fermion Community License 1.1 (etiqueta "other"): hay que leer el archivo LICENSE.md antes de descargar; no se detallan aquí las restricciones de uso comercial.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo de razonamiento con modo de pensamiento, conviene validar salidas en producción.
- El tamaño de 18,65 GB en Q5_0 limita el despliegue a máquinas con al menos 24 GB de RAM/VRAM combinados para contexto moderado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/paulccg/Neutrino-2-GGUF
- Modelo base: https://huggingface.co/FermionResearch/Neutrino-2
- Archivo GGUF Q5_0: https://huggingface.co/paulccg/Neutrino-2-GGUF/resolve/main/Neutrino-2-Q5_0.gguf
- Calculadora de RAM y VRAM: https://paul-cch.github.io/which-gguf/neutrino-2/
- Herramienta which-gguf: https://github.com/paul-cch/which-gguf
- Scripts de conversión: https://github.com/paul-cch/which-gguf/tree/neutrino-fit-v1.0.0/tools/neutrino
- Resultados de pruebas: https://github.com/paul-cch/which-gguf/tree/neutrino-fit-v1.0.0/data/neutrino-2
- Planificador neutrino-fit: https://github.com/paul-cch/which-gguf/releases/download/neutrino-fit-v1.0.0/neutrino-fit.pyz
- Conversión Trellis: https://huggingface.co/paulccg/Neutrino-2-Trellis
- Port Vulkan de Daniel Oliveira: https://github.com/danslo/neutrino2-vulkan/tree/b2f73316b31148bb974b6c102c0ff1600ea58b9e
- Decodificador usado en la conversión: https://github.com/danslo/neutrino2-vulkan/blob/b2f73316b31148bb974b6c102c0ff1600ea58b9e/convert_neutrino2_to_gguf.py
- Release de llama.cpp b13638: https://github.com/ggml-org/llama.cpp/releases/tag/b13638
