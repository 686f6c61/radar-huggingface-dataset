# theOman/CSC2529_Project

## Resumen

CSC2529_Project es un conjunto de checkpoints de un modelo de deblurring de vídeo condicionado por cinemática y profundidad, desarrollado por Shengxiang (Owen) Sun y Yoonsu Kang como proyecto final del curso CSC2529 (Computational Imaging, University of Toronto, otoño 2026). No es un modelo de lenguaje: es una red de restauración de imagen orientada a cámaras de robot, que parte de la arquitectura Shift-Net+ del benchmark DAVIDE (Torres et al., ECCV 2024) y la condiciona con dos señales que un robot ya tiene disponibles: la profundidad de un sensor RGB-D y el movimiento 6-DoF de la muñeca durante cada exposición, derivado de la cinemática directa.

El problema que aborda es el desenfoque de movimiento en cámaras montadas en brazos robóticos, donde la velocidad de la herramienta y las exposiciones de 25-50 ms producen motion blur severo que degrada tareas posteriores de percepción. La aportación técnica es la inyección de la cinemática mediante una rama MLP de 32k parámetros con modulación FiLM, combinada con el mapa de profundidad, sobre una red de 5 fotogramas de entrada.

Los resultados reportados sobre el conjunto de test LIBERO v2 (escenas no vistas, media de 3 semillas) muestran una mejora de 4,46 dB de PSNR frente a la entrada desenfocada (28,61 → 33,07 dB) y una reducción de LPIPS de 0,155 a 0,071, con ganancias acumulativas al añadir cinemática (+0,61 dB) y profundidad (+0,50 dB) sobre la línea base RGB. El repositorio ocupa 0,1 GB y la licencia es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Shift-Net+ (DAVIDE) con rama de cinemática MLP + FiLM y condicionamiento por profundidad |
| Parámetros totales | no disponible (la rama de cinemática añade 32k parámetros) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de 5 fotogramas de entrada |
| Tipos de cuantización | no disponible (checkpoints PyTorch en fp32) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pth` en formato BasicSR (`net_g_latest.pth`) |

## Arquitectura y entrenamiento

La red base es Shift-Net+, la red de deblurring de vídeo del benchmark DAVIDE, que procesa 5 fotogramas consecutivos y produce el fotograma central restaurado. Sobre ella se añaden dos condicionamientos: un mapa de profundidad procedente de sensor RGB-D y un vector de movimiento 6-DoF de la cámara de muñeca durante la exposición, obtenido por cinemática directa e inyectado mediante un MLP de 32k parámetros con modulación FiLM sobre las features de la red. Se publican seis variantes que cubren las combinaciones RGB, RGB+cinemática, RGB-D y RGB-D+cinemática.

El entrenamiento usa desenfoque de movimiento sintético renderizado a partir de trayectorias LIBERO en MuJoCo: sub-fotogramas a 500 Hz promediados sobre exposiciones de 25-50 ms, más un temblor de montaje de cámara de 0-5 grados. Todos los checkpoints publicados son de la semilla 13, con 5 fotogramas de entrada y 25k iteraciones. Cuatro variantes se entrenan con recortes de 192 píxeles y dos con fotogramas completos de 256x256; una de ellas (`c256_dblur`) usa profundidad con desenfoque de exposición y debe evaluarse con `--depth_dir depth_blur`. No se documenta el número de tokens ni composición del dataset más allá de las trayectorias LIBERO.

## Capacidades

- Restauración de vídeo con desenfoque de movimiento (video deblurring) sobre secuencias de 5 fotogramas.
- Condicionamiento opcional por profundidad RGB-D para mejorar la restauración en escenas con estructura conocida.
- Condicionamiento opcional por cinemática 6-DoF de la cámara de muñeca durante la exposición.
- Funciona en modo solo RGB, RGB+cinemática, RGB-D o RGB-D+cinemática según el checkpoint elegido.
- Diseñado específicamente para cámaras montadas en robots manipuladores (entorno LIBERO/MuJoCo).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Percepción robótica en manipulación: restaurar fotogramas de la cámara de muñeca antes de pasarlos a un detector de objetos o estimador de pose, aprovechando la cinemática ya disponible en el lazo de control para reducir el blur sin coste de sensor adicional.
- Pipeline de imitación y aprendizaje por refuerzo: limpiar las observaciones visuales de demostraciones grabadas en LIBERO para mejorar la calidad de las políticas entrenadas sobre ellas.
- Teleoperación y revisión de episodios: mejorar el vídeo de cámaras de robot para inspección humana o anotación, usando el checkpoint `rgbd_kinfilm` para máxima fidelidad.
- SLAM y odometría visual: preprocesar fotogramas desenfocados antes de la extracción de features, donde el blur degrada el matching entre fotogramas consecutivos.
- Benchmarking de métodos de deblurring: servir como línea base reproducible con ablaciones controladas (RGB, +K, +D, +K+D) sobre el mismo conjunto LIBERO v2.
- Investigación en condicionamiento físico: evaluar cómo señales de bajo coste (profundidad, cinemática) sustituyen a arquitecturas más pesadas en tareas de restauración.
- Validación de sensores RGB-D en entornos simulados: comparar el efecto de profundidad limpia frente a profundidad con desenfoque de exposición usando la variante `c256_dblur`.

## Benchmarks y rendimiento

Resultados sobre LIBERO v2 test (escenas no vistas, 5 fotogramas de entrada, media de 3 semillas, PSNR medido por encima del gripper):

| Entradas | PSNR (dB) | SSIM | LPIPS |
|---|---|---|---|
| Entrada desenfocada | 28,61 | 0,892 | 0,155 |
| RGB (Shift-Net+) | 31,66 | 0,924 | 0,092 |
| RGB-K (+ cinemática) | 32,27 | 0,930 | 0,081 |
| RGB-D (+ profundidad, = DAVIDE) | 32,77 | 0,935 | 0,080 |
| RGB-K-D (+ ambos) | 33,07 | 0,939 | 0,071 |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repositorio completo ocupa 0,1 GB, lo que sugiere que la inferencia cabe holgadamente en GPUs de consumo, pero no se confirma el pico de memoria.
- GPU recomendadas: no disponible; por el tamaño del modelo y el formato BasicSR, una GPU con soporte CUDA de gama media es suficiente en principio.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repo y la arquitectura Shift-Net+, aunque no se documenta explícitamente.
- Opciones de despliegue: scripts propios del repositorio de código (`python -m src.eval.run` con configuración YAML), descarga de pesos vía `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Condicionamiento | PSNR (LIBERO v2) | Licencia |
|---|---|---|---|---|
| CSC2529_Project (RGB-K-D) | Shift-Net+ + MLP/FiLM | RGB + cinemática + profundidad | 33,07 dB | MIT |
| DAVIDE (RGB-D) | Shift-Net+ | RGB + profundidad | 32,77 dB | no disponible en esta ficha |
| Shift-Net+ (RGB) | Shift-Net+ | solo RGB | 31,66 dB | no disponible en esta ficha |

