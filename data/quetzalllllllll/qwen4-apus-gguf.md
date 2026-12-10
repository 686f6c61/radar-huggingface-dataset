# Quetzalllllllll/Qwen4-Apus-GGUF

## Resumen

Qwen4-Apus GGUF es la distribucion cuantizada a 3 bits (formato IQ3_XXS) del modelo Qwen4-Apus, publicada por el usuario Quetzalllllllll. Se trata de un derivado del modelo base Qwen4-35B-A3B del equipo Qwen (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos), sobre el que se han aplicado tecnicas de abliteration (por SC117) y un metodo de "loop" de capas intermedias (por Jason Titus). El resultado es un modelo que reutiliza capas recurrentes para aumentar la profundidad efectiva sin incrementar el numero de parametros.

La relevancia de esta publicacion es practica: demuestra que un modelo de 35B en Mixture-of-Experts puede ejecutarse en un MacBook con Apple Silicon de 24 GB de memoria unificada, gracias a la cuantizacion agresiva a 3 bits y a la carga perezosa de la tabla de embeddings por capa (PLE). El autor reporta velocidades de aproximadamente 49 tok/s a una pasada y 29 tok/s a tres pasadas en un M5 de 24 GB, con aceleraciones adicionales mediante decodificacion especulativa por n-gramas.

La model card advierte explicitamente de que la generacion 1.2 no ha sido evaluada con benchmarks todavia, y de que el modelo requiere un parche no oficial sobre llama.cpp (commit 4066b9d mas el parche qwen4exp-loop) para funcionar. Es, por tanto, un artefacto experimental orientado a usuarios avanzados con capacidad de compilar herramientas y asumir riesgos tecnicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes (loop) y capa MTP; derivado de Qwen4-35B-A3B |
| Parametros totales | 23.412.746 (segun safetensors del repo base); el modelo origen declara 35B con 3B activos |
| Parametros activos | 3.000 millones (arquitectura A3B del modelo base) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en la model card) |
| Tipos de cuantizacion | IQ3_XXS (3 bits, con imatrix); requiere ademas un GGUF PLE en UD-IQ2_XS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos del modelo); pesos de loop bajo MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, e incorpora capas recurrentes que, segun la model card, no pueden "rebobinar" (de ahi la necesidad de checkpoints de prompt con `-cms` y `-cram`). Sobre esta base se aplicaron dos modificaciones: una abliteration realizada por SC117 (que elimina direcciones de rechazo en el espacio de activaciones) y un metodo de loop de Jason Titus que ejecuta las capas intermedias varias veces por token (`--loop 3`), aumentando la profundidad de computo sin anadir pesos nuevos.

La cuantizacion IQ3_XXS se genero con una imatrix calculada sobre datos del propio modelo Apus, y el autor mantiene la capa MTP (multi-token prediction) del modelo original, lo que permite usarla para decodificacion especulativa a una sola pasada (`--spec-type draft-mtp`). El modelo requiere ademas una tabla PLE externa (per-layer embedding) de la release de SC117, leida de forma perezosa desde disco, lo que reduce el impacto en RAM. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Generacion y reescritura de codigo, con aceleracion notable mediante decodificacion especulativa por n-gramas cuando el modelo reescribe o repite codigo ya presente en el contexto.
- Capacidad multimodal de imagen: la model card indica que se puede anadir el `mmproj-BF16.gguf` de SC117 con el flag `--mmproj`, lo que habilita entrada de imagenes.
- Decodificacion especulativa: soporta `--spec-type ngram-mod` (borradores a partir del texto en contexto) y `--spec-type draft-mtp` (a una pasada, usando la capa MTP).
- Ejecucion de comandos de shell mediante el harness Apus, con puerta de consentimiento para comandos destructivos.
- Soporte de plantillas de chat mediante `--jinja`.
- Capacidades multilingues: no disponible (no se especifican idiomas en la informacion proporcionada).
- Tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre Apple Silicon: con 24 GB de memoria unificada y la cuantizacion IQ3_XXS, el modelo cabe en un MacBook y permite reescribir o refactorizar codigo con aceleracion por n-gramas cuando el texto a modificar ya esta en el contexto.
- Reescritura y edicion de codigo en bucles largos: la decodificacion especulativa por n-gramas (`--spec-type ngram-mod`) aprovecha la repeticion estructural del codigo para multiplicar la velocidad, lo que lo hace adecuado para tareas de transformacion masiva de ficheros.
- Agente de shell con supervision: el harness Apus anade una puerta de consentimiento para comandos destructivos, notas de proyecto y busqueda/memoria, lo que permite usar el modelo como agente de terminal con un minimo de red de seguridad.
- Analisis de imagenes en local: anadiendo el `mmproj-BF16.gguf` con `--mmproj`, el modelo puede procesar capturas de pantalla o diagramas junto con texto, sin salir del equipo.
- Prototipado e investigacion de tecnicas de loop: el modelo sirve como banco de pruebas para evaluar el metodo de Jason Titus (`--loop 3` frente a `--loop 1`) y la decodificacion especulativa en llama.cpp sobre hardware de consumo.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local con llama.cpp y no requerir conexion externa, es apto para procesar codigo o datos sensibles en maquinas personales.
- Generacion de titulos y tareas auxiliares en editores: la model card menciona explicitamente el uso de checkpoints de prompt (`-cms 512 -cram 3072`) para evitar que cada peticion secundaria obligue a releer todo el prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica literalmente que la generacion 1.2 "hasn't been benchmarked yet" y remite a la model card del modelo principal para los objetivos y las cifras de la generacion 1.1.

