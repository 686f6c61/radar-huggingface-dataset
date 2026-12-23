# shuntian-zheng/Agile-mmWave-HPE

## Resumen

Agile-mmWave-HPE es un modelo de estimacion de pose humana 3D a partir de senales de radar de onda milimetrica (mmWave), desarrollado por Shuntian Zheng, Jiaqi Li, Minzhe Ni, Xiaoman Lu y Yu Guan, y presentado en ICME 2026. El modelo predice la pose 3D de una persona (26 articulaciones en milimetros relativas a la cadera) usando unicamente un radar FMCW de 60 GHz (TI IWR6843AOP), sin camara ni sensores opticos, lo que permite funcionar en condiciones de baja visibilidad o con requisitos de privacidad estrictos.

Su propuesta tecnica es un enfoque "guiado por fisica": en lugar de aprender a interpretar la senal de radar con una red grande, aplica reglas fijas derivadas de la fisica del radar y del movimiento humano (region donde una persona puede estar, velocidades plausibles del cuerpo) y resume la senal a tres escalas (torso, extremidades, articulaciones). Solo la red final, de 5,1 millones de parametros, se entrena. Esto lo hace especialmente adecuado para despliegue en dispositivos edge con recursos limitados.

El modelo se publica con licencia Apache 2.0, pesos en formato PyTorch (`.pt`) y una libreria propia (`radarhpe`), junto con codigo de entrenamiento en GitHub y un tutorial para principiantes. Es relevante ahora porque combina deteccion de pose sin camara con un coste computacional muy bajo, abriendo aplicaciones en monitorizacion de interiores, rehabilitacion y entornos industriales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con preprocesado guiado por fisica (reglas fijas de radar y movimiento humano) y resumen multi-escala de la senal (torso, extremidades, articulaciones); red aprendida final de 5,1 M de parametros |
| Parametros totales | 5.1 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa una trama de radar cada vez; salida de 60 tramas x 26 articulaciones x 3) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision/radar, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), tres semillas: `Agile-1F_..._seed0.pt`, `seed1`, `seed2` |

## Arquitectura y entrenamiento

El modelo sigue un diseno hibrido entre procesado clasico y aprendizaje profundo. El preprocesado es determinista y no aprendido: aplica restricciones fisicas del radar (region de espacio donde una persona puede estar) y del cuerpo humano (velocidades plausibles de movimiento) para filtrar la senal, y despues resume la informacion en tres escalas espaciales correspondientes a torso, extremidades y articulaciones. La red aprendida es pequena (5,1 M de parametros) y se encarga solo de la prediccion final de la pose. El modelo procesa una trama de radar cada vez; existe un filtro de movimiento opcional (`motion_filter=True`) sin parametros aprendidos que suaviza la salida usando predicciones previas y que no forma parte del paper.

El entrenamiento se realizo sobre el dataset mmRadPose: 12 personas, 12 ejercicios, radar de 60 GHz (TI IWR6843AOP) y captura de movimiento como ground truth. La particion es por persona: los participantes 1, 2 y 12 forman el conjunto de test y el participante 3 el de validacion; ninguno de ellos se uso en entrenamiento. Se publican tres semillas de entrenamiento (`seed0`, `seed1`, `seed2`), y `create_model` carga la semilla 0 por defecto. No se dispone de informacion sobre el numero de tokens, composicion del dataset ni uso de tecnicas de RLHF/DPO (no aplicables a este tipo de modelo).

## Capacidades

- Estimacion de pose humana 3D sin camara a partir de senal de radar mmWave FMCW.
- Prediccion de 26 articulaciones en coordenadas 3D (en milimetros, relativas a la cadera) a lo largo de secuencias de 60 tramas.
- Funcionamiento en condiciones de baja visibilidad y con preservacion de la privacidad (no captura imagenes).
- Deteccion de puntos clave (pipeline `keypoint-detection`).
- Filtro de movimiento opcional para suavizado temporal de las predicciones.
- Ejecucion en dispositivos edge gracias al reducido tamano del modelo (5,1 M de parametros).
- No dispone de capacidades linguisticas, de generacion de texto, de codigo, de tool calling ni de razonamiento multi-paso.

## Casos de uso

