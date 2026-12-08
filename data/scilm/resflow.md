# SciLM/ResFlow

## Resumen

ResFlow es un modelo generativo de difusión 3D desarrollado por SciLM para la síntesis de facies de reservorios siliciclásticos (arena y fango) en ocho entornos sedimentarios simulados: lóbulos de aguas profundas, un delta distributario y seis clases fluviales. Resuelve el problema de generar volúmenes geológicos 3D realistas condicionados por parámetros geológicos y datos de pozos, algo relevante para la modelización de reservorios, la cuantificación de incertidumbre y el entrenamiento de flujos de trabajo geocientíficos.

El modelo emplea una arquitectura de transformer de difusión 3D de 32,6 millones de parámetros entrenada con flow matching condicional. Genera volúmenes individuales de 64×64×32 celdas o campos completos de cualquier tamaño en una sola pasada, e incorpora condicionamiento por pozos que todas las realizaciones respetan exactamente.

Es relevante ahora porque acompaña al dataset SiliciclasticReservoirs (900.000 volúmenes) y al benchmark ResBench, presentados en NeurIPS 2026 (Track on Evaluations and Datasets). Su licencia MIT y su tamaño compacto lo hacen accesible para investigación y prototipado en geociencias computacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer 3D (DiT3D) con flow matching condicional; parches 4×4×2, 12 bloques, anchura 384, 6 cabezas, QK-norm, posiciones rotatorias 3D (θ = 100), adaptive layer norm |
| Parametros totales | 32.586.409 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por vector de 18 numeros y canales de pozo; atención global en volúmenes, atención de ventana deslizante ±12 tokens por eje en campos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo generativo de volúmenes, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ResFlow es un transformer de difusión 3D entrenado con flow matching condicional. El vector de condición tiene 18 números: one-hot del entorno, NTG (fracción de arena), anchura, profundidad, seno y coseno del azimut, y cinco parámetros específicos de cada entorno. Los pozos entran como dos canales de entrada adicionales. El muestreo usa el método de Euler con 100 pasos y classifier-free guidance de escala 3. Los volúmenes usan atención global como en entrenamiento; los campos cambian a atención de ventana deslizante de ±12 tokens por eje, lo que permite generar cualquier extensión completa sin teselado.

El entrenamiento utilizó 900.000 volúmenes del dataset SiliciclasticReservoirs (los ocho entornos) durante 40 épocas en 16 GPUs NVIDIA GH200 (lote global 512, AdamW, tasa de aprendizaje pico 5,77×10⁻⁴, schedule coseno, unas 7,5 horas). Los pesos publicados son la media móvil exponencial final de la época 40.

## Capacidades

- Generación de volúmenes 3D de facies (arena/fango) para ocho entornos: `lobe`, `pv_shoestring`, `cb_labyrinth`, `cb_jigsaw`, `sh_distal`, `sh_proximal`, `meander` y `delta`.
- Condicionamiento por parámetros geológicos: NTG, anchura, profundidad, azimut, relación de aspecto de lóbulo, sinuosidad de canal, fracción de canales abandonados, probabilidad de avulsión y longitud del tronco.
- Condicionamiento por pozos verticales: cada realización respeta exactamente el registro de pozo proporcionado.
- Generación de campos completos de cualquier tamaño en una sola pasada mediante atención de ventana deslizante.
- Mapas de parámetros (X, Y) en `generate_field` para variar tendencias a lo largo de un reservorio.
- Generación de conjuntos (ensembles) de realizaciones para cuantificación de incertidumbre.
- API de Python (`resflow`) con `load_pretrained`, `generate`, `generate_field`, `Well` y `parameters(env)`.

## Casos de uso

