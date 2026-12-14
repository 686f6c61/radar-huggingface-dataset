# ucu-space-robotics/traversability-costmap-model

## Resumen

El modelo `traversability-costmap-model`, publicado por `ucu-space-robotics`, es una red neuronal de percepcion para robotica que genera un mapa de costes de transitabilidad en vista cenital (bird's-eye-view, BEV) a partir de seis fotogramas RGB-D de una camara ZED 2i. Cada celda de 10 x 10 cm recibe un coste de vibracion entre 0 y 1 que depende de la velocidad lineal y la velocidad angular seleccionadas, de modo que el rover puede consultar "cuanto va a vibrar aqui a 0,5 m/s". El modelo es un fine-tune de WayFASTER (Gasparino et al., ICRA 2024), con la cabeza original de dos salidas de deslizamiento (mu, nu) sustituida por una unica cabeza de coste.

El modelo es experimental y de alcance reducido: se ha entrenado con 17 grabaciones del rover en dos ubicaciones (una obra del cine de la UCU y el parque Stryiskiy) y se ha validado con dos grabaciones completas de los mismos sitios. La etiqueta de vibracion es auto-supervisada a partir de la IMU del rover (potencia de la aceleracion vertical en 1-30 Hz, ventana de 1 s, escala logaritmica). El repositorio ocupa 0,1 GB y los pesos se distribuyen como un checkpoint de PyTorch (`wayfaster_vib_epoch3.pt`).

Su relevancia actual es acotada: no es un modelo de proposito general, sino un componente especifico de un stack de navegacion para un rover concreto, con 0 descargas y 0 likes en Hugging Face. Resulta util como referencia tecnica de como condicionar un coste de transitabilidad por velocidad usando features BEV y Fourier features, pero no esta listo para produccion ni para uso generalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de percepcion BEV basada en WayFASTER; cabeza de coste con MLP de 3 capas sobre Fourier features de \|v\| y \|omega\| (16 frecuencias, sigma = 1) y MLP por celda con sigmoide |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de 6 fotogramas RGB-D) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precision de entrenamiento) |
| Idiomas soportados | no disponible (no aplica; modelo de robotica) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, `wayfaster_vib_epoch3.pt`) |

## Arquitectura y entrenamiento

El modelo parte de WayFASTER (Gasparino et al., ICRA 2024, licencia MIT), preentrenado y ajustado durante 10 epocas; el archivo publicado corresponde a la epoca 3, que obtuvo la menor perdida total de validacion. WayFASTER produce features BEV a partir de seis fotogramas RGB-D y originalmente emite dos salidas de deslizamiento (mu, nu). En este fine-tune esas dos salidas se sustituyen por una unica cabeza de coste: las features BEV se combinan con un MLP de 3 capas aplicado sobre Fourier features de \|v\| y \|omega\| (16 frecuencias, sigma = 1), y la representacion resultante alimenta un MLP por celda seguido de una sigmoide. La idea de condicionar el coste por velocidad procede de HDIF (arXiv:2209.10788) y de Zhu et al. 2024 (arXiv:2406.08187).

La etiqueta de vibracion es auto-supervisada a partir de la IMU del rover: se calcula la potencia de la aceleracion vertical en la banda de 1-30 Hz mediante el metodo de Welch en una ventana de 1 s centrada en cada pose, se escala logaritmicamente para que los percentiles 1 y 99 de las grabaciones de entrenamiento mapeen a 0 y 0,9, se limita a 1 (`vibration_cost.yaml`) y se desenfoca a lo largo de aproximadamente una longitud del rover. Los datos de entrenamiento son 17 grabaciones (0,3-1,0 m/s) del dataset `ucu-space-robotics/traversability-costmap`; la validacion usa dos grabaciones completas reservadas (unos 7 minutos) de los mismos sitios.

## Capacidades

- Generacion de mapas de coste de transitabilidad en vista cenital (BEV) de 100 x 100 celdas, con celdas de 10 x 10 cm; la fila 0 corresponde a 8 m por delante y la ultima fila a 2 m por detras, y la columna 0 a 5 m a la izquierda.
- Prediccion de coste de vibracion condicionada por velocidad lineal (\|v\|) y velocidad angular (\|omega\|), consultable para cualquier par de valores dentro del rango visto en entrenamiento.
- Prediccion auxiliar de profundidad (salida `depth_logits`), heredada de WayFASTER.
- Fusión de nube de puntos y color (parametros `FUSE_PCLOUD` y `PREDICT_DEPTH` de la configuracion).
- Entrada de seis fotogramas RGB-D con intrinsecos y extrinsecos de la camara ZED 2i.
- No soporta tool calling, agentes, razonamiento multilingue ni generacion de texto; no es un modelo de lenguaje.

## Casos de uso

