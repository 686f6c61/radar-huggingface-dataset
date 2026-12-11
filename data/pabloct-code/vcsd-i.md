# PabloCT-code/VCSD-I

## Resumen

VCSD-I (Modelo de Cosmología de Isla Cósmica) es un repositorio de investigación científica publicado por PabloCT-code en Hugging Face, no un modelo de lenguaje neuronal. Contiene la especificación geométrica, las derivaciones simbólicas y la suite de validación numérica de un modelo cosmológico basado en relatividad general covariante y gravedad de Einstein-Cartan, que prescinde de materia oscura fría y de energía oscura. El repositorio incluye documentación PDF (especificación técnica, adendas y anexos) y tres scripts de Python que reproducen los cálculos.

El modelo describe el universo como una perturbación de alta densidad en un contenedor plano de Minkowski, con acoplamiento suave de Israel (C¹), un rebote torsional primordial en el factor de escala a_c = 3,534 × 10⁻¹⁶, inflación confinada de duración Δt_inf = 4,490 × 10⁻⁴² s y una aceleración tardía por relajación de vacíos con γ = 0,25 Gyr⁻¹. Los parámetros clave incluyen densidad primordial ρ₀ = 1,79 × 10³⁰ kg/m³, espín s₀ = 2,784 × 10²¹ J·s/m³, H0,iso = 65,83 km/s/Mpc y un umbral galáctico a₀ = 1,02 × 10⁻¹⁰ m/s².

