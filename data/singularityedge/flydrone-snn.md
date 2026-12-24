# SingularityEdge/FlyDrone-SNN

## Resumen
FlyDrone-SNN es un sistema de control robótico bioinspirado que implementa una red neuronal de impulsos (SNN) de cerebro completo de *Drosophila melanogaster* acoplada a un entorno de simulación de cuadricóptero en MuJoCo. Lo desarrolla el usuario SingularityEdge y se publica con licencia MIT en Hugging Face. El componente central reproduce el conectoma FlyWire FAFB v783 con 138.639 neuronas y 14.792.434 sinapsis restringidas por la ley de Dale, modeladas con neuronas ALIF (Adaptive Leaky Integrate-and-Fire) sobre kernels CUDA C propios.

El sistema resuelve el problema de control de vuelo sin PID: la red recibe entradas sensoriales inspiradas en la mosca (visión DVS retinotópica en la médula y propiocepción de halterios lateralizados) y produce directamente consignas de RPM para los cuatro rotores mediante una VNC motora con impulsos. La plasticidad se implementa con e-prop causal de dos fases y neuromodulación endógena (DA PAM/PPL1, OCT y SER), lo que permite entrenamiento supervisado con DAgger y refinamiento por RL sin crítico.

Es relevante ahora porque demuestra que un conectoma biológico completo puede ejecutarse en tiempo real en una GPU de consumo (unos 550-600 MiB de VRAM en una RTX 3070 de 8 GB) dentro de un bucle cerrado de física a 120 Hz, lo que abre la puerta a arquitecturas neuromórficas verificables frente a redes densas convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SNN de tipo ALIF sobre conectoma FlyWire FAFB v783; frontend sensorial multimodal (DVS retinotópico + halterios) y VNC motora de impulsos (`1.301 DN -> 4x32 ALIF -> decodificación de tasa fija`) |
| Parametros totales | 138.639 neuronas y 14.792.434 sinapsis (magnitudes sinápticas en `flywire_v783_weights.npz`, ~60 MB) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No aplica como modelo de lenguaje; el estado es la dinámica del conectoma y la ventana sensorial del bucle a 120 Hz |
| Tipos de cuantizacion | No disponible (pesos sinápticos precompilados en NPZ; signos de Dale inmutables en `int8`) |
| Idiomas soportados | Inglés exclusivamente (`language: en`); no es un modelo generativo de texto |
| Licencia | MIT |
| Formato de pesos | NPZ (`flywire_v783_bundle.npz` ~198 MB y `flywire_v783_weights.npz` ~60 MB) con manifiesto JSON y SHA-256; repo total ~0,9 GB |

## Arquitectura y entrenamiento
La arquitectura es un modelo híbrido SNN + frontend sensorial + decodificador motor. El núcleo `AutonomousFlyBrainSNN` ejecuta 138.639 neuronas ALIF con parámetros biológicos concretos ($v_{rest}=-52$ mV, $v_{th}=-45$ mV, $\tau_m=20$ ms, $\tau_{syn}=5$ ms, $\beta=1{,}8$ mV y $\tau_a=200$ ms), homeostasis de tasa de disparo local (`h_thresh`), ganancia modulada por OCT y frenado por SER. Las sinapsis rápidas siguen la ley de Dale con signos inmutables (`ACH=+1`, `GABA=-1`, `GLUT=-1`) y se almacenan como grafos CSR separados para DA (PAM frente a PPL1), OCT y SER. Los kernels CUDA C propios cubren la integración ALIF, la aplicación de signos de Dale, la elegibilidad de e-prop y la transposición del adjunto a 3 saltos.

