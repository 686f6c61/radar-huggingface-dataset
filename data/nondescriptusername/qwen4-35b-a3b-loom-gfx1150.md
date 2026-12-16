# nondescriptusername/Qwen4-35B-A3B-Loom-gfx1150

## Resumen

Qwen4-35B-A3B-Loom-gfx1150 es un paquete de despliegue para el runtime Loom (`.loom` y `model.json`) que empaqueta el checkpoint GGUF `Qwen4-35B-A3B-Q4_K_M.gguf`, publicado por el usuario `nondescriptusername` y derivado del repositorio `loom-fun/Qwen4-35B-A3B-GGUF`. No es un modelo entrenado desde cero: es una adaptación de inferencia optimizada para la GPU integrada AMD Radeon 890M (gfx1150) mediante el flujo de trabajo `loom-skills`.

El modelo subyacente, Qwen4-35B-A3B, es un transformer de tipo Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que permite servir una ventana nativa de 1.048.576 tokens en hardware de consumo con memoria compartida. El paquete añade decodificación especulativa con Multi-Token Prediction (MTP, profundidad 3) y gestión de memoria por streaming para encajar el GGUF de 33,5 GiB en un GTT de 27 GiB.

Su relevancia radica en que demuestra inferencia de un MoE de 35B en una APU de 32 GB de RAM LPDDR5X con 28 tokens/s en decodificación de contexto corto, un escenario que llama.cpp ROCm no puede cubrir porque exige mantener todo el checkpoint residente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), inferido del sufijo A3B; detalles internos no disponibles |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 1.048.576 tokens nativos; 32.768 tokens por peticion en Radeon 890M con `--pool_backing=elastic` |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M), empaquetado como programa `.loom` + `model.json` para Loom |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base ni su proceso de entrenamiento: no se especifican numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Por la nomenclatura (Qwen4-35B-A3B) se trata de un transformer con mezcla de expertos de 35B totales y 3B activos, pero no hay confirmacion documental en la informacion proporcionada.

La innovacion tecnica destacable de este paquete no esta en el modelo sino en el runtime: Loom aplica decodificacion especulativa con Multi-Token Prediction de profundidad 3 (tasa de aceptacion medida del 33 % en contexto corto y 36 % en contexto de 2k), streaming de la tabla n-gram de 26,8 GiB desde el checkpoint y un pool de memoria elastico que crece dentro del presupuesto `--memory_bytes=28500000000`. El paquete tambien expone un modo de pensamiento opcional controlado mediante `chat_template_kwargs` con `enable_thinking`.

## Capacidades

- Generacion de texto en conversaciones multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional (thinking) activable o desactivable por peticion.
- Ventana de contexto nativa de 1.048.576 tokens, con 32.768 tokens por peticion en la configuracion medida en Radeon 890M.
- Decodificacion especulativa con MTP que acelera la generacion en un solo flujo.
- Servicio concurrente: la tabla de rendimiento reporta 4 flujos en paralelo con 56,6 tokens/s agregados.
- Capacidades de codigo, matematicas o tool calling: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos largos en local: con 32.768 tokens por peticion y prefill de 660-714 tokens/s para documentos de 1k a 16k tokens, el paquete permite resumir o extraer informacion de contratos, informes o articulos extensos en un portatil con APU AMD sin GPU dedicada.
- Asistente conversacional privado en portatil: el modelo se sirve via API local en `127.0.0.1:8080` con 28 tokens/s de decodificacion, suficiente para chat interactivo con datos que no salen del equipo.
- Evaluacion de modelos Qwen4 sin infraestructura de datacenter: investigadores con hardware AMD integrado pueden probar el comportamiento del MoE 35B-A3B antes de desplegarlo en GPUs mayores, usando el mismo GGUF.
- Servicio multi-usuario ligero: los 4 flujos concurrentes a 56,6 tokens/s agregados permiten atender a un pequeno equipo (2-4 personas) con un unico portatil como backend.
- Desarrollo de agentes con contexto largo: la ventana nativa de 1M tokens (limitada a 32k por peticion en esta GPU) admite mantener historiales extensos de herramientas y resultados intermedios, aunque la informacion no confirma soporte explicito de function calling.
- Banco de pruebas de decodificacion especulativa: el paquete incluye metricas de aceptacion de tokens redactados (33 % y 36 %) y una puerta de drafting configurable, util para estudiar el impacto de MTP en distintas cargas.
- Inferencia en entornos con restricciones de memoria: el streaming de la tabla n-gram permite cargar un GGUF de 33,5 GiB en un GTT de 27 GiB, escenario imposible con llama.cpp ROCm segun la comparativa del autor.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI 9 HX 375 con Radeon 890M (gfx1150), 32 GB LPDDR5X-7500, Ubuntu 26.04.1, hrx-loom 0.3.0, frente a llama.cpp ROCm `llamacpp-rocm/b1397`:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 28,0 | — | 67 % |
| Decode tok/s, contexto 2k | 26,4 | — | 61 % |
| Decode tok/s, contexto 32k | n/a | n/a | n/a |
| Prefill tok/s, documento 1k | 655,0 | — | 16 % |
| Prefill tok/s, documento 2k | 714,6 | — | 17 % |
| Prefill tok/s, documento 8k | 709,3 | — | 18 % |
| Prefill tok/s, documento 16k | 660,3 | — | 17 % |
| Prefill tok/s, documento 32k | n/a | n/a | n/a |
| 4 flujos, decode agregado tok/s | 56,6 | — | 48 % |
| Decodificacion especulativa, tokens aceptados | — | n/a | n/a |

