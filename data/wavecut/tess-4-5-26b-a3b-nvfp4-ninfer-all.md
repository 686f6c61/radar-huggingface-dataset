# WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer-all

## Resumen

Tess-4.5-26B-A3B-NVFP4-NInfer-all es un artefacto cuantizado en formato propietario `.ninfer` (version v3) del modelo Tess-4.5-26B-A3B, un fine-tune orientado a agentes y programacion desarrollado por Migel Tissera sobre Thinking Machines' Inkling 2 Mini. El modelo base tiene 26,4 mil millones de parametros totales con 3,4 mil millones activos por token, lo que lo situa en la categoria de modelos MoE de eficiencia alta. Este artefacto concreto lo publica el usuario WaveCut y empaqueta en un unico fichero el modelo, su torre de vision, el drafter DSpark y el drafter DFlash2 de incoai.

La relevancia de esta ficha radica en que no es un lanzamiento de modelo nuevo, sino un empaquetado de inferencia especializado: requiere NInfer-all (fork de NInfer mantenido por iamwavecut) y no funciona con NInfer upstream ni con motores convencionales como llama.cpp, vLLM u Ollama. El fichero ocupa 17,7 GiB y combina cuantizacion NVFP4 en los expertos enrutados, Q8_0 en atencion y expertos de capas finales, FP32 en router y normas, y Q8_G32 e IQ4_NL en los drafters. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) y mezcla de expertos (MoE); 24 capas almacenadas ejecutadas como 48 visitas, con las capas 6-17 repetidas tres veces |
| Parametros totales | 26,4B (26B en el nombre del artefacto) |
| Parametros activos | 3,4B por token |
| Longitud de contexto | Hasta 65.536 tokens configurados en el servidor (`--max-context 65536`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, capas 0-19), Q8_0 (atencion, head, tabla de tokens, expertos capas 20-23, torre de vision), FP32 (router, convoluciones, controladores de bucle, normas), Q8_G32 (proyecciones DFlash2), IQ4_NL (DSpark drafter), BF16 (convoluciones y codebooks DFlash2, proyeccion de parches) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (fichero unico de 18.995.885.056 bytes, 17,7 GiB); el modelo base se distribuye tambien en GGUF y NVFP4 GGUF |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea una arquitectura de transformer con bucles: 24 capas almacenadas que se ejecutan como 48 visitas, repitiendo tres veces las capas centrales 6-17. Es un modelo de mezcla de expertos con 26,4B de parametros totales y 3,4B activos por token. La cuantizacion del artefacto respeta la estructura original del GGUF de referencia: los expertos enrutados de las capas 0-19 en NVFP4, la atencion y los expertos de las capas 20-23 en Q8_0, y router, convoluciones, controladores de bucle y normas en FP32.

Tess-4.5 es un fine-tune de Migel Tissera orientado a tareas agenticas y de programacion. El artefacto incluye ademas dos drafters para decodificacion especulativa: DSpark (re-cuantizado a IQ4_NL con cuantizacion ponderada por entrada y tablas de Markov en BF16) y DFlash2 de incoai (entrenado para el modelo base, con proyecciones Q8_G32 y convoluciones y codebooks en BF16). La torre de vision es identica tensor a tensor a la del modelo base y se toma de `mmproj-Inkling-2-Mini-Q8_0.gguf` de ggml-org. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas agenticas.
- Programacion y asistencia de codigo, segun los tags `agentic` y `coding`.
- Vision: pipeline `image-text-to-text` con torre de vision Q8_0 incluida en el mismo fichero.
- Soporte de tool calling / function calling.
- Razonamiento multi-paso para agentes.
- Decodificacion especulativa con dos drafters alternativos (DSpark por defecto, DFlash2 opcional con `--spec dflash2 --draft-min-p 0.5`).
- Servidor compatible con los protocolos OpenAI y Anthropic en el puerto 8080.
- Multilingue: solo ingles declarado.

## Casos de uso

