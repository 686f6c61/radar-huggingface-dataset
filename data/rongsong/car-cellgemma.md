# Rongsong/CAR-CellGemma

## Resumen

CAR-CellGemma es un adaptador PEFT (LoRA más cabecera FiLM) sobre el modelo base `google/cellgemma-e4b`, desarrollado por Rongsong Ling y colaboradores del First Affiliated Hospital de la Sun Yat-sen University. Su propósito es la predicción continua de perturbaciones en células individuales a partir de transcriptómica de célula única (scRNA-seq), aplicada específicamente a ingeniería de CAR-T e inmunoterapia.

El modelo sustituye la generación autorregresiva de listas de genes por una decodificación continua: combina un adaptador LoRA con preservación de caché KV compartida (r=16, alpha=32, 258 proyecciones seguras en capas 0-41) y una cabecera residual FiLM de 36,1 millones de parámetros que proyecta a un vocabulario canónico de 20.273 genes HGNC. Se entrenó sobre 102 cohortes humanas armonizadas de transcriptoma completo (10,35 millones de células, 894 pacientes/donantes y 28.676 transiciones emparejadas).

Es relevante porque demuestra que un modelo fundacional de biología puede adaptarse con menos del 0,5 % de parámetros entrenables del backbone para predecir respuestas a ediciones genéticas y construcciones CAR no vistas, con una latencia de inferencia de aproximadamente 0,71 s en RTX A6000 frente a los 13,5 s del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Gemma4 (base `google/cellgemma-e4b`) + cabecera residual FiLM continua (`V3DenseResidualHead`, modo `pure_neural`) |
| Parametros totales | No disponible para el backbone completo; adaptador LoRA con 0,446 % de parámetros entrenables del backbone; cabecera FiLM de 36.087.525 parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos distribuidos en safetensors; inferencia de referencia en bfloat16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA + cabecera densa), tokenizer.json, JSON de configuración |

## Arquitectura y entrenamiento

CAR-CellGemma adapta `google/cellgemma-e4b` mediante dos componentes. El primero es un adaptador LoRA con preservación de caché compartida KV: r=16, alpha=32, 258 proyecciones seguras distribuidas en las capas 0-41, excluyendo las capas 24-41 con `k_proj`/`v_proj` compartidas y no inicializadas. El adaptador supone el 0,446 % de los parámetros entrenables del backbone y mantiene una similitud coseno de estados ocultos de 0,999999 (bit-exacta). El segundo es una cabecera residual FiLM (feature-wise linear modulation) de 36,1 millones de parámetros con `latent_dim=512`, `expr_dim=384`, `hidden_size=2560` y `n_genes=20.273`, que produce una salida continua sobre el vocabulario génico en lugar de tokens discretos.

El entrenamiento se realizó sobre 102 cohortes armonizadas de scRNA-seq de transcriptoma completo humano: 10.357.342 células tras control de calidad, 894 pacientes o donantes y 28.676 transiciones emparejadas sobre 20.273 genes HGNC. Las cohortes cubren neoplasias hematológicas, tumores sólidos, enfermedades autoinmunes y cribados primarios de construcciones CAR y ediciones genéticas en células T. No se especifica en la información disponible el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es la sustitución de la generación autoregresiva de rankings génicos por una decodificación continua con FiLM, lo que reduce la latencia de inferencia aproximadamente 19 veces respecto al modelo base.

## Capacidades

