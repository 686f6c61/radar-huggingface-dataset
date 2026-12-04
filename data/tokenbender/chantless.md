# TokenBender/Chantless

## Resumen

Chantless es un marco de compresión de modelos de lenguaje desarrollado por TokenBender (Deus Experiments) que extrae capacidades de modelos congelados sin entrenar sus pesos. En lugar de preservar la mayor parte posible del modelo bajo una restricción de tamaño, emplea algoritmos de búsqueda para atribuir qué componentes contribuyen realmente a una capacidad concreta y los abstrae de forma que la capacidad extraída siga siendo desplegable y adaptable de manera independiente.

El repositorio aloja mallas (masks) de extracción verificadas en formato JSON puro (entre 6,4 y 52,8 KB, sin floats entrenados) para modelos como Gemma 4 E2B, Qwen3.5-4B, Qwen3-4B, Inkling-2-Mini (MoE con bucles de 26,4B) y Qwen3.8-27B, además de detectores especializados de texto generado por IA derivados de Gemma 4 E2B y Qwen3.5-0.8B. El mecanismo consiste en identificar un pequeño conjunto de neuronas de capas tardías que se desactivan, lo que añade cero bytes al archivo resultante.

La relevancia actual reside en que permite obtener especialistas funcionales (por ejemplo, un detector de texto IA de 200 MB o 930 MB) a partir de checkpoints fuente de 3 a 10 GB, con retención declarada del 99,76 % en decisiones de examen y sin necesidad de reentrenar pesos. El modelo base de mayor tamaño indexado en el repositorio contiene 1.834.765.603 parámetros según los safetensors, y el repositorio ocupa 17,5 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelos base subyacentes: Gemma 4 E2B, Qwen3.5-4B, Qwen3-4B, Inkling-2-Mini MoE con bucles, Qwen3.8-27B, Qwen3.5-0.8B) |
| Parametros totales | 1.834.765.603 (dato real de safetensors del repositorio) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (BF16, IQ1_S como referencia de comparacion, cortes Q4 en el detector de 200 MB); mallas JSON de extraccion |
| Idiomas soportados | No disponible |
| Licencia | chantless-mixed-open-research (license: other) |
| Formato de pesos | safetensors, GGUF, JSON (mallas `chantless.mask/v3`) |

## Arquitectura y entrenamiento

Chantless no entrena pesos nuevos: opera sobre checkpoints congelados y aplica búsqueda algorítmica para localizar el subconjunto de neuronas de capas tardías cuya desactivación preserva una capacidad objetivo. La extracción se materializa en mallas JSON (`chantless.mask/v3`) que se compilan en GGUFs deterministas e idénticos byte a byte (SHA256 exacto) mediante la CLI `chantless build`, construida sobre una versión fijada de llama.cpp (`afe77e18`). El flujo de trabajo parte de un lote pequeño de hasta 25 errores reales del modelo y decide qué neuronas apagar, sin escribir nuevos valores float.

El repositorio incluye checkpoints fuente afinados en BF16 sobre 842.301 documentos de WildOutlines para los detectores de texto IA (Gemma 4 E2B y Qwen3.5-0.8B), con resultados retenidos del 98,54 % y 98,39 % sobre WildOutlines AI respectivamente. La variante "Apprentice" añade una capa de conmutación de cero bytes (por ejemplo, 3.569 de 96.768 neuronas apagadas en Gemma 4 E2B), que mejora el rendimiento en pasajes frescos de 8/25 a 18/25 sin marcar falsos positivos humanos. El proyecto incluye recibos de evaluación auditados (`claim_ledger.json`) y compuertas de examen (`gate_exam.json`).

## Capacidades

- Extracción de capacidades de modelos congelados sin entrenamiento de pesos, con mallas de tamaño entre 6,4 y 52,8 KB.
- Detección de texto generado por IA (AI-text-detection) con especialistas extraídos de 200 MB, 396 MB y 930 MB.
- Compilación determinista de mallas a GGUF con verificación SHA256 exacta.
- Soporte de conmutación "Apprentice" de cero bytes para adaptar el especialista a dominios nuevos.
- Compatibilidad con llama.cpp y endpoints compatibles (tag `endpoints_compatible`).
- Flujo CLI con `chantless mask pull` y `chantless build` para reconstruir especialistas desde pesos base abiertos.
- Soporte de cuantización GGUF e imatrix (tag `imatrix`).
- Capacidad conversacional declarada en los tags del repositorio.

## Casos de uso