Notas metodologicas relevantes: llama.cpp ROCm no pudo medirse porque su comprobacion de memoria rechaza el modelo (33,5 GiB residentes frente a 27 GiB de GTT), por lo que las columnas de margen aparecen vacias. Loom uso MTP profundidad 3 en las filas de un flujo y llama.cpp sin drafting, de modo que la comparacion no es equivalente. Tasa de aceptacion del drafter: 33 % en decode corto y 36 % en decode a 2k. Roofline calculado para 96 GB/s y 24 TFLOP/s. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el GGUF Q4_K_M ocupa 33,5 GiB, pero Loom lo sirve con un presupuesto de 28.500.000.000 bytes (26,8 GiB de tabla n-gram en streaming). Se necesita un GTT de al menos 27 GiB, lo que en la practica exige una maquina de 32 GB de RAM con `sudo amd-ttm --set 27` (paquete `amd-debug-tools`) y reinicio.
- GPU objetivo: AMD Radeon 890M (gfx1150) en Ryzen AI 9 HX 375; el paquete apunta especificamente a esta arquitectura.
- Cabe en hardware de consumo: si, en APUs AMD con 32 GB de memoria unificada; no se documenta compatibilidad con GPUs dedicadas NVIDIA ni con otras gfx.
- Despliegue: `hrx-loom[hf]==0.3.0` (instalable con pipx), `loom-fetch` para descargar el paquete y `loom-serve` para servirlo; expone API compatible con OpenAI en el puerto 8080. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: 28,0 tokens/s en decode corto, 26,4 tokens/s a 2k de contexto, 655-714 tokens/s de prefill en documentos de 1k-16k y 56,6 tokens/s agregados con 4 flujos. El ajuste `completion_spin_ns=4294967295` activa espera activa en CPU y es el usado en las mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Loom-gfx1150 | 35B totales / 3B activos | 1.048.576 nativos; 32.768 por peticion en 890M | MIT | Paquete `.loom` en Hugging Face | Optimizado para gfx1150 con MTP y streaming |
| Qwen4-35B-A3B-GGUF (modelo base) | 35B totales / 3B activos | no disponible | MIT (heredada) | GGUF en Hugging Face | Checkpoint sin empaquetar; requiere un runtime compatible |
| llama.cpp ROCm b1397 sobre el mismo GGUF | 35B totales / 3B activos | no disponible | MIT | Runtime generico | No cabe en 27 GiB de GTT segun el autor; sin medicion |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se proporcionan otros modelos comparables en la informacion |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado; no hay benchmarks de calidad ni notas del autor al respecto.
- Limitacion de contexto en esta GPU: aunque el modelo soporta 1.048.576 tokens nativos, en Radeon 890M solo se sirven 32.768 tokens por peticion; las filas de 32k en la tabla de rendimiento aparecen como no medidas.
- Restricciones de licencia: MIT, permisiva para uso comercial; el paquete hereda la licencia del checkpoint base.
- Dependencia de hardware: el paquete esta generado para gfx1150 y requiere una APU AMD con GTT de 27 GiB configurado manualmente; no hay evidencia de funcionamiento en otras GPUs.
- Comparativa no equivalente: las cifras frente a llama.cpp usan drafting en Loom y no en llama.cpp, y llama.cpp no pudo ejecutarse por falta de memoria, por lo que el margen real no esta medido.
- Madurez del proyecto: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el runtime hrx-loom 0.3.0 es una version temprana; no hay evidencia de uso en produccion.
- Idiomas soportados sin documentar: no se puede garantizar cobertura multilingue sin datos del modelo base.
- El paquete no documenta soporte de tool calling ni function calling, lo que limita su uso en pipelines de agentes que dependan de esas capacidades.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/nondescriptusername/Qwen4-35B-A3B-Loom-gfx1150
- Checkpoint base: https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
