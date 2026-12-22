# Traly/SkyDuplex-Qwen3.5-4B-GGUF

## Resumen

SkyDuplex-Qwen3.5-4B-GGUF es la version cuantizada en formato GGUF del modelo Traly/SkyDuplex-Qwen3.5-4B, un modelo multimodal de tipo image-text-to-text de aproximadamente 4.200 millones de parametros construido sobre la arquitectura Qwen3.5. Lo desarrolla el autor Traly y esta disenado especificamente para control de escritorio en macOS mediante agentes GUI (computer-use) en modo full-duplex, es decir, con capacidad de alternar entre observacion de pantalla y accion de forma continua.

El modelo resuelve un problema concreto: ejecutar agentes que controlan la interfaz grafica de un ordenador (clics, tecleo, lectura de pantalla) de forma local y sin dependencias de PyTorch, usando llama.cpp con backend Metal en Apple Silicon u Ollama. Para ello introduce un protocolo propio de ocho tokens especiales (say, act, note, wait, sleep y sus cierres) que estructuran la salida del modelo en turnos de habla y accion, y se distribuye junto a un proyector de vision mmproj-F16.gguf obligatorio para la entrada multimodal.

Su relevancia actual radica en que demuestra que un modelo de 4B puede ejecutar tareas de automatizacion de escritorio en hardware de consumo (Macs de 8-16 GB de memoria unificada) con cuantizaciones Q4_K_M (2,55 GiB) y Q8_0 (4,17 GiB), y con una licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5; no se detalla si es denso o MoE |
| Parametros totales | 4.205.751.296 (~4,2B) segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama-server usa --ctx-size 16384 |
| Tipos de cuantizacion | Q4_K_M (2,55 GiB), Q8_0 (4,17 GiB); proyector de vision mmproj-F16 (0,63 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama); el modelo base se distribuye en BF16 safetensors |
| Tamano del repo | 7,9 GB |
| Pipeline | image-text-to-text |
| Tokens de protocolo | 8 tokens especiales en IDs 248077..248084: `<|say|>`, `<|/say|>`, `<|act|>`, `<|/act|>`, `<note>`, `</note>`, `<|wait|>`, `<|sleep|>` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni los datos de entrenamiento del modelo base. Se sabe que SkyDuplex-Qwen3.5-4B se construye sobre Qwen3.5 y que anade un protocolo de tokens especiales orientado a agentes GUI full-duplex: la salida del modelo se segmenta en bloques de habla (`say`), accion (`act`), notas (`note`) y control de temporizacion (`wait`, `sleep`). El modelo base incluye un modo de razonamiento controlado mediante el formato nativo `enable_thinking` de Qwen3.5 (sin cabeceras no nativas como `reasoning_effort`).

El modelo base soporta inferencia en streaming con atencion 3D M-RoPE dispersa 1x4 nativa en servidor GPU, pero la version GGUF ejecutada con llama.cpp u Ollama opera en modo compatible de streaming no disperso y de un solo turno, con gestion de cambios de rejilla de pixeles, cache KV con `id_slot=0`, guarda de frescura de frame de +16,7 ms y compactacion proactiva en cinco secciones gestionada por el cliente `skyduplex mac`. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto) mediante el proyector de vision mmproj-F16.
- Control de interfaz grafica: clics, tecleo y lectura de pantalla mediante los tokens de accion `<|act|>` y `<|/act|>`.
- Operacion full-duplex: alternancia entre observacion y accion con tokens de temporizacion `<|wait|>` y `<|sleep|>`.
- Modo de razonamiento nativo de Qwen3.5 mediante `enable_thinking`.
- Ejecucion local en Apple Silicon sin PyTorch, usando llama-server (Metal) u Ollama.
- Compatibilidad con el cliente SkyDuplex Mac (SDK, servidor full-duplex y modo dry-run con parada de emergencia Esc+Esc).
- No se documentan capacidades de tool calling generico, agentes multi-paso fuera del protocolo GUI, ni capacidades multilingues especificas.

## Casos de uso

