# Swight5/MoonBurst-Quantized

## Resumen

MoonBurst (Quantized) es un clasificador de escenas de vídeo experimental publicado por el usuario Swight5 en Hugging Face bajo licencia Apache 2.0. No es un modelo de lenguaje ni un transformer generativo: es una red neuronal de dos capas (una oculta de 24 unidades y tres logits de salida) que recibe ocho fotogramas RGB de 48 × 48 píxeles y estima cuál de tres categorías describe mejor la ventana de vídeo: acción deportiva, multitud o tráfico rodado. El modelo se distribuye ya cuantizado a INT4 con empaquetado de nibbles y está pensado para ejecutarse en el navegador mediante WebAssembly, con un fichero de pesos de solo 3.644 bytes.

La relevancia de esta ficha es acotada y conviene ser explícito: se trata de una prueba de concepto de despliegue en el borde (edge), no de un modelo de propósito general. Su valor técnico está en la cadena de herramientas (extracción de descriptores espaciales fijos, cuantización INT4 empaquetada, exportación a ONNX y a WebAssembly) y en la honestidad de su evaluación, que incluye casos de fallo y comparaciones con controles triviales. El propio autor advierte que el modelo debe elegir entre las tres clases incluso ante escenas no relacionadas y que las puntuaciones son preferencias relativas sin calibración probabilística.

