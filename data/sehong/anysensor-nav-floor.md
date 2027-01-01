# Sehong/anysensor-nav-floor

## Resumen

AnySensor-Nav Floor es un modelo de navegación visión-lenguaje para robótica encarnada desarrollado por Sehong, presentado como un checkpoint de investigación construido sobre Qwen3.5-4B con adaptadores LoRA (rango 64). Su propósito es convertir observaciones multi-sensor y una instrucción en lenguaje natural en una única acción discreta por paso (avanzar 0,25 m, girar 15 grados a izquierda o derecha, o detenerse), aceptando cualquier subconjunto no vacío de cuatro sensores: RGB, infrarrojo cercano (NIR), profundidad estéreo de una OAK-D Pro y LiDAR 3D (Ouster OS0-128).

La diferencia clave frente a su predecesor anysensor-nav-oak es el mecanismo de memoria: en lugar de releer hasta nueve imágenes pasadas en cada paso, este modelo escribe lo observado en una memoria de suelo con celdas de 0,25 m (máximo 384 celdas activas, solo la vista más reciente) y lee esas celdas junto con la vista actual y la instrucción. No utiliza StreamVGGT, pero requiere la pose del robot obtenida de su odometría. Es relevante ahora porque explora una forma más escalable de memoria espacial para agentes navegadores con sensores heterogéneos, aunque su evaluación sigue en curso y no se ha publicado tasa de éxito. El repositorio ocupa 0,3 GB y el archivo `model.safetensors` (266 MB) contiene solo los pesos entrenados (LoRA y capas nuevas); Qwen3.5-4B se carga aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B con LoRA r=64 y capas nuevas; encoder de imagen congelado) |
| Parametros totales | 66.434.340 (metadatos del Hub, solo pesos entrenados); el modelo base Qwen3.5-4B se carga adicionalmente |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | instrucciones en inglés (idiomas del modelo base no disponibles) |
| Licencia | other (sujeta a los términos de Qwen3.5-4B) |
| Formato de pesos | safetensors (`model.safetensors`, 266 MB; LoRA y capas nuevas) |

## Arquitectura y entrenamiento

El modelo parte de los pesos públicos de Qwen3.5-4B con adaptadores LoRA de rango 64 y el encoder de imagen congelado. Acepta como entrada cualquier subconjunto no vacío de los cuatro sensores (RGB, NIR, profundidad estéreo y LiDAR 3D), la pose del robot (posición en metros y orientación en radianes en un marco de odometría fijo, convención ROS) y una instrucción en inglés. La salida es una acción por paso: `MOVE_FORWARD` (0,25 m), `TURN_LEFT` o `TURN_RIGHT` (15 grados) o `STOP`. La memoria de suelo se representa con celdas de 0,25 m, solo la vista más reciente, con un máximo de 384 celdas en uso.

El entrenamiento utilizó dos pérdidas: entropía cruzada sobre la siguiente acción y el error de la distancia estimada. Se entrenó con 240.000 muestras, todas procedentes de su simulador (43 lugares interiores, 1.281 rutas y 3 instrucciones por ruta), durante 7.500 pasos con batch total de 32. En cada muestra se sortea uno de los 15 subconjuntos no vacíos de los cuatro sensores. No hubo DAgger (el modelo nunca vio sus propios errores durante el entrenamiento). La evaluación sigue en curso y no se reporta tasa de éxito.

## Capacidades

- Navegación visión-lenguaje a partir de instrucciones en inglés con acción discreta por paso.
- Fusión flexible de sensores: acepta cualquier subconjunto no vacío de RGB, NIR, profundidad y LiDAR 3D, sin necesidad de imágenes negras para los sensores ausentes.
- Memoria espacial de suelo basada en celdas de 0,25 m (hasta 384 celdas activas).
- Estimación de distancia asociada a una pérdida de entrenamiento específica.
- Uso de la pose del robot desde odometría; si se omite, se acumula a partir de las acciones devueltas (0,25 m, 15 grados), aunque esta vía no ha sido evaluada.
- Regla opcional de bloqueo (`FloorNav(block=True)`) que rechaza avanzar hacia un obstáculo medido cerca; es una regla fija, no aprendida.
- Soporte de dos fuentes de datos: `source='render'` (simulador) y `source='robot'` (cámaras reales).
- No se documenta tool calling, function calling, agentes multi-paso ni capacidades de visión fuera del pipeline de navegación.

