# Wan0play/Helix-Chimera-32B-A3B

## Resumen
Helix-Chimera-32B-A3B es un modelo de lenguaje generativo de tipo mixture-of-experts (MoE) desarrollado por Wan0play, diseñado para ejecución local en workstations con GPU Intel Arc Pro B60 de 24 GiB. El modelo se presenta como una evolución de Helix-Chimera-29B-A3B y combina un núcleo de 32,42 mil millones de parámetros con aproximadamente 3 mil millones de parámetros activos por token, junto con una tabla de memoria externa en NVMe de 20,48B en cuantización Q8_0 que eleva el total a 52,90B de parámetros efectivos.

El modelo está orientado a tres áreas principales: razonamiento, generación de código y control de escritorio mediante agentes (computer use). La model card reporta una velocidad de decodificación de 105-118 tok/s en código y 67-70 tok/s en prosa sobre una Intel Arc Pro B60, con una ventana de contexto elástica de hasta 2.000.000 tokens gestionada en tres niveles (VRAM, DDR4 fijada y almacén NVMe). Se distribuye bajo licencia Apache 2.0 y está etiquetado exclusivamente para inglés.

La relevancia actual del modelo radica en su enfoque de despliegue local-first: propone una estación de trabajo completa (motor de inferencia `helix-engine.exe` más entorno de escritorio nativo en Rust llamado Argus) que incluye decodificación especulativa, control de pantalla completo en dos PC y edición de vídeo. El repositorio ocupa 96,4 GB y acumula 2.909 descargas en el Hub en apenas tres días tras su publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Qwen4, con núcleo de 32,42B y tabla de memoria externa en NVMe |
| Parametros totales | 20.989.018.112 en pesos del Hub; la model card declara 52,90B efectivos (32,42B núcleo + 20,48B tabla Q8_0) |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | 2.000.000 tokens elásticos (128K Tier-0 en VRAM, resto en DDR4 y NVMe) |
| Tipos de cuantizacion | Q8_0 (tabla de memoria externa), KV con máscara `k8v4 0x223` (8 bits en 4 capas); GGUF disponible en el repo |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura MoE derivada de Qwen4 con 256 expertos por capa en el núcleo original. Frente a la versión anterior de 29B-A3B (192 expertos uniformes), esta versión aplica una poda guiada por sensibilidad con un mapa de enrutamiento de 116.739 tokens: retiene 9.408 de los 10.240 expertos enrutados (99,84% del enrutamiento) y mantiene las 14 capas críticas identificadas por análisis Hessiano a densidad completa (256/256 expertos) en el formato `CSQ556`. El resto de expertos de capas menos sensibles se recorta.

La inferencia se optimiza específicamente para Intel Arc Pro B60 con kernels SYCL (Battlemage SLM LUT) y decodificación especulativa mediante `RadixArk DFlash2` con `MoE-Union 4/7/0.08`. Adicionalmente, la model card menciona una tabla de memoria por capas de 20,48B en cuantización Q8_0 almacenada en NVMe, que no ocupa VRAM y permite prefill de 1.612-1.647 tok/s con reutilización de caché KV del 97-99%. También se describe un mecanismo de dirección por vector de steering (`--steering-vec`) para modular la verbosidad sin ralentizar la decodificación.

No se publican en la información disponible detalles sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si se aplicaron etapas de RLHF o DPO. La model card indica que el modelo parte de una base Qwen4, pero no concluye el proceso de entrenamiento.

## Capacidades
- Generación de texto en inglés con modos de razonamiento y decodificación optimizada por perfil (código y prosa).
- Generación y edición de código con autoasistencia de programación integrada en el entorno Argus.
- Razonamiento en tareas de tipología Fluid-IQ, espacial (ARC Spatial) y matemáticas evaluadas en la suite interna de benchmarks.
- Agentes de escritorio y control de pantalla completo (computer use): funciones `screen_control`, `screen_action` y `screen_annotate` con HUD transparente no capturable y toma de control física en menos de 10 ms.
- Soporte de fundamentación visual en cascada (parches en caché, OCR local y modelos `GroundGUI-8B` / Qwen4-VL) para localización en interfaz gráfica.
- Multi-turno y concurrencia con `-np 4` (cuatro procesos paralelos de inferencia sobre 2M de contexto elástico).
- Decodificación especulativa y reutilización de caché KV para tool calling en pipelines interactivos.
- Rebobinado de estados de pensamiento con latencia declarada de 9,6 ms.
- No se reporta soporte de audio, ni multilingüismo fuera del inglés, ni etiquetas think explícitas en la documentación disponible.

