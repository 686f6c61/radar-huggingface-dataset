# WonseokJayJung/ZERA-5.3-Pico-GGUF

## Resumen
ZERA 5.3 Pico es un modelo derivado de Qwen/Qwen3.5-4B, publicado por el autor WonseokJayJung (CONNECT AI LAB), pensado para desplegar agentes locales sobre navegador de escritorio y automatización física de telemetría Android (ELDO Browser, ELDO Phone, OPCT OS, AKAR). Se distribuye como un único archivo GGUF cuantizado en Q4_K_M de 2,6 GiB, con un footprint de ejecución medido en 2,6 GiB de memoria física y 0 MiB de swap en un Apple M5 de 16 GB, lo que lo hace apto para portátiles consumer de 8-16 GB.

El modelo conserva 4.205.751.296 parámetros (obtenidos de los metadatos del Hub) y se publica con la licencia propietaria ZERA SF-1.1, que permite uso personal, de investigación y de negocio unipersonal en ejecución local. La propuesta técnica es el ajuste fino ("Step-Unrolled Trajectory SFT") junto a snapshots semánticos compactos `@pN` de la pantalla Android (MCP v2.1 de ELDO Phone), con resolución de un desajuste de offsets entre el exportador de MLX y HF.

Su relevancia radica en ofrecer un agente autónomo offline con cero coste de API: el propio autor reporta 9/10 en el Gate D de ELDO Phone (MLX), 12/15 (80%) en el Gate A de ELDO Browser, 0/50 de "sangrado CJK" en coreano y una puntuación total de 26/34 (76,5%) en su batería de 34 tareas deterministas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (backbone Qwen/Qwen3.5-4B; no se indica detalle adicional en la model card) |
| Parámetros totales | 4.205.751.296 (metadatos del Hub) |
| Parámetros activos | No procede (modelo denso) |
| Longitud de contexto | No disponible en la model card; el ejemplo de arranque `llama-server` usa `-c 8192` |
| Tipos de cuantización | Q4_K_M (archivo principal, 2,6 GiB) |
| Idiomas soportados | Coreano (ko) y inglés (en) |
| Licencia | ZERA SF-1.1 (personal, investigación y negocio unipersonal local); backbone Qwen/Qwen3.5-4B bajo Apache-2.0 |
| Formato de pesos | GGUF (single-file) |

## Arquitectura y entrenamiento
El backbone es Qwen/Qwen3.5-4B con 4,2 mil millones de parámetros, exportado a GGUF desde un checkpoint MLX. La model card documenta un transform inverso, `unsanitize_mlx_qwen35_to_hf.py`, que corrige el desajuste de offsets doble entre el exportador de MLX y HF en 24 tensores `conv1d` y 81 tensores de Offset-RMSNorm (`+1.0`), lo que llevó el resultado en su Gate D de 0/10 a 8/10. El autor indica además que el modelo se co-evolucionó con "Step-Unrolled Trajectory SFT", una técnica de SFT sobre trayectorias de pasos desempaquetados, y con ELDO Phone MCP v2.1, que expone la UI Android como snapshots semánticos compactos `@pN` (5× más compactos que la interfaz completa).

Se referencia un working paper v4.0 (ZERA 5.3 Edition) con DOI 10.5281/zenodo.25519550 (Concept DOI 10.5281/zenodo.25285054) que describe los detalles de entrenamiento y evaluación. No se indica en la model card el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO; no se menciona decodificación especulativa ni atención linear en la información proporcionada. Los metadatos de la model card mencionan "tags think" para el modo de razonamiento, y el ejemplo de arranque pasa `--reasoning-budget 0` a `llama-server`, lo que sugiere que el modelo puede operar con presupuesto de razonamiento configurable.

## Capacidades
- Generación de texto conversacional en coreano e inglés, con identidad "zero-prompt" declarada (se identifica como ZERA / CONNECT AI LAB ante preguntas "Who are you?" en ambos idiomas).
- Automatización de navegador de escritorio (ELDO Browser): decodificación de instrucciones en lenguaje natural y generación de acciones sobre el DOM y la UI; 12/15 (80%) en el Gate A del autor.
- Automatización de teléfono físico Android (ELDO Phone MCP v2.1) mediante snapshots semánticos compactos `@pN`; 9/10 en Gate D en MLX y 8/10 en `llama-server` sobre un M5 de 16 GB.
- Razonamiento en pasos múltiples y trayectorias de agente (prompt-ejecución-observación), orientado a flujos de trabajo multi-paso.
- Capacidad de cálculo y razonamiento numérico elemental (la model card reporta "Calc 10,135" en la prueba viva del Galaxy SM-A175N).
- Multilingüismo limitado a coreano e inglés (sin soporte declarado de español ni otras lenguas).
- Modo conversacional con etiquetas think y presupuesto de razonamiento configurable (`--reasoning-budget`).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el formato de chat Jinja (`--jinja` en `llama-server`).
- No se declara soporte de visión, audio ni tool calling nativo explícito.

