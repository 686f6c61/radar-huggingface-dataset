# Sehong/anysensor-nav-v1

## Resumen

AnySensor-Nav v1 es un checkpoint de investigación desarrollado por Sehong que implementa un modelo de navegación visión-lenguaje (VLN) para IA encarnada, capaz de aceptar en inferencia cualquier subconjunto no vacío de seis sensores: RGB, infrarrojo cercano (NIR), polarización, tiempo de vuelo (ToF), LiDAR y cámara de eventos. El modelo recibe las imágenes de los sensores presentes junto con una instrucción en inglés y emite una única acción discreta entre `MOVE_FORWARD`, `TURN_LEFT`, `TURN_RIGHT` y `STOP`.

Se construye sobre Qwen3.5-4B con la arquitectura JanusVLN, con adaptadores LoRA ya fusionados en el checkpoint y los pesos congelados de StreamVGGT incluidos en `model.safetensors`, de modo que no requiere descargar el modelo base. El checkpoint ocupa 12,4 GB en el Hub y declara 6.193.435.142 parámetros en los metadatos.

Su relevancia radica en la propuesta de robustez sensorial: en lugar de entrenar un modelo por configuración de sensores, se muestrean subconjuntos aleatorios durante el entrenamiento para que el modelo generalice a combinaciones arbitrarias en inferencia (por ejemplo, `nir+tof`). No obstante, es un checkpoint de investigación sin evaluación publicada: el autor indica explícitamente que no se reporta tasa de éxito.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JanusVLN sobre Qwen3.5-4B, con LoRA fusionada y codificador de visión congelado (StreamVGGT) |
| Parametros totales | 6.193.435.142 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; hasta 8 fotogramas pasados equiespaciados más el fotograma actual |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de entrenamiento están en inglés) |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura JanusVLN aplicada sobre Qwen3.5-4B, con un adaptador LoRA (rango 64, alpha 128) entrenado mientras el codificador de visión y StreamVGGT permanecen congelados. La pérdida es entropía cruzada únicamente sobre el token de acción. StreamVGGT procesa exclusivamente `rgb` y `nir`; si falta alguno de los dos, su término se anula.

Cada sensor se representa como una imagen alineada de 512 x 384 píxeles con 3 canales desde el mismo punto de vista y con 90 grados de campo de visión horizontal. Los canales son específicos: `nir` a 850 nm con iluminador activo, `pol` con DoLP y componentes de AoLP, `tof` con profundidad logarítmica entre 0,3 y 8,3 m, `lidar` con rango logarítmico entre 0,5 y 30 m y reflectividad Ouster, y `event` con conteos ON/OFF en escala logarítmica. Los sensores se etiquetan por nombre en el prompt (`rgb:<image>tof:<image>`) y los ausentes se omiten en lugar de rellenarse.

El entrenamiento abarcó 46.063 pasos con lote total de 64 y 2.948.032 muestras: 518.412 procedentes de un simulador propio con todos los sensores y 2.429.620 muestras oficiales de R2R-CE y RxR-CE con solo RGB. En cada muestra del simulador se sortea con probabilidad uniforme un subconjunto no vacío de los sensores disponibles. Las muestras simuladas se reparten a partes iguales entre escenarios iluminados, tenues y a oscuras.

## Capacidades

- Navegación visión-lenguaje: dado un conjunto de observaciones sensoriales y una instrucción en inglés, emite una acción discreta de movimiento o parada.
- Entrada multimodal flexible: admite cualquier subconjunto no vacío de RGB, NIR, polarización, ToF, LiDAR y cámara de eventos, no solo configuraciones fijas.
- Historial temporal: hasta 8 fotogramas pasados equiespaciados más el fotograma actual, cada uno con su propio conjunto de sensores.
- Operación en oscuridad total: requiere al menos un sensor activo (`nir`, `tof` o `lidar`) cuando no hay luz visible.
- Comprensión de instrucciones en inglés para guiar la navegación.
- Salida restringida al espacio de acciones definido, lo que facilita su integración en bucles de control.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general fuera de la navegación ni modo de razonamiento explícito.

## Casos de uso

