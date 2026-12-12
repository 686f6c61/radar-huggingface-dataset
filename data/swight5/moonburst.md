# Swight5/MoonBurst

## Resumen

MoonBurst es un clasificador experimental de escenas de vídeo desarrollado por el usuario Swight5 y publicado en Hugging Face bajo licencia Apache 2.0. El modelo estima, a partir de una ventana de ocho fotogramas consecutivos, cuál de tres etiquetas describe mejor la escena: acción (movimiento atlético), multitud (aglomeraciones densas de personas) o tráfico (vehículos en movimiento por carretera). No es un modelo generativo ni un sistema de visión general: es un clasificador cerrado de tres clases que debe elegir una opción incluso ante escenas no relacionadas.

Su relevancia no reside en el rendimiento absoluto, sino en su planteamiento de despliegue extremo: el modelo completo ocupa 3.644 bytes en formato INT4 (frente a 15.764 bytes en FP32), se ejecuta íntegramente en el dispositivo mediante WebAssembly en el navegador y no requiere red. Con 3.555 parámetros aprendidos y una arquitectura de dos capas (un descriptor espacial fijo de 144 valores, una capa oculta de 24 unidades y tres logits de salida), es un ejemplo de clasificación de vídeo viable en entornos con recursos mínimos.

El modelo se distribuye con pesos en safetensors, un runtime nativo en C compartido y una página HTML autocontenida generada con la biblioteca estándar de Python. Está pensado como demostración técnica de cuantización INT4 y despliegue edge, no como componente de producción para análisis de vídeo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (MLP) de dos capas sobre descriptor espacial fijo de 144 valores |
| Parametros totales | 3.555 parámetros aprendidos (3.528 entradas de matriz + sesgos y constantes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana fija de 8 fotogramas RGB de 48 × 48 píxeles, muestreados a ~4 fps (≈2 segundos de vídeo) |
| Tipos de cuantizacion | INT4 (pesos empaquetados en pares, nibble bajo primero), FP32 para sesgos, constantes de normalización y escalas de fila; exportación ONNX del cabezal INT4 (opset 21) |
| Idiomas soportados | No disponible (clasificador visual, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 (los vídeos originales conservan sus licencias individuales) |
| Formato de pesos | safetensors (FP32 e INT4), ONNX (cabezal de clasificación) |

## Arquitectura y entrenamiento

La arquitectura es un MLP mínimo: cada entrada es una ventana de ocho fotogramas RGB ordenados de 48 × 48 píxeles. Un descriptor espacial fijo de 3 × 3 resume luminancia, textura local, orientación de bordes y cambios temporales en 144 valores. Tras normalización con estadísticas del conjunto de entrenamiento, una capa oculta de 24 unidades produce tres logits de salida. Los 3.528 pesos de la matriz se empaquetan en pares como valores de cuatro bits con signo dentro de bytes sin signo; el runtime lee directamente los pesos empaquetados.

El entrenamiento utilizó 166 ventanas de origen con 16 aumentos por ventana (incluida la vista identidad). Las actualizaciones fueron de lote completo, ponderando por igual las fuentes dentro de cada clase y las clases entre sí. Se probaron dos variantes de descriptor con 120 actualizaciones cada una, incluidas 60 con pesos de cuatro bits simulados. La variante seleccionada fue la de luminancia en la actualización 120, eligiendo el mínimo de entropía cruzada de validación ponderada por fuente y clase. Las fuentes de retención se separaron por ID de fuente, artista y uploader, y se verificaron colisiones de hash de archivo, hash de imagen decodificada y coincidencias perceptivas dentro de cuatro bits. El script `train.py` permite reproducir el entrenamiento desde cero en CPU con PyTorch 2.15.0.

## Capacidades

- Clasificación de escenas de vídeo en tres clases cerradas: acción, multitud y tráfico.
- Procesamiento de ventanas de ocho fotogramas con muestreo aproximado de cuatro muestras por segundo.
- Inferencia 100 % local y offline: nativa en CPU y en navegador mediante WebAssembly y Web Crypto.
- Exportación del cabezal de clasificación a ONNX para integración en pipelines externos.
- Ejecución en dispositivos de recursos mínimos gracias al modelo INT4 de 3.644 bytes.
- No dispone de detección de caídas, alertas, seguimiento de objetos, reconocimiento de voz ni respuesta visual a preguntas de propósito general.
- Las puntuaciones miden preferencia relativa entre las tres clases y no están calibradas como probabilidades.

## Casos de uso

- Clasificación de escenas en dispositivos edge sin conectividad: el modelo cabe en 3.644 bytes y se ejecuta en WebAssembly, por lo que puede integrarse en páginas web o aplicaciones locales que necesiten etiquetar ventanas de vídeo sin enviar datos a un servidor.
- Demostración educativa de cuantización INT4: sirve para ilustrar cómo empaquetar pesos en cuatro bits, mantener sesgos en FP32 y comparar decisiones FP32 frente a INT4 (el cambio fue de +1,54 puntos porcentuales en precisión de ventana).
- Filtrado previo en pipelines de vídeo: dado su coste de 0,062 ms p50 en CPU nativa con fotogramas RGB listos, puede actuar como primer filtro para descartar o priorizar ventanas antes de modelos más pesados.
- Prototipado de clasificadores de escena en navegador: la página `MoonBurst.html` generada con la biblioteca estándar de Python permite probar la clasificación de un vídeo local sin instalar dependencias.
- Investigación sobre descriptores espaciales compactos: el descriptor fijo de 3 × 3 que resume luminancia, textura, bordes y cambios temporales en 144 valores es un punto de partida reproducible para experimentos de visión de bajo coste.
- Evaluación de robustez en entornos con restricciones de memoria: con 196.608 bytes de memoria lineal reservada por WebAssembly y 1.286.824 bytes de heap JavaScript tras la carga, es adecuado para estudiar despliegues en navegadores con recursos limitados.
- Integración en sistemas de monitorización de tráfico o afluencia a pequeña escala: aunque con limitaciones de generalización, puede etiquetar ventanas de tráfico o multitud en escenarios controlados y con vídeos similares a los de entrenamiento.

## Benchmarks y rendimiento

Resultados sobre el conjunto de retención (65 ventanas de 11 vídeos fuente; las ventanas de un mismo vídeo están correlacionadas):

| Modelo | Ventanas correctas | Precisión balanceada ventanas | Fuentes correctas | Precisión balanceada fuentes |
|---|---:|---:|---:|---:|
| Pesos iniciales sin entrenar | 23/65 (35,4 %) | 29,5 % | 4/11 | 33,3 % |
| Mayoría del entrenamiento | 31/65 (47,7 %) | 33,3 % | 4/11 | 33,3 % |
| Pesos FP32 seleccionados | 42/65 (64,6 %) | 72,8 % | 7/11 | 66,7 % |
| INT4 en CPU nativa y navegador | 43/65 (66,2 %) | 74,3 % | 7/11 | 66,7 % |

Matriz de confusión del modelo INT4 seleccionado:

| Etiqueta esperada | Predicho acción | Predicho multitud | Predicho tráfico | Correctos |
|---|---:|---:|---:|---:|
| acción | 8 | 0 | 0 | 8/8 |
| multitud | 4 | 16 | 6 | 16/26 |
| tráfico | 5 | 7 | 19 | 19/31 |

El modelo cuantizado superó a ambos controles simples en precisión de ventana y en precisión balanceada por fuente. El cambio de FP32 a INT4 fue de +1,54 puntos porcentuales en precisión de ventana y alteró 3 decisiones. El modelo cuantizado seleccionado obtuvo 45/56 en el split de validación separado usado para la selección.

Rendimiento en un Mac Apple Silicon de 32 GB:

| Ruta | p50 (ms) | p95 (ms) |
|---|---:|---:|
| CPU nativa con fotogramas RGB listos | 0,062 | 0,087 |
| CPU nativa con carga de JPEG local y redimensionado | 3,108 | 5,129 |
| Navegador offline con fotogramas RGB listos | 0,100 | 0,200 |
| Navegador procesando cada actualización decodificada | 0,900 | 1,960 |

Los kernels nativo y de navegador ejecutaron 600 llamadas cronometradas cada uno. La prueba de actualización decodificada midió 15 actualizaciones sobre un vídeo de validación separado, incluyendo lectura de canvas, redimensionado y clasificación, pero excluyendo decodificación de medios, buffering y refresco de pantalla. El test offline usó Chrome/158.0.8127.108 con renderizado software y red deshabilitada. No se realizaron benchmarks en teléfonos ni dispositivos de baja RAM.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU y en navegador, sin requisitos de GPU.
- GPU recomendadas: no disponible; no se han publicado pruebas con GPU.
- ¿Cabe en GPU de consumo? No aplica; el despliegue objetivo es CPU y WebAssembly.
- Opciones de despliegue: runtime nativo en C compartido (`build.sh` con Clang y backend WebAssembly), inferencia nativa con `python3 mb.py` y ocho rutas de imagen en orden temporal (requiere NumPy, Pillow y safetensors), exportación ONNX del cabezal INT4 con `python3 export_onnx.py head.onnx` (opset 21) y página HTML offline autocontenida generada con `python3 offline.py`.
- Memoria: el archivo del modelo ocupa 3.644 bytes en INT4 frente a 15.764 bytes en FP32; la página offline generada ocupa 16.087 bytes; WebAssembly reserva 196.608 bytes de memoria lineal; el heap JavaScript del navegador usó 1.286.824 bytes tras la carga; el proceso nativo de benchmark alcanzó 52,6 MiB incluyendo Python y manejo de imágenes.
- Latencia y throughput: 0,062 ms p50 y 0,087 ms p95 en CPU nativa con fotogramas listos; 0,100 ms p50 y 0,200 ms p95 en navegador offline con fotogramas listos. La ruta con carga y redimensionado de JPEG local sube a 3,108 ms p50 y 5,129 ms p95 en CPU nativa.

## Comparativa con modelos similares

No disponible. No se han publicado en la información proporcionada comparaciones con otros clasificadores de vídeo de tres clases, ni con modelos de visión compactos desplegables en WebAssembly. Los únicos puntos de referencia son los controles internos del propio autor (pesos sin entrenar y mayoría del entrenamiento), recogidos en la tabla de benchmarks.

## Limitaciones y advertencias

- El modelo debe elegir entre acción, multitud y tráfico incluso ante escenas no relacionadas; no puede abstenerse ni indicar incertidumbre calibrada.
- Las puntuaciones miden preferencia relativa y no están calibradas como probabilidades.
- El conjunto de retención es muy pequeño (65 ventanas de 11 vídeos) y las ventanas de un mismo vídeo están correlacionadas, lo que limita la generalización.
- Las etiquetas provienen de descripciones de archivo y revisión visual de hojas de contacto, no de anotación exhaustiva.
- El modelo confunde con frecuencia multitud con tráfico (6 casos de multitud predichos como tráfico) y tráfico con multitud (7 casos), según la matriz de confusión.
- No dispone de detección de caídas, alertas, seguimiento, reconocimiento de voz ni respuesta visual a preguntas general.
- No se han realizado benchmarks en teléfonos ni dispositivos de baja RAM; las mediciones de memoria no estiman la memoria total del navegador.
- Los fotogramas no utilizados quedaron fuera de la comprobación de colisiones de hash y coincidencias perceptivas.
- La licencia Apache 2.0 cubre la implementación y los parámetros entrenados, pero los vídeos originales conservan sus licencias individuales; su uso comercial requiere revisar dichas licencias.
- El modelo es experimental y no está pensado para producción; el autor lo presenta como demostración de despliegue edge y cuantización INT4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Swight5/MoonBurst
- Casos de fallo documentados: FAILURE_CASES.md (incluido en el repositorio del modelo)
- Créditos de fuentes: THIRD_PARTY_NOTICES.txt (incluido en el repositorio del modelo)
- Licencia: LICENSE (Apache 2.0, incluida en el repositorio del modelo)
- Gráfico de recuento de fuentes y ventanas: processing.svg (incluido en el repositorio del modelo)