El entrenamiento combina dos pipelines: un preentrenado de 12 escenarios con e-prop ALIF conjunto del cerebro FlyWire y la VNC, y un pipeline de DAgger supervisado con múltiples rondas y desplazamiento temporal. El refinamiento usa e-prop RL sin crítico con aleatorización de masa e inercia, turbulencia Dryden y ráfagas de viento, además de perturbaciones de daño. La plasticidad no usa backprop clásico: emplea e-prop causal de Bellec et al. (2020) con elegibilidad de adaptación lenta (`eps_a`), puerta de DA endógena que preserva el signo y alineado con adjunto firmado del conectoma. No se documenta el número de tokens ni un corpus de texto: la señal de entrenamiento proviene de la simulación física en MuJoCo (`MJC_GND_DRAG_DW`, 240 Hz RK4 con bucle de consigna a 120 Hz).

## Capacidades
- Percepción visual inspirada en mosca: frontend DVS por diferencia de fotogramas e intensidad logarítmica con contraste de bordes espacial, mapeado retinotópicamente a columnas de médula ON (`Mi1`, `Tm3`) y OFF (`Tm1`, `Tm2`).
- Propiocepción lateralizada: IMU de halterios con oposición hemisférica (`roll`, `yaw`, `acc_y`) y señales bilaterales balanceadas (`pitch`, `acc_x`, `acc_z`).
- Control motor directo sin PID: la VNC motora traduce 1.301 neuronas descendentes a 4 grupos de 32 neuronas ALIF rápidas y decodifica consignas de RPM para los cuatro rotores (`0 spikes -> 0.0 RPM`).
- Neuromodulación endógena: liberación y decaimiento de dopamina (PAM/PPL1 con significados opuestos de recompensa/aversión), octopamina (ganancia) y serotonina (frenado).
- Plasticidad en línea: e-prop causal ALIF de dos fases con elegibilidad lenta y adjunto del conectoma a 3 saltos.
- Seguridad de arranque: decodificadores con sesgo cero (`b === 0`), de modo que sin actividad no se generan consignas de rotor.
- Robustez a perturbaciones: soporte para viento Dryden con ráfagas y escenarios de daño durante el entrenamiento y la evaluación.
- No dispone de generación de texto, razonamiento simbólico, tool calling ni capacidades multilingües.

## Casos de uso
- Control de cuadricóptero en simulación sin sintonización PID: el sistema opera en bucle cerrado a 120 Hz sobre MuJoCo, usando una red conectómica fija; como la decodificación es de sesgo cero y de tasa fija, la dinámica de vuelo no depende de ganancias ajustadas a mano.
- Investigación neuromórfica reproducible: investigadores pueden ejecutar un conectoma de *Drosophila* completo (FAFB v783) en una GPU de consumo y comparar la dinámica del SNN frente a modelos de control clásicos sin depender de hardware neuromórfico especializado.
- Estudio de plasticidad biológica: la combinación de e-prop causal, neuromodulación PAM/PPL1 y homeostasis permite experimentar con reglas de aprendizaje locales verificables frente a backprop convencional.
- Entrenamiento por imitación y RL en robótica: los pipelines de DAgger y e-prop RL sin crítico sirven como referencia para entrenar políticas con feedback humano en el bucle (HITL) y dominio aleatorizado.
- Benchmarking de kernels CUDA para SNN: los kernels propios (integración ALIF, Dale, e-prop y adjunto del conectoma) son un objetivo de prueba para medir throughput y consumo de memoria en GPUs de consumo.
- Percepción neuromórfica de bajo consumo: el pipeline DVS retinotópico más halterios digitales se puede reutilizar como frontend en sensores de visión y de inercia con arquitectura de impulsos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 550-600 MiB en GPU NVIDIA de consumo, con el grafo CSR completo residente; probado en una RTX 3070 de 8 GB.
- Repositorio completo: ~0,9 GB en disco por los archivos NPZ y las tablas del conectoma.
- GPU recomendadas: NVIDIA con soporte CUDA; cabe en GPUs de consumo (RTX 3070 o superior) y también en A100/H100 si se requieren ejecuciones en paralelo o lotes.
- Aceleradores: los kernels están escritos en CUDA C con CuPy, por lo que no hay ruta de ejecución en CPU documentada; no se mencionan backends neuromórficos de hardware (Loihi, SpiNNaker) en la información disponible.
- Despliegue: el paquete es `custom` (librería propia `flydrone_snn`), no compatible con vLLM, llama.cpp, Ollama ni TGI; se usa mediante Python, MuJoCo, CUDA y CuPy, con `examples/quickstart_flight_step.py` y `examples/watch_flight.py`.
- Latencia y throughput: no disponible; solo se documenta el bucle de simulación a 240 Hz RK4 con consigna directa de RPM a 120 Hz.
- Entorno: `viewer_hud.py` aporta visor 3D de MuJoCo con HUD RGB/DVS conmutable con la barra espaciadora.

