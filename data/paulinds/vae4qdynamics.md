# PaulinDS/VAE4QDynamics

## Resumen

VAE4QDynamics es un conjunto de pesos entrenados (en JAX/Flax) de autoencoders variacionales (VAE) publicados junto al artículo *Interpretable machine learning of quantum dynamics reveals slow scars in driven Rydberg arrays* (de Schoulepnikoff et al., arXiv:2612.18565). El modelo no es un modelo de lenguaje: recibe series temporales de mediciones proyectivas de una cadena de espines (tensor de forma `(T, N)`, con T instantes y N sitios) y las comprime en un espacio latente de 5 dimensiones. Condicionado a esos latentes y a un tiempo t, el decodificador genera instantáneas de la distribución de mediciones aprendida.

El repositorio incluye dos modelos entrenados: uno para la cadena PXP conducida (N = 14, condiciones periódicas, estado inicial de Néel, ω = 3) y otro para el quench de la cadena de Ising con campo transversal (TFIM, N = 12, estado inicial |+⟩^⊗N, K = 8 frecuencias). La relevancia reside en su interpretabilidad: tras el entrenamiento, los latentes activos (los de menor log-varianza media) separan los distintos regímenes dinámicos y señalan los observables que los distinguen, lo que permite identificar cicatrices cuánticas de muchos cuerpos (quantum many-body scars) de forma automática.