- Monitorizacion de personas mayores en el hogar: el modelo estima la pose 3D sin camara, lo que permite detectar caidas o patrones de movimiento anomalos respetando la privacidad en dormitorios y banos, con un radar de bajo coste y un modelo de 5,1 M de parametros desplegable en un dispositivo edge.
- Rehabilitacion fisioterapeutica: al predecir 26 articulaciones en 3D con precision milimetrica relativa a la cadera, puede registrar la ejecucion de ejercicios (los 12 ejercicios del dataset mmRadPose son un punto de partida) y comparar la trayectoria del paciente con la de referencia.
- Entornos industriales y de seguridad: en zonas con polvo, humo o iluminacion deficiente donde una camara no funciona, el radar mmWave permite supervisar posturas de trabajadores y detectar situaciones de riesgo ergonomico.
- Domotica y automatizacion del hogar: la deteccion de pose y movimiento permite activar luces, climatizacion o alertas segun la postura y actividad de los ocupantes, integrándose en sistemas de bajo consumo.
- Investigacion en sensing humano: como modelo de referencia en el toolbox RadarHPE, sirve para reproducir experimentos, comparar metodos y desarrollar nuevas tecnicas de preprocesado guiado por fisica.
- Prototipado rapido en edge: con 5,1 M de parametros y pesos PyTorch, se puede integrar en placas como Raspberry Pi o Jetson junto a un radar TI IWR6843AOP para validar aplicaciones de sensing antes de invertir en hardware mayor.
- Docencia y formacion: el tutorial oficial y el notebook de Colab permiten aprender el flujo completo desde la senal cruda de radar hasta la prediccion de pose.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,1 M de parametros en precision completa (fp32) los pesos ocupan aproximadamente 20 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no disponible; por el tamano del modelo, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es mas que suficiente, y es probable que funcione en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer actual e incluso en dispositivos edge (Raspberry Pi, Jetson Nano o similares), aunque no se especifican requisitos oficiales.
- Opciones de despliegue: libreria `radarhpe` (instalable con `pip install huggingface_hub git+https://github.com/DandongExpress/RadarHPE-Toolbox.git`), pesos PyTorch cargables con `radarhpe.create_model('agile_hpe', pretrained='shuntian-zheng/Agile-mmWave-HPE')`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el propio autor senala que muchos metodos de estimacion de pose por radar dedican la mayor parte de sus parametros a interpretar la senal, mientras que Agile lo hace con reglas fijas de fisica y deja solo 5,1 M de parametros aprendidos; no obstante, no se aportan cifras de comparacion.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agile-mmWave-HPE | 5.1 M | no disponible | no disponible | Apache 2.0 | Hugging Face + GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los pesos estan ajustados al radar y a la configuracion concreta de mmRadPose: una persona, a unos 2,5-5 m delante del radar. Otro radar, otra sala u otra distancia requieren reentrenamiento.
- El dataset contiene solo 12 personas y 12 ejercicios; los movimientos no vistos en entrenamiento pueden degradar la precision.
- Es codigo de investigacion: no debe usarse para decisiones medicas ni de seguridad.
- Riesgo de alucinacion o predicciones erroneas fuera de la distribucion de entrenamiento (posturas atipicas, multiples personas, distancias fuera de rango).
- Licencia Apache 2.0: permite uso comercial, pero los datos de radar de la animacion (mmRadPose, de L. Engel et al.) estan bajo CC BY-SA 4.0, con las obligaciones de atribucion y compartir igual que ello implica.
- No se especifican sesgos conocidos ni limitaciones de idioma (el modelo no procesa lenguaje).
- El filtro de movimiento opcional no forma parte del paper y no tiene parametros aprendidos; su comportamiento en produccion no esta documentado en detalle.

## Enlaces

- Hugging Face: https://huggingface.co/shuntian-zheng/Agile-mmWave-HPE
- Paper (arXiv): https://arxiv.org/abs/2603.08236
- Codigo (GitHub): https://github.com/DandongExpress/Agile-MmWave-Hpe
- Tutorial para principiantes: https://dandongexpress.github.io/RadarHPE-Toolbox/
- Notebook en Colab: https://colab.research.google.com/github/DandongExpress/RadarHPE-Toolbox/blob/main/notebooks/radar_to_pose.ipynb
- Dataset mmRadPose (Zenodo): https://zenodo.org/records/14738837
- Web del autor: https://zhengshuntian.github.io/
