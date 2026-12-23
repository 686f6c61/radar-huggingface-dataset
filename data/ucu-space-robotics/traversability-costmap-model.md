# ucu-space-robotics/traversability-costmap-model

## Resumen

El traversability costmap model de ucu-space-robotics es un modelo de percepcion para robotica que genera, a partir de seis fotogramas RGB-D de una camara ZED 2i, un mapa de coste cenital (bird's-eye-view) de 100 x 100 celdas de 10 x 10 cm cada una. Cada celda recibe un coste de vibracion entre 0 (terreno liso) y 1 (terreno rugoso) condicionado por la velocidad lineal y la velocidad de giro que se le pida al rover, de modo que permite responder preguntas del tipo "cuanto se va a sacudir el rover en esta zona a 0,5 m/s".

El modelo parte de WayFASTER (Gasparino et al., ICRA 2024), una red de prediccion de deslizamiento con representacion BEV, y sustituye sus dos salidas de deslizamiento (mu, nu) por una unica cabeza de coste de vibracion. La etiqueta de entrenamiento es auto-supervisada a partir de la IMU del rover: potencia de la aceleracion vertical en la banda de 1-30 Hz (metodo de Welch) en una ventana de 1 s, escalada de forma logaritmica.

Es relevante porque aborda un problema practico de navegacion off-road: predecir la rugosidad del terreno dependiente de la velocidad antes de recorrerlo, usando solo vision RGB-D y datos de IMU sin anotacion manual. El modelo es experimental y sus resultados de validacion corresponden a conducciones nuevas en emplazamientos ya vistos durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WayFASTER (red de prediccion de deslizamiento con representacion BEV) adaptada con una cabeza de coste de vibracion; MLP de 3 capas sobre caracteristicas de Fourier de \|v\| y \|omega\| (16 frecuencias, sigma = 1) y MLP por celda con salida sigmoide |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de 6 fotogramas RGB-D y salida de mapa BEV de 100 x 100 celdas (10 x 10 cm por celda) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision para robotica, sin salida de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt), con state_dict bajo la clave `state_dict` |

## Arquitectura y entrenamiento

El modelo hereda de WayFASTER la extraccion de caracteristicas BEV a partir de nubes de puntos y color, con prediccion auxiliar de profundidad (`predict_depth`) y fusion de nube de puntos (`fuse_pcloud`). Sobre esas caracteristicas BEV se anade una rama condicionada por la velocidad: las caracteristicas de Fourier de la velocidad lineal absoluta y la velocidad angular absoluta (16 frecuencias, sigma = 1) pasan por un MLP de 3 capas, se combinan con las caracteristicas BEV y se procesan con un MLP pequeno por celda cuya salida pasa por una funcion sigmoide. La idea procede de HDIF (arXiv:2209.10788) y de Zhu et al. 2024 (arXiv:2406.08187).

El entrenamiento es un fine-tune de 10 epocas sobre pesos preentrenados de WayFASTER. Los datos son 17 grabaciones del rover en el emplazamiento de construccion del cinema de la UCU y en el parque Stryiskiy, a velocidades de 0,3 a 1,0 m/s, procedentes del dataset ucu-space-robotics/traversability-costmap. La etiqueta se obtiene de la IMU: potencia de la aceleracion vertical en 1-30 Hz mediante el metodo de Welch en una ventana de 1 s centrada en cada pose, con escala logaritmica tal que los percentiles 1 y 99 de las grabaciones de entrenamiento se mapean a 0 y 0,9, con tope en 1 (`vibration_cost.yaml`); la etiqueta se desenfoca en aproximadamente una longitud del rover. La validacion usa 2 grabaciones completas reservadas (unos 7 minutos) de los mismos emplazamientos.

La version recomendada, `wayfaster_vib_cal_epoch2.pt`, se reentreno con una calibracion de camara por sesion (`camera_calibration/*.json`) porque la transformada de camara original inclinaba la nube de puntos del cinema en 20 grados. La version sin calibrar, `wayfaster_vib_epoch3.pt`, se conserva para comparacion.

