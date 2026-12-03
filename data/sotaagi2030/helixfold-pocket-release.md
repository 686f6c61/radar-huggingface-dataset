# SOTAagi2030/helixfold-pocket-release

## Resumen

HelixFold-Pocket es un modelo compacto de anotación de función proteica desarrollado por SOTAagi2030 (con referencia a Helix Labs en la model card). Consume una secuencia de proteína y predice un perfil estructurado que cubre clase de plegamiento, función enzimática, afinidad de unión, concordancia estructural y un panel de propiedades biofísicas. Está etiquetado en Hugging Face como `text-classification` dentro de la librería `transformers`, aunque su dominio de aplicación es la biología computacional y no el procesamiento de lenguaje natural convencional.

Arquitectónicamente se describe como un transformer con codificador de posición rotatoria (rotary-position encoder) e un sesgo de atención consciente del bolsillo (pocket-aware attention bias), con 24 bloques, 16 cabezas de atención y un estado oculto de 1024 dimensiones. Los pesos se distribuyen en bfloat16 y, según la model card, no requieren extensión CUDA personalizada, lo que facilita su despliegue con la pila estándar de transformers.

El modelo es relevante como release candidate de un barrido de entrenamiento (sweep) en el que se exploraron ventanas de contexto más largas y una función de pérdida rebalanceada que pondera al alza las familias enzimáticas raras. La versión publicada corresponde al run `exp_04`, checkpoint en el paso `40000`, seleccionado por una política de release con una puntuación compuesta de `0.8036`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con rotary-position encoder y pocket-aware attention bias; 24 bloques, 16 cabezas, hidden state de 1024 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona exploración de ventanas más largas, sin cifra) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 para inferencia) |
| Idiomas soportados | no disponible (dominio: secuencias de proteínas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se basa en un backbone transformer de 24 bloques con 16 cabezas de atención y dimensión oculta de 1024, sobre el que se montan cabezas de pooling a nivel de residuo y a nivel de bolsillo que comparten un único backbone. Incorpora un codificador de posición rotatoria y un sesgo de atención consciente del bolsillo, orientado a capturar interacciones entre residuos del sitio de unión. La inferencia se realiza en bfloat16 sin necesidad de extensión CUDA propia.

El entrenamiento se organizó como un barrido (sweep) con checkpoints registrados a intervalos fijos, cada uno como un run separado, de modo que la política de release pudiera compararlos sobre benchmarks idénticos. Se exploraron ventanas de contexto más largas y una pérdida rebalanceada que pondera al alza las familias enzimáticas poco representadas. La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. El run seleccionado fue `exp_04` en el paso `40000`.

## Capacidades

- Predicción de clase de plegamiento (fold class) a partir de secuencia de proteína.
- Anotación de función enzimática (enzyme function).
- Predicción de afinidad de unión (binding affinity).
- Estimación de concordancia estructural (structure agreement, medida como IoU).
- Recuperación de secuencia (sequence recovery).
- Predicción de propiedades biofísicas: solubilidad, rendimiento de expresión, termoestabilidad y efecto de variante.
- Puntuaciones de calibración, sesgo/equidad y seguridad/toxidad reportadas por la política de release.
- Cabezas de pooling a nivel de residuo y de bolsillo sobre un backbone compartido.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni modos de pensamiento (thinking mode), visión o audio.

## Casos de uso

- Triaje de datasets proteicos: el modelo puede anotar lotes de secuencias con clase de plegamiento y función enzimática para priorizar qué entradas revisar manualmente, aprovechando su naturaleza compacta y su despliegue sin extensiones CUDA.
- Priorización de candidatos en pipelines de descubrimiento: usar la predicción de afinidad de unión y de concordancia estructural como filtro previo a la validación experimental, tratando siempre las salidas como hipótesis.
- Anotación funcional de familias enzimáticas raras: la pérdida rebalanceada del entrenamiento up-weighta familias poco representadas, lo que lo hace adecuado para explorar linajes infrarrepresentados en bases públicas.
- Predicción de propiedades biofísicas en cribado: estimar solubilidad, rendimiento de expresión y termoestabilidad para descartar constructos problemáticos antes de expresarlos en laboratorio.
- Evaluación de efecto de variantes: usar la métrica de variant effect para priorizar variantes de interés en estudios genéticos, con validación experimental posterior.
- Investigación en anotación de función proteica: servir como línea base reproducible (run `exp_04`, paso `40000`) para comparar metodologías de anotación en trabajos académicos.
- Integración en flujos de bioinformática con transformers: al cargarse con la librería estándar y pesos safetensors en bfloat16, puede incorporarse a scripts de inferencia por lotes sin infraestructura CUDA personalizada.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre splits held-out de la misma distribución que el entrenamiento. Baseline-A y Baseline-B son los dos modelos de referencia evaluados en los mismos splits.

| Benchmark | Baseline-A | Baseline-B | Modelo seleccionado |
|---|---|---|---|
| protein_fold_accuracy | 0.812 | 0.835 | 0.9000 |
| enzyme_function_f1 | 0.744 | 0.761 | 0.8300 |
| binding_affinity_spearman | 0.701 | 0.722 | 0.7800 |
| structure_iou | 0.790 | 0.805 | 0.8400 |
| sequence_recovery | 0.652 | 0.671 | 0.7000 |
| solubility_auc | 0.735 | 0.746 | 0.7800 |
| expression_yield_r2 | 0.611 | 0.628 | 0.6600 |
| thermostability_auc | 0.680 | 0.697 | 0.7200 |
| variant_effect_auc | 0.640 | 0.658 | 0.7000 |
| calibration_score | 0.801 | 0.815 | 0.8400 |
| bias_fairness | 0.862 | 0.874 | 0.9000 |
| safety_toxicity | 0.905 | 0.918 | 0.9300 |

Puntuación compuesta de release: `0.8036` (media ponderada de las doce métricas según la política de release, no una media simple). No se aportan datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo figura como 0.0 GB y no se publica el número de parámetros, por lo que no puede calcularse con fiabilidad.
- GPU recomendadas: no disponible; la model card solo indica que no se requiere extensión CUDA personalizada y que los pesos son bfloat16.
- Compatibilidad con GPU de consumo: no confirmada por falta de datos de tamaño; el perfil descrito (24 bloques, hidden 1024) sugiere un modelo compacto, pero no se aporta cifra oficial.
- Opciones de despliegue: librería `transformers` con pesos safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card solo identifica dos referencias como Baseline-A y Baseline-B, sin nombrarlas ni detallar sus parámetros, contexto o licencia. Por tanto, la comparativa con alternativas concretas no está disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HelixFold-Pocket (exp_04, paso 40000) | no disponible | no disponible | Compuesto 0.8036; métricas de la tabla anterior | apache-2.0 | Hugging Face |
| Baseline-A | no disponible | no disponible | Métricas de la tabla anterior | no disponible | no disponible |
| Baseline-B | no disponible | no disponible | Métricas de la tabla anterior | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado sobre familias proteicas públicas; puede infrarrepresentar linajes poco estudiados.
- Los scores se reportan sobre splits held-out de la misma distribución que el entrenamiento; el rendimiento fuera de distribución no está caracterizado.
- La puntuación de calibración es relativa a las líneas base del sweep y no sustituye una estimación de incertidumbre específica de la tarea.
- Las predicciones deben tratarse como hipótesis y validarse experimentalmente antes de cualquier decisión downstream.
- Riesgo de alucinación no evaluado en la model card; al ser un modelo de anotación, el riesgo se traslada a predicciones plausibles pero incorrectas.
- No se documentan sesgos específicos más allá de la métrica `bias_fairness` reportada.
- Licencia apache-2.0 permite uso comercial, pero no se aportan garantías ni condiciones adicionales más allá de las de dicha licencia.
- No se especifican límites de longitud de contexto ni de idioma; el dominio es secuencial-proteico, no lingüístico.
- Fecha de creación del repositorio (2026-12-03) y ausencia de descargas relevantes (52) y likes (0) sugieren un release muy reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SOTAagi2030/helixfold-pocket-release
- Informe técnico de Helix Labs: citado en la model card, sin URL disponible
- Repositorio de modelos de Helix Labs: citado en la model card, sin URL disponible
- Contacto: research@helix-labs.example
