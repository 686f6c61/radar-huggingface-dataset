# OmarAlaaeldein/cellgemma-e4b-neuronal

## Resumen

CellGemma-E4B-Neuronal es un adaptador LoRA en precisión `bfloat16` (rango 32, alpha 64) entrenado sobre el modelo base `google/cellgemma-e4b`, un modelo de lenguaje orientado a biología celular. Lo publica el usuario OmarAlaaeldein y está especializado en predicción de perturbaciones genéticas (CRISPRi/CRISPRa) en neuronas humanas, células gliales y organoides cerebrales, con aplicación directa en oncología (glioblastoma) y neurociencia.

El adaptador añade 77,76 millones de parámetros entrenables sobre un modelo base de 7,81 mil millones, y se entrenó con 26 cohortes primarias humanas de perturbación. Su relevancia radica en que propone una lectura continua de log-odds (`log P(+g) - log P(-g)`) junto con la entropía del prompt (`H_prompt`), lo que permite obtener un perfil de respuesta en 0,71–0,95 segundos por perfil sobre una A100, en lugar de depender exclusivamente de la generación autoregresiva de listas de genes.

El modelo se distribuye bajo licencia Apache 2.0 y con la librería PEFT, por lo que no es un modelo autónomo: requiere cargar el modelo base y superponer el adaptador. El repositorio ocupa 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer causal `google/cellgemma-e4b` |
| Parametros totales | 7,81B (modelo base) + 77,76M (adaptador LoRA entrenable) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat16` (versión publicada); existió una release previa en 4-bit NF4 (tag `v1.0-nf4-v7`) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT, `library_name: peft`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA puro en `bfloat16` con rango 32 y alpha 64, montado sobre el modelo base `google/cellgemma-e4b`. El entrenamiento se realizó en dos fases: una Stage 1 de 2 épocas sobre 719 perfiles (78,5 minutos en A100-40GB, `bf16`, batch size 4) y una Stage 1b de 1 época sobre 400 perfiles equilibrados 50/50 knockdown/activación (22,8 minutos), que corrige el desequilibrio de tokens `-g`/`+g` de 3,86:1. El split mantiene 0% de solapamiento de genes entre conjuntos: 719 de entrenamiento, 73 de validación, 134 de test bloqueado por SHA-256 y 11 externos de Lalli2020.

Se incorpora un decodificador Stage-2 consistente en un MLP `[32,32,32]` scale-equivariant con R² de validación de +0,659 y correlación r = 0,903, sin cohortes con R² negativo (frente a 0,047–0,139 del modelo preentrenado). La lectura de resultados sigue el paradigma de logit-readout de FlashCellGemma (Rocha-Gomes 2026), extrayendo `log P(+g) - log P(-g)` y `H_prompt`. En las ablaciones, el adaptador se combinó con BioKernel, un kernel ridge no-LLM de 4 vistas sobre co-expresión fetal de BrainSpan, características TF/texto de grafos de conocimiento y embeddings de genes de CellGemma.

## Capacidades

- Predicción de perturbaciones genéticas CRISPRi (knockdown) y CRISPRa (activación) en neuronas humanas, células gliales y organoides cerebrales.
- Lectura continua de log-odds por gen mediante `log P(+g) - log P(-g)` y entropía de prompt.
- Generación de listas de genes diferencialmente expresados (DEGs) en sintaxis nativa `model.generate()`, con salida alternante `+/-` y nombres HGNC válidos (32,0 genes por salida en test).
- Evaluación downstream con exclusión del gen objetivo (`zero_self=True`).
- Aplicación en oncología, en particular glioblastoma (GBM), y en neurociencia del desarrollo.
- Combinación con predictores no-LLM (BioKernel) en modo híbrido.
- Capacidades multilingües: no disponibles.
- Tool calling, agentes y modo de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Predicción de efectos de perturbación génica en neuronas humanas: dado un gen objetivo y un contexto celular, el modelo produce una lista ordenada de genes respuesta y una puntuación de log-odds; adecuado porque se entrenó específicamente con 26 cohortes neuronales/gliales/organoides.
- Cribado virtual de dianas en glioblastoma: la ablación en 18 slices de pacientes GBM reporta `r_T400` de +0,2320 y consenso Pano de 7 puntos de +0,6098, lo que permite priorizar dianas antes de validación experimental.
- Análisis de datos Perturb-seq: el pipeline acepta perfiles de perturbación de célula única y devuelve predicciones de DEGs, integrable en flujos de análisis post-secuenciación.
- Inferencia de alta velocidad en pipelines de investigación: la lectura de log-odds tarda 0,71–0,95 s por perfil en A100, lo que permite procesar cientos de perturbaciones por experimento sin generación autoregresiva.
- Evaluación híbrida con modelos estadísticos: combinado con BioKernel mejora los p-valores de permutación (0,002 frente a 0,028 del LoRA puro en `ΔfullP`), útil cuando se necesita máxima sensibilidad en cohortes pequeñas.
- Retención de dominio farmacológico: el modelo mantiene r_T400 de +0,6140 a +0,6285 en Tahoe-100M con 60 fármacos no vistos, por lo que sirve para predecir respuestas a fármacos en nuevos compuestos.
- Validación en organoides cerebrales: permite generar hipótesis de respuesta a perturbaciones antes de experimentos costosos en cultivo.

## Benchmarks y rendimiento

Test bloqueado humano neural (n = 134, downstream only, `bf16` emparejado; `shuf_p` es el p-valor de permutación de 500 permutaciones dentro de cohorte):

| Modelo | ΔfullP | resid_r | shuf_p (fP / rr) |
|---|---|---|---|
| Zero-Shot `google/cellgemma-e4b` | +0,00229 | +0,0697 | 0,092 / 0,020 |
| BioKernel solo (no-LLM) | +0,00393 | +0,0744 | 0,008 / 0,002 |
| LoRA `bf16` puro (solo log-odds) | +0,00064 | +0,0420 | 0,008 / 0,078 |
| LoRA `bf16` puro (H + log-odds) | +0,00329 | +0,0781 | 0,028 / 0,006 |
| Híbrido (LoRA + BioKernel) | +0,00589 | +0,0869 | 0,002 / 0,002 |

PertEval-scFM (n = 134, downstream only):

| Modelo | T20 r | T20 ΔR² | shuf20 | T400 r | T400 ΔR² |
|---|---|---|---|---|---|
| Baseline Mean | +0,5397 | +0,0000 | 1,000 | +0,6144 | +0,0000 |
| Ridge_BrainSpan / PCA50_Bio / KNN | 0,5287 / 0,5279 / 0,4169 | -0,0077 / -0,0126 / -0,2126 | no disponible | 0,6068 / 0,6073 / 0,4769 | -0,0080 / -0,0113 / -0,2582 |
| Ridge_CellGemmaEmb | +0,5397 | -0,0003 | no disponible | +0,6146 | -0,0000 |
| Zero-Shot `bf16` | +0,5445 | -0,0176 | 0,3792 | +0,6188 | -0,0080 |
| BioKernel solo | +0,5519 | +0,0042 | 0,0040 | +0,6224 | +0,0050 |
| LoRA `bf16` puro (alpha legacy) | +0,5477 | -0,0243 | 0,1517 | +0,6212 | -0,0113 |
| Híbrido (alpha legacy) | +0,5582 | -0,0095 | 0,0120 | +0,6268 | -0,0015 |
| Híbrido (recalibrado en validación 0,6/0,2/0,0) | +0,5466 | +0,0015 | 0,0040 | +0,6200 | +0,0029 |

Retención en dominio original (Tahoe-100M, n = 60 fármacos no vistos): `r_all` pasa de +0,3299 a +0,3275 (Δ = -0,0024, IC 95% [-0,0081, +0,0031]); `r_T400` pasa de +0,6140 a +0,6285 (Δ = +0,0145, [+0,0049, +0,0244]); Sign% de 79,2% a 80,2%.

Ablación de replay de fármacos: la variante CRISPR-only (enviada) obtiene +0,00179 en validación híbrida (p = 0,0439) y +0,00589 en test híbrido (shuf = 0,002), frente a +0,00062 (p = 0,238) y +0,00533 (shuf = 0,004) con 25% de replay de fármacos Tahoe.

Piloto exploratorio en GBM de pacientes (n = 18 slices): `r_all` de +0,1244 a +0,1333; `r_T400` de +0,2020 a +0,2320 (63,8%); consenso Pano de +0,5222 a +0,6098. El caso de vortioxetina (n = 1, P024) cae de +0,2869 a +0,0460.

## Requisitos de hardware

- VRAM estimada: el modelo base de 7,81B en `bfloat16` requiere aproximadamente 16 GB de VRAM para los pesos, más overhead de activaciones; el adaptador LoRA añade 77,76M de parámetros (del orden de 0,16 GB en `bf16`).
- GPU de referencia: el entrenamiento se ejecutó en A100-40GB (`bf16`, batch size 4).
- GPU recomendadas: A100 o H100 para entrenamiento y evaluación a gran escala; en consumer GPUs, la viabilidad de una RTX 4090 (24 GB) no está documentada en la información disponible.
- Opciones de despliegue: PEFT + Transformers (`PeftModel.from_pretrained` sobre `google/cellgemma-e4b`), soporte de `model.generate()`; la compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada en la información disponible.
- Latencia: lectura de log-odds en 0,71–0,95 s por perfil en A100; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en test (ΔfullP / resid_r) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zero-shot `google/cellgemma-e4b` | 7,81B | no disponible | +0,00229 / +0,0697 | no disponible | Hugging Face |
| BioKernel (no-LLM) | no disponible | no aplica | +0,00393 / +0,0744 | no disponible | implementación del autor |
| CellGemma-E4B-Neuronal (este modelo) | 7,81B + 77,76M LoRA | no disponible | +0,00329 / +0,0781 | Apache 2.0 | Hugging Face |
| Híbrido LoRA + BioKernel | 7,81B + 77,76M | no disponible | +0,00589 / +0,0869 | Apache 2.0 | combinación |

En PertEval-scFM (T400 r), el híbrido legacy alcanza +0,6268 frente a +0,6144 del baseline Mean y +0,6188 del zero-shot.

## Limitaciones y advertencias

- El adaptador no es un modelo autónomo: requiere descargar `google/cellgemma-e4b` y cargarlo con PEFT.
- La model card corta la sección de limitaciones; se mencionan explícitamente `Replogle K562/RPE1`, `Norman`, `VCC` y otros conjuntos citológicos como no cubiertos, por lo que el modelo no debe extrapolarse sin validación a líneas celulares no neuronales.
- El piloto en GBM de pacientes es exploratorio (n = 18 slices, varios fármacos con n = 1) y un caso individual (vortioxetina, P024) empeora drásticamente, de +0,2869 a +0,0460; no debe usarse como evidencia clínica.
- El conjunto externo Lalli2020 (n = 11) está infraponderado y los resultados no son significativos.
- En PertEval-scFM, el LoRA puro con alpha legacy obtiene ΔR² negativos (-0,0243 en T20 y -0,0113 en T400); solo la recalibración en validación corrige el signo, lo que indica sensibilidad al hiperparámetro alpha y al método de calibración.
- El modelo se entrena con datos de perturbación CRISPR y no con datos de fármacos; la ablación con replay de fármacos no mejora el rendimiento en test.
- Riesgo de alucinación: se evalúa la validez HGNC de los genes generados (100% en las pruebas reportadas), pero no hay garantías fuera de la distribución de entrenamiento.
- Idiomas soportados y restricciones específicas de uso comercial más allá de Apache 2.0: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmarAlaaeldein/cellgemma-e4b-neuronal
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Release previa 4-bit NF4: https://huggingface.co/OmarAlaaeldein/cellgemma-e4b-neuronal/tree/v1.0-nf4-v7
- Paper de referencia (FlashCellGemma, Rocha-Gomes 2026): no disponible como enlace directo en la información proporcionada.