## Capacidades

- Prediccion de mapa de coste de vibracion cenital (BEV) de 100 x 100 celdas de 10 x 10 cm, con fila 0 a 8 m por delante y ultima fila a 2 m por detras, y columna 0 a 5 m a la izquierda.
- Condicionamiento explicito por velocidad lineal y velocidad angular: el coste de cada celda se evalua a la velocidad y tasa de giro seleccionadas (por ejemplo, 0,5 m/s y 0 rad/s).
- Fusion de entrada RGB-D de seis fotogramas de camara ZED 2i con nube de puntos e intrinsics/extrinsics.
- Prediccion auxiliar de profundidad durante la inferencia (`depth_logits`).
- Discriminacion de tipo de terreno a nivel de zona: AUC de 0,915 para distinguir piedras frente a suelo, practicamente igual al techo que impone la propia etiqueta (0,913).
- No dispone de generacion de texto, tool calling, capacidades de agente, soporte multilingue ni modo de razonamiento.

## Casos de uso

- Planificacion de ruta dependiente de velocidad en el rover: evaluar el coste de vibracion del mapa a varias velocidades (por ejemplo, 0,3, 0,5 y 0,8 m/s) y elegir el par velocidad-ruta que minimiza la sacudida de la carga util o de los instrumentos.
- Control de velocidad adaptativo: usar el coste predicho por delante del rover para reducir la velocidad antes de entrar en zonas de piedras, donde la correlacion con la etiqueta medida sube de 0,21 a 0,3 m/s hasta 0,48 a 0,8 m/s.
- Deteccion de zonas de piedras frente a suelo: la AUC de 0,915 permite clasificar regiones del mapa como terreno pedregoso o suelo liso y activar comportamientos de navegacion conservadora.
- Etiquetado automatico de terreno para nuevos datasets: el modelo genera costes de vibracion sin anotacion manual, utiles como pseudoetiquetas para ampliar el dataset de traversability.
- Analisis post-mision: reconstruir mapas de coste a partir de las grabaciones RGB-D almacenadas para auditar que zonas produjeron mas vibracion y a que velocidades.
- Integracion en el pipeline WayFASTER existente: el codigo de carga y la firma de inferencia son los mismos que WayFASTER (`net(color_img, pcloud, intrinsics, extrinsics)`), lo que facilita sustituir la cabeza de deslizamiento por la de coste en prototipos de investigacion.
- Evaluacion de calibracion de camara: comparar `wayfaster_vib_cal_epoch2.pt` frente a `wayfaster_vib_epoch3.pt` con los fotogramas de muestra (`showcase_calibrated.png` y `showcase_uncalibrated.png`) para medir el impacto de la calibracion por sesion.

## Benchmarks y rendimiento

Error cuadratico medio frente a la etiqueta medida (menor es mejor; el ruido propio de la etiqueta es de aproximadamente 0,014). Validacion con el modelo calibrado, epoca 2:

| Terreno | Este modelo | Epoca 3 sin calibrar | Solo velocidad (sin imagen) | Constante |
|---|---|---|---|---|
| Todos | 0,0156 | 0,0166 | 0,029 | 0,107 |
| Suelo | 0,0133 | 0,0145 | 0,0120 | 0,089 |
| Piedras | 0,0186 | 0,0169 | 0,060 | 0,0177 |
| Hojas | 0,0163 | 0,0186 | 0,036 | 0,198 |

AUC piedras frente a suelo: 0,915 (la propia etiqueta: 0,913). La ordenacion dentro de un mismo tipo de terreno es debil (Spearman 0,16-0,25). Las diferencias entre las dos versiones estan dentro de los rangos de confianza.

Resultados de la primera version (validacion, epoca 3):

| Metrica | Valor |
|---|---|
| Perdida de coste de vibracion (error cuadratico medio) | 0,0161 (entrenamiento: 0,0069) |
| Perdida de profundidad | 0,816 |

