# NUTMEG-Generator/nutmeg-m2-microboone-tune

## Resumen

NUTMEG M2 MicroBooNE Tune (`nutmeg-m2-microboone-tune`) es un paquete de generadores de eventos de física de neutrinos desarrollado por la organizacion NUTMEG-Generator. Se trata de una adaptacion experimental del modelo fundacional NUTMEG M2 (`nutmeg-m2-50gev`, con `QMAX=60` y rango energetico `[0.11, 50.0) GeV`) ajustada a las medidas de seccion eficaz de dispersion \(\nu_\mu\text{--}^{40}\mathrm{Ar}\) publicadas por el experimento MicroBooNE en el haz Booster Neutrino Beam (BNB).

El repositorio no contiene un modelo de lenguaje, sino un generador de eventos fisicos con cuantificacion de incertidumbre (UQ). Incluye dos brazos centrales: un brazo LoRA (`model.pt`, `r10_full_p2_bma_lora`) con adaptadores esfericos-BMA fusionados en pesos EMA FP32, y un brazo de pesos completos (`model_r10_bma_full.pt`). Ademas, empaqueta un haz de incertidumbre tangencial universal de 112 dimensiones (`TangentBasisV112`: `16 z' + 32 C + 64 K`) y covarianzas Woodbury que combinan incertidumbres experimentales (estadisticas y sistematicas) con incertidumbres del modelo nuclear.

Su relevancia radica en que permite generar predicciones calibradas con MicroBooNE y propagar incertidumbres de forma analitica y rapida (menos de 0,1 s en CPU en NumPy puro), ademas de evaluar transferencia entre nucleos sin reentrenamiento (\(\mathrm{Ar} \to \mathrm{CH}\)) frente a T2K ND280 y MINERvA LE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional NUTMEG M2 (`QMAX=60`, `k_backbone=base`, `slot_cap=120`); no se especifica la arquitectura interna de red neuronal |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; rango energetico `[0.11, 50.0) GeV`) |
| Tipos de cuantizacion | no disponible (pesos FP32 EMA; sin cuantizacion documentada) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), adaptador LoRA (`lora_adapter_r10_bma.pt`), bundles NumPy (`.npz`) |

## Arquitectura y entrenamiento

El modelo parte del modelo fundacional NUTMEG M2 (`nutmeg-m2-50gev`, paso `80,000` EMA, `QMAX=60`, rango `[0.11, 50.0) GeV`). Sobre esa base se aplica un ajuste experimental (tune) a las secciones eficaces diferenciales \(\nu_\mu\text{--}^{40}\mathrm{Ar}\) de MicroBooNE publicadas en `arXiv:2609.40237` (completo) y `arXiv:2402.19216` (1D), con `238` grados de libertad y `observable_mode="rate_shape"`. El brazo por defecto es `r10_full_p2_bma_lora`, que combina `R10_full` con un LoRA de BMA esferico fusionado en pesos EMA FP32 (`SC_LORA_RMS_FIX=1`). Existe tambien un brazo de pesos completos (`r10_full_p2_bma_full`) que adapta `c`/`k`/`context` y el `zmap` base.

El proceso de adaptacion emplea un solver de Gauss-Newton regularizado con perfilado de covarianza Woodbury y shrinkage consciente del rango `T1 x T2`. Como restriccion de coherencia teorica se usan las condiciones analiticas de Born consistentes de `R10_full`. El modelo de tasa y flujo combina un desplazamiento suave de seccion eficaz total mediante log-B-spline (`BLogSplineRateModel`, `rate_knots_adapt = 5`) con una base de flujo BNB compartida. La base de sensibilidad es un haz tangencial universal de 112 dimensiones sin formulas (`TangentBasisV112`: `16 z' + 32 C + 64 K`, `univ_exp_enu_rff`).

## Capacidades

- Generacion de eventos de dispersion \(\nu_\mu\text{--}^{40}\mathrm{Ar}\) en el rango `[0.11, 50.0) GeV` calibrados a MicroBooNE BNB.
- Cuantificacion de incertidumbre en 112 dimensiones mediante `UQReleaseBundle`, con bandas Central + `T2` + `T1` Term 1 + `T1` Term 2 y covarianzas conjuntas estrictamente PSD.
- Evaluacion de observables personalizados (por ejemplo, momento del muon en 6 bins) en NumPy puro, sin llamadas a PyTorch, en menos de 0,1 s en CPU.
- Transferencia entre nucleos sin reentrenamiento (\(\mathrm{Ar} \to \mathrm{CH}\)) para T2K ND280 y MINERvA LE.
- Validacion ciega frente al bloque MicroBooNE Track 5a (1D, 2D y 3D, `621` DoF en `all_14_blocks`).
- No dispone de capacidades de generacion de texto, codigo, vision, tool calling ni agentes.

