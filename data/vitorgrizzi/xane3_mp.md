# vitorgrizzi/xane3_mp

## Resumen

XANE(3) Materials Project baseline es un modelo de red neuronal de grafos (GNN) desarrollado por vitorgrizzi que predice espectros XANES (X-ray absorption near-edge structure) normalizados a partir de una estructura atómica periódica, un sitio absorbedor etiquetado y un borde de absorción. El modelo resuelve un problema concreto de ciencia de materiales: la simulación de espectros de absorción de rayos X mediante FEFF9 es computacionalmente costosa, y este checkpoint ofrece una alternativa de inferencia rápida entrenada sobre espectros simulados del Materials Project.

El checkpoint publicado corresponde a los pesos EMA (media móvil exponencial) de la época 65, utilizados en la evaluación de 40.000 espectros del manuscrito asociado. Con 9.727.350 parámetros y 105 tensores en `model.safetensors`, es un modelo compacto orientado a inferencia en CPU por defecto. Soporta predicciones para bordes K, L₂ y L₃ en combinaciones elemento-borde representadas en sus datos de calibración, y actúa como modelo zero-shot en el benchmark de transferencia de óxidos de hierro.

Es relevante ahora porque reduce el coste de caracterización espectroscópica en flujos de descubrimiento de materiales, y porque su licencia MIT y su implementación de inferencia incluida en el repositorio facilitan su integración en pipelines existentes. No es un modelo de lenguaje: es un modelo científico de regresión sobre estructuras cristalinas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos (GNN) con cutoff de grafo de 5 Å; usa e3nn y torch-geometric |
| Parámetros totales | 9.727.350 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; rejilla de energía de 100 puntos de 0 a 55 eV |
| Tipos de cuantización | no disponible (pesos en safetensors sin cuantización publicada) |
| Idiomas soportados | no disponible (modelo científico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, 105 tensores) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal de grafos sobre estructuras atómicas periódicas, con un cutoff de grafo de 5 Å especificado en `config.json`. El modelo recibe una estructura periódica legible por ASE, uno o varios índices de absorbedor (base cero) del mismo elemento y un borde (`K`, `L2` o `L3`), y produce una predicción de espectro XANES normalizado sobre una rejilla de 100 puntos entre 0 y 55 eV. La implementación de inferencia se incluye en `src/` y `predict.py`, y depende de torch-geometric 2.7.0, e3nn 0.4.4, ase 3.27.0, cuequivariance 0.10.0 y safetensors 0.7.0, con PyTorch 2.8.0 y torch-scatter 2.1.2.

El entrenamiento se realizó sobre espectros de cristales bulk del Materials Project simulados con FEFF9, con un corpus total de 617.203 espectros. El checkpoint publicado son los pesos EMA de la época 65. La normalización de la intensidad divide cada espectro de referencia por su propio percentil 99 de intensidad antes de la interpolación. La evaluación se hizo sobre 40.000 espectros reservados, con partición por espectro (no por cristal), de modo que espectros del mismo cristal pueden aparecer en particiones distintas. Las estadísticas de calibración específicas por elemento y borde se calcularon sobre el corpus completo, incluyendo registros de validación y test.

## Capacidades

