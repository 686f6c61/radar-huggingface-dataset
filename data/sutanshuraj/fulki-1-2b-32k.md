# SutanshuRaj/Fulki-1.2B-32K

## Resumen

Fulki-1.2B-32K es un checkpoint de investigación de un modelo de lenguaje decoder-only de 1.185.355.136 parámetros (aproximadamente 1,2B) desarrollado por SutanshuRaj (Sutanshu Saksena Raj) y publicado en Hugging Face. Su propósito no es ser un asistente generalista, sino servir como banco de pruebas empírico para una hipótesis arquitectónica concreta: un híbrido de atención 3:1 en el que tres capas usan ventana deslizante con RoPE y una cuarta usa atención completa sin codificación posicional (NoPE). La motivación es reducir el coste del KV cache en contextos largos sin degradar tareas de recuperación.

El modelo se entrenó desde cero sobre FineWeb-Edu (24B tokens a 8K de contexto) y después se extendió a 32K con 1.5B tokens adicionales de una mezcla derivada de ProLong. La relevancia actual reside en que cuantifica el coste real de una decisión de diseño muy extendida en modelos híbridos de contexto largo: según la model card, el diseño almacena el 25,6% del KV cache de un modelo de atención completa equivalente y alcanza un RULER rankeado de 79,60 a 32K, frente a 88,47 de un control sin posiciones con caché completa.

