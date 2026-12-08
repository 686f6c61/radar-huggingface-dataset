# TimeLordRaps/cellsim

## Resumen

CellSim es un simulador de red reguladora génica (gene-regulatory network) construido como artefacto derivado de `google/cellgemma-e4b`. No es un modelo entrenado con descenso de gradiente: es un operador lineal de 383×383 extraído directamente de los embeddings de tokens congelados de CellGemma, empaquetado como un bloque transformer exacto que implementa una actualización contractiva del estado celular. Lo desarrolla Tyler Roost (usuario TimeLordRaps) como investigación independiente, sin vinculación con Google DeepMind.

El problema que aborda es la predicción de perturbaciones en células individuales (knockdowns CRISPRi) sin necesidad de datos medidos en el momento de construcción ni de signos de regulón curados manualmente. La innovación central es que el operador se compila en un bloque transformer exacto cuya especificación NumPy se verifica con un error máximo absoluto de 1,67×10⁻⁷ antes de consultar cualquier puntuación biológica, lo que separa la corrección computacional de la validación empírica.

Es relevante porque demuestra que la información funcional sobre relaciones génicas puede extraerse de los pesos de un modelo biológico preentrenado y convertirse en un simulador determinista y ligero (el repositorio ocupa 0,0 GB y contiene solo el operador, el bloque, el panel y la configuración). El panel cubre 383 genes de los 400 más expresados en K562 que tokenizan de forma atómica en el vocabulario de CellGemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque transformer exacto (`ExactTransitionBlock`) que implementa una actualización contractiva ψ ← u₀ + Aψ; operador lineal A de 383×383 derivado de embeddings |
| Parametros totales | No disponible (el artefacto es un operador de 383×383 más los pesos del bloque; no se declara recuento de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo autorregresivo de texto; el estado es un vector de 383 dimensiones) |
| Tipos de cuantizacion | No disponible (operador en float64, bloque en float32 para PyTorch) |
| Idiomas soportados | No disponible (dominio biológico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.npy` (operador A, float64), `.pt` (state dict de PyTorch), `.json` (panel y configuración) |

## Arquitectura y entrenamiento

CellSim no se entrena. El operador A se construye algebraicamente: para cada gen del panel se toman sus k=8 vecinos más cercanos por similitud coseno de embeddings de tokens, con peso w = cos(eⱼ, eᵢ) − b, donde b es la similitud mediana por pares; solo se retienen pesos positivos. El operador resultante es A = (1−d)I + gW con decaimiento d=0,45 y ganancia g=0,05, reescalado para que el tope espectral 0,8 se sature exactamente (norma realizada 0,612). El bloque de interacción se convierte en un bloque transformer exacto donde la normalización, el sesgo de activación y la suma residual se cancelan algebraicamente.

La simulación de un knockdown aplica un shock u₀ = 1 con la coordenada del gen objetivo a 0 y calcula la diferencia de punto fijo tras 100 pasos compilados; la lectura es la identidad sobre el panel. La validación se hace contra datos medidos de CRISPRi en K562 del conjunto PIE Replogle, con un gate de traza que exige error relativo menor que 10⁻² y que se cumple con margen amplio (1,67×10⁻⁷ sobre réplicas de 5 pasos).

## Capacidades

- Predicción de deltas de expresión génica ante knockdowns CRISPRi sobre un panel fijo de 383 genes de K562.
- Simulación determinista de estados celulares mediante iteración de punto fijo (100 pasos compilados).
- Extracción de estructura de red reguladora a partir de proximidad de embeddings, sin signos de activación/represión.
- Verificación numérica reproducible contra especificación NumPy (error ~10⁻⁷).
- Inferencia ligera en CPU o GPU sin necesidad de cargar el modelo base completo.
- No soporta tool calling, agentes, generación de texto, visión ni audio; es un artefacto de simulación, no un modelo conversacional.

## Casos de uso

- Validación de hipótesis de perturbación génica: dado un gen del panel, el modelo predice el delta de expresión de los 383 genes tras su knockdown, útil para priorizar experimentos CRISPRi antes de ejecutarlos en laboratorio.
- Filtrado previo de dianas terapéuticas: permite descartar genes cuya perturbación produce deltas pequeños o inconsistentes en K562 antes de invertir en validación húmeda.
- Reproducibilidad computacional: el gate de traza y la especificación NumPy permiten auditar que el bloque implementa exactamente el operador declarado, lo que facilita la revisión por pares.
- Enseñanza de biología computacional: el artefacto es pequeño, determinista y con código de uso explícito, adecuado para demostrar cómo se extrae estructura funcional de embeddings.
- Benchmark de métodos de simulación: sirve como referencia ligera contra la que comparar aproximaciones más costosas (modelos de expresión completos, redes neuronales de perturbación).
- Integración en pipelines de análisis single-cell: el operador puede cargarse en scripts de Python junto a datos de expresión para contrastar predicciones con mediciones propias.
- Estudio de la geometría de embeddings biológicos: analizar qué relaciones génicas captura la proximidad coseno en el espacio de CellGemma y cuáles no.

## Benchmarks y rendimiento

Datos de validación publicados en la model card contra CRISPRi medido en K562 (PIE Replogle):

| Evaluación | CellSim | Baseline |
|---|---|---|
| Validación externa (138 knockdowns, 383 genes) | +0,6084 | — |
| Evaluación held-out (hiperparámetros ajustados en mitad disjunta, 69 knockdowns) | +0,599 | mean-shift +0,239 |
| Comparación justa misma partición (40 knockdowns, 354 genes, coordenadas idénticas) | +0,574 | CellGemma stock +0,331; mean-shift +0,232 |
| Gate de traza (error absoluto máximo, réplicas de 5 pasos) | 1,67×10⁻⁷ | especificación: error relativo < 10⁻² |

La métrica de las tres primeras filas es la correlación declarada por el autor; la model card no especifica el coeficiente exacto (Pearson o Spearman) en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: mínima. El operador es una matriz de 383×383 en float64 (unos 1,2 MB) y el bloque en float32 ocupa un orden de magnitud similar; cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: ninguna en particular; funciona en CPU, RTX 3060 o superior, A100 o H100 sin aprovechamiento especial.
- Cabe en cualquier GPU consumer, incluida una iGPU, y en Raspberry Pi para inferencia en CPU.
- Opciones de despliegue: script Python con NumPy y PyTorch; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del operador se espera inferencia en milisegundos por knockdown en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CellSim | Simulador de red reguladora derivado de embeddings | Operador 383×383 | No aplica | +0,574 en misma partición | Apache 2.0 | Hugging Face |
| google/cellgemma-e4b (stock) | Modelo biológico preentrenado | No disponible | No disponible | +0,331 en misma partición | No disponible en la información | Hugging Face |
| Mean-shift baseline | Baseline estadístico | No aplica | No aplica | +0,232 en misma partición | No aplica | No aplica |

No se dispone de información sobre otros simuladores de perturbación comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Panel restringido a los 400 genes más expresados en K562 que tokenizan atómicamente (383 finales); no cubre el transcriptoma completo.
- Aristas sin signo: la proximidad de embeddings no distingue activación de represión, por lo que el modelo no puede predecir la dirección regulatoria de una interacción.
- Solo validado en línea celular K562; la extrapolación a otros tipos celulares no está respaldada por los datos publicados.
- Lectura identidad sobre el panel: no modela capas posteriores ni efectos no lineales fuera del operador.
- Riesgo de sobreajuste de hiperparámetros: la evaluación held-out usa una mitad disjunta, pero el espacio de búsqueda no se detalla en la model card.
- Artefacto de investigación independiente, no afiliado a Google DeepMind; no hay garantía de mantenimiento ni de soporte.
- Uso previsto exclusivamente para investigación computacional; no apto para decisión clínica.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el modelo base CellGemma puede tener condiciones propias que el autor no detalla.

## Enlaces

- Hugging Face: https://huggingface.co/TimeLordRaps/cellsim
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Repositorio GitHub (motor de inferencia y paper): https://github.com/TimeLordRaps/cellgemma-plus