## Casos de uso
- Automatización de escritorio en estaciones locales: el modelo controla ratón y teclado sobre aplicaciones no protegidas mediante `screen_control`, con confirmaciones en línea y bloqueo obligatorio de ventanas sensibles, lo que permite flujos agenticos sobre Windows sin enviar datos a la nube.
- Asistencia a programación en producción: el paquete incluye autoasistencia de código y decodificación especulativa con 105-118 tok/s en código, adecuado para bucles de refactorización locales y revisión de diffs antes de integrar en CI/CD.
- Edición de vídeo con pipeline local: Argus Cinema v2/v4 ofrece edición multipista, gradación en directo con 10 perfiles Log y exportación con ACES 2.0, medidor LUFS BS.1770 y fusión con audio streaming O(1), lo que convierte el modelo en backend de anotación y guion en un editor de vídeo integrado.
- Investigación sobre MoE de baja activación: el repositorio documenta la poda sensible a routing y el formato CSQ556, útil para estudiar enrutamiento y eficiencia de expertos en aplicaciones de contexto largo.
- Procesamiento de documentos extensos en local: con 2M de contexto elástico y KV reusado al 97-99%, el modelo puede analizar repositorios completos o corpus de documentación de varias decenas de miles de tokens sin salir del equipo.
- Razonamiento con verificación estructurada: la suite interna de 82 tareas (Fluid-IQ, Anti-Hallucination, Exact-Edit) sugiere uso en gates deterministas de evaluación y generación con verificadores exactos.
- Puesta en marcha de agentes multi-paso con presupuesto de renderizaciones: el rebobinado de pensamiento de 9,6 ms permite explorar ramas antes de comprometer un plan de acción en tareas de automatización.

## Benchmarks y rendimiento

| Benchmark | Helix-Chimera-32B-A3B | Helix-Chimera-29B-A3B (versión previa) |
|---|---|---|
| Hard Fluid-IQ (v3, 24 tareas) | 23/24 (95,83%) | 20/24 (83,33%) |
| ARC Spatial | 4/4 | no disponible |
| Hard Coding | 4/4 | no disponible |
| Unseen | 4/4 | no disponible |
| Math | 4/4 | no disponible |
| Interactive | 4/4 | no disponible |
| Deep Memory | 3/4 | no disponible |
| Workstation (v2, 44 tareas) | 41/44 (93,18%) | 43/44 (97,73%) |
| Anti-Hallucination & Exact-Edit (14 tareas) | 13/14 (92,9%) | no disponible |
| Decodificación en código | 105-118 tok/s | 126 tok/s |
| Decodificación en prosa | 67-70 tok/s | 63 tok/s |
| Decodificación en prosa a 28K | 77,6 tok/s | no disponible |
| Prefill | 1.612-1.647 tok/s | 348 tok/s |
| Reutilización de caché KV | 97-99% | no disponible |

Los benchmarks reportados son suites internas del proyecto (Fluid-IQ, Workstation, Anti-Hallucination), no referencias públicas como MMLU, HumanEval o GSM8K, que no aparecen en la información disponible. Las cifras de velocidad se midieron en una Intel Arc Pro B60 de 24 GiB con decodificación especulativa DFlash2 y configuración `MoE-Union 4/7/0.08`.

