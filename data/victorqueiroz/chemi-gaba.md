# victorqueiroz/chemi-gaba

## Resumen

Chemi GABA es un simulador mecanicista escrito en C++23 que modela la liberación de una única molécula de GABA en una hendidura sináptica modelada y predice la trayectoria de conductancia bajo voltage clamp. Lo desarrolla el usuario victorqueiroz y se publica en Hugging Face como repositorio de código y parámetros científicos, no como un modelo de red neuronal: no contiene tensores entrenados, registros de pacientes, imágenes sin procesar ni binarios ejecutables.

El componente principal es un esquema estocástico de cinco estados con 112 receptores y 3.000 moléculas de neurotransmisor, con una constante de disociación rápida de 2,5 ms⁻¹ y un filtro de observación de constante de tiempo 2,25 ms. El modelo incorpora dos fenotipos (rápido y lento) que compiten por el mismo pool de receptores, con una fracción lenta del 25 % como suposición declarada por el autor.

Su relevancia ahora es metodológica: propone un benchmark reproducible de corriente evocada (Chemi evoked-current benchmark) con grabaciones pareadas que no se usaron para ajustar los parámetros, lo que permite evaluar calibración y sensibilidad del modelo estocástico frente a datos de electrofisiología. El autor advierte explícitamente de que no establece amplitud absoluta, respuesta individual, composición de subtipos ni un mecanismo causal de cloruro en humanos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Simulador mecanicista estocástico en C++23 (esquema de cinco estados), no es una red neuronal |
| Parámetros totales | No aplica como parámetros aprendidos; configuración nominal: 112 receptores y 3.000 moléculas |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de simulación de 16 ms con paso de tiempo de 5 µs (3.201 muestras) |
| Tipos de cuantización | No aplica; salida en float32 crudo |
| Idiomas soportados | Inglés (documentación y etiquetas) |
| Licencia | No disponible |
| Formato de pesos | No hay pesos; repositorio de código fuente y JSON de configuración (`science/quantal.json`, `science/modulation.hpp`) |

## Arquitectura y entrenamiento

No existe entrenamiento en el sentido de machine learning: el modelo es un simulador mecanicista de reacciones estocásticas en una hendidura sináptica. Emplea un esquema de cinco estados por receptor, con una tasa de disociación rápida de 2,5 ms⁻¹, 112 receptores y 3.000 moléculas de GABA. La calibración de los cinco estados se realizó con resúmenes publicados de corrientes miniatura humanas en condiciones de cloruro alto (Martinello et al., doi:10.1111/epi.13991); el autor indica que el ajuste previo falló en dos comparaciones independientes de corrientes miniatura.

El módulo de modulación (`science/modulation.hpp`) hace competir dos fenotipos por el mismo pool de receptores: el fenotipo lento usa 28/99 de la tasa de disociación rápida, inspirado en Dixon et al. (PMC3937617), y los ratios de desactivación de rata recombinante provienen de Moroni et al. (PMC3204932). Una interpolación acotada acelera todas las transiciones no de asociación a cloruro bajo, con saturación por debajo de 10 mM y efecto neutro a partir de 130 mM. La fracción lenta del 25 % es una hipótesis del autor, no una medición de subtipos humanos. Los protocolos de evaluación (`legacy`, `clock`, `mixture`, `both`, `half`, `slow`) usan semillas 401–464 y fijan filtro de medida previo y suavizado gaussiano con σ = 0,15 ms.

## Capacidades

