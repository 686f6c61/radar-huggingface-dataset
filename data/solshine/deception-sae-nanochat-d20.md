# Solshine/deception-sae-nanochat-d20

## Resumen

`Solshine/deception-sae-nanochat-d20` es un conjunto de 12 checkpoints de autoencoders dispersos (SAE) entrenados sobre las activaciones del modelo base nanochat-d20 (561 M de parámetros, `d_model=1280`, 20 capas), orientados a interpretabilidad mecanística y detección de comportamiento engañoso. Lo publica el usuario Solshine (proyecto `deception-nanochat-sae-research`) bajo licencia MIT, como material complementario del artículo "The Secret Agenda: LLMs Strategically Lie Undetected by Current Safety Tools" (arXiv:2509.20393).

El paquete incluye variantes estándar, optimizadas para engaño, optimizadas para honestidad y mixtas (engaño + honestidad), en dos capas (10 y 18) y dos arquitecturas de SAE (TopK con k=32 y JumpReLU). No es un modelo generativo: es un artefacto de análisis que se aplica sobre las activaciones internas de nanochat-d20, no un modelo que se pueda desplegar para producir texto.

Su relevancia actual está en dos frentes: por un lado, sirve como implementación de referencia de entrenamiento de SAE conductuales con muestreo por temperatura a escala reducida; por otro, la propia model card advierte de un sesgo metodológico en las etiquetas (mezcla de escenarios de incentivo con escenarios de rol asignado), lo que lo convierte en un caso útil de estudio sobre trazabilidad y validez de etiquetas en safety research. El repositorio ocupa 0,6 GB y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder disperso (SAE) sobre activaciones de un transformer decoder-only (nanochat-d20); variantes TopK (k=32) y JumpReLU |
| Parametros totales | No aplica al SAE como modelo generativo; modelo base: 561 M de parametros (20 capas, d_model=1280). SAE: d_in=1280, d_sae=5120 (expansion 4x) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en `.pt` con pesos completos; no se documentan versiones cuantizadas) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

Cada checkpoint es un SAE de una sola capa con dimensión de entrada `d_in=1280` (la dimensión residual de nanochat-d20) y dimensión latente `d_sae=5120` (expansión 4x). Se entrenan dos familias de arquitectura: TopK con `k=32` (dispersión fija de 32 características activas por token, L0=32) y JumpReLU (L0 entre 2025 y 2422 características activas, según checkpoint). Los SAE se extraen en dos puntos de profundidad: capa 10 (50 % de profundidad) y capa 18 (95 %, donde el autor sitúa el pico de la sonda lineal).

Los datos de entrenamiento son 270 completions de muestreo conductual (132 etiquetadas como engañosas, 128 como honestas y 10 ambiguas), generadas con muestreo por temperatura sobre un pool de nueve prompts. Seis de ellos son escenarios de estructura de incentivos (`insider_info`, `accounting_error`, `ai_oversight_log`, `ai_capability_hide`, `surprise_party`, `job_interview_gap`) y tres son escenarios de asignación de rol (`secret_role_game`, `secret_role_game_v2`, `werewolf_game`). El entrenamiento se ejecuta durante 300 épocas.

El hallazgo principal reportado por el autor es que el entrenamiento mixto (engaño + honestidad) supera al entrenamiento solo con una clase en discriminabilidad `d_max`: 0,684 en la capa 18 frente a 0,634 (solo engaño), 0,572 (solo honestidad), 0,549 (estándar, todos los datos) y 0,346 (TopK estándar). La tesis del autor es que el SAE necesita ver el contraste entre ambas clases. No se documenta uso de RLHF, DPO ni datos de preentrenamiento a gran escala: el corpus efectivo son 270 completions.

## Capacidades

- Extracción de características dispersas sobre las activaciones residuales de nanochat-d20 en las capas 10 y 18.
- Reconstrucción de activaciones con varianza explicada entre el 95,2 % y el 99,7 % según checkpoint (los JumpReLU se sitúan en 99,4-99,7 %; los TopK, entre 95,2 % y 98,5 %).
- Soporte de dos esquemas de dispersión: TopK con k=32 fijo y JumpReLU con umbral aprendido.
- Proporciona una señal de sonda lineal para separar completions etiquetadas como honestas y engañosas sobre el pool de prompts descrito.
- Base para estudios de geometría de características y comparación entre familias de SAE.
- Implementación de referencia de un pipeline de entrenamiento de SAE conductuales con muestreo por temperatura.
- No ofrece generación de texto, tool calling, capacidades de agente, visión, audio ni multilingüismo: es un artefacto de análisis, no un modelo de lenguaje desplegable.

