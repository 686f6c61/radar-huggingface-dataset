# Riely122/ego-motion-deblur

## Resumen

Ego-Motion-Conditioned Deblurring via Physics-Unrolled Networks es un proyecto de investigacion academica (asignatura EE 5561, otono 2026, equipo Occipital: Deepti Jobi y Yun "Riley" Zong) que publica pesos entrenados, un dataset sintetico de desenfoque de movimiento y predicciones de test para el problema del desenfoque por ego-movimiento en imagenes. El modelo propuesto es una red "unrolled" que desenrolla un proceso fisico de formacion de imagen (integracion del movimiento de la camara durante el tiempo de exposicion) en K pasos iterativos, condicionada por el campo de movimiento (velocidad lineal v y velocidad angular omega) y por mapas de profundidad.

El repositorio de Hugging Face no contiene un unico modelo, sino una coleccion de checkpoints de ~200 MB cada uno: redes NAFNet de ancho 16 y 32 como lineas base, variantes de NAFNet con el campo de movimiento como entrada adicional, y la red unrolled propuesta con K = 3, 5 y 8 pasos, ademas de variantes hibridas y entrenadas con ruido en los metadatos. Todos se entrenaron durante 30.000 iteraciones sobre TartanAir V1 Hard (escenas office, hospital, carwelding y abandonedfactory).

Es relevante porque compara de forma controlada una formulacion con conocimiento fisico frente a baselines puramente de imagen, e incluye analisis de robustez a errores en los metadatos de movimiento y profundidad, algo poco habitual en repositorios de deblurring. La licencia es CC BY 4.0, lo que permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red unrolled basada en un proceso fisico de formacion de imagen (K pasos iterativos, K = 3 / 5 / 8) y NAFNet como baseline; anchos 16 y 32 |
| Parametros totales | No disponible (cada checkpoint ocupa ~200 MB en disco, incluyendo config y log) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (procesamiento de imagen) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Checkpoints PyTorch (`.pt`) con estado del modelo, config, iteracion y PSNR de validacion (sin estado del optimizador) |

## Arquitectura y entrenamiento

La propuesta principal es una red unrolled que modela explicitamente el desenfoque por ego-movimiento: durante el tiempo de exposicion T, la camara se desplaza con velocidad lineal v y velocidad angular omega, y la imagen observada es la integral de la escena a lo largo de esa trayectoria. La red desenrolla esa integracion en K pasos (K = 5 en la configuracion principal, con variantes K = 3 y K = 8), usando el campo de movimiento y la profundidad como condicionamiento fisico en cada paso. El denoiser interno es una NAFNet de ancho 16 (o 32 en las variantes `_w32`). Existe tambien una variante hibrida (`ours_motion`) en la que el denoiser recibe ademas el campo de movimiento como entrada.

