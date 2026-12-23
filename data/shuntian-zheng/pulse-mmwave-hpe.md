# shuntian-zheng/PULSE-mmWave-HPE

## Resumen

PULSE (Doppler Prompting for Stable mmWave-based Human Pose Estimation) es un modelo de estimacion de pose humana 3D a partir de senal de radar de onda milimetrica (mmWave), sin necesidad de camara. Lo desarrollan Shuntian Zheng, Jiaqi Li, Xiaoman Lu, Shuai He y Yu Guan, y se presenta en ICML 2026 con el paper arXiv:2605.13233. Resuelve el problema de reconstruir 26 articulaciones en 3D (en milimetros, relativas a la cadera) a partir de senales FMCW y sus mapas Doppler, un escenario donde la vision por computador falla por privacidad, iluminacion o presencia de obstaculos.

El modelo tiene 12,4 millones de parametros y se distribuye en dos variantes: `pulse_1f`, que usa solo el fotograma actual, y `pulse_kf`, que consume los ultimos 9 fotogramas. Ambas incorporan un pequeno estabilizador temporal que reutiliza la salida anterior. La innovacion principal es el "Doppler prompting": en lugar de mezclar libremente velocidad y posicion, la red aprende una confianza por cada indicio de velocidad y cada region de la escena atiende solo a los indicios fiables cercanos.

Es relevante ahora porque demuestra que un radar de bajo coste (TI IWR6843AOP, 60 GHz) puede sostener estimacion de pose 3D estable en entornos donde una camara no es viable, y porque publica pesos, codigo de entrenamiento y un cuaderno de Colab para reproducir el flujo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal profunda para estimacion de pose 3D con mecanismo de Doppler prompting y estabilizador temporal (detalles de capas no disponibles) |
| Parametros totales | 12,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana temporal de 1 fotograma (`pulse_1f`) o 9 fotogramas (`pulse_kf`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`); tres semillas por variante (`seed0`, `seed1`, `seed2`) |

## Arquitectura y entrenamiento

PULSE procesa la senal FMCW de un radar mmWave y su informacion Doppler para predecir 26 articulaciones en 3D. La idea central es tratar la velocidad como un prompt: la red estima una confianza para cada indicio de velocidad y restringe la atencion de cada parte de la escena a los indicios cercanos y fiables, evitando que reflexiones y ruido, que tambien parecen movimiento, contaminen la prediccion. Ambas variantes incluyen un estabilizador temporal que aprovecha la salida previa; `pulse_kf` amplia la entrada a los ultimos 9 fotogramas.

El entrenamiento se realizo sobre el conjunto mmRadPose: 12 personas, 12 ejercicios, radar de 60 GHz (TI IWR6843AOP) y captura de movimiento como verdad de referencia. La particion es por persona: los participantes 1, 2 y 12 forman el conjunto de test y el participante 3 el de validacion, sin que ninguno se usara en entrenamiento. No se indica el numero de tokens ni si hubo RLHF/DPO, algo que no aplica a este tipo de modelo.

## Capacidades

- Estimacion de pose humana 3D con 26 articulaciones, en milimetros y relativas a la cadera.
- Funcionamiento exclusivamente con radar mmWave FMCW, sin camara ni iluminacion.
- Entrada de fotograma unico (`pulse_1f`) o ventana de 9 fotogramas (`pulse_kf`) para mayor estabilidad temporal.
- Estabilizador temporal integrado que reutiliza la prediccion anterior.
- Extraccion implicita de mapas Doppler y nubes de puntos a partir de la senal cruda.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de percepcion, no de lenguaje.

## Casos de uso

- Monitorizacion de ejercicios en domicilio: con `pulse_kf` y su ventana de 9 fotogramas se puede seguir la ejecucion de rutinas de rehabilitacion o fitness sin camara, preservando la privacidad en el hogar.
- Cuidado de personas mayores: deteccion de caidas y analisis de postura en habitaciones o banos donde instalar una camara es inaceptable por privacidad.
- Ambientes con poca luz o con obstaculos: el radar atraviesa humo, vapor y ciertos materiales, por lo que sirve en cocinas industriales, saunas o zonas con iluminacion nula.
- Investigacion en sensing humano: linea base reproducible (pesos, codigo y Colab) para comparar metodos de radar HPE sobre mmRadPose.
- Robotica de interior: percepcion de la postura de un operario a 2,5-5 m para ajustar la velocidad de un brazo o un vehiculo autonomo en planta.
- Prototipado con hardware de bajo coste: el TI IWR6843AOP es un radar accesible; el modelo permite montar un demostrador de pose 3D con un coste muy inferior a un sistema de captura de movimiento.
- Analisis ergonomico en puestos de trabajo: registro de posturas durante turnos para evaluar riesgos posturales sin grabar video de los trabajadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (12,4 M de parametros, aproximadamente 50 MB en fp32), mas el coste de los mapas de radar; no se especifica oficialmente.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es sobrada; tambien cabe en CPU para inferencia por fotograma.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: libreria `radarhpe` del repositorio RadarHPE-Toolbox (instalable con `pip install huggingface_hub git+https://github.com/DandongExpress/RadarHPE-Toolbox.git`), PyTorch directo y cuaderno de Colab oficial. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel cualitativo, PULSE se distingue por combinar radar mmWave de bajo coste, 26 articulaciones en 3D y pesos abiertos bajo licencia MIT, frente a enfoques basados en camara (que requieren vision) o en sistemas de captura de movimiento (mucho mas caros). Cualquier comparacion numerica con otros metodos de radar HPE exigiria consultar el paper arXiv:2605.13233.

## Limitaciones y advertencias

- Los pesos estan ajustados al radar y al montaje de mmRadPose: una persona, a unos 2,5-5 m delante del radar. Otro radar, habitacion o distancia requiere reentrenamiento.
- El conjunto de entrenamiento cubre 12 personas y 12 ejercicios; movimientos fuera de ese repertorio no se han visto en entrenamiento.
- Es codigo de investigacion: no debe usarse para decisiones medicas ni de seguridad.
- Riesgo de generalizacion limitada a condiciones de ruido, multipath o entornos distintos a los de captura.
- No hay informacion sobre sesgos demograficos; con 12 participantes, la diversidad es baja.
- Licencia MIT para el modelo; los datos de radar mostrados en la animacion (mmRadPose, de L. Engel et al.) estan bajo CC BY-SA 4.0, con obligaciones de atribucion y share-alike si se reutilizan.

## Enlaces

- Hugging Face: https://huggingface.co/shuntian-zheng/PULSE-mmWave-HPE
- Paper (arXiv): https://arxiv.org/abs/2605.13233
- Codigo: https://github.com/DandongExpress/Doppler-Prompting-for-Stable-mmWave-based-Human-Pose-Estimation
- Tutorial para principiantes: https://dandongexpress.github.io/RadarHPE-Toolbox/
- Cuaderno de Colab: https://colab.research.google.com/github/DandongExpress/RadarHPE-Toolbox/blob/main/notebooks/radar_to_pose.ipynb
- Conjunto de datos mmRadPose: https://zenodo.org/records/14738837
- Web del autor: https://zhengshuntian.github.io/