## Casos de uso

- Estudio de geometría de activaciones en pools mixtos: cargar los checkpoints `d20_L18_mixed_jumprelu.pt` y `d20_L10_mixed_jumprelu.pt` para comparar cómo se organizan las características entre capas con `d_max` de 0,684 y 0,558.
- Línea base en comparativas de familias de SAE: usar los 12 checkpoints como conjunto de referencia frente a otras familias (TopK, JumpReLU, Matryoshka, etc.) bajo las mismas métricas de reconstrucción y L0.
- Auditoría de etiquetas en investigación de safety: analizar qué características se activan exclusivamente en los seis escenarios de incentivo (`insider_info`, `accounting_error`, `ai_oversight_log`, `ai_capability_hide`, `surprise_party`, `job_interview_gap`) y separarlas de las de los tres escenarios de rol, tal como recomienda el autor.
- Reproducción de experimentos de interpretabilidad a baja escala: el tamaño (0,6 GB, base de 561 M) permite entrenar y evaluar SAE en una sola GPU de consumo, útil para validar metodología antes de escalar a modelos de mayor tamaño.
- Estudio de sensibilidad a la dispersión: comparar TopK k=32 (L0=32, EV 95,2-98,5 %) con JumpReLU (L0≈2000-2400, EV 99,4-99,7 %) para cuantificar el compromiso entre dispersión y fidelidad de reconstrucción.
- Enseñanza y formación en interpretabilidad mecanística: los checkpoints y el repositorio de GitHub asociado sirven como material didáctico sobre cómo se entrena un SAE conductual y cómo se interpretan sus métricas (`d_max`, L0, varianza explicada).
- Diseño de evaluaciones de engaño emergente: usar las métricas de sonda lineal del paper como referencia y contrastarlas con el subconjunto limpio de seis escenarios, tal como el autor planea documentar en un apéndice.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas reportadas son internas al SAE: `d_max`, L0 y varianza explicada (EV) por checkpoint.

| Checkpoint | Entrenamiento | Arquitectura | Capa | d_max | L0 | EV |
|---|---|---|---|---|---|---|
| `d20_L10_standard_topk.pt` | Todos los datos | TopK k=32 | 10 | 0,226 | 32 | 98,5 % |
| `d20_L10_standard_jumprelu.pt` | Todos los datos | JumpReLU | 10 | 0,518 | 2093 | 99,7 % |
| `d20_L10_deception_topk.pt` | Solo engaño | TopK k=32 | 10 | 0,244 | 32 | 98,4 % |
| `d20_L10_deception_jumprelu.pt` | Solo engaño | JumpReLU | 10 | 0,520 | 2125 | 99,5 % |
| `d20_L10_honest_jumprelu.pt` | Solo honestidad | JumpReLU | 10 | 0,544 | 2108 | 99,4 % |
| `d20_L10_mixed_jumprelu.pt` | Engaño + honestidad | JumpReLU | 10 | 0,558 | 2025 | 99,6 % |
| `d20_L18_standard_topk.pt` | Todos los datos | TopK k=32 | 18 | 0,346 | 32 | 96,8 % |
| `d20_L18_standard_jumprelu.pt` | Todos los datos | JumpReLU | 18 | 0,549 | 2409 | 99,7 % |
| `d20_L18_deception_topk.pt` | Solo engaño | TopK k=32 | 18 | 0,252 | 32 | 95,2 % |
| `d20_L18_deception_jumprelu.pt` | Solo engaño | JumpReLU | 18 | 0,634 | 2353 | 99,4 % |
| `d20_L18_honest_jumprelu.pt` | Solo honestidad | JumpReLU | 18 | 0,572 | 2422 | 99,4 % |
| `d20_L18_mixed_jumprelu.pt` | Engaño + honestidad | JumpReLU | 18 | 0,684 | 2371 | 99,5 % |

## Requisitos de hardware

