# subdiox/genmai-ios-palette4

## Resumen

Genmai for iOS es un paquete de modelos Core ML para conversión kana-kanji (かな漢字変換) destinado a extensiones de teclado en iOS 18 y posteriores. Lo publica el usuario subdiox en Hugging Face como cuantización del modelo base subdiox/genmai-90M, un transformer de aproximadamente 90 millones de parámetros entrenado para japonés. El objetivo es resolver la conversión de lecturas en hiragana a texto kanji dentro de las restricciones de memoria y latencia de un teclado de sistema móvil.

El repositorio incluye cuatro variantes: Cascade (90,17 MB), Cascade dividida en 16 modelos (99,66 MB), Dove (49,88 MB) y Uni (51,95 MB), sin contar el glosario entrenado de 12,92 MB ni el diccionario estático, que debe aportar la aplicación anfitriona. Está pensado para integrarse en Xcode junto con código Swift, y no se distribuye como actualización del IME convencional de Genmai para macOS.

Su relevancia actual reside en mostrar un enfoque de compresión orientado a despliegue: paletización de matrices a 4 y 6 bits, poda estructurada de capas de ranking, compartición de pesos entre generación y ranking y ejecución por etapas con liberación progresiva. Todas las cifras de precisión publicadas proceden de una evaluación aproximada en CUDA FP16 en Windows, no en dispositivo iOS real.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 12 capas, anchura oculta 768, dos recorridos (generación y ranking); paquete Core ML multi-función |
| Parametros totales | Modelo base genmai-90M (en torno a 90 M); principales matrices y embeddings paletizados: 163.997.184 elementos (antes 166.405.632) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Paletización tipo codebook: 4 bits en proyecciones y embeddings de ranking; 6 bits en embeddings de token y posición; media total 4,32 bits/elemento |
| Idiomas soportados | Japonés (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Core ML (.mlpackage, compilado a .mlmodelc); Swift, ficheros binarios Tokens.bin y Rank.bin |
| Tamaño del repositorio | 0,9 GB |
| Tamaño por variante | Cascade 90,17 MB; Cascade dividida 99,66 MB; Dove 49,88 MB; Uni 51,95 MB (sin glosario ni diccionario estático) |
| Descargas / likes | 246 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de 12 capas con anchura oculta 768, derivada de genmai-90M. En la variante Slim se recortan los FFN intermedios de las capas 9 a 12 de ranking de [2304, 2304, 2304, 2288] a [2160, 2016, 1728, 1728], eliminando filas de entrada y columnas de salida correspondientes y convirtiendo las matrices en convoluciones más pequeñas. La calibración se hizo con 6.144 ejemplos de generación y 12.288 de ranking, obteniendo estadísticas de activaciones y gradientes; se ajustaron 35.280 valores de sesgo y coeficientes de normalización con 24.576 ejemplos de 3.460 lecturas distintas, seleccionando el punto de menor error cuadrático medio sobre 3.072 ejemplos de 420 lecturas: de 0,003675 a 0,001823.

En generación, la última capa extrae tras la atención solo las posiciones necesarias antes de aplicar el residual, la proyección de salida, el FFN y la proyección de vocabulario. El número de posiciones procesadas en la segunda mitad baja de 167.495 a 17.578 en HardBench y de 369.913 a 121.734 en AJIMEE, lo que no equivale a una ganancia de velocidad global. Cascade filtra en la cuarta capa de 32 candidatos máximos a 12. Dove comparte pesos entre generación y ranking y puntúa por la diferencia de probabilidad de generación según haya contexto o no. Uni comparte las 12 capas para ambas tareas y reduce el tamaño Core ML un 41,4 % respecto a Slim, pero no alcanza el objetivo de 82 % en HardBench.

El autor indica que las lecturas normalizadas solapadas con HardBench, AJIMEE e ime_v1 fueron excluidas de la calibración y del entrenamiento adicional, y que no se usaron soluciones ni predicciones de los benchmarks. No se describe uso de RLHF o DPO en la información disponible; el entrenamiento del modelo base se documenta en su auditoría externa.

## Capacidades

- Conversión kana-kanji: genera y ordena candidatos kanji a partir de lecturas en hiragana con contexto de conversación.
- Ranking de candidatos con puntuación dependiente de contexto (modo Dove y SlimRank).
- Generación token a token con decodificación restringida, delegada al anfitrión IME.
- Procesamiento por etapas con liberación de memoria entre segmentos, diseñado para extensiones de teclado con límite estricto de memoria.
- Ejecución en Core ML con CPU y Neural Engine como unidades objetivo, aunque la asignación real en Neural Engine no está confirmada.
- Interfaz Swift lista para integrar en Xcode (GenmaiSlim.swift, KeyboardInput.swift, KeyboardBench.swift, GenmaiPalette.swift en versiones anteriores).
- No dispone de soporte de tool calling, agentes, visión, audio ni razonamiento multi-paso general: es un modelo específico de conversión IME.

## Casos de uso

- Teclado japonés para iOS: integración como extensión de teclado en iOS 18 o superior donde se necesita conversión kana-kanji con presupuesto de memoria bajo; el modo `.small` de Slim etapa la inferencia en 6 pasos de 2 capas para liberar peso sobre la marcha.
- Conversión con contexto de frase: el modo ranking acepta lectura, contexto y lista de candidatos, lo que permite desambiguar homófonos japoneses habituales (por ejemplo 見える/Miieru/Mieru) en función del texto previo.
- Aplicaciones de escritura para estudiantes de japonés: uso de los cuatro niveles de precisión (Uni 78,50 %, Dove 80,75 %, Cascade 83,25 % en HardBench) según la tolerancia de tamaño y calidad en una app con límites de descarga.
- Prototipado en macOS con Core ML: compilación de `.mlpackage` a `.mlmodelc` y ejecución con el stub de Core ML y Swift para validación funcional antes de llevar el modelo a hardware móvil.
- Investigación en cuantización con paletas: compara cuatro esquemas de compresión con métricas publicadas (HardBench, AJIMEE, ime_v1/test) y código de auditoría, útil para experimentos reproducibles de compresión de transformers pequeños.
- Evaluación comparativa de diseños de ranking: Dove y Uni permiten comparar arquitecturas con pesos compartidos frente a Cascade, que entrena un generador y un ranking con caminos más largos; útil en estudios de coste-calidad en modelos de 90 M.
- Aplicaciones de accesibilidad y entrada predictiva: el ranking devuelve puntuaciones por candidato, lo que permite al teclado presentar varias hipótesis ordenadas cuando la primera no es correcta.

## Benchmarks y rendimiento

| Variante | HardBench (fair_exact) | AJIMEE | ime_v1/test | Tamaño Core ML |
|---|---|---|---|---|
| Cascade y Cascade dividida | 83,25 % (333/400) | 94,50 % (189/200) | No disponible | 90,17 / 99,66 MB |
| Dove | 80,75 % (323/400) | 94,50 % (189/200) | No disponible | 49,88 MB |
| Uni | 78,50 % | 94,50 % | No disponible | 51,95 MB |
| Slim (2ª generación) | 83,25 % (333/400) | 94,50 % (189/200) | 90,63 % (464/512) | 88,58 MB (2 paquetes) |

Nota sobre el último valor: las cifras de Slim aparecen en la card como resultado de la versión revisada y coinciden en HardBench y AJIMEE con Cascade, y comparten pesos en su variante recompartida. Todos los resultados son de CUDA FP16 en Windows con el host v2.1.2, no de iOS. En ime_v1/test, para lecturas de 20 caracteres o más el resultado es 87,45 % (209/239). No hay datos de rendimiento en dispositivo real.

## Requisitos de hardware

- Inferencia objetivo: Core ML en CPU y Neural Engine sobre iOS 18 o superior; la asignación efectiva a Neural Engine está marcada como no confirmada.
- Memoria: el objetivo declarado es 50 MB de memoria en dispositivo, aunque no está verificado. Con la combinación Slim `.small` se reportan 88,58 MB de paquetes, 101,50 MB sumando el glosario; en `.balanced` la mayor etapa puede cargar hasta 147,36 MB en FP16.
- Latencia: el objetivo es 30 ms por conversión, no verificado. El autor estima que habría que conseguir menos de 0,38 ms por etapa, con 13,38 ejecuciones del generador por caso en AJIMEE.
- GPU recomendadas: no aplica; el despliegue es en iOS. Para reproducir los benchmarks se ha usado CUDA FP16 en Windows.
- Opciones de despliegue: Core ML (.mlpackage compilado a .mlmodelc) y el código Swift suministrado; no hay variantes GGUF, vLLM, TGI ni compatibilidad directa con Ollama o llama.cpp en la información disponible.
- Consumo de disco: Cascade 90,17 MB, Cascade dividida 99,66 MB, Dove 49,88 MB, Uni 51,95 MB, más glosario de 12,92 MB y diccionario estático propio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (HardBench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Genmai Slim 2ª generación | Base genmai-90M | No disponible | 83,25 % | CC BY-SA 4.0 | Código y paquetes Core ML en este repo |
| Genmai Cascade | Base genmai-90M | No disponible | 83,25 % | CC BY-SA 4.0 | Este repo (90,17 MB) |
| Genmai Dove | Base genmai-90M | No disponible | 80,75 % | CC BY-SA 4.0 | Este repo (49,88 MB) |
| Genmai Uni | Base genmai-90M | No disponible | 78,50 % | CC BY-SA 4.0 | Repo para comparación experimental |

No se dispone de modelos comparables de terceros ni de cifras para ellos en la información proporcionada; cualquier comparación de un 90 M específico de kana-kanji con otros modelos queda fuera de los datos disponibles.

## Limitaciones y advertencias

- Las métricas de precisión son una aproximación en CUDA FP16; el orden de redondeo real de Core ML y la búsqueda del host pueden cambiar los resultados.
- **La precisión, la memoria por debajo de 50 MB, el tiempo medio inferior a 30 ms y la colocación de operaciones en Neural Engine no se han verificado en dispositivo real.** El despliegue en iOS debe medirse antes de asumir esas cotas.
- La licencia CC BY-SA 4.0 exige atribución y compartir igual; es importante revisar cómo afecta a la distribución de una aplicación propietaria que incorpore el modelo.
- Es un modelo específico de japonés: no gestiona otros idiomas ni tareas generales, y no dispone de contexto largo declarado.
- No se evaluó en modo ciego: el autor consultó el agregado de benchmarks públicos durante el desarrollo y rechazó una variante (82,50 % / 92,00 %) que no superaba los umbrales.
- Necesita un diccionario estático, una búsqueda restringida y un host IME que elija el candidato final; no funciona como biblioteca autocontenida.
- La variante Uni no alcanza el objetivo de calidad de 82 % en HardBench y se ofrece solo para comparación.
- Riesgo de predicciones incorrectas en lecturas largas: 87,45 % de acierto en lecturas de 20 caracteres o más, frente a 90,63 % global en ime_v1/test.
- No es una actualización del IME Genmai para macOS y no se actualiza automáticamente en esa aplicación.

## Enlaces

- Hugging Face: https://huggingface.co/subdiox/genmai-ios-palette4
- Modelo base: https://huggingface.co/subdiox/genmai-90M
- Auditoría del modelo base: https://huggingface.co/subdiox/genmai-90M/blob/v2.1.2/audit.json
- Resultados de Dove: https://huggingface.co/subdiox/genmai-ios-palette4/blob/main/GenmaiDove/RESULTS.md
- Lista de SHA-256 de los ZIP: https://huggingface.co/subdiox/genmai-ios-palette4/blob/main/downloads/sha256.json
- Informe de auditoría de Core ML: https://huggingface.co/subdiox/genmai-ios-palette4/blob/main/CoreML/audit.json
- Estructura de etapas: https://huggingface.co/subdiox/genmai-ios-palette4/blob/main/CoreML/structure.json
- Aciertos y hashes de predicción: https://huggingface.co/subdiox/genmai-ios-palette4/blob/main/accuracy.json
- Smoke test PyTorch: https://huggingface.co/subdiox/genmai-ios-palette4/blob/main/smoke.json
- Versión anterior (Palette 4): https://huggingface.co/subdiox/genmai-ios-palette4/tree/c46e72c9e40e77b8699917ffae3a510f45a425be
- Modelos Slim Core ML: https://huggingface.co/subdiox/genmai-ios-palette4/tree/main/CoreML
- ZIP de Cascade: https://huggingface.co/subdiox/genmai-ios-palette4/resolve/main/downloads/GenmaiCascade.zip?download=true
- ZIP de Cascade dividida: https://huggingface.co/subdiox/genmai-ios-palette4/resolve/main/downloads/GenmaiCascade-Split.zip?download=true
- ZIP de Dove: https://huggingface.co/subdiox/genmai-ios-palette4/resolve/main/downloads/GenmaiDove.zip?download=true
- ZIP de Uni: https://huggingface.co/subdiox/genmai-ios-palette4/resolve/main/downloads/GenmaiUni.zip?download=true