- Simulación estocástica de una liberación de GABA en una hendidura sináptica modelada.
- Predicción de trayectoria de conductancia en nS bajo voltage clamp, en muestras de 5 µs.
- Soporte de dos esquemas: `mixed` para el benchmark y `subtypes` para grafos inspirados en recombinantes.
- Modulación opcional de tasas dependiente de la concentración de cloruro intracelular (0/1) y del potencial de mantenimiento en mV.
- Reproducción de curvas de predicción mediante script de Python 3.13 en entorno aislado (`tools/ephys/transfer.py`).
- Pruebas nativas con CTest que verifican unión, conductancia, escalado de tasas y washout (no validez biológica).
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Calibración de modelos sinápticos: usar `chemi_event` con los parámetros nominales para obtener una trayectoria de conductancia de referencia de 16 ms y comparar con mediciones de corrientes miniatura en condiciones de cloruro alto.
- Evaluación de sensibilidad a semillas: ejecutar los protocolos con semillas 401–464 y cuantificar la variabilidad estocástica de la predicción antes de ajustar parámetros.
- Validación de esquemas de integración: comparar los modos `legacy` y `clock` para detectar sesgos numéricos en la resolución temporal de 5 µs.
- Estudio de modulación por cloruro: activar el parámetro de modulación y barrer concentraciones de Cl⁻ intracelular por debajo de 10 mM para caracterizar el efecto saturante de la interpolación acotada.
- Explotación de heterogeneidad de subtipos: ejecutar las variantes `half` (50 % lenta) y `slow` (100 % lenta) para evaluar cuánto pesa la composición de fenotipos en la velocidad de desactivación.
- Docencia en neurofisiología computacional: usar el repositorio como ejemplo reproducible de modelado estocástico de una hendidura sináptica con dependencias exclusivas de Linux, Clang C++23 y CMake ≥3.24.
- Comparación frente a corrientes evocadas: aplicar el protocolo del benchmark Chemi evoked-current para medir únicamente la caída normalizada al pico temprano, documentando errores y sensibilidad a las semillas.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. El autor describe la existencia del Chemi evoked-current benchmark con grabaciones pareadas no usadas en el ajuste y menciona que las pruebas nativas cubren unión, conductancia, escalado de tasas y washout, pero no se proporcionan cifras en la model card.

## Requisitos de hardware

- No requiere GPU ni Python para el simulador nativo ni para sus pruebas.
- Entorno admitido: Linux sobre CPU little-endian, Clang con soporte C++23 y CMake ≥3.24.
- Compilación en modo RelWithDebInfo con paralelismo de 2 trabajos según el ejemplo del autor.
- Salida por evento: 3.201 muestras float32 de conductancia en nS para una simulación de 16 ms.
- Pasos opcionales de Python requieren Python 3.13 con entorno virtual y `requirements.txt`.
- Latencia y throughput no están especificados en la información disponible.
- Opciones de despliegue: compilación nativa con CMake y ejecución directa del binario `build/native/chemi_event`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).

## Comparativa con modelos similares

No es un modelo de lenguaje, por lo que las alternativas son simuladores mecanicistas de sinapsis.

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Chemi GABA | Simulador estocástico de cinco estados en C++23 | 112 receptores, 3.000 moléculas | 16 ms por evento | Benchmarks sin cifras publicadas | No disponible | Hugging Face, código fuente |
| Alternativas mecanicistas de hendidura sináptica | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo mecanicista, no una red neuronal ni un predictor clínico; no hay tensores entrenados.
- La fracción lenta del 25 % es una suposición del autor, no una medición de subtipos humanos.
- Los datos de destinatarios son de rata recombinante (Moroni et al.) y los resúmenes de corrientes miniatura con cloruro alto provienen de Martinello et al.; la extrapolación a humanos no está establecida.
- La comparación frente a corrientes evocadas cubre solo la caída normalizada al pico temprano; las respuestas evocadas pueden incluir múltiples sitios de liberación, jitter y artefactos de registro.
- No se establece amplitud absoluta, respuesta individual, composición de subtipos ni un mecanismo causal de cloruro en humanos.
- Las semillas fijas no garantizan un redondeo idéntico entre plataformas.
- Las pruebas nativas verifican mecanismos internos, no validez biológica.
- Requisito de plataforma: CPU little-endian con Linux, Clang C++23 y CMake ≥3.24.
- La licencia no está declarada; la atribución de geometría (coeficientes derivados de H01 y coordenadas de unión de PDB 9CRS) aplica solo a esos datos y no constituye una licencia general del código del simulador.
- Riesgo de sesgo y de alucinación en el sentido de LLM: no aplica, pero sí existe riesgo de sobreinterpretación biológica de las predicciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/victorqueiroz/chemi-gaba
- Dataset de evaluación: https://huggingface.co/datasets/victorqueiroz/chemi-gaba-evoked
- Referencia de calibración (Martinello et al.): https://doi.org/10.1111/epi.13991
- Referencia de fenotipo lento (Dixon et al.): https://pmc.ncbi.nlm.nih.gov/articles/PMC3937617/
- Referencia de ratios de desactivación (Moroni et al.): https://pmc.ncbi.nlm.nih.gov/articles/PMC3204932/