Los unicos datos de rendimiento aportados son de velocidad de inferencia en un M5 MacBook con 24 GB: aproximadamente 49 tok/s a una pasada y 29 tok/s a tres pasadas para chat, con aceleraciones de "varias veces" al reescribir codigo mediante n-gram drafting.

## Requisitos de hardware

- VRAM/memoria estimada: el fichero IQ3_XXS ocupa 14,3 GB; la tabla PLE externa ocupa 11,5 GB pero se lee de forma perezosa desde disco, por lo que apenas consume RAM.
- Memoria total practica: el autor lo ejecuta en un MacBook con 24 GB de memoria unificada (Apple Silicon M5).
- GPU recomendadas: Apple Silicon con 24 GB o mas (M5 segun la model card). Para GPUs discretas no se aportan datos; por tamano del fichero (14,3 GB) cabria en GPUs con 16-24 GB de VRAM, aunque no esta verificado en la informacion disponible.
- Cabe en GPU de consumo: si, segun el autor, en un MacBook de 24 GB; para RTX 4090 (24 GB) o similares no hay confirmacion explicita.
- Opciones de despliegue: llama.cpp compilado desde el commit 4066b9d con el parche `qwen4exp-loop.patch` y el script `fix_post_arch.py`; se usa `llama-server`. No se mencionan vLLM, Ollama ni TGI, y el modelo no funciona con llama.cpp estandar.
- Latencia y throughput: 49 tok/s a una pasada y 29 tok/s a tres pasadas en M5 de 24 GB para chat; varias veces mas rapido con n-gram drafting al reescribir codigo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni comparaciones con otros modelos, y las cifras de parametros del repo base (23.412.746) no coinciden con las del modelo origen declarado (35B con 3B activos), por lo que no es posible establecer una comparacion fiable con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo experimental sin benchmarks publicados: la generacion 1.2 no ha sido evaluada, por lo que no hay garantias de calidad medible.
- Requiere compilar llama.cpp desde un commit concreto (4066b9d) y aplicar dos parches no oficiales; el llama.cpp estandar no ejecuta el loop.
- Depende de un fichero PLE externo de otra release (SC117) que debe descargarse por separado (11,5 GB).
- Riesgo de comandos destructivos: la model card advierte de que, sin el harness Apus, el modelo puede ejecutar comandos de shell destructivos cuando se le indica; el uso en produccion sin la puerta de consentimiento es desaconsejado.
- Las capas recurrentes no pueden rebobinar, lo que obliga a configurar checkpoints de prompt (`-cms 512 -cram 3072`) y complica la gestion de peticiones concurrentes.
- Sin informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico; al ser un derivado abliterated, cabe esperar una reduccion de los rechazos de seguridad del modelo original.
- Licencia Apache 2.0 para los pesos, MIT para los pesos de loop; no se detallan restricciones adicionales de uso comercial mas alla de las de dichas licencias.
- El numero de descargas y likes es cero en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Quetzalllllllll/Qwen4-Apus-GGUF
- Modelo base: https://huggingface.co/Quetzalllllllll/Qwen4-Apus
- Harness Apus (Hugging Face): https://huggingface.co/Quetzalllllllll/Qwen4-Apus/tree/main/harness
- Harness Apus (GitLab): https://gitlab.com/anylogmogger/apus-harness
- Release PLE de SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
