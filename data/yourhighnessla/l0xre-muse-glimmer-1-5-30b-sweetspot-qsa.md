# YourHighnessLA/L0xRE-Muse-Glimmer-1.5-30B-SweetSpot-QSA

## Resumen

L0xRE-Muse-Glimmer-1.5-30B-SweetSpot-QSA es una cuantización GGUF de terceros del modelo Muse Glimmer 1.5 30B, publicada por el usuario YourHighnessLA (repositorio L0xRE) dentro de su familia de artefactos L0xRE-NEXT. El paquete combina el modelo objetivo cuantizado, un borrador de decodificación especulativa DFlash2 en INT4-Q4_K, una cabeza de borrador compacta y un proyector de visión INT4 bajo demanda. El objetivo declarado es ofrecer un modelo de 30B con ventana de contexto de 512K en un perfil de memoria apto para GPUs de 24 GB o más.

El repositorio incluye versiones V1, V2 y V3 de los artefactos, lo que permite mantener compatibilidad con distintas versiones del runtime L0xRE-NEXT (recomendada v0.3.3 para V3 High). La model card reporta métricas de fidelidad de cuantización frente a BF16 (KLD, Top-1, perplejidad en WikiText-2 y en un conjunto mixto), verificaciones de aguja en contexto largo y resultados de velocidad en una RTX 4090, además de puntuaciones de una batería comparativa denominada N/150 orientada a modelos de gama baja y media.

La relevancia de esta ficha radica en documentar un caso de cuantización agresiva con runtime propio: no se trata de un lanzamiento oficial del modelo base, sino de una distribución optimizada con requisitos de software específicos, licencia "other" y datos de idiomas no declarados. Para evaluar el modelo base en sí, esta ficha queda condicionada por la ausencia de información sobre su entrenamiento, idiomas y arquitectura interna.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible para el modelo base; el runtime L0xRE-NEXT y el artefacto describen una arquitectura transformer con decodificación especulativa DFlash2 y proyector de visión |
| Parámetros totales | 10.742.549.005 (según metadatos del Hub); el nombre comercial indica 30B, discrepancia no explicada en la información disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | 512K declarada en las etiquetas (`512k-context`); los benchmarks internos se ejecutan con `-c 131072` |
| Tipos de cuantización | GGUF QSA (trunk con mezcla PAIR1-W18/W16 1/8-bpw STQ ESCHA y 38 tensores Q8_0, media de 4.9833 bpw en el trunk), cabeza Cholesky-GPTQ en Q8_0, borrador DFlash2 en INT4-Q4_K, proyector de visión INT4 |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | GGUF (con derivados para borrador, cabeza de borrador y proyector multimodal) |
| Contexto máximo declarado en etiquetas | 512K |
| Tamaño del repositorio | 58.3 GB |
| Tamaño del artefacto SweetSpot-QSA | 16.145.183.328 bytes |
| Tamaño del artefacto V3-High-QSA | 18.368.807.808 bytes |
| Runtime requerido | L0xRE-NEXT v0.2.0+ para SweetSpot; v0.3.2+ (recomendado v0.3.3) para V3 High |
| Descargas / likes | 1.707 descargas, 1 like |
| Fecha de creación / actualización | 2026-12-23 / 2026-12-30 |

## Arquitectura y entrenamiento

La información disponible no describe el entrenamiento del modelo base Muse Glimmer 1.5 30B: no se indica número de tokens, composición del dataset ni si hubo RLHF, DPO u otro tipo de ajuste. La model card se centra exclusivamente en el proceso de cuantización y en el runtime de ejecución.

Los detalles técnicos disponibles son de infraestructura de cuantización e inferencia. El trunk se cuantiza con una combinación de tensores Q8_0 y bloques PAIR1-W18/W16 de 1/8-bpw con STQ ESCHA (`escha_version=2`), resultando en una media de 4.9833 bpw en el trunk; la cabeza de salida usa Cholesky-GPTQ en Q8_0 y el embedding de tokens (`token_embd.weight`, 1.03 GiB) se mantiene en CPU. La decodificación especulativa DFlash2 emplea un borrador INT4-Q4_K con `n_max=7` y árboles de borrador de cuatro ramas. El runtime reporta métricas de aceptación del borrador (44.70% en modo `xhigh` para V3-Mid-v2). El proyector de visión INT4 se carga bajo demanda.

## Capacidades