Los tres modelos comparten la misma red base, por lo que la comparación es directa y controlada. No se dispone de comparación con otros métodos de deblurring fuera de esta familia.

## Limitaciones y advertencias

- Entrenado exclusivamente con desenfoque sintético renderizado en MuJoCo sobre trayectorias LIBERO; la generalización a cámaras reales y desenfoque real no está validada.
- Requiere, para las variantes condicionadas, profundidad RGB-D y cinemática 6-DoF fiables; si estas señales faltan o son ruidosas, el modelo degrada hacia el comportamiento RGB.
- La variante `c256_dblur` exige evaluarse con `--depth_dir depth_blur`; usarla con profundidad limpia produce resultados inconsistentes con su entrenamiento.
- Solo se publican checkpoints de la semilla 13; la variabilidad entre semillas no está documentada en el repo.
- Sin capacidades de lenguaje, tool calling ni agentes: no es adecuado para tareas de texto.
- Riesgo de artefactos de alucinación visual en regiones ocluidas o con movimiento extremo fuera del rango de entrenamiento (exposiciones de 25-50 ms, temblor de 0-5 grados).
- Licencia MIT permite uso comercial, pero el modelo depende de DAVIDE y Shift-Net; conviene revisar las licencias de esos componentes antes de producción.
- Proyecto académico sin mantenimiento declarado ni versión estable.

## Enlaces

- Hugging Face: https://huggingface.co/theOman/CSC2529_Project
- Repositorio de código: no disponible en la información proporcionada (la model card lo referencia como "the code repository" sin URL)
- DAVIDE benchmark: https://github.com/germanftv/DAVIDE-Benckmark
- Shift-Net (Li et al., CVPR 2023): no disponible en la información proporcionada
- Paper de DAVIDE (Torres et al., ECCV 2024): no disponible en la información proporcionada
- LIBERO: no disponible en la información proporcionada