- Detección de texto generado por IA en plataformas editoriales: usar `detector-200mb-combo.gguf` (200,30 MB) con AUROC de 0,98 en TextSight y 85,71 % de detección AI a 2,66 % de FPR para filtrar envíos sospechosos en tiempo real.
- Moderación de contenido en foros y redes: desplegar el especialista de 396,45 MB con 98,09 % de retención en WildOutlines y 1,83 % de falsos positivos, ejecutable en CPU vía llama.cpp sin GPU dedicada.
- Auditoría académica de integridad: emplear el detector Gemma 4 E2B de 930,97 MB con retención del 99,76 % (50.944/51.066 decisiones correctas) sobre corpus de exámenes y trabajos.
- Investigación en compresión de modelos: reproducir mallas desde el repositorio y medir la retención de capacidad con la CLI `chantless build` sobre checkpoints BF16 fijados.
- Despliegue en entornos con restricciones de almacenamiento: sustituir un checkpoint fuente de 3,01 GB por un especialista de 200,30 MB con sobrecoste de cero bytes en la capa Apprentice.
- Integración en pipelines de clasificación por lotes: usar los GGUFs deterministas con hashes SHA256 verificables para garantizar reproducibilidad en producción.
- Adaptación rápida a nuevos dominios: aportar hasta 25 errores reales y generar una máscara Apprentice que ajuste el especialista sin reentrenar pesos.

## Benchmarks y rendimiento

| Artefacto | Tamano | Resultado retenido |
|---|---|---|
| `gemma4-e2b-detector-mask10.gguf` | 930,97 MB (10 %) | 99,76 % retención (50.944/51.066); 98,53 % WO AI; 57,98 % Beemo AI |
| `gemma4-e2b-detector-mask10-apprentice-i1.gguf` | 930,97 MB (+0 B) | 3.569/96.768 neuronas off; 8/25 → 18/25 pasajes frescos; 0 falsos humanos |
| `detector-bf16.gguf` (Qwen3.5-0.8B) | 1.516,74 MB | 98,39 % / 1,89 % WO (48.869 docs); 48,38 % / 12,59 % Beemo (4.549 docs) |
| `detector-cls396.gguf` | 396,45 MB | 98,09 % / 1,83 % WO; 50,66 % / 14,04 % Beemo |
| `detector-200mb-q4cut50.gguf` | 200,30 MB | 50,4 % / 14,2 % Beemo |
| `detector-200mb-combo.gguf` | 200,30 MB (+0 B) | 46,01 % / 13,05 % Beemo; TextSight AUROC 0,98; 85,71 % AI / 2,66 % FPR |
| `Gemma 4 E2B` ClsBench (mask) | 928,7 MB (9,97 %) | 99,21 % (+49,78 pts vs IQ1_S); 15/60 no vistos |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los especialistas de 200,30 MB y 396,45 MB son aptos para CPU y GPU de gama baja; el detector de 930,97 MB requiere aproximadamente 1 GB en BF16.
- GPU recomendadas: no disponible; el pipeline usa llama.cpp con backend configurable (`--backend auto`).
- Cabe en GPU de consumo: sí, los especialistas de 200-930 MB caben en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU.
- Opciones de despliegue: llama.cpp (versión fijada `afe77e18`), endpoints compatibles; CLI `chantless` para construcción de mallas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chantless (este repo) | 1.834.765.603 (base) | No disponible | Extracción por mallas sin entrenamiento | chantless-mixed-open-research | Hugging Face + GitHub |
| Gemma 4 E2B (base) | No disponible | No disponible | Transformer denso | No disponible | Pesos abiertos |
| Qwen3.5-0.8B (base) | No disponible | No disponible | Transformer denso | No disponible | Pesos abiertos |
| IQ1_S (referencia de cuantización) | No disponible | No disponible | Cuantización extrema | No disponible | llama.cpp |

La comparación directa con modelos de detección de texto IA (por ejemplo, clasificadores dedicados) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El detector Gemma 4 E2B pasa la no inferioridad agrupada (50.944/51.066) pero Beemo por sí solo queda fuera del margen de dos puntos (`receipts/gemma4-e2b-detector/gate_exam.json`).
- El especialista de 200 MB (`detector-200mb-q4cut50.gguf`) cae a 50,4 % en Beemo, muy por debajo del detector completo.
- La licencia `chantless-mixed-open-research` es de tipo "other"; no se detallan restricciones de uso comercial en la información disponible.
- Los idiomas soportados no están declarados; el rendimiento multilingüe es desconocido.
- Riesgo de alucinación y sesgos: no documentado en la información proporcionada.
- La reproducibilidad depende de la versión fijada de llama.cpp (`afe77e18`) y de los hashes SHA256 del `manifest.json`; cualquier desviación invalida la compilación determinista.
- El flujo requiere clonar el repositorio, compilar la toolchain y disponer de los checkpoints BF16 base, lo que añade complejidad operativa frente a un GGUF convencional.
- El repositorio ocupa 17,5 GB, mayoritariamente por los checkpoints fuente en BF16.

## Enlaces

- Hugging Face: https://huggingface.co/TokenBender/Chantless
- Anuncio de investigación: https://deusexperiments.com/research/how-do-models-lose-weight-without-crying/
- Código y CLI en GitHub: https://github.com/DeusExperiments/chantless
- Mallas en GitHub: https://github.com/DeusExperiments/chantless/tree/main/masks
- Manifiesto del repositorio: https://huggingface.co/TokenBender/Chantless/blob/main/manifest.json
