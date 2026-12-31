# Sehong/anysensor-nav-oak

## Resumen

AnySensor-Nav OAK es un checkpoint de investigación para navegación vision-and-language (VLN) en robótica encarnada, desarrollado por el usuario Sehong sobre la arquitectura JanusVLN y construido a partir de Qwen3.5-4B. El modelo recibe como entrada una instrucción en inglés y las imágenes de un subconjunto no vacío arbitrario de cuatro sensores —RGB, infrarrojo cercano (NIR), profundidad estéreo de una OAK-D Pro y LiDAR 3D Ouster OS0-128— y emite una acción discreta por paso (`MOVE_FORWARD` 0,25 m, `TURN_LEFT`/`TURN_RIGHT` 15 grados, `STOP`).

La relevancia del checkpoint radica en su robustez a configuraciones sensoras variables: durante el entrenamiento se muestreó con igual probabilidad cada uno de los 15 subconjuntos no vacíos de los cuatro sensores, de modo que el mismo modelo funciona con una sola cámara o con la suite completa sin reentrenamiento. Cuenta con 6.193.435.142 parámetros totales, un repositorio de 12,4 GB en formato safetensors y un historial interno de hasta 8 fotogramas pasados equiespaciados más el actual.

Se trata de un checkpoint de investigación con la evaluación todavía en curso: el autor no publica tasa de éxito. El modelo está entrenado únicamente con imágenes de simulador y la inferencia con cámaras reales (`source='robot'`) no se ha probado aún en un robot físico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language navigation sobre Qwen3.5-4B con adaptación LoRA (r 64, alpha 128), codificador visual congelado y StreamVGGT congelado (arquitectura JanusVLN) |
| Parámetros totales | 6.193.435.142 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el historial interno mantiene hasta 8 fotogramas pasados equiespaciados más el actual |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (las instrucciones de entrenamiento están en inglés) |
| Licencia | Other (los pesos derivan de Qwen3.5-4B, JanusVLN y StreamVGGT; aplican sus términos) |
| Formato de pesos | safetensors (LoRA fusionado y pesos de StreamVGGT incluidos en `model.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura JanusVLN: un backbone de lenguaje Qwen3.5-4B adaptado mediante LoRA (rango 64, alpha 128) sobre el que se acoplan un codificador visual congelado y el módulo StreamVGGT, también congelado, cuyos pesos están embebidos en `model.safetensors`, por lo que no es necesario descargar el modelo base. La pérdida es entropía cruzada calculada únicamente sobre el token de acción. En inferencia se mantiene un historial de hasta 8 fotogramas pasados equiespaciados más el fotograma actual; con `speed='fast'` (por defecto) cada imagen se codifica una vez, mientras que `speed='exact'` recodifica todo el historial en cada paso, como en las evaluaciones del autor, con pequeñas diferencias de redondeo entre ambos modos. Sin `flash-linear-attention` ni `causal-conv1d` se usa una implementación en PyTorch puro, más lenta.

El entrenamiento empleó 271.425 muestras generadas íntegramente en simulador: 43 espacios interiores, 1.281 rutas y 3 instrucciones por ruta, durante una época, 4.241 pasos y un batch total de 64. Para cada muestra se sorteó con igual probabilidad uno de los 15 subconjuntos no vacíos de los cuatro sensores. La simulación cubre ruido, exposición, emparejamiento estéreo y lámpara infrarroja de la cámara, así como los haces del LiDAR. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de acciones de navegación discretas a partir de instrucciones en inglés: avance de 0,25 m, giro de 15 grados a izquierda o derecha y parada.
- Fusión multimodal flexible: acepta cualquier subconjunto no vacío de RGB, NIR, profundidad estéreo y LiDAR 3D, con preprocesado interno de recorte, redimensionado y color.
- Memoria temporal de episodio: historial interno de hasta 8 fotogramas pasados equiespaciados más el actual.
- Manejo de profundidad y LiDAR en milímetros con valor 0 como ausencia de lectura, y reflectividad LiDAR en rango 0-255.
- Conversión de lecturas Ouster mediante `from_ouster()` en `code/oak/ouster_view.py`, que construye la matriz 128 x 2048 x 2 a partir de una vuelta del sensor.
- Operación en oscuridad total siempre que al menos un sensor activo (NIR, profundidad o LiDAR) esté presente.
- No se documentan capacidades de tool calling, agentes o mathematics; el modelo está especializado en navegación.

## Casos de uso

- Navegación indoor con instrucciones en lenguaje natural: el modelo traduce consignas como "pasa junto al sofá y párate en la escalera" en secuencias de acciones gracias a su historial de 8 fotogramas y a la fusión de sensores.
- Robots con presupuesto de sensores reducido: al soportar cualquier subconjunto no vacío, permite desplegar una sola cámara RGB o solo LiDAR en plataformas donde no caben los cuatro sensores.
- Investigación en VLN multimodal: sirve como baseline reproducible para estudiar la contribución de cada modalidad sensora, ya que el entrenamiento balancea los 15 subconjuntos.
- Simulación y evaluación en render: con `source='render'` se integra en entornos simulados para probar políticas de navegación antes de llevarlas a hardware.
- Navegación en condiciones de baja visibilidad: la combinación de NIR con iluminación activa a 850 nm, profundidad estéreo y LiDAR permite operar en oscuridad total con al menos un sensor activo.
- Prototipado de pipelines de percepción OAK-D Pro + Ouster: el código de ejemplo (`example.py`, `example.py nir+depth`) y la utilidad `from_ouster()` facilitan la integración de datos reales de ambos dispositivos.
- Generación de datos de entrenamiento o evaluación en simulación: las 43 localizaciones y 1.281 rutas descritas permiten reproducir episodios y comparar configuraciones de sensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la evaluación sigue en curso y que no se reporta tasa de éxito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 6.193.435.142 parámetros, en FP16 rondaría los 12,4 GB de pesos (tamaño del repositorio), más activaciones y el historial de hasta 9 fotogramas.
- GPU recomendadas: no disponibles en la información proporcionada; el setup exige CUDA 12.x y Python 3.12, con wheels de `flash-attention` v2.8.3 para `cu12torch2.8`.
- Cabe en GPU de consumo: no confirmado; por tamaño de pesos es plausible en tarjetas de 24 GB en FP16, pero el autor no lo documenta.
- Opciones de despliegue: el modelo usa la librería `transformers` y el código JanusVLN (commit `8cfe3129f7af4ca276bd5e38f1fae7e5367a09ec`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modo `speed='fast'` codifica cada imagen una sola vez y el modo `speed='exact'` recodifica todo el historial en cada paso; sin `flash-linear-attention`/`causal-conv1d` se usa una versión PyTorch más lenta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnySensor-Nav OAK | 6.193.435.142 | No disponible (historial de 8+1 fotogramas) | Sin tasa de éxito publicada (evaluación en curso) | Other (Qwen3.5-4B, JanusVLN, StreamVGGT) | Hugging Face, 0 descargas |
| AnySensor-Nav v1 | No disponible | No disponible | No disponible | No disponible | No disponible (el autor indica que no es una actualización de v1: otros sensores, cámaras, datos y código) |
| JanusVLN (base arquitectónica) | No disponible | No disponible | No disponible | No disponible | Repositorio GitHub MIV-XJTU/JanusVLN |
| Qwen3.5-4B (backbone) | ~4B (según nombre del modelo) | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Entrenado exclusivamente con imágenes de simulador; el modo `source='robot'` no se ha probado todavía en un robot real.
- Sin validación de seguridad: en un robot físico debe mantenerse una parada de colisión independiente.
- En oscuridad total se requiere al menos un sensor activo (NIR, profundidad o LiDAR).
- No se aceptan NIR ni profundidad en modo 16:9 (1280 x 720) porque faltan filas arriba y abajo.
- El ángulo de montaje del LiDAR debe medirse en el robot; las filas van del haz superior al inferior, la dirección frontal queda entre las columnas 1023 y 1024 y la izquierda es la izquierda.
- Debe usarse el mismo conjunto de sensores en todos los pasos de un episodio y omitir los ausentes, sin imágenes negras.
- Las diferencias de redondeo entre `speed='fast'` y `speed='exact'` pueden producir respuestas distintas ocasionalmente.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un checkpoint de investigación sin evaluación publicada, no hay evidencia de robustez fuera de la distribución del simulador.
- Licencia `other`: los términos de Qwen3.5-4B, JanusVLN y StreamVGGT aplican al uso comercial; deben revisarse antes de producción.
- Idiomas: las instrucciones de entrenamiento están en inglés; no se documenta soporte multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/Sehong/anysensor-nav-oak
- Repositorio JanusVLN: https://github.com/MIV-XJTU/JanusVLN
- Wheel de flash-attention v2.8.3 (cu12, torch 2.8, cp312): https://github.com/Dao-AILab/flash-attention/releases/download/v2.8.3/flash_attn-2.8.3%2Bcu12torch2.8cxx11abiTRUE-cp312-cp312-linux_x86_64.whl
- Paper, blog o demo: no disponibles en la información proporcionada.