Con 2.106 parámetros reportados en los metadatos de safetensors y 3.555 parámetros aprendidos según la model card, el modelo no debe confundirse con un LLM. No tiene tokenizador, no procesa texto y no soporta instrucciones. Cualquier uso que requiera razonamiento, diálogo o descripción visual general queda fuera de su alcance por diseño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward de dos capas (144 → 24 → 3) sobre descriptor espacial fijo 3 × 3 |
| Parametros totales | 3.555 aprendidos (2.106 reportados en safetensors); matriz de 3.528 entradas empaquetada en INT4 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana fija de 8 fotogramas RGB de 48 × 48 píxeles |
| Tipos de cuantizacion | INT4 empaquetado (nibbles con signo, low nibble first), sesgos y escalas en FP32; disponible también FP32 de referencia |
| Idiomas soportados | No disponible (modelo sin entrada de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, ONNX (opset 21), WebAssembly y shared object nativo |

## Arquitectura y entrenamiento

La arquitectura es deliberadamente minimalista. Cada entrada se resume mediante un descriptor espacial fijo de 3 × 3 que captura luminancia, textura local, orientación de bordes y cambios temporales, produciendo 144 valores. Estos pasan por una normalización calculada sobre el conjunto de entrenamiento, una capa oculta de 24 unidades y tres logits de salida. La matriz de pesos de 3.528 entradas se empaqueta por pares en bytes sin signo como valores de cuatro bits con signo; el runtime lee directamente los pesos empaquetados sin descomprimirlos.

El entrenamiento utilizó 166 ventanas de origen con 16 aumentos por ventana (incluida la vista identidad), actualizaciones de lote completo ponderando fuentes por igual dentro de cada clase y clases por igual, durante 120 actualizaciones por variante de descriptor, 60 de ellas con pesos simulados a cuatro bits. Se seleccionó la variante "luma" en la actualización 120 minimizando la entropía cruzada de validación ponderada por fuente y clase. La separación de fuentes retenidas se hizo por identificador de fuente, artista y uploader, con comprobaciones de hash de fichero, hash de imagen decodificada y coincidencias perceptuales dentro de cuatro bits. El conjunto de datos bruto no se incluye en el paquete.

## Capacidades

- Clasificación de ventanas de vídeo de ocho fotogramas en tres clases cerradas: acción, multitud y tráfico.
- Inferencia totalmente local en navegador mediante WebAssembly y Web Crypto, sin envío de datos a servidores.
- Ejecución nativa en CPU con NumPy, Pillow y safetensors.
- Exportación del cabezal de clasificación INT4 a ONNX opset 21, con coincidencia de decisiones respecto al runtime nativo y diferencia máxima absoluta de logits de 1,2e-06.
- Reproducción del entrenamiento desde cero con CPU PyTorch 2.15.0 mediante `train.py`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas, visión general, preguntas y respuestas visuales, detección de caídas, alertas, seguimiento de objetos, voz ni audio.
- No dispone de capacidades multilingües porque no procesa lenguaje.

## Casos de uso

- Demostración educativa de despliegue en el borde: sirve para ilustrar en un curso o taller cómo se empaqueta un modelo INT4 en 3.644 bytes y se ejecuta en WebAssembly dentro del navegador sin red, con una página offline de 16.087 bytes.
- Prototipado de clasificación de escenas en dispositivos sin GPU: el modelo cabe en cualquier equipo y su kernel nativo tarda 0,062 ms de mediana con fotogramas RGB ya preparados, lo que permite iterar rápidamente sobre pipelines de preprocesado.
- Filtro preliminar en aplicaciones de vídeo local: puede etiquetar ventanas de dos segundos como acción, multitud o tráfico antes de invocar un modelo mayor, siempre que se acepte su precisión limitada y la ausencia de calibración.
- Prueba de concepto de privacidad por diseño: al procesar todo en el dispositivo, encaja en escenarios donde no se permite subir vídeo a la nube, como auditorías internas o demos de cumplimiento.
- Validación de cadenas de herramientas de cuantización: el paquete incluye scripts de compilación, exportación ONNX y entrenamiento reproducible, útil para equipos que quieran replicar el flujo INT4 + WebAssembly en otros modelos pequeños.
- Investigación sobre evaluación honesta: su conjunto retenido de 65 ventanas de 11 vídeos, con separación por fuente y análisis de casos de fallo, sirve como ejemplo de protocolo de evaluación para clasificadores de vídeo de bajo presupuesto.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto retenido (65 ventanas de 11 vídeos fuente):

| Modelo | Ventanas | Ventanas balanceadas | Fuentes | Fuentes balanceadas |
|---|---:|---:|---:|---:|
| Pesos iniciales sin entrenar | 23/65 (35,4%) | 29,5% | 4/11 | 33,3% |
| Mayoría del entrenamiento | 31/65 (47,7%) | 33,3% | 4/11 | 33,3% |
| Pesos FP32 seleccionados | 42/65 (64,6%) | 72,8% | 7/11 | 66,7% |
| INT4 en CPU nativa y navegador | 43/65 (66,2%) | 74,3% | 7/11 | 66,7% |

Matriz de confusión del modelo cuantizado:

| Etiqueta esperada | Predicho acción | Predicho multitud | Predicho tráfico | Correctos |
|---|---:|---:|---:|---:|
| acción | 8 | 0 | 0 | 8/8 |
| multitud | 4 | 16 | 6 | 16/26 |
| tráfico | 5 | 7 | 19 | 19/31 |

La cuantización de FP32 a INT4 supuso +1,54 puntos porcentuales en precisión por ventana y cambió 3 decisiones. El modelo cuantizado seleccionado obtuvo 45/56 en el split de validación usado para selección. Latencias medidas en un Mac Apple Silicon de 32 GB: CPU nativa con fotogramas listos, p50 0,062 ms y p95 0,087 ms; CPU nativa con carga y redimensionado de JPEG locales, p50 3,108 ms y p95 5,129 ms; navegador offline con fotogramas listos, p50 0,100 ms y p95 0,200 ms; navegador procesando cada actualización decodificada, p50 0,900 ms y p95 1,960 ms. Las pruebas de navegador usaron Chrome 158.0.8127.108 con renderizado software y red desactivada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo corre en CPU y no requiere GPU.
- GPU recomendadas: ninguna; no se han publicado pruebas en GPU.
- Cabe en cualquier GPU de consumo y en cualquier CPU moderna, pero no está optimizado para aceleración gráfica.
- Despliegue: WebAssembly en navegador (Chrome con soporte WASM y Web Crypto), shared object nativo compilado con Clang con backend WebAssembly, ONNX Runtime para el cabezal exportado, y scripts Python con NumPy, Pillow y safetensors.
- Memoria: el fichero de pesos ocupa 3.644 bytes frente a 15.764 bytes en FP32; WebAssembly reserva 196.608 bytes de memoria lineal; el heap JavaScript usó 1.286.824 bytes tras la carga; el proceso nativo alcanzó 52,6 MiB incluyendo Python y manejo de imágenes.
- Latencia y throughput: ver tabla de benchmarks; no se ejecutaron pruebas en teléfonos ni dispositivos de baja RAM.
- Nota: ninguna de las mediciones de memoria estima el consumo total del navegador.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros clasificadores de vídeo de tres clases ni con modelos de la misma categoría. Los únicos controles citados son los pesos iniciales sin entrenar y la predicción por mayoría del conjunto de entrenamiento, incluidos en la tabla de benchmarks.

## Limitaciones y advertencias

- El modelo debe elegir entre acción, multitud y tráfico incluso ante escenas no relacionadas; no existe opción "ninguna de las anteriores".
- Las puntuaciones miden preferencia relativa y no están calibradas como probabilidades.
- El conjunto retenido es muy pequeño (65 ventanas de 11 vídeos) y las ventanas de un mismo vídeo están correlacionadas, lo que limita la generalización.
- Las etiquetas provienen de descripciones de archivo y revisión visual de hojas de contacto, no de anotación exhaustiva.
- El rendimiento es desigual por clase: 8/8 en acción, 16/26 en multitud y 19/31 en tráfico.
- No dispone de detección de caídas, alertas, seguimiento, voz ni preguntas y respuestas visuales generales.
- No se han ejecutado pruebas en teléfonos ni dispositivos de baja RAM; el rendimiento en esos entornos es desconocido.
- El conjunto de datos bruto no se incluye en el paquete, lo que dificulta la auditoría completa del entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero la precisión y el alcance limitados hacen desaconsejable su uso en producción sin validación adicional.
- Riesgo de alucinación en sentido estricto no aplica (no genera texto), pero sí de clasificación errónea sistemática en escenas ambiguas o fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Swight5/MoonBurst-Quantized
- Casos de fallo del conjunto de test: FAILURE_CASES.md (referenciado en la model card, dentro del repositorio)
- Créditos de fuentes: THIRD_PARTY_NOTICES.txt (referenciado en la model card, dentro del repositorio)
- Scripts de reproducción citados en la model card: `offline.py`, `mb.py`, `export_onnx.py`, `train.py`, `build.sh` (incluidos en el repositorio)
- No se han encontrado papers, blogs, repositorios externos ni demos adicionales en la información proporcionada.