- Modelización de reservorios siliciclásticos: generar múltiples realizaciones de facies condicionadas por parámetros geológicos para explorar el espacio de modelos geológicos antes de la simulación de flujo.
- Condicionamiento por pozos en exploración: usar `wells` para generar ensembles que honren exactamente los registros de pozos disponibles, útil para actualizar modelos estáticos con datos de perforación.
- Generación de campos a escala de yacimiento: crear volúmenes de 512×512×32 o mayores en una sola pasada para estudios regionales sin artefactos de teselado.
- Aumento de datos para entrenamiento: producir volúmenes sintéticos adicionales para entrenar modelos de segmentación de facies o de inversión sísmica.
- Docencia y divulgación en geociencias: generar ejemplos visuales de arquitecturas sedimentarias (meandros, deltas, lóbulos) con parámetros controlados.
- Benchmarking de modelos generativos geológicos: usar ResFlow como referencia en ResBench para comparar nuevos métodos generativos contra el simulador ResMill.

## Benchmarks y rendimiento

Resultados en ResBench (1 = indistinguible de la variabilidad del simulador; menor es mejor):

| Metrica | ResFlow |
|---|---|
| Puntuacion global | 1,70 |
| Volumenes incondicionales | 1,24 |
| Volumenes condicionados por pozo | 1,96 |
| Campos | 1,90 |

Comparativas cualitativas mencionadas en la model card (sin cifras completas disponibles):

| Entorno | ResFlow | DiffSIM |
|---|---|---|
| Meander | 1,67 | 1,81 |
| PV shoestring | 1,55 | 1,52 |
| SH proximal | 1,84 | 1,67 |

ResFlow supera a especialistas de un solo entorno con su propia arquitectura y receta en siete de ocho entornos, y es mucho más cercano al simulador que GANSim-3D y un modelo de difusión latente 3D. DiffSIM es cinco veces mayor, se entrena por entorno y no está diseñado para campos heterogéneos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo tiene 32,6 M de parámetros (unos 130 MB en fp32) y el repositorio ocupa 0,1 GB.
- GPU recomendadas: NVIDIA GH200 (referencia del autor); cualquier GPU con suficiente memoria para atención de ventana deslizante en campos.
- Cabe en GPU de consumo: sí para volúmenes de 64×64×32; los campos completos requieren GPU por el coste de memoria de la atención.
- CPU: funciona para volúmenes 64×64×32 (decenas de minutos por volumen en pocos núcleos); los campos necesitan GPU (un campo de 128×128×32 requiere unos 43 GB en CPU).
- Despliegue: paquete Python `resflow` (`pip install git+https://github.com/SciLM-ai/ResFlow`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este modelo).
- Latencia: en GH200, un volumen de 64×64×32 tarda unos 0,8 s en lotes de 128; un campo de 512×512×32 unos 2 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / escala | Rendimiento ResBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResFlow | 32,6 M | Volumenes 64×64×32 y campos de cualquier tamano | 1,70 global | MIT | Pesos en Hugging Face |
| DiffSIM | ~5× mayor (no disponible exacto) | Por entorno, no para campos heterogeneos | Meander 1,81; PV shoestring 1,52; SH proximal 1,67 | no disponible | no disponible |
| GANSim-3D | no disponible | no disponible | Peor que ResFlow (sin cifras) | no disponible | no disponible |
| Difusion latente 3D | no disponible | no disponible | Peor que ResFlow (sin cifras) | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado solo con reservorios simulados de ResMill; no validado con datos reales del subsuelo. Predecir un reservorio real requiere calibración aparte.
- Cubre solo los ocho entornos de entrenamiento; valores de parámetros fuera de los rangos de entrenamiento no están soportados (la API avisa).
- Con una entrada fija subestima la incertidumbre del simulador en la mayoría de entornos de canal, por lo que sus ensembles infravaloran la incertidumbre.
- A escala de campo, la conectividad y los variogramas se desvían más del simulador en campos shoestring, delta y SH proximal; los campos de lóbulo contienen más motas de arena aisladas que el simulador.
- No hay información sobre sesgos más allá de las limitaciones geológicas indicadas.
- Licencia MIT: permite uso comercial, pero la falta de validación con datos reales desaconseja su uso en producción sin calibración previa.

## Enlaces

- Hugging Face: https://huggingface.co/SciLM/ResFlow
- Codigo: https://github.com/SciLM-ai/ResFlow
- Dataset: https://huggingface.co/datasets/SciLM/SiliciclasticReservoirs
- Benchmark: https://github.com/SciLM-ai/ResBench
- Simulador: https://github.com/SciLM-ai/ResMill