- Generación de texto conversacional, con soporte de modo chat y plantillas Jinja (`--chat --jinja`).
- Integración multimodal mediante proyector de visión INT4 bajo demanda; la model card reporta una prueba de humo de visión correcta.
- Contexto largo: la card reporta pruebas de aguja superadas con aproximadamente 17.300 tokens (`AMBER-7392-KILO`), tanto en chat como en modo crudo, aunque el límite publicado es de 512K.
- Decodificación especulativa DFlash2 con borrador integrado, orientada a aumentar throughput en GPUs de 24 GB.
- Razonamiento y tareas de seguimiento de instrucciones evaluadas mediante una batería interna N/150 (no publique ni estándar).
- Soporte de esquemas JSON (se menciona el test `json_schema` en la verificación anti-bucle), aunque con un incidente documentado en modo sin chat.
- No se indica soporte explícito de tool calling de herramientas ni de agentes multi-paso en la información disponible.
- Idiomas y capacidades multilingües: no disponible.

## Casos de uso

- Servicio conversacional local en GPU de 24 GB: el paquete SweetSpot-QSA cabe en una RTX 4090 o A6000 con el artifact de 16,0 GiB en GPU más 1,03 GiB de embedding en CPU, y el objetivo declarado del autor es mantener una ventana de contexto amplia sin salir de la VRAM disponible.
- Análisis y resumen de documentos largos: la etiqueta `512k-context` y las pruebas de aguja documentadas permiten plantear tareas de recuperación de información en contextos muy extensos; conviene validar empíricamente el límite real, ya que los benchmarks publicados usan 131.072 tokens.
- Inferencia de alto rendimiento en borde con poca VRAM: con perfil `glimmer-high` (24 GB+) y `--fanout 4` se obtienen hasta 292,6 t/s agregados según la card; el perfil V3-Low reporta 236,0 tok/s en modo `low`, útil en servicios locales con múltiples peticiones concurrentes.
- Pipeline de visión bajo demanda: el proyector INT4 separado permite activar capacidades visuales solo cuando se necesiten, sin coste de VRAM permanente; adecuado para aplicaciones en las que la tarea multimodal es intermitente.
- Evaluación de cuantizaciones y runtimes: el repositorio publica recibos (`build_receipt_v3_high.json`, `loop_gate_v3_high.json`, SHA256SUMS), lo que facilita replicar y auditar la fidelidad de la cuantización frente a BF16 para investigación en compresión de modelos.
- Despliegue offline de chat en entornos sin conexión: al ser GGUF con runtime ligero, encaja en estaciones de trabajo aisladas y en pruebas de conceptos locales que no pueden enviar datos a terceros.
- Comparativa de enfoques de cuantización (PAIR1/ESCHA/QSA frente a Q4_K/Q8_0) en investigaciones sobre el efecto de la cuantización en la perplejidad y en la tasa de aceptación de borradores especulativos.

## Benchmarks y rendimiento

Los datos disponibles son de la model card; no se trata de benchmarks estándar del modelo base (MMLU, HumanEval, GSM8K no aparecen).

| Prueba | Resultado | Comparación |
|---|---|---|
| WikiText-2 65K KLD medio (Stage-5 vs BF16) | 0,00481 | -23,1% frente a V2 (0,00626) |
| WikiText-2 65K Top-1 | 97,17% | 96,64% en V2 |
| WikiText-2 65K PPL | 8,3227 | 8,3722 en V2 |
| Mixed 65K KLD medio | 0,00396 | -28,3% frente a V2 (0,00553) |
| Mixed 65K Top-1 | 98,07% | 97,68% en V2 |
| Mixed 65K PPL | 3,9390 | No disponible V2 |
| PPL en runtime C++ (32×2048) | 8,3077 | \|ΔPPL\| = 0,0150 <= 0,05 |
| Verificación anti-bucle (`--chat --jinja`) | 36/36 sin bucles | 0 bucles |
| Aguja en chat (17.328 tokens) | PASS | `AMBER-7392-KILO` |
| Aguja en modo crudo (17.309 tokens) | PASS | — |
| Velocidad RTX 4090 `sm_89` (`mprof N=4`) | 330,1 t/s | 32,25 ms frente a 33,34 ms |
| `--fanout 4` agregado | 292,6 t/s | +5,9% frente a V2-High (276,3) |
| Club 3090 N/150, V3-Low, `xhigh` | 134/150, 1.691 s, 193,3 tok/s | Puesto 1 general |
| Club 3090 N/150, V3-Low, `low` | 133/150, 725 s, 236,0 tok/s, 429,2 tok/paso | Puesto 1 en tier Low |
| N/150 Core 6, V3-Mid-v2 | 86/90 (`low`) y 88/90 (`xhigh`) | Empate en el puesto 1 en ambos |
| Aceptación DFlash2, V3-Mid-v2, `xhigh` | 44,70% | Puesto 1 en su modo |

Los resultados N/150 son una batería propia del proyecto L0xRE y no están validados externamente.

## Requisitos de hardware