Es un modelo base en inglés, sin ajuste para chat ni instrucciones, con licencia Apache 2.0 y pesos en safetensors. Su utilidad práctica es la investigación reproducible, no el despliegue en producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer híbrido 3:1 (3 capas de ventana deslizante con RoPE por cada capa de atención completa sin codificación posicional), 24 capas, ancho 2.048, GQA con 16 cabezas de consulta y 4 grupos de clave-valor, convolución causal de 4 taps sobre queries, keys y values en las capas 0-7 |
| Parametros totales | 1.185.355.136 (1,19B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (entrenado y evaluado hasta 32K) |
| Tipos de cuantizacion | No disponible (la model card no publica cuantizaciones; los pesos se distribuyen en safetensors en precisión de entrenamiento) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (pesos y código); los datos de entrenamiento conservan sus propios términos |
| Formato de pesos | safetensors (`model.safetensors`) con `config.json`, código del modelo y `load.py`; requiere `torch` y `safetensors`, no es un modelo de `transformers` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 24 capas y dimensión 2.048 con atención de consultas agrupadas (16 cabezas de consulta, 4 grupos KV). El patrón híbrido 3:1 alterna tres capas de atención con ventana deslizante —4 posiciones sink más una ventana de 256 tokens, con RoPE— por cada capa de atención completa, y estas últimas prescinden por completo de codificación posicional (NoPE). Las capas 0-7 incorporan además una convolución causal de 4 taps sobre queries, keys y values. El tokenizador es GPT-2 con vocabulario de 50.304 entradas. El entrenamiento aplica document masking: la atención no cruza el token de fin de texto (id 50256), que debe colocarse al inicio de cada documento.

El preentrenamiento usó FineWeb-Edu con 24B tokens a 8K de contexto, learning rate pico de 1e-3 y 45.777 pasos de 524.288 tokens. La extensión a 32K consumió 1.5B tokens de una mezcla derivada de ProLong (30% código, 30% libros, 3% libros de texto y 37% documentos cortos de FineWeb-Edu) con learning rate de 3e-4 y 2.862 pasos. La configuración fija una base RoPE de 500K para las capas de atención completa, valor que en la práctica no tiene efecto porque esas capas no usan codificación posicional. La semilla 4 afecta únicamente a la inicialización: el orden de los datos es fijo entre ejecuciones.

## Capacidades

- Generación de texto autoregresiva en inglés como modelo base, sin ajuste de instrucciones ni formato de chat.
- Razonamiento y comprensión de lenguaje a escala de 1,2B parámetros, medido con una métrica agregada de cinco tareas (47,37 de precisión).
- Recuperación de información en contexto largo hasta 32K tokens, evaluada mediante ranking (RULER rankeado de 79,60) y no mediante generación puntuada.
- Copia de fragmentos largos del contexto: pérdida de copia de 0,493 a 30K, en línea con atención de caché completa con su mejor escalado posicional en tiempo de test (0,478), y sin necesidad de ese escalado.
- Soporte de tool calling / function calling: no disponible (modelo base sin ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo base sin ajuste).
- Capacidades multilingües: limitadas al inglés, único idioma declarado.
- Capacidades especiales: no dispone de modo de razonamiento, visión ni audio. Su rasgo diferencial es la eficiencia de KV cache (25,6% del de un modelo de atención completa) y la ausencia de codificación posicional en las capas globales.

## Casos de uso

- Investigación sobre eficiencia de KV cache: el checkpoint permite reproducir la comparación entre híbridos 3:1 NoPE y atención completa midiendo el coste en memoria del caché y la pérdida de copia a 30K, con la ventaja de que el diseño no requiere escalado posicional en tiempo de test.
- Estudio de codificaciones posicionales alternativas: sirve como referencia empírica para evaluar qué ocurre al eliminar RoPE en las capas globales de un híbrido, comparando el RULER rankeado de 79,60 frente al control sin posiciones de caché completa (88,47).
- Experimentos de continuación de preentrenamiento: al ser un modelo base con tokenizador GPT-2 y document masking explícito, es adecuado para probar recetas de extensión de contexto (por ejemplo, mezclas tipo ProLong) sobre un modelo pequeño y barato de entrenar.
- Evaluación de técnicas de recuperación en contexto largo: con 32K de ventana y atención que no cruza el token de fin de documento, se pueden montar pruebas de ranking sobre documentos concatenados y medir el efecto de la ventana de 256 tokens y las 4 posiciones sink.
- Base para ablaciones de arquitectura a pequeña escala: el diseño admite variantes (semilla, learning rate, número de capas globales) y el autor documenta que con learning rate 2e-3 el diseño divergió en 2 de 4 ejecuciones a 1,2B, lo que lo convierte en un caso de estudio de estabilidad de entrenamiento.
- Prototipado de pipelines de inferencia con caché reducida: en entornos con VRAM limitada, el 25,6% de KV cache frente a atención completa permite servir secuencias de hasta 32K con menos memoria, siempre que la aplicación tolere un modelo base sin instrucciones.
- Análisis de contaminación y evaluación: la model card advierte de solapamiento entre texto de evaluación y de relleno con el flujo de entrenamiento, por lo que el checkpoint es útil para estudiar metodologías de evaluación de copia y medición de contaminación.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| RULER rankeado a 32K | 79,60 | Metrica principal del checkpoint |
| RULER rankeado, control sin posiciones con caché completa | 88,47 | Solo reportado a 1,2B; el modelo queda por detrás en recuperación con claves |
| Perdida en libros held-out | 2,672 | La más baja de las ejecuciones con learning rate 1e-3 |
| Precision agregada en cinco tareas | 47,37 | Metrica agregada del autor |
| Perdida de copia a 30K | 0,493 | Resultado a nivel de diseño con 3 semillas; la atención de caché completa con su mejor escalado posicional obtiene 0,478 |
| Perdida en texto ordinario más allá de 32K | No disponible como valor absoluto | El autor indica que es la más alta de los diseños, entre 0,03 y 0,05 nats por encima |

Nota del autor: "reported only" significa que la comprobación de ruido registrada no permitió un veredicto de aprobado o suspenso. Los benchmarks de contexto largo puntuados por generación quedan por debajo del suelo a este tamaño, por lo que la recuperación se puntúa por ranking.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de orden de magnitud, 1,19B parámetros en float32 ocupan unos 4,7 GB de pesos (coincide con el tamaño del repo), y el KV cache es el 25,6% del de un modelo de atención completa equivalente.
- GPU recomendadas: no disponible. El checkpoint se carga en CPU en modo eval y float32 según el ejemplo de la model card, por lo que no exige GPU para funcionar.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más en float32, y con más margen si se convierte a precisiones menores; no hay datos publicados de latencia ni de memoria medida.
- Opciones de despliegue: no es un modelo de `transformers`, por lo que no funciona directamente con vLLM, TGI ni Ollama. La carga documentada es mediante `torch` y `safetensors` con el `load.py` del repositorio, más `huggingface_hub` para la descarga y `tiktoken` para el tokenizador GPT-2.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de atención | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fulki-1.2B-32K | 1,19B | 32K | Híbrido 3:1, ventana de 256 + 4 sinks con RoPE, capas globales NoPE | Apache 2.0 | Hugging Face, safetensors, carga con PyTorch propio |
| Control sin posiciones con caché completa (mismo autor) | 1,2B | 32K | Atención completa sin codificación posicional | No disponible | Solo resultados reportados en la model card |
| Control de atención completa con caché completa (mismo autor) | 1,2B | 32K | Atención completa con escalado posicional en tiempo de test | No disponible | Solo resultados reportados en la model card |

No se dispone de comparaciones con modelos de terceros de la misma categoría en la información proporcionada. La única referencia cuantitativa del autor es el control sin posiciones con caché completa, que supera a este checkpoint en recuperación con claves (88,47 frente a 79,60 de RULER rankeado) y queda ligeramente mejor en pérdida de copia a 30K (0,478 frente a 0,493).

## Limitaciones y advertencias

- Es un checkpoint de investigación: modelo base, sin ajuste para chat ni instrucciones. No debe usarse como asistente conversacional sin un post-entrenamiento previo.
- Entrenado y probado hasta 32K tokens; más allá de esa longitud su pérdida en texto ordinario es la más alta de los diseños comparados, entre 0,03 y 0,05 nats por encima.
- Solapamiento de datos: parte del texto held-out y de relleno aparece también en el flujo de entrenamiento. El autor indica que repetir las pruebas de copia con relleno limpio no cambió ninguna lectura registrada a 350M, pero el caveat afecta a la interpretación de las métricas de copia.
- La semilla varía solo la inicialización; el orden de los datos es fijo, lo que limita la estimación de varianza entre ejecuciones.
- Los benchmarks de contexto largo puntuados por generación quedan por debajo del suelo a este tamaño; la recuperación se mide por ranking, no por generación exacta.
- Estabilidad de entrenamiento: con learning rate 2e-3 el diseño divergió en 2 de 4 ejecuciones a 1,2B. Este checkpoint se entrenó a 1e-3.
- Idioma: solo inglés declarado. No hay datos de rendimiento en castellano ni en otros idiomas.
- Licencia: Apache 2.0 para pesos y código, pero los datos de entrenamiento conservan sus propios términos (FineWeb-Edu y una mezcla derivada de ProLong con libros, código y libros de texto), lo que debe revisarse antes de un uso comercial.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo base de 1,2B sin alineamiento, cabe esperar una fiabilidad baja en generación factual.
- Integración: al no ser un modelo de `transformers`, no hay soporte directo en servidores de inferencia habituales; requiere el código propio del repositorio.
- Uso de document masking: si no se antepone el token de fin de texto (50256) al inicio de cada documento, la atención cruzará documentos y los resultados se degradarán.

## Enlaces

- Hugging Face: https://huggingface.co/SutanshuRaj/Fulki-1.2B-32K
- Cita del autor (preprint en preparación): "What Fair Baselines Do to Long-Context Claims: Position-Free Global Layers in KV-Cache Hybrids", Sutanshu Saksena Raj, 2026. No se ha proporcionado URL del preprint.