La perdida de validacion se mantuvo en 0,016-0,019 durante las 10 epocas mientras la de entrenamiento seguia bajando. La correlacion con la etiqueta medida a lo largo de la trayectoria recorrida fue de 0,21 a 0,3 m/s y de 0,48 a 0,8 m/s.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,1 GB, por lo que los pesos son pequenos y cabe con holgura en cualquier GPU con unos pocos GB de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del repositorio (0,1 GB) es previsible que funcione en GPU de consumo, aunque no se especifica un modelo concreto.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 0,1 GB, aunque no hay datos explicitos de VRAM.
- Opciones de despliegue: PyTorch con el codigo del repositorio UCUSpaceRobotics/traversability-costmap (rama `rhe-mu-only-labels`, `wayfaster/wayfaster/models/traversability_net.py`, entrenado en el commit `0b2dbec`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / salida | Condicionado por velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (WayFASTER fine-tune) | Coste de vibracion BEV | 6 fotogramas RGB-D / mapa 100 x 100 | Si (\|v\| y \|omega\|) | MIT | Hugging Face, experimental |
| WayFASTER original (Gasparino et al., ICRA 2024) | Prediccion de deslizamiento | RGB-D / mapa BEV con mu y nu | No | MIT | Codigo y pesos publicos |
| HDIF (arXiv:2209.10788) | Referencia metodologica para el condicionamiento por velocidad | no disponible | no disponible | no disponible | Paper |
| Zhu et al. 2024 (arXiv:2406.08187) | Referencia metodologica para el condicionamiento por velocidad | no disponible | no disponible | no disponible | Paper |

## Limitaciones y advertencias

- Estado experimental: las grabaciones de validacion funcionan tambien como conjunto de prueba y comparten emplazamientos con el entrenamiento, por lo que las metricas significan "conducciones nuevas en lugares ya vistos", no rendimiento en una ubicacion nueva.
- La epoca 2 se eligio sobre las mismas grabaciones de validacion que se usan como test, lo que introduce sesgo de seleccion.
- Captura piedras y baches, pero no arena blanda: terreno liso donde el rover puede quedarse atascado.
- Velocidades fuera del rango 0,3-1,0 m/s nunca se vieron durante el entrenamiento.
- La ordenacion del coste dentro de un mismo tipo de terreno es debil (Spearman 0,16-0,25): el modelo identifica el tipo de zona, no la posicion de piedras individuales.
- El controlador de WayFASTER lee mu y nu y no puede usar esta salida sin modificaciones.
- La version sin calibrar inclinaba la nube de puntos del cinema en 20 grados; debe usarse la version calibrada salvo para comparacion.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible en el sentido de generacion de texto; el riesgo equivalente es sobreestimar o subestimar el coste en terrenos no representados en el entrenamiento (por ejemplo, arena blanda).
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion y sin garantia.
- Caveats para produccion: no hay datos de latencia, throughput ni VRAM; el modelo depende de la calibracion de camara por sesion y de la disponibilidad de seis fotogramas RGB-D sincronizados con la IMU para generar etiquetas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ucu-space-robotics/traversability-costmap-model
- Dataset: https://huggingface.co/datasets/ucu-space-robotics/traversability-costmap
- Codigo: https://github.com/UCUSpaceRobotics/traversability-costmap (rama `rhe-mu-only-labels`)
- Paper WayFASTER: https://arxiv.org/abs/2402.00683
- Paper HDIF: https://arxiv.org/abs/2209.10788
- Paper Zhu et al. 2024: https://arxiv.org/abs/2406.08187
- Entrenamiento, epocas 0-7: https://forge.coreweave.com/wandb/yagodanr-ucu/WayFASTER/runs/8qfrku4h
- Entrenamiento, epocas 8-9: https://forge.coreweave.com/wandb/yagodanr-ucu/WayFASTER/runs/7mtbl8wx