- Predicción continua de perturbaciones genéticas y construcciones CAR en células individuales (single-cell perturbation prediction).
- Extracción de características transcriptómicas sobre un vocabulario canónico de 20.273 genes HGNC.
- Predicción zero-shot de ediciones genéticas y construcciones CAR no vistas en entrenamiento (36 ediciones y construcciones evaluadas).
- Estratificación clínica sin etiquetas de respuesta, supervivencia y progresión a partir de perfiles basales de pacientes.
- Verificación longitudinal de pacientes emparejados externos (107 pacientes, 461.690 células T).
- Separación de programas metabólico-proliferativos (FOXO1, DNMT3A, PTPN2, RASA2, ZC3H12A) y detección de artefactos de quiescencia por knockout de TCR.
- Procesamiento en una sola pasada (single-pass) con latencia aproximada de 0,71 s y pico de VRAM de 21,75 GiB en RTX A6000 en bfloat16.
- No se documenta soporte de tool calling, function calling ni capacidades de agentes multi-paso; la tarea declarada es `feature-extraction`, no generación de texto general.

## Casos de uso

- Diseño in silico de construcciones CAR-T: el modelo predice el perfil de expresión resultante de una edición o construcción CAR concreta (por ejemplo, sobreexpresión de FOXO1) a partir de un perfil basal y un prior de dominio, permitiendo priorizar candidatos antes de validación experimental.
- Cribado de ediciones genéticas en células T primarias: dado un conjunto de knockouts o activaciones CRISPR, el modelo estima la respuesta transcripcional continua sobre 20.273 genes, útil para separar editores metabólico-proliferativos de artefactos de quiescencia.
- Estratificación clínica de pacientes sin etiquetas: con 632 pacientes basales evaluados, el modelo alcanza 0,688 en respuesta agrupada y 0,603 en respuesta completa ciega, lo que permite clasificar pacientes candidatos a terapia CAR-T a partir de su transcriptoma basal.
- Predicción de supervivencia y progresión: el modelo obtiene Harrell C = 0,812 en landmark ciego de día 35 y 0,609 en PFS de glioblastoma, aplicable a modelos pronósticos multi-enfermedad.
- Monitorización longitudinal de pacientes: con 107 pacientes externos y 461.690 células T, el modelo empareja programas de expresión tempranos y a día 28 (P = 0,0443 y P = 0,0002), útil para seguimiento post-infusión.
- Investigación traslacional en inmunoterapia: la validación en 11 hospitales ciegos (ρ = 0,594) permite usar el modelo como herramienta de análisis en cohortes multicéntricas sin reentrenamiento.
- Análisis de transcriptómica de célula única a gran escala: la inferencia en una sola pasada (0,71 s, 21,75 GiB) facilita el procesamiento de cohortes de millones de células en infraestructura de una sola GPU.

## Benchmarks y rendimiento

| Dominio de evaluacion | Metrica | CAR-CellGemma | Comparadores de referencia |
|---|---|---|---|
| Eje 1: ediciones genéticas y construcciones CAR no vistas (n=96, 19 cohortes holdout) | Top-512 Spearman ρ | 0,415 | Coexpr-SVD 0,369 (P = 2,8 × 10⁻¹⁰, 81,2 % de victorias); Ridge 0,338; GEARS 0,264; Geneformer-V2 0,219; scGPT 0,197 |
| Eje 2: estados de paciente/donante disjuntos (n=96) | Top-512 Spearman ρ | 0,491 | Coexpr-SVD 0,427; CellGemma base 0,138 |
| Eje 3: hospitales clínicos ciegos (n=96, 11 centros no vistos) | Top-512 Spearman ρ | 0,594 | Supera a CellGemma base y Ridge en 11/11 hospitales ciegos |
| Velocidad y memoria de inferencia en una pasada (RTX A6000, bfloat16) | Latencia / VRAM pico | ≈0,71 s / 21,75 GiB | CellGemma base 13,5 s (≈19× más rápido; ρ macro 0,500 frente a 0,128) |
| Ingeniería CAR-T in silico zero-shot (36 ediciones y construcciones) | Replicación multiproducto | 11/12 y 12/12 | Separa potenciadores metabólico-proliferativos (FOXO1, DNMT3A, PTPN2, RASA2, ZC3H12A) y marca artefactos de quiescencia por knockout de TCR |
| Eje 4: estratificación clínica sin etiquetas (632 pacientes basales, 19 modelos) | Respuesta agrupada / CR ciega / PFS GBM | 0,688 / 0,603 / 0,609 | N.º 1 de 19 modelos en respuesta agrupada, CR ciega (0,635 en B-cell/MM) y supervivencia en 4 enfermedades; Harrell C = 0,812 en landmark ciego de día 35 |
| Verificación longitudinal externa emparejada (107 pacientes no vistos, 461.690 células T) | MAE de emparejamiento de 5 programas | P temprano = 0,0443; P día 28 = 0,0002 | Calibración de amplitud con un parámetro (0,466) reduce RMSE temprano a 0,1543 y supera a carry-forward en 6/7 grupos de estudio externos |

