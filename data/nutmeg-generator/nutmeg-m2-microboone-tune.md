# NUTMEG-Generator/nutmeg-m2-microboone-tune

## Resumen

NUTMEG M2 MicroBooNE Tune es un generador de eventos para física de neutrinos de alta energía, desarrollado por la organización NUTMEG-Generator. No es un modelo de lenguaje: se trata de un modelo generativo basado en PyTorch que produce eventos de dispersión neutrino-núcleo, concretamente νμ–⁴⁰Ar, calibrado contra las medidas publicadas por el experimento MicroBooNE en el haz BNB (Booster Neutrino Beam). El modelo parte de una base fundacional unificada (QMAX=60, rango 0,11–50,0 GeV) y añade un ajuste experimental específico para MicroBooNE.

La relevancia del modelo reside en que combina la generación de eventos con cuantificación de incertidumbre (UQ) de 112 dimensiones, empaquetada en bundles `UQReleaseBundle` que permiten calcular bandas de incertidumbre y covarianzas PSD en CPU puro NumPy en menos de 0,1 s. Esto es poco habitual en generadores de eventos de física de partículas, donde la propagación de incertidumbres suele requerir simulaciones Monte Carlo costosas.

El repositorio incluye dos brazos centrales (uno con LoRA fusionado y otro con pesos completos), un adaptador LoRA independiente, y soporte para transferencia entre núcleos (⁴⁰Ar → CH) sin reentrenamiento, orientada a validaciones cruzadas con T2K ND280 y MINERvA LE. El tamaño del repositorio es de 0,2 GB y la licencia es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo generativo de eventos basado en PyTorch (detalles internos de la red no disponibles en la información proporcionada) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplica (no es un modelo de lenguaje); rango de energía del modelo base: 0,11–50,0 GeV |
| Tipos de cuantización | no disponible (se distribuyen pesos FP32 EMA) |
| Idiomas soportados | en (documentación y metadatos; el modelo no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, `model_r10_bma_full.pt`, `lora_adapter_r10_bma.pt`), NumPy (`.npz` para bundles UQ) |

## Arquitectura y entrenamiento

El modelo se construye sobre la base fundacional `NUTMEG-Generator/nutmeg-m2-50gev` (QMAX=60, step=80.000 EMA, `k_backbone=base`, `slot_cap=120`, rango [0,11, 50,0) GeV). Sobre esa base se aplica un ajuste experimental mediante un solver de Gauss–Newton regularizado con perfilado de covarianza Woodbury y shrinkage con reconocimiento de rango `T1 x T2`. El brazo central por defecto (`r10_full_p2_bma_lora`) fusiona un LoRA con promedio esférico BMA (spherical-BMA) en los pesos EMA FP32, con `SC_LORA_RMS_FIX=1`. Se ofrece además un brazo de pesos completos (`r10_full_p2_bma_full`) que ajusta `c`, `k`, `context` y el `zmap` base.