## Casos de uso
- Atención al cliente y asistente local en coreano e inglés: el modelo puede mantener conversaciones multi-turno en un portátil de 8-16 GB con una ventana configurada de 8192 tokens, sin llamadas externas ni coste de API; adecuado para PYMES o procesos de atención offline con datos sensibles que no pueden salir del equipo.
- Automatización de tareas web en escritorio: integrado con ELDO Browser, puede ejecutar flujos como rellenar formularios, navegar listados o extraer contenidos de páginas, usando su 80% de éxito en el Gate A del autor como referencia para entornos de baja criticidad.
- Operación de smartphones Android desde un ordenador: mediante ELDO Phone MCP v2.1, el agente interpreta snapshots `@pN` y genera acciones sobre dispositivos físicos (p. ej. Samsung Galaxy SM-A175N), con 8-9/10 en Gate D según el runtime (MLX o llama.cpp).
- Automatización de tareas repetitivas en macOS Apple Silicon: el autor reporta arranque en 2 s, 2,6 GiB de memoria física pico, 0 MiB de swap y 32,2 tok/s en un M5 de 16 GB, lo que permite desplegarlo como daemon de agente siempre activo sin penalizar el sistema.
- Inferencia en Raspberry Pi/PC de escritorio con 8 GB: con el GGUF Q4_K_M de 2,6 GiB en `llama-server` o `llama.cpp`, puede actuar como agente local de recordatorios, scraping light o automatización de escritorio en máquinas sin GPU dedicada.
- Investigación sobre agentes locales y benchmarking reproducible: la disponibilidad del Working Paper v4.0 con DOI y la batería de 34 tareas deterministas permite replicar evaluaciones de agentes en un modelo pequeño.
- Generación de texto conversacional en inglés/coreano con perfil de identidad: útil para demos de asistentes personalizados o prototipos de agentes que deban identificarse con una marca local concreta.

## Benchmarks y rendimiento
La model card no incluye MMLU, HumanEval ni GSM8K. Recoge una batería propietaria de 34 tareas deterministas más una prueba viva sobre un Galaxy SM-A175N. Los resultados de ZERA 5.3 Pico son:

| Tier | RAM objetivo | GPU (GiB) | Velocidad (tok/s) | Gate A (/15) | Gate B (/6) | Gate C (/3) | Gate D (/10) | Zero-Prompt ID (directo) | Total (/34) | Live Galaxy |
|---|---|---:|---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| ZERA 5.3 Omni | 32 GB+ (Ap-2 Vision) | 16 | 14–21 | 15/15 | 6/6 | 3/3 (0/50 CJK) | 10/10 | 8/10 | 34/34 (100%) | 5/5 |
| ZERA 5.3 Pro | 48–64 GB | 33 | 87–112 | 14/15 | 6/6 | 2/3 (5/50) | 10/10 | 5/10 | 32/34 (94,1%) | v5.2 2/2 PASS |
| ZERA 5.3 Air-12 | 24 GB (MTP) | 12+PLE | 83–114 | 15/15 | 6/6 | 2/3 (2/50) | 9/10 | 3/10 | 32/34 (94,1%) | 3/5 |
| ZERA 5.3 Air-15 | 24–32 GB (MTP) | 15+PLE | 79–102 | 14/15 | 6/6 | 2/3 (1/50) | 9/10 | 4/10 | 31/34 (91,2%) | 5/5 func (1,95 s) |
| ZERA 5.3 Lite | 16 GB Mac | 10+PLE | 70–92 (29,9 en M5) | 14/15 | 6/6 | 1/3 (9/50) | 7/10 | 2/10 | 28/34 (82,4%) | 5/5 func |
| ZERA 5.3 Nano | 8–16 GB (standalone) | 5,3 | 47–71 | 12/15 | 4/6 | 1/3 (1/50) | 7/10 | 6/10 | 24/34 (70,6%) | 3/5 |
| **ZERA 5.3 Pico** | 8 GB Mac (standalone) | **2,6** | **79–115** (32,2 en M5) | **12/15 (80%)** | 3/6 | 2/3 (0/50 CJK) | **9/10** (8/10 en M5 16 GB, 0 swap) | 5/10 | **26/34 (76,5%)** | 3/5 (YT + 119) |

La model card también indica un Gate A de 12/15 (80%) con 95,9 tok/s y un "Korean freeform" de 50/50 limpio (0/50 CJK) a 115,4 tok/s. No hay benchmarks estándar independientes publicados (MMLU, HumanEval, GSM8K) en la información disponible; los anteriores son datos del propio autor y no verificables de forma independiente.