## Requisitos de hardware

- VRAM estimada para inferencia: 21,75 GiB de pico en RTX A6000 con bfloat16, según la model card. No se documentan cifras para cuantizaciones de menor precisión.
- GPU recomendadas: RTX A6000 (configuración de referencia). No se especifican otras GPU en la información disponible.
- Cabe en GPU de consumo: no disponible; el pico de 21,75 GiB supera la VRAM de las GPU de consumo habituales (24 GiB en RTX 4090 sería el límite más cercano, sin confirmación del autor).
- Opciones de despliegue: carga programática con `transformers` + `peft` + `safetensors` y el repositorio de código `CAR-CellGemma` (`src/inference/predict_perturbation.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: aproximadamente 0,71 s por pasada en RTX A6000 en bfloat16; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Top-512 Spearman ρ, Eje 1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAR-CellGemma | Adaptador LoRA + cabecera FiLM de 36,1 M sobre cellgemma-e4b | No disponible | 0,415 | Apache 2.0 | Hugging Face (adaptador) + repo GitHub |
| CellGemma base (`google/cellgemma-e4b`) | No disponible | No disponible | 0,138 (Eje 2); 0,128 macro ρ | Apache 2.0 | Hugging Face |
| GEARS | No disponible | No disponible | 0,264 | No disponible | No disponible |
| Geneformer-V2 | No disponible | No disponible | 0,219 | No disponible | No disponible |
| scGPT | No disponible | No disponible | 0,197 | No disponible | No disponible |
| Coexpr-SVD (línea base estadística) | No aplica | No aplica | 0,369 | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el entrenamiento se limita a cohortes humanas de scRNA-seq, por lo que la generalización a otras especies o tejidos no está caracterizada.
- Riesgo de alucinación: al ser un modelo de predicción continua sobre un vocabulario génico fijo, el riesgo se manifiesta como predicciones transcripcionales plausibles pero incorrectas; la model card reporta artefactos de quiescencia en knockouts de TCR que el modelo debe marcar explícitamente.
- Limitaciones de contexto e idioma: solo inglés (`en`); no se especifica longitud de contexto. El vocabulario génico está fijado a 20.273 genes HGNC (máscara biológica limpia de 20.250 genes), lo que restringe la aplicación a genes fuera de ese conjunto.
- Restricciones de licencia: Apache 2.0 en el adaptador y la cabecera; el modelo base `google/cellgemma-e4b` se distribuye por separado bajo su propia licencia Apache 2.0, que debe respetarse al cargarlo.
- Caveats para producción: el repositorio distribuye solo el adaptador, la cabecera FiLM, el tokenizer y el vocabulario génico (aproximadamente 307 MB); es obligatorio descargar el backbone `google/cellgemma-e4b` por separado. La carga requiere código auxiliar del repositorio GitHub (`car_cellgemma_utils_v3_1`) y no se documenta compatibilidad con servidores de inferencia estándar. Los resultados clínicos son de validación retrospectiva en cohortes de investigación, no de uso diagnóstico aprobado.

## Enlaces

- Hugging Face: https://huggingface.co/Rongsong/CAR-CellGemma
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Código y benchmarks: https://github.com/Lings01/CAR-CellGemma
