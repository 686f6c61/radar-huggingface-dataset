# tiagoft/chordlm

## Resumen

ChordLM es una colección de 80 modelos de lenguaje de pequeño tamaño entrenados para predecir la siguiente acorde en una progresión armónica. No es un modelo de lenguaje natural: opera sobre vocabulario simbólico de 96 acordes y ventanas de contexto de 8 o 32 acordes. Lo desarrolla tiagoft y se publica bajo licencia CC BY-SA 4.0, heredada del dataset de entrenamiento LMD Chords.

El objetivo declarado es estudiar las sustituciones que preservan la continuidad armónica: reemplazar un acorde de una progresión sin alterar la expectativa del modelo sobre lo que viene después. Para medir esa expectativa de forma robusta, cada configuración se entrena con cinco semillas distintas y se compara la divergencia entre ellas.

La colección cubre cinco arquitecturas (transformer, LSTM, GRU, RNN y CNN) en ventanas de 8 y 32 acordes. Los modelos transformer escalan en tamaño oculto desde 4 hasta 256 dimensiones. El modelo más preciso de la tabla es el transformer de ventana 32 con tamaño oculto 128, con perplejidad de validación de 5,99.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer, LSTM, GRU, RNN y CNN (variantes independientes) |
| Parámetros totales | No disponible (tamaños ocultos de 4 a 256; cinco semillas por familia) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8 o 32 acordes según la variante |
| Tipos de cuantización | No disponible (pesos safetensors en precisión original) |
| Idiomas soportados | No aplica: vocabulario simbólico de 96 acordes |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (con código de carga propio en Python) |

## Arquitectura y entrenamiento

La colección agrupa cinco familias de arquitecturas. Las variantes transformer usan atención sobre secuencias de 8 o 32 acordes con tamaños ocultos entre 4 y 256; las variantes recurrentes (LSTM, GRU, RNN) y la convolucional (CNN) se publican con tamaño oculto 128. Cada carpeta contiene un `config.json` con los ajustes, el umbral τ y el vocabulario, y un `model.safetensors` con los pesos de las cinco semillas.

El entrenamiento usa el dataset LMD Chords, derivado del Lakh MIDI Dataset: 18.052 canciones tras limpieza y eliminación de duplicados, transpuestas a do mayor o la menor, con vocabulario de 96 acordes. El 70 % se destinó a entrenamiento y el 10 % a parada temprana y validación, con partición por artista. Se optimizó con AdamW, recortando ventanas en un desplazamiento aleatorio en cada época y aplicando parada temprana sobre la perplejidad de validación.

La innovación metodológica es el cálculo del umbral τ: el cuantil 0,9 de la divergencia Jensen-Shannon entre las distribuciones de siguiente acorde de dos semillas distintas sobre progresiones reales. La función `replacements` devuelve, para cada acorde candidato en una posición, su probabilidad y un valor `r` (la máxima divergencia entre semillas normalizada por τ); un `r <= 1` indica que la sustitución preserva la continuidad.

## Capacidades

- Predicción del siguiente acorde a partir de los últimos 8 o 32 acordes de una progresión.
- Sustitución de acordes con preservación de continuidad medida mediante divergencia Jensen-Shannon normalizada.
- Salida de distribuciones de probabilidad sobre un vocabulario cerrado de 96 acordes.
- Carga mediante `transformers` con `trust_remote_code=True` o mediante PyTorch plano con los scripts `load_chordlm.py` y `modeling_chordlm.py`.
- Comparación entre cinco semillas por familia para cuantificar la incertidumbre del modelo.
- No soporta tool calling, agentes, multilingüismo ni modalidades distintas del simbolismo armónico.

## Casos de uso

- Composición asistida: dado un fragmento de progresión, el modelo propone los acordes más probables a continuación, útil para desbloquear bloqueos creativos en un contexto tonal concreto.
- Rearmonización conservadora: usar `replacements` con el filtro `r <= 1` para sustituir un acorde por otro que mantenga la expectativa armónica, por ejemplo al adaptar una pieza a un registro o instrumentación distinta.
- Análisis musicológico: estudiar qué sustituciones son armónicamente equivalentes según el modelo y compararlas con las prácticas documentadas en la literatura.
- Generación de variaciones: producir versiones alternativas de una progresión manteniendo la función armónica global, útil en producción musical para generar varias tomas de un mismo pasaje.
- Docencia de armonía: ilustrar con probabilidades concretas por qué ciertos acordes encajan mejor que otros en una cadencia o un giro tonal.
- Investigación en modelos simbólicos: servir como línea base ligera para experimentos de modelado musical simbólico, con cinco semillas por configuración para medir varianza.
- Filtrado en pipelines de generación musical: descartar candidatos generados por otros sistemas que rompan la continuidad armónica según el criterio `r <= 1`.

## Benchmarks y rendimiento

La model card publica perplejidad de validación (media sobre semillas; menor es mejor) y el umbral τ por configuración.

| Ventana | Arquitectura | Tamaño oculto | Perplejidad validación | τ |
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

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ni comparaciones con otros modelos de predicción de acordes.

## Requisitos de hardware

- VRAM estimada: mínima. El repositorio completo ocupa 0,1 GB y cada familia individual pesa una fracción de eso; cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada. Una RTX 4090, A100 o H100 están sobredimensionadas para este modelo; cualquier GPU con unos pocos cientos de MB libres es suficiente.
- Cabe en GPU consumer: sí, en cualquier modelo actual (GTX 1050, RTX 3060, etc.) y probablemente en iGPU.
- Despliegue: `transformers` con `trust_remote_code=True`, o PyTorch plano con `load_chordlm.py` y `modeling_chordlm.py` descargados del repo. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos en CPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de predicción de acordes ni con modelos de lenguaje musical simbólico.

## Limitaciones y advertencias

- Las canciones se transpusieron a do mayor o la menor; otras tonalidades apenas aparecen en el entrenamiento, lo que puede degradar las predicciones fuera de esas dos tonalidades.
- Solo modela acordes: sin ritmo, duración, disposición de voces ni melodía. El vocabulario se limita a 96 tipos de acorde.
- Las estimaciones de tonalidad usadas para la transposición son ruidosas, lo que introduce error en los datos de entrenamiento.
- Los datos reflejan la música popular presente en el Lakh MIDI Dataset, no todas las tradiciones musicales.
- No se ha realizado ningún estudio de escucha sobre las sustituciones propuestas; la validez musical de las mismas no está evaluada perceptualemente.
- La licencia CC BY-SA 4.0 es copyleft: obliga a compartir bajo la misma licencia las obras derivadas, lo que puede ser restrictivo para uso comercial propietario.
- El uso con `transformers` requiere `trust_remote_code=True`, que ejecuta código Python del repositorio; la alternativa es descargar y revisar los scripts antes de usarlos.
- Riesgo de alucinación: al ser un modelo de vocabulario cerrado sobre acordes, no genera texto libre, pero puede producir predicciones musicalmente pobres en contextos alejados de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiagoft/chordlm
- Dataset LMD Chords: https://huggingface.co/datasets/ohollo/lmd_chords