Los datos de calibración son las medidas publicadas de sección eficaz diferencial νμ–⁴⁰Ar de MicroBooNE en BNB (`arXiv:2609.40237` completo y `arXiv:2402.19216` 1D, 238 grados de libertad, `observable_mode="rate_shape"`). Se incluye una restricción analítica de consistencia Born (`R10_full`) como salvaguarda teórica. El modelo de tasa y flujo usa un desplazamiento log-B-spline suave de la sección eficaz total (`BLogSplineRateModel`, `rate_knots_adapt = 5`) más una base de flujo BNB compartida. La base de sensibilidad es un basis tangente universal de 112 dimensiones (`TangentBasisV112`: 16 z' + 32 C + 64 K, `univ_exp_enu_rff`). No se especifican en la información disponible el número de tokens de entrenamiento (no aplica) ni detalles de la composición del dataset más allá de los conjuntos de calibración y validación citados.

## Capacidades

- Generación de eventos de dispersión νμ–⁴⁰Ar en el rango de energía 0,2–5,0 GeV (configurable en el comando de muestreo).
- Cuantificación de incertidumbre de 112 dimensiones mediante bundles `UQReleaseBundle` con cálculo de bandas Central + T2 + T1 (Term 1 y Term 2) y covarianzas conjuntas estrictamente PSD.
- Evaluación de observables personalizados en CPU puro NumPy en menos de 0,1 s (sin llamadas a PyTorch).
- Transferencia entre núcleos sin reentrenamiento: ⁴⁰Ar → CH, validada contra T2K ND280 y MINERvA LE.
- Dos brazos centrales intercambiables (LoRA fusionado y pesos completos) para comparación de sistemáticas.
- Soporte de validación ciega contra bloques multi-diferenciales 1D, 2D y 3D de MicroBooNE Track 5a (621 grados de libertad en `all_14_blocks`).
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: es un modelo específico de dominio físico.

## Casos de uso

- Análisis de sección eficaz diferencial en MicroBooNE: el modelo genera eventos νμ–⁴⁰Ar calibrados contra las medidas publicadas, permitiendo comparar predicciones con datos en modo `rate_shape` con 238 grados de libertad y propagar sistemáticas experimentales y de modelo nuclear de forma conjunta.
- Propagación de incertidumbres en análisis de oscilación de neutrinos: los bundles UQ de 112 dimensiones permiten construir covarianzas PSD para observables personalizados (por ejemplo, momento del muón líder en 6 bins) en menos de 0,1 s, sustituyendo campañas Monte Carlo costosas.
- Validación cruzada entre experimentos: la transferencia cero-reentrenamiento ⁴⁰Ar → CH permite predecir secciones eficaces en T2K ND280 y MINERvA LE y comparar con sus publicaciones (`arXiv:1802.05078`, Phys. Rev. Lett. 121, 022504), útil para estudios de universalidad y modelos nucleares.
- Estudios de sistemáticas nucleares: el brazo de pesos completos (`model_r10_bma_full.pt`) permite evaluar el impacto de la elección de parámetros ajustados (`c`, `k`, `context`, `zmap`) frente al brazo LoRA, informando la elección de modelo en análisis de precisión.
- Generación de muestras para entrenamiento de clasificadores de eventos: el comando `nutmeg sample` produce ficheros HDF5 con 25.000 eventos (configurable) en el rango 0,2–5,0 GeV, utilizables como conjunto sintético para pipelines de reconstrucción y selección.
- Docencia y divulgación en física de neutrinos: la API de Python y el ejemplo puro NumPy permiten construir observables y visualizar bandas de incertidumbre sin infraestructura de simulación completa, facilitando ejercicios prácticos sobre ajustes y covarianzas.
- Desarrollo de análisis reproducibles: la combinación de pesos versionados, bundles UQ en `.npz` y código MIT en `github.com/NUTMEG-Generator/nutmeg` permite reproducir ajustes y validaciones de forma determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una "Validation Summary" con resultados lado a lado para ambos brazos centrales (`p2_bma_lora` y `p2_bma_full`), pero los valores numéricos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,2 GB, lo que sugiere que el modelo cabe holgadamente en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible. El muestreo se ejecuta vía PyTorch; la evaluación UQ se ejecuta en CPU puro NumPy.
- ¿Cabe en GPU de consumo? Probable dado el tamaño del repositorio (0,2 GB), pero no confirmado en la información disponible.
- Opciones de despliegue: CLI `nutmeg download` y `nutmeg sample` (paquete `nutmeg`), API Python `nutmeg.uq.jvp_release.UQReleaseBundle`, `huggingface_hub.snapshot_download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: la evaluación de observables personalizados con el bundle UQ se completa en menos de 0,1 s en CPU; no se especifica latencia de muestreo de eventos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros generadores de eventos de neutrinos (por ejemplo, GENIE, NuWro, NEUT o Achilles) ni con otros modelos de la familia NUTMEG más allá de la base `nutmeg-m2-50gev`, de la que este repositorio es un ajuste derivado.

## Limitaciones y advertencias

- Modelo de dominio muy específico: solo genera eventos νμ–⁴⁰Ar (y transferencia a CH); no es un modelo de lenguaje y no debe evaluarse como tal.
- Calibración limitada a MicroBooNE BNB en el rango 0,11–50,0 GeV del modelo base; el muestreo de ejemplo se restringe a 0,2–5,0 GeV. Fuera de ese rango la validez no está garantizada.
- La transferencia ⁴⁰Ar → CH es cero-reentrenamiento y depende de la base de flujo BNB compartida; su aplicabilidad a otros haces o rangos de energía no está documentada.
- No se han publicado métricas de benchmarks en la información disponible; la validación se limita a los conjuntos citados (MicroBooNE Track 5a ciego, T2K ND280, MINERvA LE).
- Riesgo de sesgo de modelo: las predicciones heredan las sistemáticas del modelo nuclear subyacente y de la base fundacional; la salvaguarda Born es "conservadora" según la model card, lo que puede infraestimar ciertas incertidumbres.
- Licencia MIT: permite uso comercial, pero la validez física del modelo para aplicaciones fuera de física de neutrinos no está establecida.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación independiente.
- El identificador `arXiv:2609.40237` no es verificable como referencia estándar; conviene contrastar su existencia antes de citarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/NUTMEG-Generator/nutmeg-m2-microboone-tune
- Modelo base: https://huggingface.co/NUTMEG-Generator/nutmeg-m2-50gev
- Organización: https://huggingface.co/NUTMEG-Generator
- Código y librería UQ: https://github.com/NUTMEG-Generator/nutmeg
- Paper MicroBooNE (referencia completa): arXiv:2609.40237
- Paper MicroBooNE (1D): arXiv:2402.19216
- Paper T2K ND280: arXiv:1802.05078 (Phys. Rev. D 98, 032003)
- Paper MINERvA LE: Phys. Rev. Lett. 121, 022504 / Phys. Rev. D 101, 092001
