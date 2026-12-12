# TimeLordRaps/cellsim

## Resumen

CellSim es un simulador de células virtuales basado en embeddings que se construye extrayendo un operador de red reguladora génica a partir de los embeddings de tokens congelados de `google/cellgemma-e4b`. No implica actualizaciones por gradiente ni datos curados de signos de regulones: el operador se compila en un bloque transformer exacto que implementa una actualización contractiva ψ ← u₀ + Aψ, verificado contra su especificación NumPy con un error de ~10⁻⁷ antes de consultar cualquier puntuación biológica. Lo desarrolla TimeLordRaps y se distribuye como artefacto de simulación (operador, bloque PyTorch, panel de genes y configuración) bajo licencia Apache 2.0.

El modelo aborda la predicción de perturbaciones genéticas (knockdown) en líneas celulares, un problema central en biología computacional. En lugar de generar texto biológico mediante el LLM base, CellSim materializa la dinámica de la red en pesos: el operador A de 383×383 se deriva de similitudes coseno entre embeddings de tokens de genes y se ejecuta como un bloque transformer determinista. La validación se realiza sobre datos CRISPRi medidos en K562 (PIE Replogle), con correlaciones de +0.6084 en validación externa y +0.578 en comparación justa con CellGemma stock.

La relevancia actual reside en su enfoque de "simulación en pesos": demuestra que la geometría de los embeddings de un modelo biológico preentrenado contiene señal reguladora utilizable sin reentrenamiento, y que dicha señal transfiere (aunque débilmente) a otras líneas celulares como HepG2, Jurkat y RPE1 mediante un eje de signo derivado del primer componente principal de la nube de embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque transformer exacto (`ExactTransitionBlock`) que implementa una actualización contractiva ψ ← u₀ + Aψ; operador A derivado de embeddings de tokens |
| Parametros totales | No disponible (el artefacto es un operador de 383×383 y un bloque transformer; no se reporta recuento de parámetros del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el panel es de 383 genes; el modelo base CellGemma-e4b recomienda `max_new_tokens=8192` según su model card) |
| Tipos de cuantizacion | No disponible (operador en float64, bloque en PyTorch state dict) |
| Idiomas soportados | No disponible (modelo de dominio biológico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | `cellsim_operator.npy` (NumPy float64), `cellsim_block.pt` (PyTorch state dict), `panel.json`, `config.json` |

## Arquitectura y entrenamiento

CellSim no entrena un modelo en el sentido convencional: construye un operador lineal A de 383×383 a partir de los embeddings de tokens congelados de CellGemma-e4b. Para cada gen del panel (top-400 expresados en K562 según medias control de PIE Replogle, de los cuales 383 tokenizan atómicamente en el vocabulario de CellGemma), se calculan sus k=8 vecinos más cercanos por similitud coseno de embeddings, con peso w = cos(eⱼ, eᵢ) − b, donde b es la similitud mediana por pares y solo se conservan pesos positivos. El operador resultante es A = (1−d)I + gW con decaimiento d=0.45 y ganancia g=0.05, reescalado para que el tope espectral 0.8 se cumpla exactamente (norma realizada 0.612).

El operador se compila en un bloque transformer exacto donde la normalización, el sesgo de activación y la suma residual se cancelan algebraicamente, de modo que un bloque equivale a una actualización contractiva. La compilación es fail-closed: un bloque no certificado no produce salida biológica. El knockdown se modela con un shock u₀ = 1 (vector de unos) con la coordenada del gen objetivo a 0, y el delta predicho es la diferencia de punto fijo tras 100 pasos compilados. La validación de trazabilidad reporta un error absoluto máximo de 1.67×10⁻⁷ sobre réplicas de 5 pasos, frente a una especificación de error relativo < 10⁻².

## Capacidades

- Predicción de deltas de expresión génica ante knockdown (CRISPRi) en un panel de 383 genes.
- Simulación determinista de la dinámica de red reguladora mediante punto fijo contractivo (100 pasos compilados).
- Transferencia cross-line con el operador PC1-signed: K562 +0.167, HepG2 +0.122, Jurkat +0.145, RPE1 +0.045 (media Pearson excluyendo el target).
- Recuperación de familias génicas conocidas: los vecinos top de embedding recuperan familias génicas a 6× la tasa base del panel (39% vs 6%).
- Ejecución en CPU mediante resolvente NumPy, sin GPU ni llamadas a API.
- No soporta tool calling, agentes, multi-step reasoning lingüístico ni capacidades multilingües: es un artefacto de simulación biológica, no un modelo generativo de texto.
- No captura el régimen de sobreexpresión (Norman CRISPRa resulta nulo en todos los paneles evaluados).

## Casos de uso

- Predicción de efectos de knockdown en cribados CRISPRi: dado un gen objetivo, el modelo calcula el delta de expresión en el panel de 383 genes mediante 100 pasos compilados, útil para priorizar dianas antes de experimentos húmedos.
- Validación cruzada de líneas celulares: el operador PC1-signed permite estimar tendencias en HepG2, Jurkat y RPE1 a partir de datos K562, adecuado para exploración temprana en líneas sin datos propios.
- Análisis de familias génicas: los vecinos de embedding recuperan familias conocidas a 6× la tasa base, lo que sirve para anotación funcional exploratoria y generación de hipótesis.
- Integración en pipelines de biología computacional en CPU: al ejecutarse con NumPy sin GPU, puede incorporarse en flujos de análisis por lotes o en entornos sin acelerador.
- Reproducibilidad de experimentos in silico: el artefacto incluye operador, bloque, panel y configuración, lo que permite replicar exactamente las predicciones y auditar el error de compilación (1.67×10⁻⁷).
- Estudio de la geometría de embeddings biológicos: el operador derivado de CellGemma-e4b sirve como caso de estudio de "simulación en pesos" para investigar qué señal reguladora contiene un LLM biológico preentrenado.
- Control negativo y evaluación metodológica: los controles negativos incluidos (Gaussian aleatorio, etiquetas barajadas) permiten usar CellSim como referencia para calibrar pipelines de predicción de perturbaciones.

## Benchmarks y rendimiento

| Evaluacion | CellSim | Baseline |
|---|---|---|
| Validación externa (138 knockdowns, 383 genes) | +0.6084 | — |
| Evaluación held-out (hiperparámetros ajustados en mitad disjunta, 69 knockdowns) | +0.599 | mean-shift +0.239 |
| Comparación justa mismo split (138 knockdowns, 354 genes, coordenadas idénticas) | +0.578 | CellGemma stock +0.352 (límite 512 tokens), mean-shift +0.254 |

| Operador (target-excluded, K562, 138 knockdowns) | Embeddings reales | Gaussiano aleatorio | Etiquetas barajadas |
|---|---|---|---|
| Unsigned, denso | +0.091 | −0.001 | −0.028 |
| PC1-signed, denso | +0.167 | −0.004 | −0.001 |

| Panel | Operador | K562 | HepG2 | Jurkat | RPE1 | Norman CRISPRa (n) |
|---|---|---|---|---|---|---|
| atomic383 (distribuido) | PC1-signed | +0.167 | +0.122 | +0.145 | +0.045 | no evaluado |
| atomic383 (distribuido) | unsigned | +0.055 | −0.051 | −0.016 | −0.143 | no evaluado |
| pooled400 | PC1-signed | +0.146 | +0.093 | +0.101 | +0.029 | no evaluado |
| union428 | PC1-signed | +0.142 | +0.093 | +0.088 | +0.032 | −0.043 (9) |
| pooled2000 | PC1-signed | +0.024 | +0.014 | +0.013 | +0.005 | +0.022 (9) |

Nota: la correlación de perfil completo está dominada por la coordenada del target knockdown (un operador solo diagonal sin aristas puntúa +0.607), por lo que las cifras honestas de señal downstream excluyen el target. El baseline stock de CellGemma usa T=0.7, una muestra y límite de 512 tokens; la configuración de 8192 tokens recomendada por Google no se ejecutó.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto distribuido (0.0 GB) se ejecuta en CPU con NumPy y PyTorch sin GPU.
- GPU recomendadas: no aplica para el artefacto CellSim; el modelo base CellGemma-e4b requeriría GPU para generación, pero CellSim no ejecuta el LLM.
- Cabe en cualquier CPU consumer: el resolvente NumPy y el bloque de 383×383 no requieren acelerador.
- Opciones de despliegue: Python con NumPy y PyTorch, mediante `cellgemma_plus.virtual_cell` (repositorio GitHub `TimeLordRaps/cellgemma-plus`).
- Latencia y throughput: no disponibles; el coste es el de 100 pasos compilados sobre un operador de 383×383, trivial en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CellSim | Operador 383×383 + bloque | Panel de 383 genes | Simulación en pesos desde embeddings de CellGemma-e4b | Apache 2.0 | Hugging Face + GitHub |
| CellGemma-e4b (stock) | No disponible | `max_new_tokens=8192` recomendado | LLM biológico generativo | No disponible en la información | Hugging Face (google/cellgemma-e4b) |
| Mean-shift (baseline) | No aplica | No aplica | Predicción por desplazamiento medio | No aplica | Baseline interno |

No se dispone de otros modelos comparables de simulación de perturbaciones en la información proporcionada.

## Limitaciones y advertencias

- El panel top-400 expresados es donde la señal es más fuerte; ampliarlo a 2000 genes diluye la señal (K562 cae a +0.024).
- Las aristas unsigned (proximidad de embedding sin signo de activación/represión) no transfieren entre líneas y pueden ser negativas fuera de K562 (RPE1 −0.143).
- La transferencia cross-line con signo PC1 es real pero débil fuera de K562 (RPE1 solo +0.045).
- El régimen de sobreexpresión (Norman CRISPRa) no se captura: resulta nulo en todos los paneles, con solo 9 perturbaciones evaluables.
- La correlación de perfil completo está dominada por la coordenada del target; las cifras honestas deben excluir el target.
- El baseline stock de CellGemma está limitado a 512 tokens y puede subestimar su mejor caso.
- La compilación es fail-closed: un bloque no certificado no produce salida biológica, lo que puede bloquear el uso si falla la verificación.
- Riesgo de alucinación biológica: el operador es una aproximación lineal de una dinámica no lineal; no sustituye validación experimental.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base CellGemma-e4b tiene su propia licencia que debe verificarse por separado.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/TimeLordRaps/cellsim
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Repositorio GitHub (motor de inferencia + paper): https://github.com/TimeLordRaps/cellgemma-plus
