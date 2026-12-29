# omarZACK/daftari-digits-crnn-ctc

## Resumen
Daftari es un conjunto de tres modelos CRNN-CTC en PyTorch para reconocimiento de cadenas de dígitos manuscritos en tiempo real (0–9, longitud arbitraria) a partir de trayectorias de bolígrafo normalizadas por longitud de arco de 8 dimensiones. Lo desarrolla el usuario omarZACK y se publica en Hugging Face el 29 de diciembre de 2026 bajo licencia Apache 2.0. Cada checkpoint tiene 1,48 millones de parámetros y ocupa unos 5,8 MB, por lo que está pensado para inferencia en CPU con baja latencia.

La relevancia del modelo radica en su formato de entrada: trabajos de OCR manuscrito "online" (con trazas) en lugar de imagen rasterizada, lo que permite bajar la latencia y el consumo de recursos en aplicaciones interactivas como lienzos de escritura digital. El repositorio propone además una estrategia de ensamblado mediante re-puntuación de secuencias con `F.ctc_loss` sobre tres semillas independientes (42, 1337 y 2026).

El modelo no es un modelo lingüístico ni de propósito general: es un reconocedor específico de dígitos manuscritos. En la información disponible no se indica pipeline declarado, idiomas soportados ni descargas acumuladas (0 descargas y 0 likes en el momento de la consulta).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN: CNN 1D + BiLSTM de 2 capas + CTC |
| Parámetros totales | 1,48 M por checkpoint (3 checkpoints: semillas 42, 1337, 2026) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencia de trayectoria de longitud variable, sin ventana fijada en la documentación) |
| Tipos de cuantización | no disponible (los checkpoints se distribuyen en precision nativa de PyTorch) |
| Idiomas soportados | no disponible (reconoce dígitos 0–9, no texto en idiomas naturales) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints de PyTorch (`.pt`/`.pth`, no se especifica en la información); tamaño 5,8 MB por checkpoint |
| Entrada | Trayectorias de bolígrafo de 8 dimensiones normalizadas por longitud de arco |
| Salida | Cadena de dígitos de longitud arbitraria |
| Métrica principal | CER (Character Error Rate) |

## Arquitectura y entrenamiento

La red combina una pila de convoluciones unidimensionales sobre la secuencia de puntos de la traza, una capa recurrente BiLSTM de dos capas y una cabeza CTC para alinear secuencias sin segmentación previa. El tamaño reducido (1,48 M de parámetros, 5,8 MB por checkpoint) confirma que el diseño prioriza la inferencia en dispositivo y en CPU. Los checkpoints están entrenados con 25 épocas (`ep25` en el nombre de archivo) y tres semillas independientes, lo que aporta diversidad para el ensamblado.

El ensamblado propuesto no es una votación de caracteres, sino una re-puntuación de secuencias mediante `F.ctc_loss`: se comparan las hipótesis generadas por cada modelo y se elige la que minimiza la pérdida CTC conjunta. Este esquema evita problemas de alineamiento cuando los modelos producen cadenas de longitud distinta. En la documentación no se detallan la composición del dataset de entrenamiento, el número de trayectorias, si se aplicó data augmentation ni si hubo etapas de refinamiento posteriores.

Los datos de evaluación que sí aporta la model card incluyen un conjunto de validación, un conjunto de test de 5.000 muestras y una prueba sobre MathWriting real (n=65).

## Capacidades

- Reconocimiento online de cadenas de dígitos manuscritos (0–9) de longitud arbitraria a partir de trayectorias de bolígrafo.
- Reconocimiento en tiempo real: el modelo individual procesa una trayectoria en 9,34 ms P50 en CPU; el ensamblado en 18,58 ms P50.
- Re-puntuación CTC de hipótesis de tres modelos independientes para reducir errores.
- Funciona sobre datos de traza normalizada por longitud de arco en 8 dimensiones, por lo que no requiere renderizar la escritura a imagen.
- No ofrece, según la información disponible: generación de texto, razonamiento, matemáticas simbólicas, visión sobre imágenes, tool calling, capacidades de agente, modo de pensamiento ni soporte multilingüe de texto natural.
- No se documenta soporte de function calling ni de conversación multi-turno.

## Casos de uso

