# rmems/Spikenaut-SNN

## Resumen

Spikenaut-SNN-v2 es un artefacto de investigación publicado por el usuario rmems en Hugging Face: una red neuronal de impulsos (SNN) de 16 neuronas con modelo Leaky-Integrate-and-Fire (LIF) pensada para aprender una representación temporal compacta del estado de máquina a partir de telemetría de hardware y de nodo, con destino en una FPGA Xilinx Artix-7. Forma parte de un programa de investigación más amplio denominado "Artificial Interoception / Neuromorphic Supervisor", en el que Spikenaut actúa como capa supervisora de pequeño tamaño. El nombre combina "spike" (disparo neuronal) y "naut" (navegante).

El repositorio contiene únicamente el artefacto del modelo: los ficheros de pesos en formato `.mem` para síntesis en FPGA, un `snn_model.json` con la descripción de la red y el contrato de exportación en punto fijo Q8.8. No es un modelo de lenguaje ni un transformer: es una red de impulsos con 16 neuronas, decay de 0.8515625 (tau ≈ 6.21 ms), pesos ocultos con signo mixto y una capa de salida de 48 palabras Q8.8 con tres canales de regresión `(comfort, temp, power)`.

La relevancia del artefacto es metodológica más que de rendimiento: documenta con trazabilidad de commits un pipeline de entrenamiento (SynapticDistill.jl), un contrato de exportación a hardware y sesiones de telemetría real en placa (Basys 3 con Artix-7). El propio autor advierte de que los pesos publicados no están establecidos como entrenados y de que la paridad software-FPGA no se ha medido, por lo que debe tratarse como material de investigación reproducible, no como un supervisor validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de impulsos (SNN) Leaky-Integrate-and-Fire (LIF), 16 neuronas |
| Parametros totales | 16 neuronas; pesos ocultos con signo mixto y 48 palabras Q8.8 en la capa de salida (recuento total de parámetros no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de estado temporal, no de contexto textual) |
| Tipos de cuantizacion | Punto fijo Q8.8 (contrato de exportación); ficheros `.mem` para FPGA |
| Idiomas soportados | No aplica; el tag de idioma es `code` (artefacto de código/hardware) |
| Licencia | MIT (la model card declara además Apache-2.0 en los metadatos) |
| Formato de pesos | `.mem` (memorias de FPGA) y `snn_model.json` |
| Hardware objetivo | Xilinx Artix-7 (placa Basys 3) |
| Decay / tau | decay = 0.8515625 en las 16 unidades; tau ≈ 6.21 ms con dt del diseño |
| Capa de salida | 48 palabras Q8.8, disposición neuron-major 16×3, canales `(comfort, temp, power)` |
| Entrenador | `scripts/spikenaut_train.jl` sobre SynapticDistill.jl (pin `a1fa491`) |
| Dataset asociado | `rmems/Spikenaut-SNN-Telemetry` |
| Descargas / likes | 149 descargas, 2 likes |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

La red es una SNN LIF de 16 neuronas con dinámica de decaimiento uniforme: las 16 palabras de `parameters_decay.mem` valen `00DA`, es decir, 0.8515625, lo que corresponde a la semántica `keep=0.85` del sidecar de entrenamiento y no a un `linspace(0.8, 0.95, 16)` como en versiones anteriores. Con `tau = -dt / ln(decay)` todas las unidades comparten la misma constante de tiempo de aproximadamente 6.21 ms. Los pesos ocultos tienen signo mixto y la conectividad saliente sigue la regla de Dale en proporción 12:4, con las neuronas 12 a 15 marcadas como inhibitorias.

El entrenamiento se realizó con SynapticDistill.jl en el pin `a1fa491` (semilla 123, 20 épocas), generando un export de salud PASS del sidecar Distill y un JSONL en el Hub con hash `26d7d744…`, 5 canales legales y linaje `74acdd0f`. La capa de salida se entrenó como regresión sobre tres objetivos `(comfort, temp, power)`. El artefacto incluye funciones de contrato de decisión (`replay_output_row`, `score_readout`, `replay_tick`) que aplican argmax con desempate por índice más bajo, fallo cerrado ante NaN, vacío o anchura incorrecta, y rechazo de sumas desbordadas. El autor documenta que el entrenador no se ejecuta desde este repositorio y que la procedencia de los pesos depende del pin del sidecar Distill.

