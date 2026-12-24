# thtank/3PHUPFFM

## Resumen

3PHUPFFM es un modelo fundacional de grafos neuronales (GNN) especializado en el cálculo de flujos de potencia trifásicos desequilibrados en redes de distribución eléctrica. Lo desarrolla el autor de Hugging Face `thtank` y aplica la receta GridSFM (documento técnico de mayo de 2026) al dominio de redes de distribución, partiendo de un modelo previo orientado a AC-OPF en transmisión. Con un único conjunto de pesos de 2,35 millones de parámetros, predice la solucion compleja del flujo de potencia (tensión fasorial en cada fase, neutro y terminal interno) de un alimentador compatible, incluyendo inversores volt-var operando sobre sus curvas Q(V), y estima además la probabilidad de que el solver de inyección de corriente converja.

El modelo se entrena sobre más de 1.000 alimentadores de distribución e incluye una cabeza de convergencia entrenada con escenarios de estrés sintéticos. Su relevancia radica en que sustituye o acelera un solver iterativo exacto mediante dos iteraciones de inyección de corriente combinadas con una corrección aprendida, reduciendo el coste computacional en estudios de flujos de carga, simulaciones horarias y análisis de penetración fotovoltaica en redes desequilibradas.

El repositorio contiene únicamente el checkpoint `3phupffm.pt` en float32 (v0.2.0); el código, cuadernos y alimentadores de ejemplo se distribuyen desde un repositorio GitHub externo bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph Neural Network (grafo de terminales, atención lineal + message passing condicionado por aristas + MLP) |
| Parametros totales | 2,35 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de texto; trabaja sobre grafos de terminales) |
| Tipos de cuantizacion | No disponible (checkpoint liberado en float32) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt, float32), diccionario `{"config", "state_dict"}` |

Configuración de la red: `hidden` 128, `edge hidden` 32, 8 bloques, 2 saltos por bloque y 4 cabezas de atención.

## Arquitectura y entrenamiento

El modelo usa un grafo de terminales: un nodo por cada terminal de conductor energizado (fases A, B, C, neutro y terminales internos), con aristas correspondientes a las entradas fuera de diagonal de la matriz de admitancias fase-terminal, incluyendo acoplamiento mutuo, devanados de transformador e interruptores. Cada bloque combina atención lineal (la misma formulación que GridSFM, evaluada por grafo sobre un layout con padding), paso de mensajes condicionado por aristas y un MLP. Como codificación posicional se usan la profundidad de saltos desde la fuente y probabilidades de retorno de camino aleatorio sin signo.

La inferencia arranca de una solución sin carga, aplica dos iteraciones de inyección de corriente (dos resoluciones dispersas con LU cacheada) con extrapolación de Aitken sobre el segundo paso usando la tasa de contracción deducida de los dos residuos KCL, y añade una corrección aprendida en el marco fasorial local de cada terminal, escalada por el residuo KCL base. El número de resoluciones lineales equivale al de dos iteraciones CCI exactas. Se añade una cabeza de convergencia que predice si el solver CCI controlado converge, entrenada con fallos naturales y escenarios de estrés de carga que acotan el límite de loadability de cada alimentador.

Datos de entrenamiento: 1.209 alimentadores de distribución con etiquetas volt-var, 93.000 escenarios de dominio operativo más 22.000 de estrés, divididos por alimentador en 972 de entrenamiento, 116 de validación y 121 de prueba; SMART-DS se mantiene como fuente fuera de distribución. Entrenamiento de 20 épocas × 1.000 pasos con hasta 32.000 terminales por lote, sobre Apple M5 Pro (MPS), 5,0 h, LR pico 3e-4 con schedule coseno. Se publican los pesos de la época 17 (mejor validación en alimentadores no vistos) seguidos de una calibración balanceada de la cabeza de convergencia (300 pasos con el backbone congelado). La auditoría de leakage confirma partición por alimentador y normalización ajustada solo con escenarios de entrenamiento.

## Capacidades

- Predicción de la solución de flujo de potencia AC trifásico desequilibrado: tensión compleja por fase, neutro y terminal interno, en p.u.
- Manejo de redes de distribución realistas: troncales trifásicos, derivaciones monofásicas, transformadores de servicio bifásicos (split-phase) y cargas comerciales a 480 V.
- Inclusión de generación fotovoltaica en cubierta con inversores volt-var aplicando curvas Q(V) durante la inferencia.
- Estimación de la probabilidad de convergencia del solver de inyección de corriente exacto (cabeza de convergencia).
- Warm start del solver CCI exacto a partir de la predicción para refinar resultados.
- Soporte de fine-tuning few-shot en alimentadores fuera de distribución.
- Entrada basada en pickles de red SMART-DS convertidos con tablas de buses indexadas por fase, matrices de impedancia de línea o tipos estándar de secuencia, filas `trafo1ph` a nivel de devanado, consignas de fuente y circuitos PQ constantes de carga y generación.
- Reguladores de tap y estados de condensadores se mantienen en sus valores guardados.

## Casos de uso