- Reconocimiento de dígitos en libretas digitales: integrar el modelo como componente de OCR en aplicaciones de apuntes con stylus, recibiendo las trazas del bolígrafo y devolviendo la cadena de dígitos. Es adecuado por la latencia de 9,34 ms P50 por modelo en CPU y el pequeño tamaño de 5,8 MB.
- Formularios de entrada numérica en dispositivos móviles o tabletas: sustituir el teclado por escritura manual para campos como cantidades, fechas o códigos postales, manteniendo todo el cómputo en el dispositivo.
- Procesamiento de cuadernos de laboratorio y hojas de campo: extraer registros numéricos de trazas recogidas con digitalizadores, donde el formato de datos ya es traza de bolígrafo y no imagen.
- Evaluación de modelos de reconocimiento de escritura: el conjunto de tres semillas con resultados documentados de CER sirve como línea base reproducible para comparar nuevos modelos CRNN-CTC.
- Sistemas de apoyo a personas con movilidad reducida que usen interfaces de escritura por gesto: la combinación de baja latencia y bajo consumo permite alimentar un sistema de entrada alternativo en CPU.
- Integración en aplicaciones educativas de aritmética: capturar los dígitos escritos por un estudiante con stylus y reconocer los operandos antes de validar el resultado en el propio dispositivo.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Modelo | CER validación ↓ | CER test (n=5.000) ↓ | Exactitud test ↑ | Exactitud MathWriting real (n=65) ↑ | Latencia CPU (P50) |
|---|---|---|---|---|---|
| `crnn_ctc_ep25_seed42` | 0,017 % | 1,214 % | 94,36 % | 92,31 % | 9,34 ms |
| `crnn_ctc_ep25_seed1337` | 0,017 % | 1,161 % | 94,62 % | 90,77 % | 9,34 ms |
| `crnn_ctc_ep25_seed2026` | 0,041 % | 0,992 % | 95,34 % | 92,31 % | 9,34 ms |
| Ensamblado CTC-Rescore (3 semillas) | 0,017 % | 0,951 % | 95,54 % | 92,31 % | 18,58 ms |

El ensamblado mejora al mejor checkpoint individual en CER de test (0,951 % frente a 0,992 %) y en exactitud (95,54 % frente a 95,34 %), a costa de duplicar la latencia (18,58 ms frente a 9,34 ms). La muestra de MathWriting real es pequeña (n=65), por lo que las diferencias en esa columna deben interpretarse con cautela. No se han publicado comparaciones con modelos externos ni resultados en suites estándar como MMLU o HumanEval, que no aplican a un reconocedor de dígitos.

## Requisitos de hardware

- VRAM estimada: no se especifica; con 1,48 M de parámetros y 5,8 MB por checkpoint, el modelo cabe en memoria de cualquier equipo, incluida CPU sin GPU.
- GPU recomendadas: no se indica ninguna en la documentación. Dada la latencia documentada en CPU, el modelo no requiere aceleración por GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1 GB de memoria, y también en CPU (latencia P50 de 9,34 ms por checkpoint).
- Opciones de despliegue: PyTorch mediante los checkpoints del repositorio; el código y una aplicación interactiva de lienzo están en el repositorio de GitHub. No se mencionan exportaciones a ONNX, TorchScript, vLLM, llama.cpp, Ollama ni TGI, que en su mayoría no aplican a este tipo de red.
- Latencia estimada: 9,34 ms P50 por checkpoint individual y 18,58 ms P50 para el ensamblado, ambos en CPU. No se indican métricas de throughput.
- Descarga de pesos: se realiza con `snapshot_download` del repositorio `omarZACK/daftari-digits-crnn-ctc`, filtrando por el patrón `crnn_ctc_ep25_seed*/*`.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia estructural, los reconocedores online de escritura basados en CRNN-CTC comparten el mismo esquema (CNN + recurrente + CTC), pero no se dispone de datos verificados de modelos concretos con los que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Dominio restringido: solo reconoce dígitos del 0 al 9; no está validado para letras, signos ni texto en idiomas naturales.
- Sesgos conocidos: no se documentan. La model card no describe la composición demográfica ni la variabilidad de estilos de escritura del dataset de entrenamiento.
- Riesgo de error: el CER de test ronda el 1 %, y la exactitud sobre MathWriting real (92,31 % con n=65) sugiere que la precisión puede degradarse en dominios o estilos alejados del entrenamiento.
- Dependencia del formato de entrada: requiere trayectorias de 8 dimensiones normalizadas por longitud de arco; no acepta imágenes de escritura sin un módulo de extracción de trazas.
- Licencia: Apache 2.0, por lo que el uso comercial está permitido; no se añaden restricciones adicionales en la documentación.
- Repositorio muy reciente: creado y actualizado el mismo día (29 de diciembre de 2026), con 0 descargas y 0 likes; no hay evidencia de uso en producción ni de soporte a largo plazo.
- Tamaño de las evaluaciones: el test de 5.000 muestras y la prueba de 65 muestras reales son limitados; no hay validación cruzada ni intervalos de confianza publicados.
- No se documenta el pipeline de Hugging Face ni la integración con `transformers`, por lo que la carga requiere código propio del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omarZACK/daftari-digits-crnn-ctc
- Repositorio de código y aplicación: https://github.com/omarZACK/Daftari
- No se han encontrado otros enlaces (papers, blogs o demos) en la información disponible.
