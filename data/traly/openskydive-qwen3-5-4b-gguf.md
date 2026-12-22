# Traly/OpenSkydive-Qwen3.5-4B-GGUF

## Resumen

OpenSkydive-Qwen3.5-4B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Traly/OpenSkydive-Qwen3.5-4B, un modelo de 4.205.751.296 parametros (~4,2 B) orientado a control de escritorio mediante agentes GUI y vision por computador. Lo desarrolla el usuario Traly y se publica bajo licencia Apache 2.0. Su proposito es servir de motor local para el protocolo SkyDuplex, un esquema de comunicacion full-duplex que permite al modelo alternar entre emision de texto (`<|say|>`), acciones sobre la interfaz (`<|act|>`), notas internas (`<note>`) y esperas (`<|wait|>`, `<|sleep|>`).

El modelo resuelve un problema concreto: ejecutar agentes de computer-use en hardware de consumo sin depender de APIs en la nube. Para ello se publica junto a un proyector de vision (`mmproj-F16.gguf`) y un `Modelfile` de Ollama, con cuantizaciones Q4_K_M (2,55 GiB) y Q8_0 (4,17 GiB) pensadas para Apple Silicon con memoria unificada de 8 a 16 GB o superior. La variante GGUF pierde la inferencia nativa con M-RoPE 3D disperso 1x4, que solo esta disponible en los pesos BF16 completos mediante el servidor `skyduplex serve`.

La relevancia actual radica en que combina tres piezas poco habituales en modelos de 4 B: entrada multimodal de imagen y texto, un protocolo de tokens especiales para control de escritorio y un ecosistema de cliente local sin PyTorch para macOS. El modelo base emplea la arquitectura y el formato de pensamiento de Qwen3.5, con etiquetas think gestionadas mediante `enable_thinking`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5) con proyector de vision; protocolo SkyDuplex full-duplex |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens en el ejemplo de despliegue con `llama-server --ctx-size 16384`; maximo nativo no disponible |
| Tipos de cuantizacion | Q4_K_M (2,55 GiB) y Q8_0 (4,17 GiB); proyector de vision en F16 (0,63 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama); pesos completos en BF16 safetensors en el repo base |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3.5 y se distribuye como un LM cuantizado en GGUF mas un proyector de vision separado (`mmproj-F16.gguf`), lo que permite alimentar tanto texto como capturas de pantalla. Sobre esa base se anaden ocho tokens especiales de protocolo SkyDuplex en los IDs `248077..248084`: `<|say|>`, `<|/say|>`, `<|act|>`, `<|/act|>`, `<note>`, `</note>`, `<|wait|>` y `<|sleep|>`. Estos tokens estructuran la salida del agente en emision de texto, acciones de interfaz, notas internas y pausas, habilitando un bucle de control full-duplex.

