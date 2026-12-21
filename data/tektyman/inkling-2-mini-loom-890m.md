# tektyman/Inkling-2-Mini-Loom-890M

## Resumen

Inkling-2-Mini-Loom-890M es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `Inkling-2-Mini-UD-Q4_K_XL.gguf` de `unsloth/Inkling-2-Mini-GGUF`, generado por el usuario tektyman sobre una AMD Radeon 890M (gfx1150, Strix Point) mediante el flujo de trabajo loom-skills. No es un modelo nuevo: es un empaquetado optimizado del modelo base con cuantización UD-Q4_K_XL, pensado para servirse con `loom-serve` en hardware AMD con memoria unificada (GTT de 48 GB).

El modelo base es un transformer de arquitectura Mixture-of-Experts (MoE) con capacidades de visión (pipeline `image-text-to-text`, proyector `mmproj-F16.gguf`), contexto nativo de 1.048.576 tokens y decodificación especulativa DFlash con profundidad 7. La relevancia de este paquete es que ofrece una alternativa de inferencia de alto rendimiento a llama.cpp ROCm en GPUs integradas AMD, con mejoras medidas de entre +43 % y +687 % según la métrica.

La ficha se centra en las características declaradas por el autor en la model card y en los datos de rendimiento medidos el 2026-12-20 en un AMD Ryzen AI 9 HX 370 con Radeon 890M bajo CachyOS Linux. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con proyector multimodal de visión |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativa; 262.144 tokens por petición en Radeon 890M con `--memory_bytes=45000000000` |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); drafter Q8_0 (`dspark-Inkling-2-Mini-Q8_0.gguf`); proyector `mmproj-F16.gguf` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado en formato Loom (`.loom` + `model.json`) |
| Modelo base | `unsloth/Inkling-2-Mini-GGUF` |
| Pipeline | `image-text-to-text` |
| Concurrencia | 4 peticiones concurrentes |
| Decodificacion especulativa | DFlash, profundidad 7, activada por defecto |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con capacidad multimodal de entrada de imagen, servido a través del proyector `mmproj-F16.gguf`. La model card no detalla el número de parámetros totales ni activos, ni la composición del dataset de entrenamiento, ni si hubo fases de RLHF o DPO. Tampoco se especifica el número de tokens de entrenamiento.

La innovación técnica destacable de este paquete es la integración de decodificación especulativa DFlash con profundidad 7 activada por defecto, usando como drafter el mismo repositorio `unsloth/Inkling-2-Mini-GGUF` (variante Q8_0). El paquete se sirve con `loom-serve` de `hrx-loom` 0.3.0, que expone una API compatible con OpenAI (`/v1/chat/completions`) y permite controlar el presupuesto de memoria (`--memory_bytes`), el tamaño de slab de estado (`--state_slab_bytes`) y de pesos (`--weight_slab_bytes`), así como la espera activa de finalizaciones GPU (`completion_spin_ns=4294967295`).

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto y desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Control de esfuerzo de razonamiento mediante `reasoning_effort` con niveles `none`, `minimal`, `low`, `medium`, `high` (por defecto), `xhigh` y `max`.
- Tool calling y function calling en estilo OpenAI (`tools` y `tool_calls`).
- Entrada de imagen en estilo OpenAI (`image_url`) mediante el proyector `mmproj-F16.gguf`.
- Decodificación especulativa DFlash con profundidad 7 activada por defecto.
- Contexto de hasta 262.144 tokens por petición en Radeon 890M (1.048.576 nativo).
- Concurrencia de 4 peticiones simultáneas.
- Muestreo configurable: `temperature`, `top_p`, `top_k`, `seed`.
- API compatible con OpenAI en `/v1/chat/completions`.
- Audio: no aplicable según la model card.
- Idiomas soportados: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 262.144 tokens por petición en Radeon 890M) y tool calling para consultar sistemas internos, con modo thinking desactivable para reducir latencia en respuestas simples.
- Generación y revisión de código en pipelines de CI/CD: el soporte de `tools` y `tool_calls` en estilo OpenAI permite integrarlo como agente que invoca linters, ejecutores de tests o APIs de repositorio, con `reasoning_effort` ajustable según la complejidad de la tarea.
- Procesamiento de documentos largos con prefill rápido: los 936–1003 tok/s de prefill en documentos de 2k–8k tokens (frente a llama.cpp ROCm, +301 % a +352 %) lo hacen adecuado para resumir o extraer información de documentos extensos en hardware AMD integrado.
- Asistente multimodal local: la entrada de imagen vía `image_url` permite describir capturas, extraer texto de imágenes o responder preguntas sobre diagramas en un portátil con Ryzen AI 9 HX 370, sin depender de la nube.
- Servicio de inferencia en GPU integrada AMD con presupuesto de memoria acotado: `--memory_bytes=45000000000` permite fijar el pool de memoria en 48 GB de GTT, útil para entornos donde la VRAM dedicada es limitada y se comparte memoria del sistema.
- Agentes multi-paso con razonamiento controlado: los niveles `reasoning_effort` de `none` a `max` permiten escalar el coste de cómputo según la tarea, desde clasificación rápida hasta planificación compleja con thinking activado.
- Evaluación comparativa de motores de inferencia: el paquete incluye métricas frente a llama.cpp ROCm `llamacpp-rocm/b1406` en la misma máquina y sesión, útil como referencia para decidir entre `loom-serve` y llama.cpp en hardware gfx1150.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI 9 HX 370 con Radeon 890M (gfx1150), CachyOS Linux, hrx-loom 0.3.0, el 2026-12-20, frente a llama.cpp ROCm `llamacpp-rocm/b1406` con el mismo GGUF y las mismas prompts:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 32,6 | +131 % | 79 % |
| Decode tok/s, contexto 2k | 26,6 | +43 % | 67 % |
| Decode tok/s, contexto 32k | 24,6 | +78 % | 75 % |
| Prefill tok/s, documento 1k | 839,9 | +276 % | 16 % |
| Prefill tok/s, documento 2k | 936,4 | +301 % | 19 % |
| Prefill tok/s, documento 8k | 1003,0 | +352 % | 21 % |
| Prefill tok/s, documento 16k | 973,5 | +441 % | 21 % |
| Prefill tok/s, documento 32k | 882,6 | +687 % | 20 % |
| 4 streams, decode agregado tok/s | 48,2 | — | 30 % |
| Decodificación especulativa, tokens aceptados | — | n/a | n/a |