Es relevante en el contexto de la cosmología teórica y la computación científica reproducible: el repositorio empaqueta derivaciones verificables con SymPy y validaciones numéricas frente a SPARC, Pantheon+ y Planck 2018. No obstante, se trata de un artefacto de investigación con cero descargas en el momento de la consulta, sin pipeline asociado y sin pesos de modelo en el sentido habitual de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; modelo cosmológico basado en relatividad general covariante y gravedad de Einstein-Cartan |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | es (castellano, según la model card) |
| Licencia | Dual: MIT para el código (.py) y CC-BY-4.0 para documentación y gráficas |
| Formato de pesos | no disponible; el repositorio contiene PDF, scripts .py y PNG (no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

No se trata de una red neuronal, por lo que no existe arquitectura transformer, MoE ni SSM. El "modelo" es una formulación teórica de cosmología relativista que combina relatividad general con gravedad de Einstein-Cartan (torsión no nula) y un mecanismo de rebote primordial. La construcción se articula en tres piezas: un acoplamiento suave de Israel (C¹) entre regiones, un rebote torsional en a_c = 3,534 × 10⁻¹⁶, una fase inflacionaria confinada de 4,490 × 10⁻⁴² s y una etapa tardía de aceleración por relajación de vacíos con tasa γ = 0,25 Gyr⁻¹.

No hay entrenamiento con datos ni ajuste por RLHF/DPO. La "validación" consiste en derivación simbólica exacta con SymPy (ecuación acústica y fase WKB), integración numérica de H(t) con SciPy, curvas de rotación galácticas y un espectro CMB calibrado en el formalismo de Euler-Bessel con picos en ℓ = 231, 519 y 816, además de una profundidad óptica de reionización estelar τ = 0,054. La auditoría estadística compara el modelo frente a SPARC, Pantheon+ y Planck 2018 mediante Δχ², AIC y BIC. No se especifica el número de tokens ni composición de dataset porque no aplica.

## Capacidades

- Reproducción de derivaciones simbólicas exactas de la ecuación acústica del plasma y de la fase WKB mediante SymPy.
- Integración numérica de la tasa de expansión H(t) y de curvas de rotación galácticas con SciPy.
- Generación de espectros CMB calibrados en el formalismo de Euler-Bessel.
- Cálculo de vorticidad filamentaria y modulación cuadrupolar.
- Análisis direccional del Punto Frío del CMB mediante efecto ISW (anexo Eridano).
- Auditoría estadística comparativa frente a SPARC, Pantheon+ y Planck 2018 (Δχ², AIC, BIC).
- Verificación dimensional y simbólica de las ecuaciones del modelo.
- Producción de gráficas de validación a 300 dpi.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento tipo thinking: no es un modelo de lenguaje.

## Casos de uso

- Reproducción de resultados cosmológicos: un investigador puede clonar el repositorio y ejecutar `vcsd1_validacion_maestra.py` para regenerar las curvas de H(t) y el espectro CMB calibrado, verificando la coherencia interna del modelo sin depender de datos propietarios.
- Docencia de relatividad general y cosmología: los scripts de derivación simbólica permiten ilustrar en clase cómo se obtiene la ecuación acústica y la fase WKB paso a paso con SymPy.
- Auditoría estadística de modelos alternativos: la suite `suite_vcsd1.py` calcula Δχ², AIC y BIC frente a SPARC, Pantheon+ y Planck 2018, lo que sirve como plantilla para comparar otros modelos sin materia oscura.
- Estudio del Punto Frío del CMB: el anexo Eridano y su código asociado permiten reproducir el análisis direccional mediante efecto ISW, útil para grupos que investigan anomalías del fondo cósmico.
- Análisis de curvas de rotación galácticas: la integración numérica con el umbral a₀ = 1,02 × 10⁻¹⁰ m/s² permite contrastar predicciones con datos de rotación de galaxias sin invocar halos de materia oscura.
- Revisión por pares y replicación: al publicarse con DOI en Zenodo y licencia dual MIT/CC-BY-4.0, el material es citables y reutilizable en revisiones abiertas de literatura cosmológica.
- Base para extensiones teóricas: la especificación geométrica y las adendas sirven como punto de partida para desarrollar variantes del modelo (por ejemplo, cambios en γ o en la profundidad óptica τ) y revalidarlas con la misma suite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en el formato habitual (MMLU, HumanEval, GSM8K) porque no es un modelo de lenguaje. La model card reporta únicamente métricas de bondad de ajuste cosmológica (Δχ², AIC, BIC) frente a SPARC, Pantheon+ y Planck 2018, pero no se incluyen los valores numéricos en la información disponible.

## Requisitos de hardware

- No requiere GPU: la suite está pensada para ejecutarse en CPU con Python 3.9 o superior.
- Dependencias: `numpy`, `scipy`, `sympy` y `matplotlib`, instalables con `pip install numpy scipy sympy matplotlib`.
- VRAM estimada: no aplica (0 GB de VRAM dedicada).
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente para los cálculos simbólicos y numéricos descritos.
- Cabe en cualquier equipo de consumo: portátil estándar, Raspberry Pi o contenedor ligero.
- Opciones de despliegue: ejecución directa desde terminal (`python vcsd1_derivacion_simbolica.py`, `python vcsd1_validacion_maestra.py`, `python suite_vcsd1.py`); no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del tamaño de las integraciones numéricas y de la máquina, pero el repositorio ocupa 0,0 GB y los scripts son de complejidad moderada.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otros repositorios de Hugging Face comparables de modelos cosmológicos con Einstein-Cartan y validación frente a SPARC, Pantheon+ y Planck 2018. Las alternativas habituales en cosmología (por ejemplo, suites como CLASS o CAMB) son códigos de Boltzmann, no repositorios de modelos teóricos alternativos, y no se dispone de datos para una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de aprendizaje automático: no genera texto, código ni respuestas conversacionales; cualquier uso en ese sentido es un error de categoría.
- Cero descargas y solo 2 likes en el momento de la consulta: no hay evidencia de adopción ni de revisión independiente por la comunidad.
- El repositorio no incluye pesos ni artefactos de modelo; solo PDF, scripts .py y PNG. El tamaño es de 0,0 GB.
- No se han publicado valores numéricos de los benchmarks cosmológicos en la información disponible; las afirmaciones de ajuste frente a SPARC, Pantheon+ y Planck 2018 no pueden verificarse con los datos proporcionados.
- El modelo propone prescindir de materia oscura fría y energía oscura, lo que lo sitúa en una posición heterodoxa respecto al modelo estándar ΛCDM; requiere escrutinio independiente antes de cualquier uso en investigación publicada.
- La licencia es dual (MIT para código, CC-BY-4.0 para documentación y gráficas); el uso comercial del código está permitido, pero la documentación exige atribución. Verificar los términos exactos antes de redistribuir.
- Idioma de la documentación: castellano; puede limitar su difusión en comunidades internacionales.
- Riesgo de sobreajuste teórico: los parámetros (ρ₀, s₀, H0,iso, a₀, τ, γ) están fijados y la validación se realiza contra conjuntos de datos concretos; no se documenta un análisis de sensibilidad o de incertidumbre en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PabloCT-code/VCSD-I
- DOI principal (Zenodo): 10.5281/zenodo.23438356
- Citación: Cañete Trinado, P. (2026). *Especificación Técnica y Simulación Numérica del Modelo de Isla Cósmica (VCSD-I)* (v2.1.0). Zenodo.
