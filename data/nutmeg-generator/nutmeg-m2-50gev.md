# NUTMEG-Generator/nutmeg-m2-50gev

## Resumen

NUTMEG M2 (50 GeV) es un generador neuronal de eventos neutrino-núcleo desarrollado por la organización NUTMEG-Generator. No es un modelo de lenguaje: es un modelo generativo especializado en física de partículas que produce estados finales completos de interacciones entre neutrinos y núcleos, con cierre exacto de cuadrimomento. Cubre el rango de energías de 0,11 a 50,0 GeV a través de 18 canales de reacción, incluyendo neutrinos muónicos y electrónicos (y sus antineutrinos) sobre argón-40, carbono-12, oxígeno-16, protón y neutrón.

El modelo resuelve un problema clásico en física de neutrinos: la discrepancia entre generadores de eventos tradicionales (GENIE, NEUT, NuWro, GiBUU) que produce incertidumbres sistemáticas significativas en experimentos como DUNE o Hyper-Kamiokande. NUTMEG aprende una variedad latente continua de 16 dimensiones sobre 16 configuraciones de generadores previos, permitiendo generar eventos que interpolan entre ellos de forma coherente y con conservación exacta de energía-momento.

La arquitectura NUTMEG M2 combina una composición factorizada (C + K) con una cinemática de cierre exacto, un backbone de aproximadamente 21,5 millones de parámetros y una cabeza nativa de sección eficaz total (RateHeadM2). El checkpoint publicado corresponde al paso 80.000 con pesos EMA, en formato PyTorch, con licencia MIT y un tamaño de repositorio de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NUTMEG M2 (composición factorizada C + K con cinemática de cierre exacto) |
| Parametros totales | ~21,5 M (backbone de cinemática base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; condicionado por energía 0,11–50,0 GeV) |
| Tipos de cuantizacion | No disponible (pesos en precisión completa para cierre relativista en float64) |
| Idiomas soportados | Inglés (documentación y CLI) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`), más `worlds.json` y `config.json` |
| Checkpoint | Paso 80.000 (pesos EMA) |
| Capacidad de estado final | `slot_cap = 120` partículas ordinarias + remanente nuclear sin restricción |
| Techo de momento en CM | `qmax = 60,0 GeV/c` |
| Registro de partículas | `nutmeg_particle_registry_v2` (545 especies PDG) |
| Canales de reacción | 18 |
| Cabeza de sección eficaz | `RateHeadM2` (`direct_log_sigma_over_e`, 16 nudos en [0,11, 50,0] GeV) |
| Condicionamiento latente | Embedding latente continuo de 16D (calibrado con métrica de Fisher) |
| Formato NUTMEG | `m2_multichan_v1` |

## Arquitectura y entrenamiento

NUTMEG M2 emplea una arquitectura propia denominada NUTMEG M2, que combina una composición factorizada (C + K) con un mecanismo de cierre cinemático exacto. El backbone de cinemática `base` tiene aproximadamente 21,5 millones de parámetros y genera estados finales exclusivos con hasta 120 partículas ordinarias más un remanente nuclear sin restricción. La conservación exacta de energía-momento se impone por construcción, con residuales máximos del orden de 10^-14 GeV en momento y 10^-12 GeV² en la condición on-shell.

El entrenamiento se realiza sobre 16 configuraciones de generadores de eventos previos convertidos a shards HDF5 estandarizados (NUTMEG v2): 9 variantes de GENIE (incluyendo G18_10a_02_11a, AR23_20i_00_000, G21_11a_00_000 y varias tunes NUISANCE y CRPA), 3 de NEUT (5.8.0 default, 5.8.0 DCC, 5.4.0 Pittsburgh2019), 3 de NuWro (19.02.2 LFG_RPA, 25.3.1 default, 19.02.2 SF) y 1 de GiBUU (2025p1 default, solo canal CC, usado como holdout de Fisher). El modelo aprende una variedad latente continua de 16 dimensiones calibrada con métrica de Fisher entre familias de generadores. Se aplica regularización teórica con consistencia analítica de scattering a nivel Born (modo T1, `--theory-penalty-mode t1`). Los benchmarks fuera de distribución (G18_10a_hf_qel, NEUT 5.9.2, NuWro 25.11.1) nunca se ven durante el entrenamiento.

## Capacidades

- Generación de eventos neutrino-núcleo en 18 canales de reacción: ν_μ, anti-ν_μ, ν_e y anti-ν_e sobre Ar-40, C-12, O-16, protón y neutrón.
- Cobertura energética continua de 0,11 a 50,0 GeV (con banda de transición 9–10 GeV excluida de los bancos de entrenamiento).
- Cierre exacto de cuadrimomento evento a evento (residual máximo ≤ 9,95e-14 GeV en momento y ≤ 4,09e-12 GeV² on-shell).
- Generación de remanentes nucleares sin restricción de estado final.
- Predicción nativa de sección eficaz total mediante la cabeza RateHeadM2 (16 nudos en el rango de energía).
- Interpolación continua entre 16 generadores previos a través del espacio latente de 16 dimensiones.
- Muestreo condicionado por canal, energía e identificador de mundo (generador de referencia).
- Interfaz de línea de comandos (`nutmeg sample`, `nutmeg download`) y API de Python.
- Soporte de pesos EMA para inferencia estable.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso: es un modelo generativo específico de dominio físico.

## Casos de uso

- Análisis de oscilación de neutrinos en DUNE: generar muestras de eventos ν_μ–Ar40 y ν_e–Ar40 en el rango 0,2–10 GeV con el CLI para estimar sistemáticas de generador en la señal de aparición de ν_e, aprovechando la interpolación latente entre GENIE, NEUT, NuWro y GiBUU.
- Evaluación de incertidumbres sistemáticas: usar el espacio latente de 16 dimensiones para producir ensembles de eventos que cubren la dispersión entre generadores, cuantificando la incertidumbre teórica en análisis de sección eficaz.
- Validación cruzada de generadores tradicionales: comparar las predicciones de NUTMEG contra GENIE o NuWro en canales y rangos energéticos específicos mediante los tests KS reportados (E_lep, Q2, multiplicidad) para detectar discrepancias.
- Generación rápida de muestras para estudios de reconstrucción: producir 25.000 eventos ν_μ–Ar40 en segundos para entrenar y validar algoritmos de reconstrucción de energía y dirección en detectores de argón líquido.
- Predicción de secciones eficaces totales: usar RateHeadM2 para obtener σ(E) con error relativo RMS del 0,51% frente a G18_10a NUISANCE en 0,25–4,875 GeV, útil en ajustes de flujo y normalización.
- Estudios de física más allá del Modelo Estándar: generar estados finales con remanentes nucleares sin restricción para analizar señales de interacciones coherentes o búsquedas de neutrinos estériles en rangos de alta energía (9–50 GeV).
- Docencia y formación: emplear el modelo como generador didáctico de eventos con conservación exacta de cuadrimomento verificable, útil para enseñar cinemática relativista y análisis de datos en física de partículas.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor |
|---|---|---|
| Validación 6 canales (`physics_validation_step80k`) | Fracción de eventos válidos | 66.391 / 66.391 (100,00%) |
| Conservación exacta (`physics_validation_step80k`) | Máx. ‖ΔP_lab‖ / residual on-shell | ≤ 9,95e-14 GeV / ≤ 4,09e-12 GeV² (100% ledger exacto) |
| Cinemática broadband (`physics_validation_step80k`) | KS de E_lep / Q2 (νμ–Ar40, νμ–C12, anti-νμ–Ar40, νe–Ar40, anti-νe–O16) | 0,0084–0,0186 (E_lep), 0,0115–0,0131 (Q2), topo_tvd = 0,0044–0,0141 |
| RateHeadM2 sección eficaz total | Error relativo RMS vs G18_10a NUISANCE (0,25–4,875 GeV) | 0,51% (máx. 1,07%; 0,22%–0,81% vs curvas truth en Ar40/C12) |
| Matriz 6 canales alta estadística (`headline_6ch_131k`, [0,11, 50) GeV) | Conservación y KS lepton/multiplicidad nativos | valid_frac = 1,0000 en Ar/C/O; KS lepton_p = 0,002–0,021; KS multiplicidad = 0,001–0,016 |
| Alta energía (`high_e_9to50gev_131k`, 1/E [9, 50) GeV) | νμ–C12 (AR23_20i / G18_10a, 131k) | KS E_lep = 0,0044 / 0,0062; KS Q2 = 0,0041 / 0,0045; KS remanente = 0,014 / 0,022 |
| Alta energía (`high_e_9to50gev_131k`, 1/E [9, 50) GeV) | νμ–Ar40 (AR23_20i / G18_10a, 131k) | KS E_lep = 0,0279 / 0,0136; KS Q2 = 0,0140 / 0,0104; KS multiplicidad = 0,0 (truncado en la información disponible) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,1 GB, por lo que el modelo es muy ligero (backbone de ~21,5 M de parámetros).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el CLI selecciona `cuda` automáticamente con `--device auto`. En Apple Silicon se ejecuta en CPU porque MPS no soporta float64.
- Cabe en GPU de consumo: sí, dado el tamaño reducido del checkpoint (0,1 GB) y los ~21,5 M de parámetros; no se especifican modelos concretos en la información disponible.
- Opciones de despliegue: instalación vía `pip install git+https://github.com/NUTMEG-Generator/nutmeg.git`; uso mediante CLI (`nutmeg download`, `nutmeg sample`) o API de Python (`resolve_model_checkpoint`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este dominio).
- Latencia y throughput: no disponibles en la información proporcionada. El ejemplo del CLI genera 25.000 eventos ν_μ–Ar40 en el rango 0,2–10 GeV, pero no se indica el tiempo de ejecución.
- Nota importante: el cierre relativista exacto requiere float64; en macOS Apple Silicon se fuerza CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NUTMEG M2 50 GeV | Generador neuronal de eventos neutrino-núcleo | ~21,5 M | 0,11–50,0 GeV, 18 canales | MIT | Hugging Face + GitHub |
| GENIE | Generador Monte Carlo tradicional | No aplica (código Fortran/C++) | Amplio rango, múltiples tunes | GPL / acuerdo académico | Distribución propia |
| NEUT | Generador Monte Carlo tradicional | No aplica | Amplio rango, usado en Super-K/T2K | Acuerdo académico | Distribución propia |
| NuWro | Generador Monte Carlo tradicional | No aplica | Amplio rango, múltiples modelos | GPL | Distribución propia |
| GiBUU | Generador Monte Carlo tradicional | No aplica | Amplio rango, transporte hadrónico | Acuerdo académico | Distribución propia |