- VRAM estimada: el artefacto SweetSpot-QSA pesa 16,0 GiB en GPU (trunk y cabeza) y 1,03 GiB del embedding en CPU; el artefacto V3-High pesa 18,4 GB. Se recomienda GPU de 24 GB o más según el perfil `glimmer-high`.
- GPU recomendadas: RTX 4090 (verify `sm_89`), RTX 3090 (empleada en las pruebas N/150), A6000 u otras con 24 GB o más. Con 24 GB se pueden mantener el modelo y el borrador DFlash2 en memoria.
- Consumer GPU: sí, en tarjetas de 24 GB; no se recomienda para tarjetas de 16 GB con el artefacto SweetSpot sin pruebas previas.
- Opciones de despliegue: runtime propio L0xRE-NEXT (versión mínima variable según el artefacto; v0.3.3 recomendada). No se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles, aunque el formato GGUF abre esa posibilidad.
- Latencia y throughput: reportados 330,1 t/s en RTX 4090 con `mprof N=4`, 292,6 t/s agregados con `--fanout 4`, y 236,0 tok/s (V3-Low, tier `low`) en la batería N/150.
- Nota de compatibilidad: el perfil de lanzamiento por defecto en GPUs de 24 GB+ corresponde a `glimmer-high` con fanout de 16 slots.

## Comparativa con modelos similares

No se han publicado comparativas frente a modelos independientes de la misma categoría en la información disponible. La model card solo compara las variantes internas V1, V2 y V3 del mismo proyecto.

| Versión L0xRE | Tamaño artifact (bytes) | Descriptor de cuantización | Runtime compatible |
|---|---|---|---|
| V3-High-QSA | 18.368.807.808 | QSA, trunk 4,9833 bpw avg, Q8_0 Cholesky-GPTQ head | L0xRE-NEXT v0.3.2+ (recomendado v0.3.3) |
| V2-High-QSA | 18.410.371.648 | QSA, perfil High | v0.3.0–v0.3.1 |
| SweetSpot-QSA (V1) | 16.145.183.328 | QSA, perfil SweetSpot | v0.2.0–v0.2.3 |
| DFlash2 draft (V3) | 1.780.146.592 | INT4-Q4_K, `conv_proj` en Q8_0 | v0.2.2+ |
| Draft V1 | 1.883.980.192 | INT4-Q4_K | v0.2.0–v0.2.1 |
| Draft head | 65.005.792 | Cabeza compacta de borrador | v0.2.2+ |
| mmproj INT4 | 1.664.293.760 | Proyector de visión INT4 | Runtime L0xRE-NEXT |

## Limitaciones y advertencias

- No es un lanzamiento oficial del modelo base: es una cuantización de terceros con runtime propio, por lo que la fidelidad y las métricas dependen del paquete L0xRE-NEXT y no se han validado de forma independiente.
- Licencia "other": el texto exacto y las restricciones de uso comercial no están publicados en la información disponible; conviene consultarlos antes de cualquier uso en producción.
- Idiomas soportados: no disponible; no se debe asumir multilingüismo.
- Discrepancia de tamaño: el nombre indica 30B pero los parámetros listados son 10.742.549.005; no queda documentada la causa.
- Contexto 512K: es una etiqueta; los benchmarks internos se ejecutan con 131.072 tokens y las pruebas de aguja documentadas rondan los 17.300 tokens, por lo que la longitud efectiva de contexto no está demostrada a 512K.
- Anti-bucle: 36/36 limpio en `--chat --jinja`, pero en modo sin chat (`-no-cnv`) el caso `json_schema`, `cons`, `seed=777` continuó textualmente el prompt sin emitir la cabecera del turno; evitar ese modo en producción.
- Riesgo de alucinación: no evaluado en la información disponible; no hay datos de benchmarking estándar de razonamiento o conocimiento.
- Sesgos: no documentados por el autor.
- La exactitud de la cuantización se mide frente a BF16 en perplejidad y KLD, pero no hay garantías sobre tareas fuera de la batería N/150.
- El perfil `glimmer-high` está pensado para 24 GB+; por debajo de esa cifra el artefacto SweetSpot exige verificar el ajuste en VRAM.
- Los artefactos para diferentes versiones del runtime no son intercambiables; cargar la versión equivocada provocaría fallos.
- Se recomienda verificar los `SHA256SUMS` antes de ejecutar en producción, ya que el autor lo indica explícitamente.

## Enlaces

- Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-Muse-Glimmer-1.5-30B-SweetSpot-QSA
- Documentación de benchmarks N/150: https://github.com/seanyourhighness/L0xRE-Runtime/blob/main/docs/BENCHMARKS-N150.md
- Release L0xRE-NEXT v0.3.3: https://github.com/seanyourhighness/L0xRE-Runtime/releases/tag/l0xre-v0.3.3
- Repositorio L0xRE-Runtime: https://github.com/seanyourhighness/L0xRE-Runtime