- Agentes de programacion autonomos: el modelo puede ejecutar bucles de razonamiento multi-paso con tool calling, integrarse en un servidor compatible con OpenAI y Anthropic y encadenar llamadas a herramientas de edicion de codigo o ejecucion de tests.
- Asistencia de codigo con contexto largo: los 65.536 tokens de ventana permiten cargar repositorios o ficheros extensos junto con el historial de conversacion, util para revision de cambios y refactorizaciones.
- Analisis de capturas y diagramas: la torre de vision integrada permite pasar imagenes junto con texto para depurar interfaces, leer diagramas de arquitectura o interpretar errores en pantalla.
- Pipelines de CI/CD con agentes: el servidor expone API compatible con OpenAI, de modo que se puede conectar a orquestadores existentes para tareas de triaje de fallos, generacion de parches o resumenes de PR.
- Despliegue en estaciones de trabajo con GPU NVIDIA: al caber en un fichero de 17,7 GiB con cuantizacion NVFP4, es adecuado para entornos locales con una sola GPU de gama alta, sin depender de servicios en la nube.
- Evaluacion de decodificacion especulativa: los dos drafters incluidos permiten comparar latencia y throughput entre DSpark y DFlash2 en un mismo artefacto, util para investigacion sobre inferencia acelerada.
- Chat multimodal interno: conversaciones multi-turno con imagenes y texto para soporte tecnico o documentacion, siempre en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 17,7 GiB; se necesita al menos esa cantidad de VRAM para cargarlo completo, mas overhead de contexto y cache KV. Con `--max-context 65536` el consumo adicional de cache KV no esta especificado en la informacion disponible.
- GPU recomendadas: NVIDIA con soporte CUDA. La imagen Docker se ofrece en variantes `cuda13.4` y `cuda12.9` (esta ultima indicada para Tesla V100).
- Cabe en GPU consumer de gama alta con 24 GB o mas de VRAM (por ejemplo RTX 4090), aunque el margen para contexto largo sera limitado.
- Opciones de despliegue: exclusivamente NInfer-all (fork `iamwavecut/ninfer-all`, release `2026-11-27.5` o posterior; build compatible `2026-12-17.4`), en Linux y Windows, o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer upstream rechaza el fichero. No hay soporte declarado para llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. El artefacto incluye decodificacion especulativa (DSpark por defecto, DFlash2 opcional) para reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-NVFP4-NInfer-all | 26,4B totales, 3,4B activos | 65.536 tokens | Apache 2.0 | `.ninfer` v3, solo NInfer-all | Incluye vision, DSpark y DFlash2 en un fichero |
| migtissera/Tess-4.5-26B-A3B | 26,4B totales, 3,4B activos | no disponible | Apache 2.0 (segun el artefacto derivado) | Pesos originales del fine-tune | Modelo base del que deriva este artefacto |
| Thinking Machines Inkling 2 Mini | 26,4B totales, 3,4B activos | no disponible | no disponible | GGUF y otros | Modelo base original; la torre de vision de Tess es identica |
| incoai/Inkling-2-Mini-DFlash2 | Drafter (no es un modelo completo) | no aplica | no disponible | Pesos del drafter | Drafter de decodificacion especulativa incluido en el artefacto |

## Limitaciones y advertencias

- Dependencia critica de motor: el fichero solo funciona con NInfer-all, un fork mantenido por un particular; NInfer upstream lo rechaza. Esto limita la portabilidad y el soporte a largo plazo.
- El autor del fork solicita patrocinadores porque paga las GPU de su bolsillo; el mantenimiento futuro del motor no esta garantizado.
- Solo ingles declarado: no hay soporte multilingue verificado.
- Riesgo de alucinacion no cuantificado: no se publican benchmarks ni evaluaciones de fiabilidad.
- La cuantizacion NVFP4 en expertos y Q8_0 en atencion puede degradar la precision frente al modelo en BF16; no se aportan mediciones de la perdida.
- El drafter DFlash2 fue entrenado para el modelo base Inkling 2 Mini, no especificamente para el fine-tune Tess-4.5, por lo que su eficacia en este modelo no esta verificada en la informacion disponible.
- Licencia Apache 2.0 en el artefacto, pero conviene verificar la licencia del modelo base Inkling 2 Mini y del fine-tune original antes de uso comercial en produccion.
- El repositorio tiene muy poca traccion (985 descargas, 1 like) y fue creado en noviembre de 2026; no hay evidencia de uso en produccion.
- Requiere GPU NVIDIA; no hay soporte declarado para CPU, Apple Silicon ni ROCm.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer-all
- Modelo base Tess-4.5-26B-A3B: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- GGUF NVFP4 de Tess-4.5-26B-A3B: https://huggingface.co/migtissera/Tess-4.5-26B-A3B-GGUF
- Modelo original Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash2 de incoai: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Motor NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Release compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Release 2026-11-27.5: https://github.com/iamwavecut/ninfer-all/tree/2026-11-27.5
- Contacto del autor del fork: https://selit.ski/#contact