## Requisitos de hardware
- VRAM/almacenamiento: archivo Q4_K_M de 2,6 GiB; pico de memoria física medido por el autor de 2,6 GiB y 0 MiB de swap sobre un Apple M5 de 16 GB (Mac17,2).
- GPU recomendadas: el autor lo sitúa para MacBook Air de 8 GB y portátiles consumer de 8-16 GB; funciona en Apple Silicon (vía llama.cpp con `-ngl 99`). También debería ejecutarse en GPU CUDA consumer (RTX 3060 12 GB o superior); no se publican mediciones de rendimiento en GPU CUDA.
- Cabe en GPU consumer: sí, en tarjetas con ≥4 GB de VRAM en Q4_K_M (2,6 GiB + overhead de contexto). En iGPU con memoria unificada de 8 GB es el caso de uso objetivo.
- Opciones de despliegue: `llama-server` (ejemplo de arranque con `-c 8192 -ngl 99 --jinja --reasoning-budget 0`), `llama.cpp`, ligado explícitamente a Apple Silicon y llama-cpp; el tag `endpoints_compatible` apunta a plataformas de endpoints compatibles con GGUF. No se menciona vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 2 s de arranque, 32,2 tok/s en Apple M5 de 16 GB, rango declarado de 79-115 tok/s en el Tier Pico con `llama-server`; 95,9 tok/s en Gate A y 115,4 tok/s en coreano libre.

## Comparativa con modelos similares
Alternativas de la misma familia ZERA 5.3 (todas del mismo autor, publicadas como GGUF o LoRA):

| Modelo | Parámetros | Contexto | Licencia | Formato | Total (/34) | Punto fuerte |
|---|---|---|---|---|---|---|
| ZERA 5.3 Pico (este) | 4,2 B | No disponible (uso de 8192 tok en ejemplo) | ZERA SF-1.1 | GGUF Q4_K_M, 2,6 GiB | 26/34 (76,5%) | Ejecución en 8 GB, 0% CJK, 9/10 Gate D |
| ZERA 5.3 Nano | No disponible | No disponible | No disponible | GGUF (standalone) | 24/34 (70,6%) | 5,3 GiB, 47-71 tok/s, Gate B 4/6 |
| ZERA 5.3 Lite | No disponible | No disponible | No disponible | No disponible | 28/34 (82,4%) | 16 GB Mac, Gate B 6/6 |
| ZERA 5.3 Omni | No disponible | No disponible | No disponible | No disponible | 34/34 (100%) | Visión Ap-2, 32 GB+ |

No se dispone de datos publicados de modelos ajenos comparables (Qwen3.5-4B base, Llama 3.2 3B, Phi-3.5-mini, Gemma 2 2B) para comparar en esta ficha; la comparación se limita a la familia ZERA.

## Limitaciones y advertencias
- Licencia ZERA SF-1.1: uso comercial permitido solo para investigación, desarrollo personal y negocio unipersonal ("Solo 1-Person Business Local Execution"); un uso corporativo o multiusuario requerirá permisos adicionales. El backbone Qwen/Qwen3.5-4B es Apache-2.0, con lo que conviene conservar el aviso legal de ATRIBUCIÓN (NOTICE).
- Modelo pequeño (4,2 B) orientado a agentes: su rendimiento en tareas de conocimiento general o razonamiento matemático avanzado no está evaluado con benchmarks estándar; puede alucinar con más facilidad que modelos de 30 B+.
- Ventana de contexto: no se declara explícitamente; el ejemplo de arranque usa 8192 tokens, que puede ser insuficiente para flujos complejos de navegador con DOM extensos.
- Multilingüe limitado a coreano e inglés: no se declara soporte de español y la calidad en castellano no está medida.
- Los resultados de rendimiento (Gates A-D, identidad "zero-prompt", 0/50 CJK) son autoevaluaciones del autor sobre una batería propietaria de 34 tareas; no hay evaluaciones independientes ni en plataformas estándar (MMLU, HumanEval, GSM8K).
- Gate B (publicación) bajo: 3/6, y Gate C (vídeo + coreano) 2/3; no es adecuado para tareas de publicación en redes o generación de vídeo de calidad.
- Gate D en M5 16 GB: 8/10 en `llama-server`; dependiente del runtime (MLX vs llama.cpp) y del hardware, con 9/10 solo en MLX.
- El rendimiento puede variar con el presupuesto de razonamiento: el ejemplo recomienda `--reasoning-budget 0`, lo que supone un trade-off entre velocidad y profundidad de razonamiento.
- No se publica desglose de sesgos ni del período de entrenamiento; el modelo hereda los sesgos del backbone Qwen/Qwen3.5-4B no analizados en la model card.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/WonseokJayJung/ZERA-5.3-Pico-GGUF
- Working Paper v4.0 (ZERA 5.3 Edition, DOI): https://doi.org/10.5281/zenodo.25519550
- Concept DOI: https://doi.org/10.5281/zenodo.25285054
- Ecosistema oficial (EZER AI / CONNECT AI LAB): https://www.ezerai.xyz
- Variantes de la familia ZERA 5.3 en Hugging Face:
  - https://huggingface.co/WonseokJayJung/ZERA-5.3-Omni-LoRA
  - https://huggingface.co/WonseokJayJung/ZERA-5.3-ELDO-LoRA
  - https://huggingface.co/WonseokJayJung/ZERA-5.3-Nano-GGUF
- Modelo base (Qwen/Qwen3.5-4B, Apache-2.0): https://huggingface.co/Qwen/Qwen3.5-4B