- Planificacion de trayectorias del rover UCU: el mapa de coste por velocidad permite a un planificador local evaluar el coste de vibracion de cada trayectoria candidata a 0,3-1,0 m/s y penalizar zonas de rocas o baches antes de recorrerlas.
- Seleccion adaptativa de velocidad: consultando `net.cost(features, v, omega)` para varios valores de v, el sistema puede reducir la velocidad en tramos donde el coste crece rapidamente con ella.
- Fusion con la capa de control existente de WayFASTER: el modelo reutiliza las mismas entradas (color, nube de puntos, intrinsecos, extrinsecos) y devuelve features BEV compatibles, lo que facilita integrarlo en el mismo pipeline aunque el controlador actual lee mu/nu y requiere cambios.
- Analisis offline de grabaciones: dado un rosbag o una secuencia de seis fotogramas, se puede generar el mapa de coste para inspeccionar donde el rover vibra mas y correlacionarlo con la IMU registrada.
- Investigacion sobre costes condicionados por accion: sirve como referencia reproducible (codigo en la rama `rhe-mu-only-labels`, commit `0b2dbec`) para experimentar con Fourier features de velocidad y cabezas de coste en arquitecturas BEV.
- Etiquetado auto-supervisado de terreno: el pipeline de etiquetas basado en Welch sobre la IMU puede reutilizarse para generar costes de vibracion en nuevas grabaciones sin anotacion manual.
- Evaluacion comparativa de baselines: el modelo puede usarse como punto de partida para comparar contra estimadores geometricos o predicciones constantes, comparacion que el autor senala como pendiente.

## Benchmarks y rendimiento

Resultados de validacion publicados en la model card (epoca 3):

| Metrica | Valor |
|---|---|
| Perdida de coste de vibracion (MSE, validacion) | 0,0161 |
| Perdida de coste de vibracion (MSE, entrenamiento) | 0,0069 |
| Perdida de profundidad (validacion) | 0,816 |
| Correlacion con la etiqueta medida a lo largo de la trayectoria recorrida, 0,3 m/s | 0,21 |
| Correlacion con la etiqueta medida a lo largo de la trayectoria recorrida, 0,8 m/s | 0,48 |

La perdida de validacion se mantuvo entre 0,016 y 0,019 durante las 10 epocas mientras la de entrenamiento seguia bajando, lo que indica sobreajuste a las grabaciones de entrenamiento. En un fotograma de validacion con rocas a 2-4 m, el coste predicho crece con la velocidad en toda la escena pero no singulariza las rocas. No se han publicado comparaciones con baselines simples (prediccion constante, solo geometria) ni resultados en ubicaciones nuevas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 0,1 GB y el checkpoint es un `.pt` de PyTorch, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponible; al ser un modelo pequeno de percepcion BEV, cualquier GPU con soporte CUDA es suficiente, aunque el autor no especifica minimos.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer con CUDA; no se indica un modelo concreto.
- Opciones de despliegue: PyTorch en Python (codigo en `UCUSpaceRobotics/traversability-costmap`, rama `rhe-mu-only-labels`, archivo `wayfaster/wayfaster/models/traversability_net.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ucu-space-robotics/traversability-costmap-model` | Coste de transitabilidad BEV condicionado por velocidad | no disponible | no aplica (6 fotogramas RGB-D) | MIT | Hugging Face, 0 descargas |
| WayFASTER (Gasparino et al., ICRA 2024) | Prediccion de deslizamiento BEV (mu, nu) | no disponible | no aplica (6 fotogramas RGB-D) | MIT | Codigo y pesos base del fine-tune |
| HDIF (arXiv:2209.10788) | Idea de coste condicionado por velocidad | no disponible | no aplica | no disponible | Paper |
| Zhu et al. 2024 (arXiv:2406.08187) | Idea de coste condicionado por velocidad | no disponible | no aplica | no disponible | Paper |

No se dispone de datos cuantitativos de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- Estado experimental: las grabaciones de validacion funcionan como conjunto de test y comparten ubicaciones con el entrenamiento, por lo que las metricas reflejan "conducciones nuevas en sitios vistos", no generalizacion a ubicaciones nuevas.
- No se ha comparado contra baselines simples (prediccion constante o solo geometria).
- Sobreajuste: la perdida de validacion se estanca en 0,016-0,019 mientras la de entrenamiento sigue bajando; el modelo ajusta principalmente las conducciones de entrenamiento.
- Captura rocas y baches, pero no arena blanda (superficie lisa donde el rover puede quedarse atascado).
- Velocidades fuera de 0,3-1,0 m/s no se han visto en entrenamiento.
- El controlador de WayFASTER lee mu/nu y no puede usar esta salida sin modificaciones.
- La etiqueta de vibracion es auto-supervisada y esta desenfocada a lo largo de aproximadamente una longitud del rover, lo que limita la resolucion espacial del coste.
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, tool calling ni agentes; las filas de idiomas y contexto no aplican.
- Uso comercial: la licencia MIT lo permite, pero el estado experimental y la falta de validacion en ubicaciones nuevas desaconsejan su uso en produccion sin evaluacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/ucu-space-robotics/traversability-costmap-model
- Dataset: https://huggingface.co/datasets/ucu-space-robotics/traversability-costmap
- Codigo: https://github.com/UCUSpaceRobotics/traversability-costmap (rama `rhe-mu-only-labels`, commit `0b2dbec`)
- WayFASTER (paper base): https://arxiv.org/abs/2402.00683
- HDIF (idea de coste condicionado por velocidad): https://arxiv.org/abs/2209.10788
- Zhu et al. 2024: https://arxiv.org/abs/2406.08187
- Entrenamiento, epocas 0-7: https://forge.coreweave.com/wandb/yagodanr-ucu/WayFASTER/runs/8qfrku4h
- Entrenamiento, epocas 8-9: https://forge.coreweave.com/wandb/yagodanr-ucu/WayFASTER/runs/7mtbl8wx