El repositorio ocupa 1,2 GB y los pesos se distribuyen como diccionarios de Python serializados con `pickle`, cuyos arrays son objetos JAX, por lo que requieren `jax` instalado para su carga. No hay pipeline declarado, ni idiomas, ni descargas registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE con encoder transformer espacio-temporal y decoder autorregresivo con cabeza Galerkin amortiguada |
| Parametros totales | no disponible (el repositorio ocupa 1,2 GB, pero no se desglosa el numero de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de forma `(T, N)` con N = 14 (PXP) o N = 12 (TFIM); T = 101 (PXP, 20 periodos de conduccion) y T = 76 (TFIM, t en [0, 15]) en entrenamiento |
| Tipos de cuantizacion | no disponible (los pesos son arrays JAX en precision de 64 bits; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo fisico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pkl` (diccionarios Python serializados con arrays JAX/Flax) y `.npz` para los datos |

Dimensiones del espacio latente: 5 en ambos modelos. Numero de bases del decoder: 8 (`num_basis=8`, equivalente a P + 1 con P = 7).

## Arquitectura y entrenamiento

El encoder es un transformer espacio-temporal: bloques de atencion sobre los sitios de cada instantánea y sobre los tiempos de la serie, seguidos de un pooling por atencion. Produce la media y el logaritmo de la varianza de una posterior gaussiana de 5 dimensiones. El decoder modela autorregresivamente p(x_i | x_{<i}, z, t) sobre los sitios mediante capas de transformer que alternan self-attention causal sobre los resultados previos y cross-attention hacia los latentes (8 cabezas). La salida final es una capa densa que emite P + 1 = 8 vectores de base resueltos por sitio, φ_i^(p). El tiempo entra solo en el ultimo modulo, una cabeza Galerkin amortiguada: los logits son ℓ_i(t) = φ_i^(0) + Σ_p c_p(t) φ_i^(p), donde cada c_p(t) es una suma de K oscilaciones amortiguadas cuyas frecuencias, tasas de decaimiento y amplitudes fijan los latentes. La funcion objetivo es un β-VAE: log-verosimilitud negativa mas β veces la divergencia KL.

Configuracion concreta por modelo:

| | TFIM | PXP conducido |
|---|---|---|
| Capas / ancho del encoder | 2 / 8 | 2 / 8 |
| Capas / ancho / cabezas del decoder | 3 / 32 / 8 | 6 / 32 / 8 |
| Frecuencias K | 8 | 16 |
| Tasa de decaimiento inicial (`tau_init`) | 1e-3 | 0.1 (por periodo de conduccion) |
| β (`gamma` en el codigo) | 0.15 | 0.07 |
| Conjunto de entrenamiento | 5 valores de g, 1000 series cada uno, T = 76 en [0, 15] | 6 parches rectangulares de la malla 41 × 41, 500 series por parametro de conduccion, T = 101 sobre 20 periodos |
| Optimizador, epocas, tamano de lote | AdaBelief (lr 1e-3), 500, 750 | AdaBelief (lr 1e-3), 200, 500 |

Las unidades de tiempo son 1/J para el TFIM y el periodo de conduccion 2π/ω para la cadena PXP. Los modelos se entrenaron en modo de 64 bits (`jax_enable_x64`).

## Capacidades

- Compresion de series temporales de instantáneas de cadenas de espines en un latente gaussiano de 5 dimensiones.
- Generacion de instantáneas muestreadas de la distribucion de mediciones aprendida, condicionadas a los latentes y al tiempo t (decodificacion autorregresiva por sitio).
- Extrapolacion temporal: el ejemplo de la model card genera instantáneas a t = 30 periodos de conduccion, fuera de la ventana de entrenamiento.
- Identificacion de regimenes dinamicos mediante los latentes activos (los de menor log-varianza media) y de los observables discriminantes.
- Deteccion de cicatrices cuanticas de muchos cuerpos (quantum many-body scars) en arreglos de Rydberg conducidos.
- Interfaz programatica en JAX/Flax (`qdisc.dynamics.core.Traj_class_learned_cpVAE`, `get_sample`).
- No soporta tool calling, agentes, vision, audio ni procesamiento de lenguaje: no es un modelo generativo de texto.

## Casos de uso

- Investigacion en simulacion cuantica: entrenar y analizar el VAE sobre snapshots de cadenas PXP conducidas para separar regimenes dinamicos (termalizacion frente a cicatrices) sin etiquetas supervisadas.
- Analisis de datos de experimentos con atomos de Rydberg: comprimir series temporales de mediciones proyectivas reales de N = 14 sitios y proyectarlas en el latente para clasificar el comportamiento dinamico observado.
- Estudio de quenches en TFIM: usar el modelo de 12 sitios y 8 frecuencias para inferir la dinamica de magnetizacion (se incluye `magn_avg_trainset` y `magn_avg_testset`) y validar sobre 50 valores de g no vistos en entrenamiento.
- Prediccion fuera de ventana: generar instantáneas a tiempos posteriores a los de entrenamiento (por ejemplo, t = 30 periodos) para comparar con simulaciones exactas o nuevos datos experimentales.
- Descubrimiento de observables interpretables: ordenar los latentes por log-varianza media, aislar los activos y correlacionarlos con magnitudes fisicas para proponer nuevos diagnosticos experimentales.
- Docencia y reproduccion cientifica: los notebooks en `projects/VAE4QDynamics` reproducen las figuras del articulo (Fig. 2a, b y Fig. 3) sobre los mismos pesos publicados.
- Benchmark de representaciones generativas: servir como referencia de un VAE con cabeza Galerkin amortiguada frente a modelos secuenciales (RNN, transformer puro) en datos de espines 1D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los archivos `pkl` incluyen historiales de entrenamiento (`history_loss`, `history_loss_KL`, `history_loss_RC`, `history_logvar` registrados cada 10 pasos), pero la model card no reporta cifras comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 1,2 GB, repartido entre los dos `.pkl` de pesos y los archivos de datos.
- El ejemplo de uso carga `pxp_driven_dataset.npz` con unos 5,3 GB en memoria RAM para recortar un subconjunto de series; dicha carga es de datos, no de pesos.
- GPU recomendadas: no disponibles. Los pesos son arrays JAX en 64 bits, lo que reduce el rendimiento en GPU de consumo (las GPU consumer tienen tasas de FP64 muy bajas) y favorece CPU o GPU de centro de datos.
- Cabe en GPU de consumo: no se documenta; la limitacion practica es el soporte de FP64 en JAX mas la RAM necesaria para los datos, mas que la VRAM de los pesos.
- Opciones de despliegue: JAX nativo con `qdisc` (libreria `qic-ibk/qdisc`); no hay exportacion documentada a ONNX, GGUF, TensorRT ni integracion con vLLM, Ollama, llama.cpp o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos comparables de VAE interpretables para dinamica cuantica de muchos cuerpos.

## Limitaciones y advertencias

- Dominio muy restringido: los modelos solo funcionan con cadenas de espines de N = 14 (PXP) o N = 12 (TFIM), con las condiciones de contorno y estados iniciales indicados; cualquier otra geometria exige reentrenar.
- Entrada fija en tiempo: las series PXP se entrenaron con T = 101 sobre 20 periodos y las TFIM con T = 76 en [0, 15]; la extrapolacion a t = 30 es una demo, no una garantia de fiabilidad.
- La rejilla temporal debe coincidir con la usada en entrenamiento (`t = np.arange(451) / 10` en el ejemplo), en unidades de 2π/ω o de 1/J segun el modelo.
- Serializacion con `pickle`: cargar archivos `.pkl` de terceros implica riesgo de ejecucion arbitraria; conviene verificar la procedencia o auditar el contenido antes de desempaquetar.
- Dependencia de JAX con `jax_enable_x64=True`: si se carga en 32 bits, los resultados pueden diferir de los del articulo.
- No es un modelo de lenguaje: no admite prompts, tool calling ni conversacion; no tiene sesgos linguisticos pero si los sesgos propios de las distribuciones de entrenamiento simulado.
- Riesgo de alucinacion equivalente a la generacion de muestras que no correspondan a la distribucion fisica real, especialmente fuera de la ventana de entrenamiento.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios, sin restricciones de tipo copyleft.
- El estado de uso es incipiente (0 descargas y 0 likes en el momento de la consulta): no hay evidencia comunitaria de estabilidad ni soporte.
- El articulo de referencia tiene identificador arXiv:2612.18565 y fecha de creacion del repositorio de noviembre de 2026; verificar su disponibilidad y version final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PaulinDS/VAE4QDynamics
- Dataset de entrenamiento: https://huggingface.co/datasets/PaulinDS/VAE4QDynamics
- Articulo: arXiv:2612.18565 (*Interpretable machine learning of quantum dynamics reveals slow scars in driven Rydberg arrays*, de Schoulepnikoff et al.)
- Repositorio de codigo QDisc: https://github.com/qic-ibk/qdisc
- Notebooks y figuras del articulo: https://github.com/qic-ibk/qdisc/tree/main/projects/VAE4QDynamics
- Archivo de pesos PXP: `VAE4QDynamics_PXPscars_TrajClass_VAE_data.pkl` (entrenado con `pxp_driven_dataset.npz`)
- Archivo de pesos TFIM: `VAE4QDynamics_TFIM_TrajClassK8_VAE_data_model0.pkl` (entrenado con `tfim_snapshots_1d.npz`)