- Automatizacion de tareas de escritorio en macOS: el cliente `skyduplex mac` envia capturas de pantalla al modelo y ejecuta las acciones generadas entre `<|act|>` y `<|/act|>` para abrir aplicaciones, cambiar ajustes o rellenar formularios, con modo dry-run por defecto y ejecucion real bajo `--execute`.
- Pruebas de regresion de interfaz grafica: el modelo puede recorrer flujos de UI (por ejemplo, abrir Ajustes del Sistema y revisar Pantallas) de forma reproducible en local, integrable en pipelines de QA de aplicaciones de escritorio.
- Asistentes de escritorio privados: al ejecutarse integramente en local sobre Apple Silicon con Q4_K_M (2,55 GiB), permite controlar el equipo sin enviar capturas de pantalla a servicios en la nube.
- Automatizacion de calculos y tareas repetitivas: por ejemplo, abrir la Calculadora y calcular operaciones (`42 * 17`) mediante el protocolo de accion, util para prototipos de agentes de escritorio.
- Investigacion en agentes GUI full-duplex: el modelo y su protocolo de tokens permiten experimentar con alternancia observacion-accion y temporizacion (`wait`, `sleep`) en entornos controlados.
- Despliegue ligero con Ollama: mediante el Modelfile incluido se puede crear una instancia local (`ollama create skyduplex-qwen3.5-4b -f Modelfile`) para integrar el agente en flujos de automatizacion personales en Macs de 8-16 GB.
- Evaluacion de cuantizaciones: la disponibilidad de Q4_K_M y Q8_0 con los mismos tokens de protocolo permite comparar fidelidad frente a huella de memoria en tareas de control GUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: Q4_K_M ocupa 2,55 GiB de pesos y Q8_0 4,17 GiB; el proyector de vision mmproj-F16 anade 0,63 GiB. Con cache KV para contexto de 16384 tokens, se recomienda un minimo de 8 GB de memoria unificada para Q4_K_M y 16 GB o mas para Q8_0.
- GPU recomendadas: Apple Silicon (Metal) es el objetivo declarado; el modelo base en BF16 safetensors puede ejecutarse en GPU de servidor con `skyduplex serve` para inferencia dispersa 1x4 nativa, aunque no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 8-16 GB o superior; no se documenta soporte verificado en GPUs NVIDIA de consumo.
- Opciones de despliegue: llama.cpp (`llama-server` con Metal y `--flash-attn on --special`), Ollama (con el Modelfile incluido) y el cliente/servidor SkyDuplex (`skyduplex mac`, `skyduplex serve`).
- Latencia y throughput: no disponibles; la model card solo menciona una guarda de frescura de frame de +16,7 ms en el cliente, no cifras de rendimiento del modelo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo se apoya en Qwen3.5-4B como base, pero no se aportan cifras que permitan compararlo con alternativas como Qwen2.5-VL-3B/7B, Gemma 3 4B o Llama 3.2 Vision 11B en parametros, contexto, rendimiento o licencia mas alla de lo indicado en esta ficha (4,2B parametros, Apache 2.0, contexto no disponible).

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, cobertura idiomatica ni evaluaciones de alucinacion; deben asumirse los riesgos habituales de un modelo de 4B en tareas de percepcion visual y control de UI.
- La ejecucion con llama.cpp u Ollama opera en modo compatible de un solo turno y no disperso, no en el modo full-duplex nativo con atencion 3D M-RoPE dispersa 1x4, que requiere `skyduplex serve` en GPU.
- Es imprescindible habilitar `--special` en `llama-server` para preservar los tokens de protocolo; sin ellos el agente GUI no funciona correctamente.
- El modelo esta orientado a macOS/Apple Silicon; el soporte en otras plataformas no esta documentado.
- El control real de raton y teclado solo se activa con `--execute`; por defecto el cliente funciona en modo dry-run, y la parada de emergencia es Esc+Esc.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento no se detallan, por lo que conviene revisar la ficha del modelo base antes de un despliegue en produccion.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un proyecto muy reciente y sin validacion comunitaria extensa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Traly/SkyDuplex-Qwen3.5-4B-GGUF
- Modelo base (BF16 safetensors): https://huggingface.co/Traly/SkyDuplex-Qwen3.5-4B
- Espejo oficial con pesos identicos: https://huggingface.co/Traly/OpenSkydive-Qwen3.5-4B-GGUF
- Repositorio GitHub del cliente, SDK y servidor full-duplex: https://github.com/lose4578/skyduplex