Notas de metodología relevantes: Loom se sirvió con espera activa (`completion_spin_ns=4294967295`); llama.cpp con `-ngl 99 -cram 0 --spec-type draft-dspark --spec-draft-model dspark-Inkling-2-Mini-Q8_0.gguf --spec-draft-n-max 3 -c 65536 -np 1`; los valores son medianas de 1–2 sesiones (4 streams: mediana de 1); el margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; el roofline corresponde a 96 GB/s y 24 TFLOP/s en Radeon 890M. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el paquete está pensado para GPU integrada AMD Radeon 890M con 48 GB de GTT; `--memory_bytes=45000000000` fija el presupuesto de servicio en 45 GB. No se indica el tamaño exacto del GGUF Q4_K_XL.
- GPU recomendadas: AMD Radeon 890M (gfx1150, Strix Point) es el objetivo declarado; el autor indica que los ficheros del paquete son los mismos en cualquier GPU.
- GPU de consumo: sí, cabe en una GPU integrada AMD Radeon 890M de un Ryzen AI 9 HX 370; no se proporcionan datos para GPUs dedicadas NVIDIA o AMD.
- Opciones de despliegue: `hrx-loom` 0.3.0 (instalable con `pipx install "hrx-loom[hf]==0.3.0"`), flujo `loom-fetch` + `loom-serve`; como alternativa, el GGUF subyacente puede servirse con llama.cpp ROCm.
- Latencia y throughput: decode de 24,6–32,6 tok/s en un stream según longitud de contexto; prefill de 839,9–1003,0 tok/s según tamaño de documento; 48,2 tok/s agregados con 4 streams sin drafting.
- Slabs de memoria: `--state_slab_bytes=8mib` y `--weight_slab_bytes=64mib` en el ejemplo de arranque del autor.

## Comparativa con modelos similares

No se dispone de datos de parámetros totales/activos del modelo base ni de benchmarks académicos, por lo que la comparativa se limita al eje de motor de inferencia y al modelo base empaquetado:

| Aspecto | Inkling-2-Mini-Loom-890M (Loom) | Inkling-2-Mini con llama.cpp ROCm | Inkling-2-Mini GGUF (unsloth) |
|---|---|---|---|
| Formato | Paquete Loom (`.loom` + `model.json`) | GGUF servido con llama.cpp | GGUF crudo |
| Contexto por petición en 890M | 262.144 tokens | 65.536 tokens (`-c 65536`) | Depende del motor |
| Decode tok/s (prompt corto) | 32,6 | Base de comparación (margen +131 % para Loom) | no disponible |
| Prefill tok/s (32k) | 882,6 | Base de comparación (margen +687 % para Loom) | no disponible |
| Decodificación especulativa | DFlash, profundidad 7, por defecto | draft-dspark, n-max 3 | no disponible |
| Licencia | MIT | MIT (hereda del base) | MIT |
| Disponibilidad | Repositorio tektyman (0 descargas) | `llamacpp-rocm/b1406` | unsloth/Inkling-2-Mini-GGUF |

No se identifican en la información proporcionada modelos comparables de la misma categoría (MoE multimodal de contexto millón) con datos de parámetros o benchmarks.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-20; no hay evidencia de uso en producción ni de validación comunitaria.
- No se especifican parámetros totales ni activos, idiomas soportados, composición del dataset ni proceso de entrenamiento (RLHF/DPO) del modelo base.
- El contexto efectivo en Radeon 890M se limita a 262.144 tokens por petición por el presupuesto de memoria de 45 GB, frente a los 1.048.576 nativos; en otras GPUs el límite dependerá del `--memory_bytes` configurado.
- El rendimiento reportado se midió en una única máquina (Ryzen AI 9 HX 370, Radeon 890M, CachyOS) con medianas de 1–2 sesiones y sin barrido de tuning en ninguno de los dos motores; la comparativa con llama.cpp usa configuraciones de drafting distintas (DFlash depth 7 frente a draft-dspark n-max 3), por lo que no es una comparación equivalente.
- La métrica "tokens aceptados en decodificación especulativa" no se midió (—) y el roofline de 4 streams asume que los cuatro streams enrutan a los mismos expertos.
- El paquete depende de `hrx-loom` 0.3.0 y de un commit de `hrx-system` no especificado, lo que introduce riesgo de reproducibilidad.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base `unsloth/Inkling-2-Mini-GGUF`.
- El modo thinking está activado por defecto, lo que incrementa el consumo de tokens; debe desactivarse explícitamente con `chat_template_kwargs: {"enable_thinking": false}` cuando no se necesite.
- No hay soporte de audio (marcado como "not applicable").

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tektyman/Inkling-2-Mini-Loom-890M
- Modelo base GGUF: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