NUTMEG M2 se distingue de los generadores tradicionales por ser un modelo neuronal que interpola entre ellos y garantiza cierre exacto de cuadrimomento, mientras que GENIE, NEUT, NuWro y GiBUU son simuladores Monte Carlo basados en modelos físicos explícitos. No se dispone de comparativas de rendimiento directas entre NUTMEG y estos generadores en la información proporcionada más allá de los tests KS reportados.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo aprende de 16 configuraciones de generadores previos, por lo que hereda sus sesgos teóricos y no puede predecir física fuera de la cobertura de esos generadores.
- Riesgo de alucinación: como modelo generativo, puede producir eventos plausibles pero no físicamente correctos en regiones poco representadas del espacio de fases; los tests KS reportados mitigan pero no eliminan este riesgo.
- Limitaciones de contexto o idioma: la banda de transición 9–10 GeV está excluida de los bancos de entrenamiento; el modelo está documentado solo en inglés y no procesa texto libre.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución; sin embargo, el uso en producción científica debe citar el modelo y validar contra datos experimentales.
- Caveat de precisión: el cierre exacto requiere float64, lo que impide ejecución en MPS de Apple Silicon y puede limitar el despliegue en algunos aceleradores.
- Dependencia de generadores: la calidad de la interpolación latente depende de la cobertura y calidad de los 16 generadores de entrenamiento; los benchmarks OOD (G18_10a_hf_qel, NEUT 5.9.2, NuWro 25.11.1) no se han visto en entrenamiento y su rendimiento no está garantizado.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; modelo recién publicado (diciembre de 2026) sin validación independiente por la comunidad.
- No apto para: tareas de lenguaje natural, visión, audio, agentes o tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/NUTMEG-Generator/nutmeg-m2-50gev
- Organización en Hugging Face: https://huggingface.co/NUTMEG-Generator
- Repositorio de código y CLI: https://github.com/NUTMEG-Generator/nutmeg
- No se han encontrado papers, blogs, demos ni otros enlaces en la información disponible.