## Casos de uso

- Analisis de secciones eficaces en MicroBooNE: generar muestras de eventos \(\nu_\mu\text{--}^{40}\mathrm{Ar}\) con `nutmeg sample --channel nu14_Ar40` y comparar directamente con las medidas publicadas, usando el tune calibrado a `238` DoF.
- Propagacion de incertidumbres en analisis de oscilacion: emplear `UQReleaseBundle` para obtener covarianzas conjuntas PSD de observables personalizados sin reentrenar el modelo.
- Transferencia a detectores de CH (T2K ND280, MINERvA LE): evaluar predicciones \(\mathrm{Ar} \to \mathrm{CH}\) sin reentrenamiento como validacion cruzada entre experimentos.
- Validacion ciega de modelos nucleares: contrastar las predicciones del tune frente al bloque Track 5a (`621` DoF) para estimar el sesgo del modelo nuclear subyacente.
- Estudios de sensibilidad sistematica: usar el haz tangencial de 112 dimensiones (`16 z' + 32 C + 64 K`) para cuantificar la sensibilidad de un observable a cada direccion de incertidumbre.
- Integracion en pipelines de analisis offline: el bundle NumPy permite calcular bandas de confianza al 90 % en CPU en menos de 0,1 s, lo que facilita su uso en bucles de ajuste o barridos de parametros.
- Comparacion de brazos (LoRA frente a pesos completos): seleccionar `model.pt` o `model_r10_bma_full.pt` segun el compromiso entre fidelidad de la adaptacion y coste de almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona conjuntos de validacion (MicroBooNE Track 5a con `621` DoF, T2K ND280 y MINERvA LE) pero no incluye tablas de metricas numericas comparativas.

## Requisitos de hardware

- El repositorio ocupa 0,3 GB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- La evaluacion de incertidumbres con `UQReleaseBundle` en NumPy puro se ejecuta en CPU en menos de 0,1 s para observables personalizados.
- No se especifican GPU recomendadas ni requisitos de VRAM para la inferencia del generador; el tamano del repo sugiere que cualquier GPU con unos pocos GB de VRAM es suficiente.
- Opciones de despliegue: el paquete `nutmeg` (CLI `nutmeg download` y `nutmeg sample`) y la libreria `nutmeg.uq` para el bundle de incertidumbre. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- No se proporcionan datos de latencia ni throughput para la generacion de eventos; solo el tiempo de evaluacion del bundle UQ (menos de 0,1 s en CPU).

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo fundacional base (`NUTMEG-Generator/nutmeg-m2-50gev`) es el unico referente citado, pero no se ofrecen datos comparativos de rendimiento frente a otros generadores de eventos de neutrinos.

## Limitaciones y advertencias

- El modelo esta calibrado exclusivamente a datos de MicroBooNE BNB \(\nu_\mu\text{--}^{40}\mathrm{Ar}\); su validez fuera de ese rango energetico (`[0.11, 50.0) GeV`) o de ese canal no esta garantizada.
- La transferencia \(\mathrm{Ar} \to \mathrm{CH}\) se realiza sin reentrenamiento, por lo que las predicciones en CH dependen de la generalizacion del modelo fundacional y no de un ajuste especifico.
- No se documentan sesgos conocidos ni tasas de alucinacion (no aplica a un generador de eventos fisicos), pero la incertidumbre del modelo nuclear subyacente se propaga explicitamente y debe tenerse en cuenta en produccion.
- La licencia MIT permite uso comercial, pero el uso en produccion cientifica debe citar los articulos de referencia (`arXiv:2609.40237`, `arXiv:2402.19216`, `arXiv:1802.05078`).
- El modelo solo soporta ingles en su documentacion y metadatos; no hay soporte multilingue.
- No se especifican tipos de cuantizacion ni formatos alternativos a PyTorch, lo que limita su despliegue en entornos que no dispongan de PyTorch o del paquete `nutmeg`.
- La model card esta truncada en la seccion de eleccion entre brazos, por lo que no se dispone de la guia completa de seleccion entre `model.pt` y `model_r10_bma_full.pt`.

## Enlaces

- Hugging Face: https://huggingface.co/NUTMEG-Generator/nutmeg-m2-microboone-tune
- Modelo fundacional: https://huggingface.co/NUTMEG-Generator/nutmeg-m2-50gev
- Organizacion: https://huggingface.co/NUTMEG-Generator
- Codigo y libreria UQ: https://github.com/NUTMEG-Generator/nutmeg
- Articulo MicroBooNE completo: https://arxiv.org/abs/2609.40237
- Articulo MicroBooNE 1D: https://arxiv.org/abs/2402.19216
- Articulo T2K ND280: https://arxiv.org/abs/1802.05078