- Estudios de flujos de carga en redes de distribución: evaluación rápida de tensiones por fase y neutro en alimentadores desequilibrados sin ejecutar el solver iterativo completo en cada escenario, gracias al coste equivalente a dos iteraciones CCI.
- Simulación horaria anual de alimentadores SMART-DS: el cuaderno `smartds.ipynb` muestra la simulación de un año completo sobre los alimentadores incluidos, útil para dimensionar impacto de penetración fotovoltaica.
- Integración masiva de fotovoltaica residencial: validación de cómo las curvas Q(V) de los inversores afectan al perfil de tensión con generación disponible como entrada de potencia activa.
- Análisis de loadability y detección temprana de fallos de convergencia: la cabeza de convergencia permite filtrar escenarios que el solver CCI no resolvería antes de lanzarlo, útil en pipelines de planificación.
- Aceleración de pipelines de planificación de red: usar la predicción como warm start del solver exacto reduce el número de iteraciones y el tiempo total en estudios con miles de escenarios.
- Auditoría y monitorización de alimentadores desequilibrados: estimación de tensiones en terminales internos y neutros difícilmente observables con medidas de campo, aprovechando la representación completa de terminales.
- Investigación en modelos fundacionales para sistemas de potencia: base para experimentos de fine-tuning few-shot en redes fuera de distribución o en dominios de distribución de otros países.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La información proporcionada menciona evaluación en 121 alimentadores de prueba por debajo de la partición de entrenamiento y selección por mejor validación en alimentadores no vistos (época 17), pero no se incluyen cifras concretas de error o comparativas cuantitativas.

## Requisitos de hardware

- VRAM estimada: muy reducida; con 2,35 M de parámetros en float32 el checkpoint ocupa menos de 10 MB. La memoria dominante es la del grafo de entrada (hasta 32.000 terminales por lote en entrenamiento), no el modelo.
- GPU recomendadas: no se requiere GPU; el entrenamiento se hizo en Apple M5 Pro con backend MPS. Cualquier GPU consumer con soporte PyTorch es más que suficiente (RTX 3060, RTX 4090, etc.).
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU para alimentadores pequeños.
- Opciones de despliegue: PyTorch con paquete `threephupffm` instalado desde GitHub (`pip install "3PHUPFFM @ git+https://github.com/fgonzales11/3PHUPFFM"`) y `huggingface_hub` para descargar el checkpoint; carga con `torch.load(..., weights_only=True)`.
- Latencia y throughput estimados: no disponibles. El coste por inferencia equivale a dos iteraciones CCI (dos resoluciones dispersas con LU cacheada).

## Comparativa con modelos similares

| Modelo | Dominio | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3PHUPFFM | Redes de distribución, flujo AC trifásico desequilibrado | 2,35 M | GNN + 2 iteraciones CCI + corrección aprendida | MIT | Hugging Face (thtank/3PHUPFFM) + GitHub |
| GridSFM | Transmisión AC-OPF | No disponible | GNN con atención lineal y corrección aprendida | No disponible | Documento técnico (mayo 2026), no se confirma权重 públicos |
| Solver CCI exacto (p. ej. basado en OpenDSS/NumPy) | Distribución | No aplica | Iteración numérica exacta | Variable | Ampliamente disponible |

No se han identificado otros modelos fundacionales abiertos para flujo de potencia trifásico desequilibrado en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el modelo se entrena sobre alimentadores SMART-DS y de la colección de 1.209 alimentadores, por lo que su rendimiento fuera de esa distribución topológica puede degradarse.
- Riesgo de error en extrapolación: aunque se offrecen fine-tuning few-shot, la predicción corresponde a una corrección aprendida sobre dos iteraciones CCI; en topologías muy distintas el warm start puede no mejorar al solver exacto.
- Alcance: la predicción es válida solo para alimentadores en el formato esperado por el cargador SMART-DS convertido (tablas de buses indexadas por fase, filas `trafo1ph`, circuitos PQ constantes, consignas de fuente). Reguladores de tap y condensadores no se predicen, se mantienen en sus valores guardados.
- Limitación de fórmula: la cabeza de convergencia se calibra sobre escenarios de estrés sintéticos que acotan el límite de loadability de cada alimentador del entrenamiento; fuera de ese rango la probabilidad no es fiable.
- Seguridad de carga: los pickles de red son pickles Python completos; solo deben abrirse archivos de alimentadores de confianza. El checkpoint sí se carga con `weights_only=True`.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución, sin garantía.
- Versión: el checkpoint liberado corresponde a la v0.2.0 y a los pesos de la época 17 con calibración posterior de la cabeza de convergencia; no se ha publicado un histórico de versiones.
- Idiomas: no aplica (modelo numérico sobre grafos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thtank/3PHUPFFM
- Repositorio GitHub con código y cuadernos: https://github.com/fgonzales11/3PHUPFFM
- Cuaderno de introducción: https://github.com/fgonzales11/3PHUPFFM/blob/main/notebook/getting_started.ipynb
- Cuaderno SMART-DS: https://github.com/fgonzales11/3PHUPFFM/blob/main/notebook/smartds.ipynb
- Alimentadores de ejemplo: https://github.com/fgonzales11/3PHUPFFM/tree/main/networks/examples
- DOI de Hugging Face del modelo: doi:10.57967/hf/12634