- Predicción de espectros XANES normalizados a partir de estructuras atómicas periódicas.
- Soporte de bordes K, L₂ y L₃ para combinaciones elemento-borde presentes en los datos de calibración.
- Predicción para un único absorbedor o para un conjunto de índices del mismo elemento (una predicción para el conjunto etiquetado).
- Salida en CSV con 100 puntos: `relative_energy_eV` (empieza en cero), `absolute_energy_eV` (añade la predicción de la energía absoluta más baja muestreada) y `normalized_intensity`.
- Modo zero-shot en el benchmark de transferencia de óxidos de hierro con los mismos pesos.
- Inferencia en CPU por defecto.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Predicción rápida de espectros XANES en cribado de materiales: dado un cristal bulk y un sitio absorbedor, generar el espectro sin ejecutar FEFF9, lo que permite filtrar candidatos antes de simulaciones costosas.
- Análisis de bordes de absorción en óxidos de hierro: el modelo sirve como referencia zero-shot en el benchmark de transferencia de óxidos de hierro, útil para comparar estructuras derivadas del Materials Project.
- Generación de espectros de referencia para comparación experimental: producir espectros simulados normalizados para contrastar con medidas de absorción de rayos X en laboratorio.
- Integración en pipelines de ciencia de materiales: al incluir `predict.py` y `src/`, puede incorporarse en flujos automatizados que procesen estructuras en formato ASE-readable y emitan CSV por lote.
- Estudio de bordes L₂ y L₃: útil en materiales con transiciones de metales de transición donde el borde L aporta información sobre estados electrónicos.
- Docencia y prototipado en espectroscopía computacional: modelo compacto (9,7 M de parámetros) que corre en CPU, adecuado para entornos sin GPU y para validar metodologías antes de escalar a simulaciones DFT/FEFF9.
- Evaluación de transferibilidad: usar el checkpoint como baseline zero-shot para medir cuánto se degrada la predicción al pasar de cristales bulk del Materials Project a nuevas familias químicas.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| MSE de intensidad (40.000 espectros reservados) | 0,00238444 |
| MAE del origen de energía | 0,142 eV |
| Corpus total de calibración | 617.203 espectros |

No se han publicado en la información disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, ya que no es un modelo de lenguaje. La partición de evaluación es por espectro, no por cristal, lo que puede sobreestimar el rendimiento en cristales vistos durante el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9,7 M de parámetros los requisitos son mínimos y la inferencia corre en CPU por defecto.
- GPU recomendadas: no se especifican; cualquier GPU compatible con PyTorch 2.8.0 y torch-scatter 2.1.2 debería servir, pero no hay datos publicados.
- Cabe en GPU de consumo: sí, por el tamaño del modelo, aunque no se documentan requisitos concretos.
- Opciones de despliegue: inferencia directa con `predict.py` y `src/` del repositorio; requiere PyTorch 2.8.0, torch-scatter 2.1.2, torch-geometric 2.7.0, e3nn 0.4.4, ase 3.27.0, cuequivariance 0.10.0, cuequivariance-torch 0.10.0 y safetensors 0.7.0. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos comparables de predicción XANES con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre espectros simulados con FEFF9 del Materials Project; la transferencia a materiales fuera de esa distribución (por ejemplo, óxidos de hierro) se evalúa como zero-shot y puede degradarse.
- Solo cubre combinaciones elemento-borde representadas en los datos de calibración; para otras combinaciones no hay garantía de validez.
- La partición de evaluación es por espectro y no por cristal, por lo que espectros del mismo cristal pueden aparecer en entrenamiento y test, lo que puede inflar las métricas reportadas.
- Las estadísticas de calibración se calcularon sobre el corpus completo, incluyendo validación y test, lo que introduce posible fuga de información en la calibración.
- Riesgo de error en la energía absoluta: el MAE del origen de energía es de 0,142 eV, relevante para comparaciones finas de desplazamientos químicos.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural, tool calling ni razonamiento multi-paso.
- Licencia MIT: permite uso comercial, pero no se documentan garantías ni soporte; el autor no publica limitaciones de sesgo específicas.
- Dependencias frágiles: requiere versiones concretas de PyTorch, torch-scatter y cuequivariance, lo que puede complicar el despliegue en entornos existentes.

## Enlaces

- Hugging Face: https://huggingface.co/vitorgrizzi/xane3_mp
- Preprint de XANE(3): https://arxiv.org/abs/2604.12140
- Datos de referencia K-edge: https://doi.org/10.6084/m9.figshare.5678998.v1
- Datos de referencia L-edge: https://doi.org/10.6084/m9.figshare.12824513.v1
- Materials Project: https://doi.org/10.1063/1.4812323
- Instalación de PyTorch: https://pytorch.org/get-started/locally/
- Selección de wheels de PyG: https://pytorch-geometric.readthedocs.io/en/latest/install/installation.html
