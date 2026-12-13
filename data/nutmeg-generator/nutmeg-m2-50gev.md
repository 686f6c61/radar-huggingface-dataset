# NUTMEG-Generator/nutmeg-m2-50gev

## Resumen

NUTMEG M2 (50 GeV) es un generador neuronal de eventos neutrino-núcleo desarrollado por la organización NUTMEG-Generator. No es un modelo de lenguaje: es un modelo generativo específico de física de partículas que produce estados finales exclusivos (cuatro-momentos de todas las partículas resultantes) para colisiones neutrino-núcleo, con cierre exacto de energía-momento por construcción. Cubre el rango de 0,11 a 50 GeV en 18 canales de reacción, incluyendo neutrinos muónicos y electrónicos (y sus antipartículas) sobre argón-40, carbono-12, oxígeno-16, protón y neutrón.

El modelo resuelve un problema clásico de la física de neutrinos: los generadores de Monte Carlo tradicionales (GENIE, NEUT, NuWro, GiBUU) discrepan entre sí y son costosos computacionalmente. NUTMEG M2 aprende una variedad latente continua de 16 dimensiones sobre 16 priors de generadores distintos, lo que permite muestrear eventos coherentes con cualquiera de esas familias mediante condicionamiento latente, además de ofrecer una cabeza nativa de sección eficaz total.

La relevancia actual radica en que los experimentos de oscilación de neutrinos (DUNE, Hyper-Kamiokande, SBND) necesitan simulaciones rápidas y precisas de interacciones neutrino-núcleo para reducir incertidumbres sistemáticas. El backbone cinemático tiene aproximadamente 21,5 millones de parámetros, con capacidad de hasta 119 partículas de estado final más un remanente nuclear sin restricción, y un techo de momento en centro de masas de 60 GeV/c.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NUTMEG M2 (composición factorizada C + K con cinemática de cierre exacto) |
| Parámetros totales | ~21,5 M (backbone cinemático base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; condicionamiento latente de 16D) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de física, no lingüístico; metadata declara en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, pesos EMA) + `worlds.json` + `config.json` |
| Checkpoint de entrenamiento | step = 80.000 (pesos EMA) |
| Rango de energía | 0,11–50 GeV |
| Canales de reacción | 18 |
| Capacidad de estado final | slot_cap = 120 (hasta 119 partículas + remanente nuclear) |
| Techo de momento CM | qmax = 60,0 GeV/c |
| Registro de partículas | nutmeg_particle_registry_v2 (545 especies PDG) |
| Cabeza de sección eficaz | RateHeadM2 (rate_knots = 16 en [0,11, 50,0] GeV) |
| Latente de condicionamiento | embedding continuo 16D calibrado con métrica de Fisher |
| Tamaño del repo | 0,1 GB |

## Arquitectura y entrenamiento

NUTMEG M2 emplea una arquitectura propietaria denominada M2, descrita como composición factorizada C + K con cinemática de cierre exacto. El backbone cinemático base tiene unos 21,5 millones de parámetros y genera estados finales exclusivos con cuatro-momentos, almacenando el retroceso coherente del blanco en `diagnostics/target_recoil_*`. El cierre evento a evento de energía-momento se impone por construcción, no como penalización blanda, lo que garantiza conservación exacta (residuales del orden de 1e-14 GeV en momento y 1e-12 GeV² en on-shell).

El entrenamiento se realizó sobre 16 priors de generadores de neutrinos convertidos a shards HDF5 estandarizados NUTMEG v2: nueve configuraciones de GENIE (incluyendo G18_10a_02_11a, AR23_20i_00_000, G21_11a_00_000 y varias tunes NUISANCE), tres de NEUT (5.8.0 default, 5.8.0 DCC, 5.4.0 Pittsburgh2019), tres de NuWro (19.02.2 LFG_RPA, 25.3.1 default, 19.02.2 SF) y una de GiBUU (2025p1 default, solo CC, usada como holdout de Fisher). El modelo aprende una variedad latente continua 16D calibrada con métrica de Fisher entre familias de generadores. Se aplica regularización teórica con consistencia analítica de dispersión a nivel Born (modo T1, `--theory-penalty-mode t1`). Los benchmarks fuera de distribución (G18_10a_hf_qel, NEUT 5.9.2, NuWro 25.11.1) se excluyeron estrictamente del entrenamiento.

## Capacidades

- Generación de eventos neutrino-núcleo con cuatro-momentos exclusivos y cierre exacto de energía-momento.
- Cobertura de 18 canales de reacción: neutrinos muónicos y electrónicos (y antineutrinos) sobre Ar40, C12, O16, protón y neutrón.
- Muestreo condicionado por energía en el rango 0,11–50 GeV.
- Selección de "mundo" (generador prior) mediante el registro `worlds.json`, permitiendo reproducir el comportamiento de GENIE, NEUT, NuWro o GiBUU.
- Cabeza nativa de sección eficaz total (`RateHeadM2`) con 16 knots en el rango completo de energía.
- Generación de remanentes nucleares sin restricción de número de partículas.
- Interpolación continua en el espacio latente 16D entre familias de generadores.
- CLI (`nutmeg sample`, `nutmeg download`) y API Python (`resolve_model_checkpoint`).
- Soporte de GPU CUDA y CPU; MPS de Apple Silicon no soportado por requerir float64.

## Casos de uso