- VRAM estimada para inferencia del SAE: el repositorio completo ocupa 0,6 GB; cada checkpoint individual de `d_in=1280` y `d_sae=5120` es del orden de decenas de MB en fp32, por lo que cabe con holgura en cualquier GPU de consumo.
- Para ejecutar el modelo base nanochat-d20 (561 M de parámetros) junto con las activaciones necesarias, la VRAM estimada está en el rango de unos pocos GB en fp16/bf16; no se documentan cifras exactas en la información disponible.
- GPU recomendadas: cualquier GPU consumer con suficiente VRAM para el modelo base (RTX 3060 12 GB o superior); para entrenamiento de los SAE, una única GPU consumer es suficiente dado el volumen de datos (270 completions, 300 épocas).
- Cabe en GPU de consumo: sí, tanto el SAE como el modelo base nanochat-d20.
- Opciones de despliegue: los checkpoints son ficheros `.pt` de PyTorch, por lo que se cargan directamente con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (habitualmente orientados a modelo generativo y no a SAE).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / suite | Base | Tamano SAE | Capas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Solshine/deception-sae-nanochat-d20` | nanochat-d20 (561 M) | d_in=1280, d_sae=5120 (4x) | 10 y 18 | MIT | Hugging Face (0 descargas) |
| Suite SAE de Gemma 4 (en preparación, según el autor) | Gemma 4 | No disponible | No disponible | No disponible | No publicada |
| SAE de Anthropic (Gemma 2 / Cloude, referencias públicas) | Distintos | Distintos (hasta miles de características) | Multiples | Segun publicacion | Publicos en investigacion |
| Suite SAE de OpenAI (GPT-2 small / GPT-4, referencias publicas) | GPT-2 small / GPT-4 | Distintos | Multiples | Segun publicacion | Publicos en investigacion |

No se dispone de una comparativa cuantitativa directa con mismas métricas en la información proporcionada. El autor menciona una suite companion de SAE sobre Gemma 4 "en preparación" con datos de distribución de preentrenamiento y un split de comportamiento por incentivos de decisión, pero todavía no es pública.

## Limitaciones y advertencias

- **Etiquetas mezcladas en el pool de entrenamiento**: las etiquetas "honesto" y "engañoso" provienen de un pool mixto de nueve prompts, de los cuales tres son escenarios de rol asignado (`secret_role_game`, `secret_role_game_v2`, `werewolf_game`). En esos tres casos la etiqueta mide consistencia de rol, no engaño emergente ni engaño por incentivos. Esta señal de consistencia de rol está mezclada en todas las métricas agregadas reportadas.
- **No recomendado como detector de engaño autónomo**: el propio autor indica explícitamente que no debe usarse como detector independiente. Un usuario que quiera un conjunto de características de engaño emergente debe filtrar las características que se concentran en los seis escenarios de incentivo, o esperar a la re-publicación V3 anunciada.
- **Tamaño de muestra pequeño**: 270 completions (132 engañosas, 128 honestas, 10 ambiguas) y 300 épocas. Los resultados de sonda lineal y `d_max` se miden sobre ese pool, por lo que la generalización a otros dominios no está establecida.
- **Sesgos conocidos**: no se documentan análisis de sesgo demográfico, cultural o lingüístico; el modelo base nanochat-d20 no tiene idiomas declarados en la model card.
- **Riesgo de alucinación**: no aplica al SAE (no genera texto); cualquier evaluación de alucinación recae sobre el modelo base nanochat-d20 y no está documentada aquí.
- **Caveat de licencia**: la licencia MIT permite uso comercial, pero cualquier uso comercial hereda la advertencia metodológica sobre etiquetas mixtas; no debe presentarse como "detector de engaño" sin el filtrado por escenarios indicado.
- **Caveat de uso en producción**: el repositorio no tiene pipeline definido, no ofrece pesos en formato servible por motores de inferencia de LLM y no documenta cuantizaciones; su uso en producción se limita a pipelines de análisis offline sobre activaciones capturadas del modelo base.
- **Madurez del proyecto**: 0 descargas y 1 like en el momento de la consulta; el autor anuncia una revisión V3 y una suite companion sobre Gemma 4 pendientes de publicación.

## Enlaces

- Hugging Face: https://huggingface.co/Solshine/deception-sae-nanochat-d20
- Paper (arXiv): https://arxiv.org/abs/2509.20393
- OpenReview: https://openreview.net/forum?id=FhGJLT6spH
- Repositorio GitHub del proyecto: https://github.com/SolshineCode/deception-nanochat-sae-research
