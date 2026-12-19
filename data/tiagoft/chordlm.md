# tiagoft/chordlm

## Resumen

ChordLM es una colección de 80 modelos de lenguaje de pequeño tamaño entrenados para predecir acordes musicales en notación simbólica. Lo desarrolla el usuario tiagoft y se publica en Hugging Face bajo el identificador `tiagoft/chordlm`. El objetivo no es generar música completa, sino modelar la progresión de acordes como una secuencia discreta sobre un vocabulario de 96 acordes, prediciendo el siguiente acorde a partir de los 8 o 32 anteriores.

La colección incluye cinco familias de arquitectura (transformer, LSTM, GRU, RNN y CNN), cada una con cinco semillas aleatorias, lo que da lugar a los 80 modelos. El propósito principal es estudiar sustituciones que preservan la continuidad armónica: reemplazar un acorde por otro sin alterar la distribución de probabilidad que el modelo espera para el acorde siguiente. Esta medición se calibra frente a la divergencia entre semillas del mismo modelo.

El modelo es relevante para investigación en generación musical simbólica, análisis armónico y sistemas de recomendación de acordes, y por su tamaño reducido puede ejecutarse en CPU o en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, LSTM, GRU, RNN y CNN (80 modelos en total) |
| Parametros totales | No disponible (hidden size entre 4 y 256 según variante) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 8 o 32 acordes según variante |
| Tipos de cuantizacion | No disponible (pesos en safetensors) |
| Idiomas soportados | No aplica; notación simbólica de acordes |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La colección cubre cinco arquitecturas: transformer, LSTM, GRU, RNN y CNN. Cada familia se entrena con cinco semillas distintas para poder medir la variabilidad entre inicializaciones. Las variantes transformer exploran tamaños ocultos de 4, 8, 16, 32, 64, 128 y 256 para ventana de 8, y de 128 para ventana de 32. Las arquitecturas recurrentes y convolucionales usan hidden size 128 en ambas ventanas.

El entrenamiento se realizó sobre el dataset LMD Chords (derivado de Lakh MIDI Dataset), con 18.052 canciones tras limpieza y eliminación de duplicados, transpuestas a Do mayor o La menor, con un vocabulario de 96 acordes. La partición es 70 % entrenamiento y 10 % validación (más un 10 % adicional para early stopping), separada por artista. Se usó AdamW, ventanas con desplazamiento aleatorio en cada época y early stopping según la perplejidad de validación.

La innovación técnica destacable es el mecanismo de sustituciones que preservan la continuidad: para cada posición se calcula la divergencia Jensen-Shannon entre la distribución del siguiente acorde antes y después del reemplazo, normalizada por un umbral τ (cuantil 0,9 de la divergencia entre semillas sobre progresiones reales). Un valor `r <= 1` indica que la sustitución mantiene la continuidad esperada.

## Capacidades

- Predicción del siguiente acorde dada una secuencia de 8 o 32 acordes previos sobre un vocabulario de 96 acordes.
- Cálculo de distribuciones de probabilidad sobre el vocabulario completo de acordes.
- Evaluación de sustituciones de acordes con métrica de continuidad (`r`) basada en divergencia Jensen-Shannon.
- Uso de cinco semillas por familia para estimar incertidumbre del modelo.
- Exposición de redes individuales por semilla para inferencia directa con PyTorch.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Análisis armónico asistido: dado un fragmento de acordes, el modelo devuelve la distribución del siguiente acorde, útil para estudiar expectativas armónicas en corpus populares.
- Composición asistida: el método `replacements` permite proponer acordes alternativos en una posición concreta que mantengan la continuidad esperada, sirviendo como sugerencia al compositor.
- Investigación en cognición musical: la métrica `r` basada en divergencia Jensen-Shannon permite cuantificar cuánto cambia la expectativa tras una sustitución, útil en estudios experimentales.
- Evaluación comparativa de arquitecturas: la colección permite contrastar transformer, LSTM, GRU, RNN y CNN bajo el mismo dataset y protocolo, con perplejidades de validación publicadas.
- Generación de progresiones sintéticas: muestreando iterativamente de la distribución del siguiente acorde se pueden generar progresiones nuevas a partir de una semilla inicial.
- Análisis de estabilidad entre semillas: las cinco semillas por familia permiten estudiar la varianza del modelo y calibrar umbrales de confianza en aplicaciones posteriores.
- Prototipado educativo: por su tamaño reducido y dependencias mínimas (torch y transformers), es adecuado para demostraciones docentes de modelado de secuencias simbólicas.