- Navegación en interiores con iluminación variable: el modelo puede operar en escenarios iluminados, tenues o a oscuras combinando `nir`, `tof` y `lidar`, lo que resulta adecuado para robots de servicio en edificios con zonas sin luz natural.
- Robots de reparto o logística con instrucciones en lenguaje natural: se le proporciona una instrucción en inglés y la secuencia de observaciones para decidir la siguiente acción en un bucle de control discreto.
- Plataformas con presupuesto sensorial heterogéneo: al aceptar subconjuntos arbitrarios de sensores, un mismo checkpoint sirve para robots que solo montan RGB y para otros con LiDAR o cámara de eventos, reduciendo el número de modelos a mantener.
- Investigación en percepción multimodal: permite comparar el impacto de cada modalidad (por ejemplo, `rgb` frente a `tof` frente a `lidar`) manteniendo constantes el resto de condiciones.
- Integración en simuladores de IA encarnada: el checkpoint se puede cargar en el entorno de JanusVLN para experimentar con configuraciones de sensores y escenas de luminosidad controlada.
- Prototipado de navegación con cámaras de eventos: la codificación de conteos ON/OFF en escala logarítmica y la marca temporal del último evento facilitan probar políticas basadas en sensores de baja latencia.
- Evaluación comparativa de robustez sensorial: aunque no hay tasa de éxito publicada, el modelo sirve como línea base para experimentos propios con datos reales frente a los simulados del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente en la model card que es un checkpoint de investigación sin evaluar y que no se reporta tasa de éxito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 12,4 GB en safetensors, lo que orienta el orden de magnitud en precisión alta.
- GPU recomendadas: no disponible. El procedimiento de instalación asume CUDA 12.x y una rueda de FlashAttention 2.8.3 compilada para `cu12torch2.8` y Python 3.12.
- ¿Cabe en GPU de consumo? no disponible; no se detalla el consumo real ni se ofrecen versiones cuantizadas.
- Opciones de despliegue: carga mediante `transformers`; el ejemplo se ejecuta con el repositorio JanusVLN (`python example.py all`, `python example.py nir+tof`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Dependencias relevantes: Python 3.12, `requirements.txt` del repositorio JanusVLN fijado en el commit `8cfe3129f7af4ca276bd5e38f1fae7e5367a09ec` y FlashAttention 2.8.3 para CUDA 12.
- Las fórmulas exactas de generación de mapas de sensores están en `code/anysensor/sensor_maps.py`, y su parte de renderizado requiere el simulador del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Sensores | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnySensor-Nav v1 (Sehong) | 6.193.435.142 | no disponible | Subconjuntos de RGB, NIR, polarización, ToF, LiDAR y eventos | other | Checkpoint en Hugging Face, sin evaluación publicada |
| Modelos VLN basados en R2R-CE/RxR-CE | no disponible | no disponible | Habitualmente solo RGB | dependiente del proyecto | no disponible en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento frente a alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Toda la información de entrenamiento que no es RGB proviene de simulación: los sensores reales tendrán características distintas y el autor advierte de esta brecha.
- El 82 % de las muestras de entrenamiento son solo RGB, lo que puede penalizar el rendimiento con modalidades no vistas con frecuencia.
- No existe validación de seguridad para robots reales; el autor lo indica de forma explícita.
- No se ha publicado tasa de éxito ni benchmark alguno, por lo que el rendimiento real es desconocido.
- Licencia `other`: los pesos se apoyan en Qwen3.5-4B, JanusVLN y StreamVGGT, y los datos incluyen R2R-CE y RxR-CE; aplican los términos de todos ellos y es necesario revisarlos antes de cualquier uso comercial.
- El espacio de salida está limitado a cuatro acciones discretas, por lo que no se puede usar como planificador de trayectorias continuas.
- Las instrucciones de entrenamiento figuran en inglés; los idiomas soportados no están documentados, así que no se garantiza el comportamiento en castellano.
- En oscuridad total se necesita al menos un sensor activo (`nir`, `tof` o `lidar`); sin ninguno la entrada no es válida.
- Riesgo de alucinación en el sentido de acciones incorrectas o prematuras: no hay evaluación publicada que cuantifique su tasa de fallo.
- Las imágenes deben ser exactamente de 512 x 384, con 3 canales, alineadas, del mismo punto de vista y con 90 grados de campo de visión horizontal; desviaciones de este formato no están soportadas según la documentación.
- El checkpoint se publica sin descargas ni valoraciones en el Hub en el momento de la consulta, lo que limita la evidencia externa de uso.

## Enlaces

- Hugging Face: https://huggingface.co/Sehong/anysensor-nav-v1
- Repositorio JanusVLN: https://github.com/MIV-XJTU/JanusVLN (commit `8cfe3129f7af4ca276bd5e38f1fae7e5367a09ec`)
- Rueda de FlashAttention 2.8.3 (CUDA 12, Python 3.12): https://github.com/Dao-AILab/flash-attention/releases/download/v2.8.3/flash_attn-2.8.3%2Bcu12torch2.8cxx11abiTRUE-cp312-cp312-linux_x86_64.whl
- Código de generación de mapas de sensores: `code/anysensor/sensor_maps.py` dentro del repositorio JanusVLN