- Simulación para análisis de oscilación de neutrinos: generar muestras de eventos nu_mu-Ar40 en el rango de DUNE (0,2–9 GeV) para estimar fondos y señales, sustituyendo generadores Monte Carlo lentos por inferencia neuronal con cierre exacto de conservación.
- Estudios de incertidumbre sistemática: muestrear el mismo canal bajo distintos "mundos" (GENIE, NEUT, NuWro) para cuantificar la dispersión entre generadores y propagarla a los ajustes de oscilación.
- Validación cruzada de generadores: comparar las predicciones de un generador tradicional con la salida de NUTMEG condicionada a otro mundo, identificando discrepancias en distribuciones de E_lep, Q2 y multiplicidad.
- Generación rápida de grandes muestras estadísticas: producir 25.000 eventos o más por canal en minutos, útil para entrenar clasificadores de señal/fondo o para pruebas de reconstrucción.
- Cálculo de secciones eficaces totales: usar `RateHeadM2` para obtener σ(E) con error relativo RMS del 0,51 % frente a G18_10a en el rango 0,25–4,875 GeV, evitando integraciones Monte Carlo costosas.
- Desarrollo de análisis en experimentos de alta energía: generar eventos en el rango 9–50 GeV para estudios de interacciones de neutrinos de alta energía y validación de modelos de dispersión profunda inelástica.
- Docencia y prototipado: la instalación vía pip y la CLI permiten integrar el generador en cuadernos de análisis sin infraestructura de simulación dedicada.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor |
|---|---|---|
| Validación 6 canales (step 80k) | Fracción de eventos válidos | 66.391 / 66.391 (100,00 %) |
| Conservación exacta | Máx. ‖ΔP_lab‖ / residual on-shell | ≤ 9,95e-14 GeV / ≤ 4,09e-12 GeV² |
| Cinemática broadband | KS de E_lep (5 canales) | 0,0084–0,0186 |
| Cinemática broadband | KS de Q2 (5 canales) | 0,0115–0,0131 |
| Cinemática broadband | TVD topológico | 0,0044–0,0141 |
| RateHeadM2 (σ total) | Error relativo RMS vs G18_10a (0,25–4,875 GeV) | 0,51 % (máx. 1,07 %) |
| Matriz 6 canales alta estadística (131k) | valid_frac en Ar/C/O | 1,0000 |
| Matriz 6 canales alta estadística | KS de p_leptón / multiplicidad | 0,002–0,021 / 0,001–0,016 |
| Alta energía (9–50 GeV, nu14_C12) | KS de E_lep (AR23_20i / G18_10a) | 0,0044 / 0,0062 |
| Alta energía (9–50 GeV, nu14_C12) | KS de Q2 (AR23_20i / G18_10a) | 0,0041 / 0,0045 |
| Alta energía (9–50 GeV, nu14_Ar40) | KS de E_lep (AR23_20i / G18_10a) | 0,0045 / 0,0028 |
| Alta energía (9–50 GeV, nu14_Ar40) | KS de Q2 (AR23_20i / G18_10a) | 0,0045 / 0,0036 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con un backbone de ~21,5 M de parámetros y pesos en float64 para el cierre relativista, la huella es modesta (del orden de cientos de MB a pocos GB según lote).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el modelo selecciona `cuda` automáticamente con `--device auto`.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier RTX con suficiente VRAM para el lote; el repositorio pesa 0,1 GB.
- Apple Silicon: MPS no soporta float64, por lo que en macOS se ejecuta en CPU.
- Opciones de despliegue: CLI `nutmeg` y API Python; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|
| NUTMEG M2 (50 GeV) | Generador neuronal neutrino-núcleo | 0,11–50 GeV, 18 canales | MIT | Hugging Face + GitHub |
| GENIE | Generador Monte Carlo tradicional | Amplia, tuneable | GPL y otras | Distribución propia |
| NEUT | Generador Monte Carlo tradicional | Amplia | Licencia propia | Distribución propia |
| NuWro | Generador Monte Carlo tradicional | Amplia | GPL | Distribución propia |
| GiBUU | Generador Monte Carlo tradicional | Amplia | Licencia propia | Distribución propia |

NUTMEG M2 se distingue de los generadores tradicionales por ser un modelo neuronal que aprende de todos ellos simultáneamente y permite interpolación latente, frente a la naturaleza determinista y costosa de los Monte Carlo. No se dispone de comparativas cuantitativas de velocidad frente a estos generadores en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de física de partículas: no es un modelo de lenguaje y no debe evaluarse con benchmarks de NLP.
- Rango de energía limitado a 0,11–50 GeV; fuera de ese intervalo la validez no está garantizada.
- Canales limitados a los 18 documentados (Ar40, C12, O16, p, n); otros núcleos o canales no están soportados.
- El mundo GiBUU se entrenó solo con enmascaramiento CC y se excluyó de la calibración del prior de incertidumbre de Fisher, por lo que su fidelidad es menor.
- Requiere float64 para el cierre relativista exacto, lo que impide su uso en MPS de Apple Silicon y puede limitar el rendimiento en algunas GPU.
- La fidelidad depende de los generadores prior: si estos tienen sesgos, NUTMEG los hereda.
- Riesgo de extrapolación incorrecta fuera de la variedad latente entrenada; no se documentan garantías de calibración de incertidumbre más allá de la métrica de Fisher.
- Licencia MIT permite uso comercial, pero la responsabilidad científica del uso en análisis de física recae en el usuario.
- No se proporcionan datos de benchmarks frente a generadores tradicionales en términos de velocidad o throughput.

## Enlaces

- Hugging Face: https://huggingface.co/NUTMEG-Generator/nutmeg-m2-50gev
- Organización en Hugging Face: https://huggingface.co/NUTMEG-Generator
- Repositorio GitHub: https://github.com/NUTMEG-Generator/nutmeg
- Los resultados de búsqueda web proporcionados no contienen enlaces relevantes al modelo (corresponden a la especia nutmeg y a servicios financieros homónimos).