## Casos de uso

- Navegación de robots móviles en interiores con instrucciones en lenguaje natural: el modelo traduce "Walk past the sofa and stop at the stairs" en secuencias de acciones discretas usando la vista actual y la memoria de suelo, adecuado para experimentos de navegación instruccional en simulación.
- Investigación en fusión de sensores heterogéneos: permite estudiar robustez ante la caída de sensores (por ejemplo, NIR+depth sin RGB) porque cada muestra de entrenamiento sortea uno de los 15 subconjuntos no vacíos.
- Evaluación de memoria espacial escalable: la representación en celdas de 0,25 m con máximo de 384 celdas facilita comparar frente a enfoques que releen marcos pasados (como anysensor-nav-oak) con menor coste de contexto.
- Prototipado de agentes encarnados con odometría ROS: integración directa con el tópico `/odom` y convención ROS (yaw 0 hacia +x, giro a izquierda positivo) para probar políticas en robots reales tras validar en simulación.
- Generación de datos y validación de pipelines de percepción: las funciones de conversión como `from_ouster()` permiten construir observaciones LiDAR desde una vuelta del sensor y comprobar el formato esperado por el modelo.
- Estudios de seguridad en navegación: la regla fija de bloqueo de avance (`block=True`) sirve como capa de seguridad independiente en pruebas, aunque la evaluación del autor usa `block=False`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la evaluación sigue en curso y que no se reporta tasa de éxito. El único dato de rendimiento disponible es el tiempo por paso: entre 0,10 s (un sensor) y 0,13 s (cuatro sensores) en una NVIDIA GH200, sin contar la lectura de los sensores. No se ha medido en RTX 4090 ni en DGX Spark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 0,3 GB y los pesos entrenados 266 MB, pero Qwen3.5-4B se carga adicionalmente.
- GPU recomendadas: NVIDIA GH200 (medición reportada de 0,10-0,13 s por paso). No se han medido RTX 4090 ni DGX Spark.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio proporciona Python 3.12, `requirements.txt`, `example.py` y la clase `FloorNav`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,10 s por paso con un sensor y 0,13 s con cuatro sensores en GH200, sin incluir la lectura de sensores. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Base | Sensores | Memoria | Pose requerida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AnySensor-Nav Floor | Qwen3.5-4B + LoRA r=64 | Cualquier subconjunto de RGB, NIR, depth, LiDAR 3D | Celdas de suelo de 0,25 m (máx. 384), última vista | Sí (odometría; opcional con acumulación no evaluada) | other (términos de Qwen3.5-4B) | Hugging Face |
| anysensor-nav-oak | no disponible | Hasta 9 imágenes pasadas por paso | Relectura de hasta 9 imágenes pasadas | No | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de tasa de éxito de ninguno de los dos modelos en la información proporcionada, por lo que la comparación de rendimiento no está disponible. No se identifican otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Entrenado solo con imágenes de simulador y poses exactas; cámaras reales, LiDAR real y odometría con deriva no han sido probados. `source='robot'` solo se ha ejecutado con arrays sintéticos.
- El modelo nunca vio sus propios errores durante el entrenamiento (sin DAgger), lo que puede degradar la recuperación tras fallos.
- No hay validación de seguridad; se recomienda mantener un sistema independiente de parada por colisión en un robot real.
- En oscuridad total se necesita al menos un sensor activo (NIR, depth o LiDAR 3D).
- Si se omite la pose en todos los pasos, el error se acumula por deslizamiento, giros inexactos y pasos bloqueados; esa vía no ha sido evaluada.
- Los modos 16:9 de NIR y depth se rechazan porque faltan filas arriba y abajo.
- No se reporta tasa de éxito ni benchmarks; es un checkpoint de investigación.
- Licencia `other`: los pesos derivan de Qwen3.5-4B y aplican sus términos; conviene revisar las condiciones de uso comercial del modelo base.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Sehong/anysensor-nav-floor
- Modelo predecesor: https://huggingface.co/Sehong/anysensor-nav-oak
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
