# netprojects/Inkling-2-Mini-codex-adapted-GGUF

## Resumen

Inkling-2-Mini-codex-adapted-GGUF es una recuantizacion en formato GGUF del modelo multimodal Inkling-2-Mini-codex-adapted, publicado por el usuario netprojects a partir del merge Q8_0 de Harness Hub. El modelo original parte de la familia Inkling-2-Mini de ggml-org y le incorpora una adaptacion LoRA orientada a tareas de codigo (estilo Codex) que se ha fusionado en los pesos. Este repositorio ofrece variantes Q3_K_M, Q4_K_M, Q5_K_M y Q6_K listas para su uso con llama.cpp y el proyector visual compartido en BF16.

Se trata de un modelo de aproximadamente 26.070 millones de parametros con pipeline image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto. La relevancia practica esta en que permite ejecutar localmente un modelo multimodal de ~26B en hardware de consumo mediante cuantizacion GGUF, algo que con pesos BF16 requeriria bastante mas VRAM. La licencia Apache 2.0 facilita su uso comercial y su integracion en pipelines de desarrollo.

No se dispone de informacion publica sobre idiomas soportados, datos de entrenamiento ni resultados de benchmarks en la informacion proporcionada. El autor advierte explicitamente de que las variantes recuantizadas solo han pasado una prueba de humo de vision y que no se han revalidado el tool calling en GGUF ni los benchmarks upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; pesos en GGUF) |
| Parametros totales | 26.070.385.152 (~26,07 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K (recuantizaciones de un merge Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con proyector visual mmproj en BF16) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Inkling-2-Mini (tipo de transformer, atencion, capas, etc.). Lo que si se sabe es que el modelo es multimodal: combina un modelo de lenguaje con un proyector visual (mmproj) que en este repositorio se mantiene en BF16 sin cambios respecto a ggml-org/Inkling-2-Mini-GGUF. El pipeline declarado es image-text-to-text, por lo que acepta imagenes junto a texto y produce texto.

Sobre el entrenamiento, la model card indica que el modelo base de Harness Hub es un merge de una adaptacion LoRA (tag lora-merged) orientada a tareas de codigo y a un adaptador de harness (tag harness-adapter). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. Las cuantizaciones de este repositorio son recuantizaciones del merge Q8_0 de Harness Hub, no conversiones directas desde BF16, lo que implica una doble cuantizacion y una posible perdida acumulada de calidad respecto al original.

## Capacidades

- Generacion de texto conversacional (tag conversational).
- Procesamiento de imagenes y texto combinados (image-text-to-text) mediante el proyector visual BF16.
- Capacidades de codigo derivadas de la adaptacion LoRA estilo Codex del modelo base.
- Soporte de tool calling / function calling segun el modelo base, aunque el autor no lo ha revalidado en las variantes GGUF.
- Uso con plantillas de chat Jinja (`--jinja` en llama-mtmd-cli).
- Capacidades multilingues: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Asistencia de codigo en local: el modelo puede integrarse en editores o CLI para autocompletado y generacion de funciones, aprovechando su adaptacion Codex y su ejecucion via llama.cpp en maquinas sin GPU de datacenter.
- Analisis de capturas y diagramas tecnicos: al aceptar imagen y texto, permite describir diagramas de arquitectura, capturas de errores o mockups y generar explicaciones o codigo a partir de ellos.
- Automatizacion de revision de PRs con contexto visual: combinando texto de diff e imagenes de UI, puede generar comentarios de revision en pipelines de CI/CD.
- Prototipado rapido en estaciones de trabajo: con cuantizacion Q4_K_M cabe en GPUs de consumo, lo que permite iterar en local sin depender de APIs.
- Documentacion tecnica a partir de imagenes: generar descripciones y texto de documentacion para capturas de pantalla o figuras en repositorios.
- Despliegue en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutable localmente, encaja en escenarios donde no se pueden enviar datos a servicios externos.
- Educacion y experimentacion: servir como base para estudiar tecnicas de cuantizacion y adaptadores LoRA en modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las variantes GGUF no han sido revalidadas en benchmarks upstream ni en pruebas amplias de calidad, y que solo pasaron una prueba de humo de vision.

## Requisitos de hardware

- VRAM estimada (solo pesos, sin overhead de contexto): Q3_K_M ~11-12 GB, Q4_K_M ~15-16 GB, Q5_K_M ~18-19 GB, Q6_K ~21-22 GB, mas el proyector visual BF16 (varios cientos de MB) y la cache KV.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) similar; A100 40/80 GB o H100 para Q6_K con contexto amplio y mayor throughput.
- GPU de consumo: Q3_K_M y Q4_K_M caben en GPUs de 16-24 GB; Q5_K_M y Q6_K requieren 24 GB o mas, o descarga parcial a RAM/CPU.
- Opciones de despliegue: llama.cpp (llama-mtmd-cli, llama-server), Ollama y otros frontends compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Doble cuantizacion: las variantes son recuantizaciones de un merge Q8_0, no conversiones desde BF16, lo que puede degradar la calidad respecto al modelo original.
- Validacion limitada: el autor solo confirma que cada variante paso una prueba de humo de vision; no se han revalidado tool calling, ranking de calidad ni benchmarks.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de codigo.
- Idiomas y contexto: no se especifican idiomas soportados ni longitud de contexto, lo que dificulta planificar su uso en produccion.
- Sesgos: no disponibles.
- Uso comercial: permitido por Apache 2.0, pero conviene revisar `LICENSE` y `NOTICE` del repositorio para atribuciones del modelo base y del merge.
- Para Q8_0 se debe usar el repositorio upstream de Harness Hub, no este.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-codex-adapted-GGUF
- Modelo base (merge): https://huggingface.co/harness-hub/Inkling-2-Mini-codex-adapted
- GGUF Q8_0 upstream de Harness Hub: https://huggingface.co/harness-hub/Inkling-2-Mini-codex-adapted-GGUF/tree/36204c34462f4f84d2fc55281b2de7dd9ecd0e82
- GGUF original de ggml-org (proyector visual): https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
