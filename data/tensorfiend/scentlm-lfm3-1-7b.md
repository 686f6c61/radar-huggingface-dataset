# tensorfiend/ScentLM-LFM3-1.7B

## Resumen

ScentLM-LFM3-1.7B es un artefacto de investigación privado desarrollado por el usuario tensorfiend que explora la transferencia de información olfativa procedente de narices electrónicas (e-nose) hacia un modelo de lenguaje congelado, concretamente LiquidAI/LFM3-1.7B. El modelo no es un LLM entrenado de forma convencional: se compone de un codificador olfativo crudo (Stage 1) y una serie de adaptadores de inyección en capas intermedias (Stage 2) de aproximadamente 13 millones de parámetros, mientras el modelo base LFM3-1.7B permanece íntegramente congelado durante todo el proceso.

El objetivo es evaluar si señales químicas de sensores (patrones de respuesta de e-nose) pueden alinearse con el espacio latente de un transformer de lenguaje y, de ese modo, aprovechar el conocimiento semántico del LLM para tareas de clasificación de escenas, materiales y objetos olorosos. El trabajo se apoya en el dataset cvlab/new-york-smells, compuesto por 6.934 grabaciones de e-nose capturadas en 59 sesiones y 37 localizaciones de Nueva York.

La relevancia de este artefacto es metodológica: documenta un pipeline completo de transferencia de modalidad (encoder olfativo, adaptadores por capa, barrido de capas L0-L12, controles de confusión y evaluación zero-shot) con resultados mixtos. El mejor adaptador (L12) alcanza un 37,7 % de composite en el split object-level, por debajo del 1D-CNN crudo propio (41,1 %) y del COIP CNN de referencia (40,6 %), lo que sugiere que la inyección en el LLM congelado no supera a los baselines clásicos en esta tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de inyección en capas intermedias (mid-layer injection) sobre LiquidAI/LFM3-1.7B congelado (stack tri-híbrido de 24 capas) + encoder olfativo crudo Stage 1 |
| Parametros totales | Modelo base LFM3-1.7B (1.700 M aprox.) + ~13 M de adaptadores entrenables; total efectivo no disponible con precisión |
| Parametros activos | No aplica (no es MoE); el modelo base es un stack tri-híbrido de LiquidAI |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base LFM3-1.7B, valor no especificado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo es un artefacto de investigación olfativa; los idiomas heredados del base no se detallan) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch `.pt` (`stage1_*.pt`, `stage2_obj_L*.pt`, `stage2_session_L*.pt`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El sistema se estructura en dos etapas. La Stage 1 entrena un codificador olfativo crudo que transforma las lecturas de la nariz electrónica en representaciones latentes. La Stage 2 entrena adaptadores ligeros (~13 M de parámetros) que se inyectan en capas intermedias del stack tri-híbrido de 24 capas de LFM3-1.7B, manteniendo el modelo base completamente congelado. Se exploran dos variantes de adaptador: una orientada a la clasificación a nivel de objeto (`stage2_obj_L*.pt`) y otra a nivel de sesión (`stage2_session_L*.pt`), y se realiza un barrido de capas (L0 a L12) para identificar el punto de inyección óptimo, siendo L12 el mejor.

El entrenamiento utiliza el dataset cvlab/new-york-smells (6.934 grabaciones, 59 sesiones, 37 localizaciones de NYC), con splits oficiales `split_objectlevel` (5.868 train / 1.036 test), `split_session` (6.134 / 770) y `split_uniform` (5.868 / 1.036). La evaluación incluye controles de sanidad explícitos: LFM3 solo texto (9,1 % Scene Top-1), ScentLM con olores barajados (20,4 %) y LFM3 con estadísticas serializadas como texto (11,3 %), además de un control de confusión "Env-Only MLP" (83,0 %) que mide cuánto de la señal es atribuible al entorno y no al olor. No se especifica en la información disponible el número de tokens de entrenamiento ni el uso de RLHF/DPO, que en este contexto no aplican al tratarse de un adaptador de modalidad y no de un LLM generativo afinado.

## Capacidades

- Clasificación de escenas a partir de lecturas de e-nose (8 clases), con Top-1 del 93,4 % en el split object-level para el adaptador L12.
- Clasificación balanceada de materiales (51 clases) y objetos (49 clases) a partir de señales olfativas, con 7,0 % y 12,8 % respectivamente en el mejor caso.
- Transferencia semántica zero-shot a atributos estrictamente retenidos: `indoor`, `material_state` (biótico/abiótico), `material_composition` (6 clases) y `material_form` (12 clases), con ganancias de hasta +7,1 pp sobre el control de olores barajados en `material_state`.
- Aprovechamiento del conocimiento semántico del LLM congelado para enriquecer representaciones olfativas mediante inyección en capas intermedias.
- Evaluación de robustez frente a deriva de sensores mediante el split `split_session` (días no vistos).
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio; el artefacto es un sistema de clasificación olfativa, no un asistente conversacional.

## Casos de uso

- Investigación en percepción multimodal: servir como banco de pruebas reproducible para estudiar si un LLM congelado puede actuar como "ancla semántica" de una modalidad química, comparando inyección en capas L0-L12 frente a baselines clásicos.
- Clasificación de entornos urbanos por olor: desplegar el codificador Stage 1 junto con el adaptador L12 para etiquetar escenas (calle, parque, interior) a partir de lecturas de e-nose en estudios de calidad ambiental, aprovechando el 93,4 % de Top-1 en escenas.
- Monitorización de materiales en espacios públicos: usar la clasificación de materiales (metal, polímero, natural, cerámica) para inferir la composición dominante del entorno a partir de patrones olfativos, con la cautela de que la balanced accuracy es baja (7,0 %).
- Detección de deriva de sensores: emplear el split `split_session` como protocolo de validación para evaluar la degradación de un sistema olfativo cuando cambian las condiciones de captura entre días, un paso previo imprescindible antes de cualquier despliegue real.
- Reproducción de experimentos de neurociencia computacional: reutilizar los checkpoints, configuraciones YAML y dumps JSON/NPZ para replicar el barrido de capas y los controles de confusión en otros datasets de e-nose.
- Estudio de transferencia zero-shot de atributos: usar los adaptadores para probar si propiedades semánticas no vistas (biótico/abiótico, forma del material) emergen de la combinación olor + LLM, con resultados modestos pero medibles (+7,1 pp en `material_state`).
- Docencia y divulgación: los diagramas Draw.io, figuras y tablas del repositorio sirven como material didáctico sobre inyección de modalidades en modelos de lenguaje congelados.

## Benchmarks y rendimiento

Resultados en `cvlab/new-york-smells`, split `split_objectlevel` (Scene = Top-1; Material y Object = Balanced Accuracy):

| Modelo | Grupo | Scene Top-1 (%) | Material Bal. Acc (%) | Object Bal. Acc (%) | Composite (%) |
|---|---|---|---|---|---|
| Chance (oficial) | Referencia | 12,5 | 2,0 | 2,0 | 5,5 |
| COIP Smellprint (paper) | Paper oficial | 32,7 | 5,0 | 4,8 | 14,2 |
| COIP CNN Raw (paper) | Paper oficial | 93,2 | 10,1 | 18,4 | 40,6 |
| COIP Transformer Raw (paper) | Paper oficial | 87,4 | 14,5 | 16,1 | 39,3 |
| Smellprint MLP (propio) | Clásico/crudo | 52,9 | 5,1 | 7,9 | 22,0 |
| Env-Only MLP (confounder) | Control de sanidad | 83,0 | 5,4 | 12,5 | 33,6 |
| Raw 1D-CNN (propio) | Clásico/crudo | 93,9 | 10,8 | 18,7 | 41,1 |
| Raw Transformer (propio) | Clásico/crudo | 92,6 | 8,5 | 14,9 | 38,6 |
| COIP Transformer Probe (repro) | Paper oficial | 90,4 | 15,1 | 15,1 | 40,2 |
| Frozen LFM3 Text-Only | Control de sanidad | 9,1 | 2,3 | 2,0 | 4,5 |
| ScentLM Shuffled-Smell | Control de sanidad | 20,4 | 2,4 | 1,7 | 8,2 |
| LFM3 Serialized-Stats Text | Control de sanidad | 11,3 | 3,3 | 0,0 | 4,9 |
| ScentLM L0 (soft-prompt) | Scent transfer | 93,4 | 8,7 | 10,2 | 37,5 |
| **ScentLM L12 (propio, LFM3 congelado)** | Scent transfer | **93,4** | **7,0** | **12,8** | **37,7** |

Generalización dura ante deriva de sensores (`split_session`, días no vistos):

| Modelo | Scene Top-1 (%) | Material Bal. Acc (%) | Object Bal. Acc (%) | Composite (%) |
|---|---|---|---|---|
| Smellprint MLP | 41,7 | 3,6 | 6,1 | 17,1 |
| Env-Only MLP (confounder) | 26,4 | 5,6 | 3,5 | 11,8 |
| Raw 1D-CNN | 37,4 | 2,8 | 3,7 | 14,6 |
| Raw Transformer | 36,6 | 2,7 | 4,3 | 14,6 |
| **ScentLM L12 (propio, LFM3 congelado)** | 33,9 | 2,7 | 2,4 | 13,0 |
| ScentLM Shuffled-Smell | 30,7 | 3,3 | 2,9 | 12,3 |

Transferencia semántica zero-shot (mejor capa L=12, atributos retenidos):

| Atributo retenido | Clases | Chance Bal. (%) | Text-Only Bal. (%) | Shuffled Bal. (%) | ScentLM Real Bal. (%) | Ganancia vs. shuffled |
|---|---|---|---|---|---|---|
| `indoor` | 2 | 50,0 | 50,0 | 50,4 | 50,4 | +0,0 pp |
| `material_state` | 2 | 50,0 | 50,0 | 50,8 | 57,9 | +7,1 pp |
| `material_composition` | 6 | 16,7 | 16,7 | 14,2 | 18,7 | +4,4 pp |
| `material_form` | 12 | 8,3 | 8,3 | 7,1 | 9,8 | +2,7 pp |

## Requisitos de hardware

- El repositorio ocupa 0,8 GB y contiene únicamente los checkpoints de adaptadores (~13 M de parámetros) y el encoder Stage 1, no los pesos del modelo base LFM3-1.7B.
- Para inferencia completa es necesario descargar aparte LiquidAI/LFM3-1.7B (1.700 M de parámetros); la VRAM estimada para el modelo base en FP16 ronda los 3,4-4 GB, más el encoder y los adaptadores.
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente para el modelo base en FP16; una A100 o H100 no son necesarias por tamaño, aunque pueden mejorar el throughput en evaluación por lotes.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más en FP16; con cuantización a 8 bits cabría en 6 GB, aunque no se documentan formatos GGUF ni cuantizaciones oficiales.
- Opciones de despliegue: al ser un artefacto de investigación con checkpoints `.pt` y código propio, el despliegue típico es PyTorch nativo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. El modelo base LFM3-1.7B sí puede servirse con frameworks estándar, pero los adaptadores requieren integrar el código de inyección.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Composite object-level (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScentLM L12 (este) | 1.700 M + ~13 M adaptadores | No disponible | 37,7 | MIT | Hugging Face (repo de investigación) |
| COIP CNN Raw (paper) | No disponible | No disponible | 40,6 | No disponible | Referencia bibliográfica |
| Raw 1D-CNN (propio) | No disponible (red convolucional ligera) | No aplica | 41,1 | No disponible | Incluido en el repo como baseline |
| COIP Transformer Probe (repro) | No disponible | No disponible | 40,2 | No disponible | Reproducción en el repo |

No se dispone de comparación con otros LLM multimodales de tamaño similar (p. ej. variantes con adaptadores de visión) porque el artefacto es específico de olfacción y no publica métricas en tareas de lenguaje general.

## Limitaciones y advertencias

- Rendimiento inferior a baselines clásicos: el composite de ScentLM L12 (37,7 %) queda por debajo del Raw 1D-CNN propio (41,1 %) y del COIP CNN de referencia (40,6 %), lo que cuestiona la ventaja de la inyección en el LLM congelado para esta tarea.
- La balanced accuracy en materiales (7,0 %) y objetos (12,8 %) es muy baja en términos absolutos, apenas por encima del azar en varias clases; no es apto para producción en clasificación fina.
- En el split de deriva de sensores (`split_session`), ScentLM L12 (13,0 %) queda por debajo del Smellprint MLP (17,1 %) y del Raw 1D-CNN (14,6 %), y muy cerca del control de olores barajados (12,3 %), lo que sugiere escasa generalización real más allá del entorno.
- El control "Env-Only MLP" alcanza un 83,0 % en Scene Top-1, indicando que gran parte de la señal de escena podría explicarse por el entorno de captura y no por el olor; esto es un riesgo de confusión importante.
- La transferencia zero-shot solo muestra ganancias claras en `material_state` (+7,1 pp); en `indoor` la ganancia es nula (+0,0 pp), lo que limita las afirmaciones sobre capacidad semántica general.
- Repositorio privado de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay garantía de mantenimiento, soporte ni estabilidad de la API.
- Licencia MIT declarada, pero al depender del modelo base LiquidAI/LFM3-1.7B conviene verificar los términos de uso comercial de dicho modelo base antes de cualquier despliegue.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación en el sentido generativo, porque el artefacto no es un modelo de generación de texto; los riesgos se centran en sobreajuste al entorno de captura y en la baja calidad de las etiquetas finas.
- El dataset procede de 37 localizaciones de Nueva York; la validez fuera de ese contexto geográfico y de ese hardware de e-nose no está demostrada.

## Enlaces

- Hugging Face: https://huggingface.co/tensorfiend/ScentLM-LFM3-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset: https://huggingface.co/datasets/cvlab/new-york-smells
- Paper de referencia COIP (citado en la model card, sin URL explícita en la información disponible): no disponible
- Blog, repositorio de código y demos: no disponibles en la información proporcionada