## Requisitos de hardware
- VRAM de inferencia: 22,12-22,58 GiB en total (incluyendo KV) según la model card, bajo un límite de 22,92 GiB en Intel Arc Pro B60 de 24 GiB, con Tier-0 de 128K en VRAM y sin spill a memoria del sistema. La tabla de memoria Q8_0 (20,78 GiB) reside en NVMe y no consume VRAM.
- GPU recomendadas: Intel Arc Pro B60 de 24 GiB (plataforma objetivo con kernels SYCL Battlemage). La documentación de Argus menciona además uso de una segunda GPU para protección de VRAM (8 GB) en el grounding visual, sin detallar modelo.
- GPU de consumo: no se documenta ejecución en RTX 4090 ni otras GPU de consumo; el formato GGUF del repositorio podría permitir otros backends, pero no hay cifras publicadas.
- Opciones de despliegue: `helix-engine.exe` (motor propio), entorno Argus.exe (Rust), soporte de endpoints compatibles y archivos GGUF para backends tipo llama.cpp/Ollama. No se describe soporte de vLLM ni TGI en la información disponible.
- Latencia y throughput: decodificación 105-118 tok/s en código, 67-70 tok/s en prosa, 77,6 tok/s en prosa a 28K; prefill 1.612-1.647 tok/s; arranque desde NVMe de 14-23 s; rebobinado de pensamiento de 9,6 ms.

## Comparativa con modelos similares
No se dispone de datos públicos de modelos comparables en la información proporcionada. La única referencia directa es la versión previa del propio proyecto, Helix-Chimera-29B-A3B (192 expertos uniformes), que sirve como línea base en la tabla de benchmarks anterior. Cualquier comparación con modelos MoE de tamaño equivalente (por ejemplo, mezclas de expertos de 30B con ~3B activos de otros autores) requeriría datos no incluidos en la información disponible.

## Limitaciones y advertencias
- El soporte idiomático se limita al inglés según la etiqueta de modelo; no se reporta calidad en castellano ni en otros idiomas.
- La base declarada es Qwen4, pero no se documentan datos de entrenamiento, alineación (RLHF/DPO) ni filtros de seguridad; el riesgo de alucinación debe evaluarse con verificadores externos, tal como sugiere la propia suite Anti-Hallucination del proyecto.
- Las métricas de rendimiento provienen de suites internas (Fluid-IQ, Workstation, Anti-Hallucination) definidas por el autor; no son directamente comparables con benchmarks académicos como MMLU, HumanEval o GSM8K, y no hay resultados publicados de esos benchmarks.
- La sección de novedades de la model card incluye avisos de corrección de errores críticos recientes (crashes de UI, problemas de seguridad con path traversal, SSRF y MCP, errores de codificación de color y de audio). Conviene fijar una versión concreta (Argus 0.7.0, Update 10) antes de evaluar en producción, y tratar las builds intermedias como inestables.
- Las funciones de control de escritorio (`screen_control`, `screen_action`) requieren mitigaciones de seguridad activas (Safety Switch, NOCA, bloqueo de ventanas protegidas); su uso sin supervisión ni confirmaciones en línea presenta riesgo de acciones no deseadas sobre el sistema.
- El contexto efectivo de 2M tokens depende de una arquitectura de tres niveles con DDR4 fijada y almacén NVMe `.hxv2`; la latencia puede degradarse por debajo del Tier-0 de 128K, y no se documenta una evaluación exhaustiva de calidad a contextos extremos.
- El consumo de disco es alto (repositorio de 96,4 GB; tabla NVMe de 20,8 GiB); es necesaria capacidad NVMe y una configuración de memoria del sistema suficiente, datos no cuantificados en la información disponible.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales declaradas, si bien los componentes propietarios del entorno (Argus, `helix-engine.exe`) pueden tener condiciones propias no especificadas en la model card.

## Enlaces
- Hugging Face: https://huggingface.co/Wan0play/Helix-Chimera-32B-A3B
- Release notes: ./RELEASE_NOTES.md
- Guía visual PDF: ./docs/Qwen_4_Helix_35B_Visual_Guide.pdf
- Referencia técnica de Argus: ./argus/ARGUS_TECHNICAL_REFERENCE.md
- Suite de benchmarks: ./benchmarks/Benchmarks.md
- YouTube (UnbiasedByDefault): https://www.youtube.com/@UnbiasedByDefault