## Capacidades

- Clasificación/regresión temporal sobre telemetría de hardware y de nodo mediante dinámica de impulsos.
- Tres canales de salida de regresión: `comfort`, `temp` y `power` (no una lista de acciones).
- Contrato de decisión determinista con argmax, desempate por índice y abstención configurable.
- Validación de entradas con fallo cerrado ante NaN, vectores vacíos o anchura incorrecta.
- STDP en chip habilitable por switch (SW14) en la implementación FPGA.
- Exportación a punto fijo Q8.8 y a memorias `.mem` para síntesis en Artix-7.
- Reproducción offline de sesiones de telemetría mediante `replay_log.rs` (silicon-bridge).
- No dispone de tool calling, function calling, agentes, capacidades multilingües ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Investigación en redes neuromórficas: servir como banco de pruebas mínimo (16 neuronas) para estudiar dinámica LIF, regla de Dale y STDP en hardware real sin depender de simuladores.
- Supervisión de estado de máquina en prototipos FPGA: ingerir telemetría de nodo y producir los tres canales de regresión como señal indicativa, siempre con validación humana y sin tratar la salida como decisión vinculante.
- Reproducción de sesiones de telemetría: usar `replay_log.rs` para reinyectar logs de GPU (por ejemplo, sesiones registradas de RTX 5080) y verificar el comportamiento determinista del array ante las mismas entradas.
- Docencia de flujo hardware-aware: el repositorio ejemplifica el ciclo completo de entrenamiento en Julia, exportación Q8.8, síntesis y smoke test en Basys 3, útil como material didáctico de extremo a extremo.
- Validación de contratos de exportación: emplear `replay_output_row` y `score_readout` como referencia para implementar capas de decisión fail-closed en otros pipelines neuromórficos.
- Estudio de interocepcion artificial: integrar la SNN como capa supervisora de un sistema mayor y analizar si mantiene una representación temporal útil del estado computacional interno.
- Comparación de estrategias de cuantización: medir el efecto de Q8.8 frente a alternativas de punto flotante en tareas de regresión de telemetría con presupuesto de recursos muy ajustado.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Cofire | 0.863 | Health k=none, `gpu-000170..198`, exp-009 PASS |
| All-16 (activación simultánea de las 16 neuronas) | 0.000 | Misma sesión |
| I_spikes | 223511 | Misma sesión |
| Scratch Hamming, k=none | 14.960 % | Arnés publicado; medición, sin umbral de aprobado |
| Scratch Hamming, k=4 | 49.095 % | Arnés publicado; medición, sin umbral |
| Consistencia json↔mem (ocultas) | 0/256 discrepancias | Verificación de exportación |
| Replay KCD2 | 37.664/37.664 ticks, 0 errores | Sesión completa offline |
| Sesión en vivo GTA IV | ~2,2 h, ~15,8k intercambios | Telemetría RTX 5080 en placa |
| Sesión en vivo KCD2 | ~5,2 h, 37.664 intercambios, 30.132 spikes | Telemetría RTX 5080 en placa |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ni tiene sentido aplicarlos a este artefacto. Las cifras de recursos de FPGA (LUT, potencia, registros, WNS) son estimaciones de síntesis Vivado externamente reportadas y no verificables desde el repositorio.

## Requisitos de hardware