Todos los modelos se entrenaron durante 30.000 iteraciones sobre el split TartanAir V1 Hard, con escenas de interior y de entorno industrial (office, hospital, carwelding, abandonedfactory). El dataset sintetico incluido (`synth/`, 2,6 GB) contiene imagen desenfocada, imagen nitida objetivo y metadatos (v, omega, T, profundidad, matriz intrinseca K). Se incluyen variantes entrenadas con metadatos perturbados (`--meta-noise`) para evaluar robustez ante errores en la estimacion de movimiento y profundidad. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Restauracion de imagen: eliminacion de desenfoque de movimiento (deblurring) condicionada por ego-movimiento de camara.
- Entrada condicionada por fisica: acepta velocidad lineal v, velocidad angular omega, tiempo de exposicion T, mapa de profundidad y matriz intrinseca K.
- Iteracion configurable: K = 3, 5 u 8 pasos de desenrollado, lo que permite ajustar el compromiso entre coste computacional y calidad.
- Robustez a metadatos imperfectos: variantes entrenadas con ruido en v, omega y profundidad.
- Analisis de regiones: evaluacion separada en regiones de borde, zonas planas y bordes de profundidad, y por bandas de frecuencia.
- No soporta generacion de texto, codigo, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Restauracion de video de camaras en movimiento: el modelo puede aplicarse fotograma a fotograma usando la velocidad estimada por odometria visual o IMU, reduciendo el desenfoque en grabaciones de vehiculos o robots moviles.
- Preprocesado para SLAM y odometria visual: al recuperar bordes nitidos en imagenes desenfocadas, mejora la extraccion de caracteristicas en pipelines de localizacion y mapeo con movimiento rapido de camara.
- Vision en drones y robots: en plataformas con vibracion o desplazamiento rapido, el condicionamiento por campo de movimiento permite corregir el desenfoque antes de tareas de deteccion o segmentacion.
- Conduccion autonoma: las escenas de carwelding y abandonedfactory del dataset son representativas de entornos industriales y de carretera; el modelo puede integrarse en etapas de preprocesado de percepcion.
- Investigacion en restauracion fisica de imagen: el repositorio incluye predicciones de test y resultados de evaluacion por imagen (PSNR/SSIM), lo que facilita reproducir y comparar nuevas formulaciones unrolled.
- Evaluacion de robustez de sistemas con metadatos ruidosos: las variantes `_aug` y el analisis de sensibilidad a errores en v, omega y profundidad sirven para estudiar el impacto de estimaciones imperfectas de sensores en produccion.
- Benchmark academico de deblurring: el conjunto de 1.017 imagenes de test (japanesealley, T = 0,25 / 0,5 / 1,0) y las metricas LPIPS, SSIM-Y, bootstrap por bloques y coste computacional permiten usar el repositorio como referencia en cursos o articulos.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. El repositorio incluye la carpeta `results/final_eval/` con PSNR y SSIM por imagen para cada modelo y `results/analysis/` con analisis de robustez, LPIPS, SSIM-Y, regiones, bandas de frecuencia, bootstrap por bloques y coste computacional, pero los valores concretos no aparecen en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; cada checkpoint ocupa ~200 MB, lo que sugiere que la inferencia cabe holgadamente en GPU de consumo (8-12 GB) para las variantes de ancho 16, y probablemente tambien para las de ancho 32.
- GPU recomendadas: no se especifican; por el tamano de los pesos, cualquier GPU con al menos 8 GB de VRAM deberia ser suficiente (RTX 3060/4070/4090, A100, H100).
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU moderna con 8 GB o mas.
- Opciones de despliegue: inferencia via PyTorch con el codigo del repositorio `deeptijobi/ego-motion-deblur` (`demo.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ego-Motion-Conditioned Deblurring (este) | Red unrolled + NAFNet, condicionada por movimiento | No disponible (~200 MB/checkpoint) | No aplica | CC BY 4.0 | Hugging Face + GitHub |
| NAFNet (baseline incluida en el repo) | Red de restauracion de imagen | Ancho 16 / 32 | No aplica | CC BY 4.0 (en este repo) | Incluida en el mismo repositorio |
| Restormer | Transformer para restauracion de imagen | No disponible | No aplica | Licencia propia (no disponible aqui) | Repositorio publico |
| DeblurGAN-v2 | GAN para deblurring | No disponible | No aplica | No disponible | Repositorio publico |

La comparativa directa mas fiable es contra las propias baselines NAFNet incluidas en el repositorio, ya que comparten datos, iteraciones y protocolo de evaluacion. No se dispone de numeros comparativos con Restormer o DeblurGAN-v2 en la informacion proporcionada.

## Limitaciones y advertencias

- Proyecto academico de un curso (EE 5561, otono 2026): no hay evidencia de validacion en produccion ni de mantenimiento a largo plazo.
- Depende de metadatos de ego-movimiento (v, omega, T) y profundidad; si estos son imprecisos, la calidad puede degradarse, aunque se incluyen variantes entrenadas con ruido para mitigarlo.
- Entrenado solo sobre TartanAir V1 Hard (cuatro escenas): la generalizacion a otros dominios (interiores domesticos, escenas nocturnas, camaras sin calibracion) no esta demostrada.
- Tamano de repo elevado (6,8 GB) por incluir dataset sintetico y predicciones, lo que complica su descarga y despliegue.
- No hay datos publicados de latencia, throughput ni requisitos de VRAM medidos.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero exige citar correctamente el origen y respetar la licencia de TartanAir.
- Riesgo de artefactos en regiones sin textura o con movimiento no modelado (rotacion pura, movimiento no rigido de objetos).
- No es un modelo de proposito general: no genera texto, no soporta tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Riely122/ego-motion-deblur
- Codigo: https://github.com/deeptijobi/ego-motion-deblur
- Dataset TartanAir: https://theairlab.org/tartanair-dataset/
- Paper o blog del proyecto: no disponible