## Comparativa con modelos similares

| Modelo | Naturaleza | Escala | Contexto / bucle | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlyDrone-SNN (este) | SNN ALIF sobre conectoma FlyWire v783 + MuJoCo | 138.639 neuronas, 14,79 M sinapsis | Bucle físico a 120 Hz, sin ventana de texto | MIT | Hugging Face, ~0,9 GB |
| Modelos de control RL para cuadricópteros (p. ej. políticas PPO en MuJoCo) | Redes densas profundas | Decenas de miles a millones de parámetros | Bucle de control estándar; sin conectoma | Variable (a menudo MIT/Apache) | No incluidos en esta ficha |
| Modelos neuromórficos de cerebro parcial de *Drosophila* | SNN sobre subconjuntos del conectoma | Subconjuntos de decenas de miles de neuronas | Escala variable; no siempre bucle físico cerrado | Variable | No disponible en esta ficha |
| Cerebro completo FlyWire en frameworks genéricos (Brian2, NEST) | Simulación SNN sin kernels específicos | 138.639 neuronas | Sin bucle físico acoplado a 120 Hz | Variable | No comparado en la información disponible |

No se recogen cifras de rendimiento de los modelos comparables en la información proporcionada, de modo que la comparación se limita a naturaleza, escala, licencia y disponibilidad.

## Limitaciones y advertencias
- El modelo no es un LLM ni un modelo de propósito general: no genera texto, no razona simbólicamente y no admite tool calling; cualquier uso fuera del bucle de control requiere reutilizar sus componentes (frontend DVS, halterios, kernels SNN).
- Entrenado y validado en MuJoCo con el modelo de dinámica `MJC_GND_DRAG_DW` y el cuadricóptero CF2X; el rendimiento fuera de ese simulador o en hardware físico no está documentado.
- Requiere GPU NVIDIA con CUDA y CuPy; no se documenta ruta de ejecución en CPU, ROCm ni aceleradores neuromórficos.
- Los pesos NPZ son específicos de la librería `custom` y del manifiesto SHA-256; la ausencia de una verificación de integridad en el pipeline de carga puede producir estados inconsistentes.
- Riesgo de deriva por la dinámica recurrente: al ser un SNN de 138.639 neuronas con lazos de realimentación a 3 saltos, perturbaciones no modeladas (cambios bruscos de masa, inercia o fallos de rotor) pueden producir comportamientos no previstos; el entrenamiento incluye aleatorización y daño, pero no hay garantías formales.
- Las condiciones de arranque con sesgo cero implican que sin actividad de entrada no se genera empuje; un fallo del frontend sensorial lleva a caída libre, no a un control degradado suave.
- El soporte de idiomas se limita a inglés en la documentación del autor; el repositorio no incluye datos en castellano.
- Licencia MIT: permite uso comercial con atribución, pero el conectoma FlyWire FAFB v783 procede de una fuente externa cuyos términos de redistribución no se detallan en la información disponible y deben verificarse antes de uso comercial.
- Comunidad reducida: 0 descargas y 5 'likes' en el momento de la consulta, lo que limita el soporte y la validación independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SingularityEdge/FlyDrone-SNN
- Referencia de plasticidad citada en la model card: Bellec et al. (2020), "A solution to the learning dilemma for recurrent networks of spiking neurons" (no se incluye URL en la información disponible)
- Conectoma de referencia: FlyWire FAFB v783 (no se incluye URL en la información disponible)
- No se documentan enlaces a paper, blog, repositorio Git ni demo más allá de la propia ficha de Hugging Face.