- Inferencia en FPGA: Xilinx Artix-7, validado en placa Basys 3 con PROGRAM_OK y `step_en` como heartbeat tras BTNC en modo de estado SW15.
- No requiere VRAM de GPU para inferencia: el modelo se ejecuta en lógica programable; la GPU solo aparece como fuente de telemetría en las sesiones registradas (RTX 5080).
- Consumo de recursos: cifras de LUT, registros, potencia y WNS no disponibles de forma reproducible en el repositorio (estimaciones Vivado no incluidas).
- Despliegue en software: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el flujo previsto es síntesis HDL y ejecución en placa.
- Comunicación con el host: UART mediante silicon-bridge, con sesiones en vivo registradas como PASS el 2026-11-13.
- Latencia y throughput: no disponibles; el diseño es orientado a eventos con paso `step_en`, sin cifras publicadas de ciclos por tick ni de frecuencia de operación.
- Alternativa de consumo: cualquier FPGA con recursos suficientes para 16 neuronas LIF y memorias Q8.8; no se han publicado mínimos verificados.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spikenaut-SNN-v2 | SNN LIF para FPGA | 16 neuronas | No aplica | MIT / Apache-2.0 | Hugging Face + GitHub |
| Alternativas SNN en FPGA | SNN LIF/Synaptic | no disponible | No aplica | no disponible | no disponible |
| Frameworks neuromórficos (p. ej., simuladores SNN) | Software | no disponible | No aplica | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría con parámetros, contexto, rendimiento y licencia verificables; la comparativa cuantitativa se marca como no disponible.

## Limitaciones y advertencias

- Los pesos publicados no están establecidos como entrenados según el propio autor; el artefacto es de investigación, no un supervisor validado.
- La paridad software-FPGA no se ha medido: los errores de spikes, acciones y membrana frente al modelo software están sin cuantificar y el issue #6 sigue abierto.
- Las sesiones en vivo y los replays no constituyen mediciones de paridad; el replay de KCD2 es un registro de reproducción, no una comparación.
- Las cifras de recursos y potencia de FPGA son estimaciones de Vivado reportadas externamente; no hay RTL, constraints ni informes de síntesis en el repositorio que permitan reproducirlas.
- Las métricas de Hamming son mediciones del sidecar Distill sobre el holdout v3 fijado, no un criterio de aprobado; no deben usarse como puerta de calidad.
- La lista de acciones de cinco valores de RM-1150 (`ALLOW/WARN/THROTTLE/PAUSE/YIELD_GPU`) no está vinculada a los tres canales de salida; mapearla sería una suposición.
- Riesgo de alucinación no aplica en el sentido de modelos generativos, pero sí existe riesgo de interpretar las salidas de regresión como decisiones operativas sin validación.
- No soporta texto, código generativo, tool calling ni agentes; el tag de idioma `code` refleja la naturaleza del artefacto, no capacidades lingüísticas.
- La licencia se declara como MIT en los metadatos pero la model card menciona también Apache-2.0; conviene verificar la aplicabilidad antes de uso comercial.
- El entrenador no se ejecuta desde este repositorio, lo que limita la reproducibilidad completa del pipeline desde el artefacto publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rmems/Spikenaut-SNN
- Dataset de telemetría: https://huggingface.co/datasets/rmems/Spikenaut-SNN-Telemetry
- Repositorio GitHub: https://github.com/rmems/Spikenaut-SNN
- Commit de artefactos (pin): https://github.com/rmems/Spikenaut-SNN/commit/6965e12a6e46d29783e69f6b0fda3dda1058bd29
- Commit de la model card: https://github.com/rmems/Spikenaut-SNN/commit/c15c31da90ce67e5e7df37d60248e3195f20fd77
- PR de promoción de artefactos: https://github.com/rmems/Spikenaut-SNN/pull/47
- PR de la model card: https://github.com/rmems/Spikenaut-SNN/pull/94
- Issue del programa de investigación: https://github.com/rmems/Spikenaut-SNN/issues/7
- Issue del ramp monótono: https://github.com/rmems/Spikenaut-SNN/issues/2
- Issue de procedencia de pesos: https://github.com/rmems/Spikenaut-SNN/issues/13
- Issue de Hamming: https://github.com/rmems/Spikenaut-SNN/issues/20
- Issue de paridad software-FPGA: https://github.com/rmems/Spikenaut-SNN/issues/6
- Issue de smoke en silicio: https://github.com/rmems/silicon-hdl/issues/68
- Entrenador SynapticDistill.jl (pin): https://github.com/rmems/SynapticDistill.jl/commit/a1fa491c70397b96967ba6cf8f08c2ce2fbb2fb7
