# Slowtownstory/ZERA-5.3-Nano-GGUF

## Resumen

ZERA 5.3 Nano es una cuantización GGUF en un único fichero de 5,3 GiB (`Q4_K_M`) publicada por Slowtownstory (CONNECT AI LAB) sobre el modelo base Qwen/Qwen3.5-9B, orientada a ejecución local de agentes de navegador y de teléfono en equipos de 8-16 GB de RAM (Mac con Apple Silicon y PC con Windows/Linux). El modelo suma 8.953.803.264 parámetros de pesos según los metadatos del Hub y se distribuye con la librería `gguf`, pensada para `llama.cpp` y `llama-server`.

Su propuesta diferencial no es un salto de capacidades generales, sino un ajuste específico para tareas agénticas deterministas: identidad propia sin prompt (ZERA identity), control de navegador (ELDO Browser Gate A), control de teléfono (ELDO Phone Gate D) y ejecución atómica de pasos en una app de calculadora sobre un Galaxy SM-A175N real. El autor reporta 24/34 en su suite interna de 34 tareas deterministas y una tasa de fluidez en coreano de 1/50 en su métrica CJK, con soporte declarado de coreano e inglés.

Es relevante ahora porque demuestra un patrón habitual en 2026: destilaciones y ajustes LoRA sobre modelos abiertos de 9B cuantizados a 4 bits que caben en portátiles consumer y ejecutan flujos de agente multi-paso con llamadas a herramientas, sin depender de la nube. Conviene tratarlo, no obstante, como un artefacto de nicho con benchmarks autoinformados y licencia restrictiva, no como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 (metadatos del Hub) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de arranque usa `-c 8192` |
| Tipos de cuantizacion | `Q4_K_M` incluido en el repo (5,3 GiB); otras cuantizaciones no disponibles |
| Idiomas soportados | Coreano (`ko`), inglés (`en`) |
| Licencia | `zera-sf-1.1` (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (fichero único) |

## Arquitectura y entrenamiento

El modelo es un ajuste sobre Qwen/Qwen3.5-9B (Apache-2.0 como backbone, según el aviso de atribución del propio repositorio) y se publica ya cuantizado en GGUF con cuantización `Q4_K_M`, lo que explica que el repositorio ocupe 5,7 GB frente a los casi 9.000 millones de parámetros nominales del backbone. La model card no detalla la arquitectura interna (número de capas, cabezas, atención lineal o híbrida, uso de decodificación especulativa), por lo que esos datos deben considerarse no disponibles.

El entrenamiento descrito en el material del autor se centra en supervisión de herramientas con "step-unrolled tool supervision", instantáneas semánticas compactas del estado de la interfaz y paridad entre runtimes (navegador y teléfono). El paper asociado (Working Paper v4.0, ZERA 5.3 Edition) menciona además técnicas de presupuesto de razonamiento: el arranque recomendado pasa `--reasoning-budget 0`, lo que sugiere que el modelo puede emitir etiquetas think y que el autor recomienda desactivarlas para tareas de agente. No se especifican volúmenes de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y coreano, con especial énfasis declarado en fluidez coreana (métrica propia CJK de 1/50).
- Ejecución de agentes locales de navegador (ELDO Browser) con flujos de varios pasos: el autor reporta 12/15 en su Gate A.
- Control de teléfono (ELDO Phone) con 7/10 en su Gate D y ejecución atómica de un lote de 12 pasos en la calculadora de Samsung sobre un Galaxy SM-A175N real (resultado reportado: 2027 × 5 = 10,135).
- Identidad de modelo sin prompt: 6/10 en la prueba de identidad "zero-prompt" del autor, con 2/2 en la variante directa.
- Soporte de tool calling y de razonamiento multi-paso orientado a agente, según los tags `local-agent`, `android-agent`, `android-agent` y la configuración `--jinja` recomendada.
- Compatible con endpoints tipo OpenAI mediante `llama-server` (tag `endpoints_compatible`).
- Capacidades de visión, audio, matemáticas avanzadas o generación de código general: no disponibles o no documentadas.

## Casos de uso

- Automatización de tareas repetitivas en el navegador: el modelo puede recibir instantáneas semánticas compactas de la página y emitir acciones sobre formularios o listados; su ajuste específico en Gate A (12/15) lo hace adecuado para flujos de relleno y navegación guiada en escritorio.
- Agente de escritorio con privacidad total en un Mac de 8-16 GB: el fichero único de 5,3 GiB en `Q4_K_M` permite ejecutar `llama-server` en local sin salida a la nube, con `-c 8192` como ventana práctica de trabajo.
- Automatización de teléfono Android en pruebas de QA: el autor demuestra ejecución de lotes atómicos sobre la app de calculadora de un Galaxy SM-A175N, útil para validar secuencias de pulsaciones deterministas en dispositivos reales.
- Asistente conversacional bilingüe coreano-inglés: con soporte declarado de `ko` y `en`, encaja en atención al cliente o asistentes internos para mercados coreanos donde la calidad en coreano es el criterio principal (1/50 CJK según el autor).
- Orquestación de herramientas en pipelines de agente: gracias al soporte de tool calling y a la compatibilidad con `--jinja`, puede integrarse como planificador de pasos intermedios que decide qué herramienta invocar a partir de un estado estructurado.
- Prototipado rápido de agentes en portátil: al ser un GGUF cuantizado y autocontenido, sirve para iterar prompts, gramáticas y esquemas de herramientas sin coste de GPU ni infraestructura de servidor.
- Evaluación de despliegues en Windows/Linux sin GPU dedicada: el autor lo posiciona explícitamente para PC de 8-16 GB, permitiendo pruebas de carga en entornos de escritorio corporativo.

## Benchmarks y rendimiento

Los únicos datos disponibles son la suite interna del autor (34 tareas deterministas más una prueba física en Galaxy SM-A175N). No hay resultados publicados de MMLU, HumanEval, GSM8K ni de benchmarks estándar de terceros.

| Modelo | RAM objetivo | VRAM (GiB) | Velocidad (tok/s) | Gate A (/15) | Gate B (/6) | Gate C (/3) | Gate D (/10) | Identidad zero-prompt (directa) | Total (/34) | Galaxy SM-A175N |
|---|---|---:|---:|:---:|:---:|:---:|:---:|:---:|:---:|---|
| ZERA 5.3 Omni | 32 GB+ | 16 | 14-21 | 15/15 | 6/6 | 3/3 (0/50 CJK) | 10/10 | 8/10 (2/2) | 34/34 (100 %) | 5/5 (100 %) |
| ZERA 5.3 Pro | 48-64 GB | 33 | 87-112 | 14/15 | 6/6 | 2/3 (5/50) | 10/10 | 5/10 (2/2) | 32/34 (94,1 %) | v5.2 2/2 PASS |
| ZERA 5.3 Air-12 | 24 GB | 12+PLE | 83-114 | 15/15 | 6/6 | 2/3 (2/50) | 9/10 | 3/10 (2/2) | 32/34 (94,1 %) | 3/5 (4/5 func) |
| ZERA 5.3 Air-15 | 24-32 GB | 15+PLE | 79-102 | 14/15 | 6/6 | 2/3 (1/50) | 9/10 | 4/10 (2/2) | 31/34 (91,2 %) | 5/5 func (1,95 s) |
| ZERA 5.3 Lite | 16 GB Mac | 10+PLE | 70-92 | 14/15 | 6/6 | 1/3 (9/50) | 7/10 | 2/10 (2/2) | 28/34 (82,4 %) | 5/5 func |
| **ZERA 5.3 Nano (este)** | 8-16 GB | **5,3** | 47-71 | 12/15 | 4/6 | 1/3 (1/50) | 7/10 | **6/10 (2/2)** | 24/34 (70,6 %) | 3/5 (Calc 10,135) |
| ZERA 5.3 Pico | 8 GB Mac | 2,6 | 79-115 | 12/15 | 3/6 | 2/3 (0/50 CJK) | 9/10 | 5/10 (2/2) | 26/34 (76,5 %) | 3/5 |

Conviene leer esta tabla como comparativa interna de la familia ZERA, no como evaluación frente a modelos de referencia del mercado. Obsérvese que Pico, con 2,6 GiB, reporta más puntuación total (26/34) que Nano pese a ocupar la mitad de memoria.

## Requisitos de hardware

- Inferencia en `Q4_K_M` de 5,3 GiB: se necesitan en torno a 6-7 GB de VRAM o memoria unificada en condiciones normales, y el autor apunta a equipos de 8-16 GB.
- GPU recomendadas: no hay lista oficial en la información disponible. Por tamaño, encaja en GPU consumer de 8 GB o más (RTX 3060/4060 Ti, RTX 4070, RTX 4090 con margen amplio) y en placas de datacenter (A100, H100) con un uso de VRAM mínimo.
- Apple Silicon: es uno de los objetivos declarados del autor (tags `apple-silicon`), con soporte nativo vía `llama.cpp`; no se publican cifras específicas de tok/s para Nano, aunque la tabla de la familia indica 47-71 tok/s en el tier de 5,3 GiB.
- Despliegue: `llama.cpp` y `llama-server` son la vía oficial descrita, con el arranque `-m ZERA-5.3-Nano-9B-Q4_K_M.gguf --host 127.0.0.1 --port 8799 -c 8192 -ngl 99 --jinja --reasoning-budget 0`. Ollama, vLLM o TGI no están documentados en la información disponible, aunque el formato GGUF es compatible con los runners que lo soportan.
- Latencia y throughput: 47-71 tok/s reportados por el autor para este tier; ningún dato medido de latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZERA 5.3 Nano (este) | 8,95 B (5,3 GiB en Q4_K_M) | No disponible (ejemplo con 8192) | 24/34 en suite interna del autor | `zera-sf-1.1` | Hugging Face, GGUF único |
| ZERA 5.3 Pico | No disponible (2,6 GiB) | No disponible | 26/34 en la misma suite | `zera-sf-1.1` | Hugging Face |
| ZERA 5.3 Lite | No disponible (10 GiB + PLE) | No disponible | 28/34 en la misma suite | `zera-sf-1.1` | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9 B | No disponible en esta ficha | Modelo de referencia; sin datos en la información disponible | Apache-2.0 | Hugging Face |

La comparación con modelos similares de terceros (Qwen3.5-9B sin ajuste, Llama 3.x de 8B, Gemma 3 de 9B) no está respaldada por datos en la información proporcionada; los propios resultados de Nano son autoinformados y solo comparables dentro de la familia ZERA.

## Limitaciones y advertencias

- Benchmarks autoinformados con metodología propia (34 tareas deterministas, gates A-D y métrica CJK) y sin evaluación independiente ni resultados en benchmarks estándar.
- Idiomas declarados únicamente coreano e inglés; el comportamiento en castellano u otros idiomas no está verificado.
- Ventana de contexto no especificada; el ejemplo de uso recomienda `-c 8192`, lo que limita tareas que requieran contexto largo.
- Licencia `zera-sf-1.1` calificada como `other`: el texto indica permiso para uso personal, investigación y negocio unipersonal, pero no consta autorización general para uso comercial en empresa. Revisar el fichero `LICENSE` antes de integrarlo en producto.
- Riesgo de alucinación en tareas agénticas: el propio autor recomienda `--reasoning-budget 0`, y el rendimiento en Gate B (4/6) y Gate D (7/10) muestra ejecución incompleta en varios flujos.
- Requiere `--jinja` para el chat template; omitir esta opción puede degradar las llamadas a herramientas.
- Modelo con muy poca validación de la comunidad (0 descargas y 0 likes en el momento de la ficha, creado y actualizado el 2026-12-30), lo que reduce la confianza en la reproducibilidad de los resultados reportados.
- Dependencia de la cadena de herramientas propietaria del autor (ELDO Browser, ELDO Phone, OPCT OS, AKAR): los buenos resultados de los gates pueden no trasladarse a otros entornos de agente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Slowtownstory/ZERA-5.3-Nano-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Working Paper v4.0 (ZERA 5.3 Edition): https://doi.org/10.5281/zenodo.25519550
- Concept DOI: https://doi.org/10.5281/zenodo.25285054
- Ecosistema oficial (EZER AI / CONNECT AI LAB): https://www.ezerai.xyz
- ZERA 5.3 Omni LoRA: https://huggingface.co/WonseokJayJung/ZERA-5.3-Omni-LoRA
- ZERA 5.3 ELDO LoRA (Pro, Air-12, Air-15, Lite): https://huggingface.co/WonseokJayJung/ZERA-5.3-ELDO-LoRA
- ZERA 5.3 Pico GGUF: https://huggingface.co/WonseokJayJung/ZERA-5.3-Pico-GGUF