La inferencia nativa con M-RoPE 3D disperso 1x4 solo esta disponible en los pesos BF16 del repositorio base mediante `skyduplex serve` con backend WebSocket. En GGUF, llama.cpp y Ollama operan en modo compatible de streaming no disperso de un solo turno, con control de cambios por rejilla de pixeles, cache de prompt KV con `id_slot=0`, una guarda de fotograma fresco de +16,7 ms y compactacion proactiva en cinco secciones implementada por el cliente `skyduplex mac`. No se han publicado datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno con el formato nativo de Qwen3.5 (`enable_thinking`).
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`) mediante el proyector de vision F16.
- Control de escritorio y agentes GUI: emision de acciones estructuradas con `<|act|>` y `<|/act|>` para clics, tecleo y navegacion de interfaz.
- Protocolo full-duplex SkyDuplex con tokens de espera y suspension (`<|wait|>`, `<|sleep|>`) y notas internas (`<note>`).
- Flujo de agente con razonamiento multi-paso, compactacion proactiva de contexto y reutilizacion de cache KV.
- Compatibilidad con `llama-server` (Metal en Apple Silicon) y Ollama mediante `Modelfile` incluido.
- Capacidades multilingues: no disponible (el repositorio no declara idiomas).

## Casos de uso

- Automatizacion de escritorio en macOS: el cliente `skyduplex mac` envia capturas de pantalla al modelo, que decide acciones sobre la interfaz y las ejecuta en modo dry-run por defecto o con `--execute`; es adecuado porque el modelo esta entrenado para el protocolo de tokens SkyDuplex y el proyector de vision procesa la pantalla.
- Agentes GUI locales sin nube: con Q4_K_M (2,55 GiB) y 8-16 GB de memoria unificada, un Mac puede ejecutar tareas como abrir Ajustes del Sistema o una calculadora sin enviar datos a servicios externos.
- Asistencia en tareas administrativas de escritorio: el modelo puede leer formularios visibles en pantalla y rellenar campos mediante acciones `<|act|>`, con notas internas para mantener el plan de accion.
- Prototipado de investigacion en computer-use: el protocolo full-duplex con tokens de espera permite estudiar politicas de agente que alternan observacion y accion en tiempo real.
- Despliegue en pipelines de agentes con contexto largo: la cache KV con `id_slot=0` y la compactacion proactiva en cinco secciones permiten mantener sesiones de control de escritorio de varios pasos dentro de una ventana de 16.384 tokens.
- Integracion via Ollama: el `Modelfile` incluido permite crear el modelo con `ollama create` y consumirlo desde cualquier cliente compatible con la API de Ollama, util para entornos de desarrollo sin llama.cpp directo.
- Evaluacion comparativa de cuantizaciones: los archivos Q4_K_M y Q8_0 permiten medir la perdida de fidelidad del agente GUI segun la cuantizacion en un mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: Q4_K_M requiere 2,55 GiB para el LM mas 0,63 GiB del proyector de vision; Q8_0 requiere 4,17 GiB mas 0,63 GiB del proyector.
- GPU recomendadas: Apple Silicon con Metal (recomendado en el README, 8-16 GB o mas de memoria unificada). Para inferencia nativa con M-RoPE 3D disperso 1x4 se indica un servidor con GPU mediante `skyduplex serve`.
- Cabe en GPU de consumo: si, en Macs Apple Silicon de 8 GB o mas; no se indican requisitos para GPUs NVIDIA en la informacion disponible.
- Opciones de despliegue: `llama-server` de llama.cpp con `-ngl -1 --flash-attn on --special`, Ollama con `Modelfile`, y `skyduplex serve` con backend WebSocket para los pesos BF16.
- Latencia y throughput: no disponibles; el README menciona una guarda de fotograma fresco de +16,7 ms y cache de prompt KV, pero no cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSkydive-Qwen3.5-4B-GGUF | ~4,2 B | 16.384 en despliegue de ejemplo | Si (imagen + texto) | Apache 2.0 | GGUF en Hugging Face y Ollama |
| Qwen3.5-4B (base) | ~4 B | no disponible | no disponible | no disponible | no disponible |
| Otros agentes GUI cuantizados de ~4 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones verificadas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- La inferencia GGUF pierde el modo nativo full-duplex con M-RoPE 3D disperso 1x4; en llama.cpp y Ollama se ejecuta en modo compatible de un solo turno, lo que puede afectar a la latencia y a la calidad del control en tiempo real.
- Es obligatorio activar `--special` en `llama-server` para conservar los tokens de protocolo SkyDuplex; sin ello, las acciones `<|act|>` y las esperas se corrompen.
- El cliente ejecuta en modo dry-run por defecto; las acciones reales sobre el escritorio requieren `--execute` y disponen de parada de emergencia Esc+Esc, pero un agente GUI mal alineado puede provocar clics o tecleo no deseados.
- No se declaran idiomas soportados ni sesgos conocidos en la informacion disponible.
- No hay benchmarks publicados que permitan estimar la tasa de alucinacion o la fiabilidad en tareas de control de escritorio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el proyector de vision pueden arrastrar condiciones adicionales no detalladas en la informacion disponible.
- El repositorio se actualiza en `main` con etiquetas inmutables (actualmente `v0.1`); fijar una version concreta es recomendable en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Traly/OpenSkydive-Qwen3.5-4B-GGUF
- Pesos completos BF16: https://huggingface.co/Traly/OpenSkydive-Qwen3.5-4B
- Espejo oficial: https://huggingface.co/Traly/SkyDuplex-Qwen3.5-4B-GGUF
- Cliente, SDK y servidor SkyDuplex: https://github.com/lose4578/skyduplex