## Benchmarks y rendimiento

Perplejidad de validación publicada en la model card (media sobre semillas; menor es mejor; comparar solo dentro de la misma ventana):

| Ventana | Arquitectura | Hidden size | Perplejidad | τ |
|---:|---|---:|---:|---:|
| 8 | cnn | 128 | 9,34 | 0,0603 |
| 8 | gru | 128 | 8,96 | 0,0589 |
| 8 | lstm | 128 | 8,88 | 0,0619 |
| 8 | rnn | 128 | 9,34 | 0,0582 |
| 8 | transformer | 4 | 16,19 | 0,0536 |
| 8 | transformer | 8 | 12,87 | 0,0279 |
| 8 | transformer | 16 | 10,17 | 0,0378 |
| 8 | transformer | 32 | 9,01 | 0,0344 |
| 8 | transformer | 64 | 8,53 | 0,0333 |
| 8 | transformer | 128 | 8,39 | 0,0380 |
| 8 | transformer | 256 | 8,38 | 0,0500 |
| 32 | cnn | 128 | 8,33 | 0,0817 |
| 32 | gru | 128 | 7,70 | 0,0757 |
| 32 | lstm | 128 | 7,72 | 0,0852 |
| 32 | rnn | 128 | 8,69 | 0,0665 |
| 32 | transformer | 128 | 5,99 | 0,0479 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todos los casos; el repositorio completo ocupa 0,1 GB y cada familia pesa del orden de megabytes.
- GPU recomendadas: no requiere GPU; funciona en CPU sin problemas. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe holgadamente en GPUs de consumo y en entornos sin GPU.
- Opciones de despliegue: carga directa con `transformers` usando `trust_remote_code=True`, o descarga de los archivos y ejecución con PyTorch puro y safetensors.
- Latencia y throughput: no disponibles; por el tamaño reducido se espera inferencia en milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han encontrado modelos directamente comparables en la información disponible. La colección ChordLM se distingue por su foco específico en predicción simbólica de acordes con vocabulario de 96 acordes y por incluir cinco semillas por arquitectura para medir incertidumbre. No se dispone de datos de otros modelos de la misma categoría para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Las canciones fueron transpuestas a Do mayor o La menor; otras tonalidades aparecen raramente en los datos.
- Solo modela acordes: no representa ritmo, duración, voicing ni melodía, y el vocabulario se limita a 96 tipos de acorde.
- Las estimaciones de tonalidad usadas para la transposición son ruidosas.
- Los datos reflejan la música popular del Lakh MIDI Dataset, no todas las tradiciones musicales.
- No se ha realizado ningún estudio de escucha sobre las sustituciones propuestas.
- La licencia CC BY-SA 4.0 obliga a compartir obras derivadas bajo la misma licencia y a atribuir; conviene revisar implicaciones para uso comercial.
- El uso con `trust_remote_code=True` ejecuta código Python del repositorio; se recomienda revisar los archivos o fijar `revision` a un commit concreto.
- Riesgo de alucinación en el sentido de generar acordes poco idiomáticos fuera de la distribución de entrenamiento; la métrica `r` ayuda a filtrar sustituciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiagoft/chordlm
- Dataset LMD Chords: https://huggingface.co/datasets/ohollo/lmd_chords
- Lakh MIDI Dataset (origen de los datos): no disponible como enlace en la información proporcionada.
