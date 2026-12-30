# nomikos-project/coptic-htr-calamari

## Resumen

El modelo `coptic-htr-calamari` (identificador de registro `coptic-bibocr-v2`) es un checkpoint de reconocimiento de texto manuscrito (HTR) para imágenes de líneas de manuscritos en copto, desarrollado por el proyecto nomikos-project. Resuelve la transcripción automática de imágenes ya segmentadas de líneas coptas, un paso previo al procesamiento de documentos históricos digitalizados.

Se trata de un modelo de aprendizaje profundo con arquitectura híbrida de red convolucional tipo ResNet seguida de dos capas LSTM bidireccionales, con decodificación CTC, y un total de 2,68 millones de parámetros. Recibe imágenes de líneas con altura normalizada a 48 píxeles y las convierte en texto en alfabeto copto. La versión v2, publicada en 2026, sustituye el checkpoint original y requiere una normalización centrada de la tinta como paso obligatorio de preprocesado; en la partición de test de 238 líneas declara un CER de 0,0661 y un exact match de 0,5084.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo ResNet (encoder) + 2 LSTM bidireccionales (200 unidades, dropout 0,3), con salida CTC |
| Parametros totales | 2,68 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por imagen de línea, dinamica en anchura; altura 48) |
| Tipos de cuantizacion | no disponible (exportacion ONNX en float32) |
| Idiomas soportados | copto (código `cop`), alfabeto copto |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`) y ONNX (`best.onnx`, opset 17) |
| Tarea | image-to-text (transcripción de línea, HTR) |
| Celebracion del registro | coptic-bibocr-v2 |
| Semilla de entrenamiento | 1 |
| Tamaño de lote | 16 |
| Radio de caracteres (charset CTC) | 40 |

## Arquitectura y entrenamiento

La arquitectura, denominada `bibocr` en su variante `slim`, combina un encoder convolucional basado en bloques residuales (convolución inicial 3×3, tres bloques básicos con anchuras 40, 60 y 80 y un adaptador 1×1 que reduce a 60 canales) con dos capas LSTM bidireccionales de 200 unidades y dropout de 0,3. La decodificación se realiza mediante CTC sobre un conjunto de caracteres de tamaño 40. Las entradas se normalizan por centrado de tinta por columna, un requisito imprescindible en inferencia: sin este preprocesado el modelo degrada decenas de puntos de CER. Este diseño reemplaza el del checkpoint v1, que usaba bloques convolucionales sin BatchNorm.

El entrenamiento se realizó en una etapa sobre la partición de finetuning, con aumento de datos de cinco copias por línea (dos fáciles, dos moderadas y una difícil), EMA de 0,99 y parada temprana según CER de validación. Se usaron las particiones de datos reconstruidas en noviembre de 2026. El autor no detalla el número de tokens ni las fuentes originales de los manuscritos en la información disponible.

## Capacidades

- Transcripción de imágenes de líneas de manuscritos coptos previamente segmentadas.
- Reconocimiento de escritura manuscrita sobre un alfabeto copto de 40 símbolos CTC.
- Evaluación asistida por expertos (HTR con revisión humana en bucle).
- Exportación a ONNX con anchura dinámica, lo que permite integración en pipelines de inferencia en producción.
- No cubre segmentación de página, maquetación ni otros alfabetos o escrituras.

## Casos de uso

- Digitalización de colecciones de manuscritos coptos: transcribe líneas ya recortadas de papiros o pergaminos digitalizados, pasando de imágenes a texto en alfabeto copto para su posterior edición crítica.
- Edición colaborativa con revisión humana: se integra en herramientas de transcripción asistida donde un investigador corrige las salidas del modelo, aprovechando el exact match de aproximadamente 0,51 sobre el conjunto de test.
- Plataformas de corpus lingüísticos: alimenta corpus históricos con reconocimiento de texto histórico copto, procesos recurrentes de revisión y normalización.
- Integración en sistemas OCR/documentales genéricos: el export en ONNX con anchura dinámica permite insertar el modelo en servicios de procesamiento por lotes.
- Investigación en HTR: sirve como línea base para medir mejoras de arquitectura o de aumento de datos en escritura copta.
- Digitalización de archivos institucionales: procesos de recuperación de fondos manuscritos no digitalizados totalmente, siempre que exista una etapa previa de segmentación de líneas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre la partición de test retenida (238 líneas):

| Metrica | Valor |
|---|---|
| CER (tasa de error de caracteres) | 0,0661 |
| WER (tasa de error de palabras) | 0,4916 |
| Exact match | 0,5084 |

Los datos no están verificados (`verified: false`) por terceros.

## Requisitos de hardware

- El modelo tiene 2,68 millones de parámetros; su peso en float32 ronda los 11 MB, lo que se alinea con el tamaño del repositorio (~0,1 GB).
- Infiere en CPU sin problema y cabe en cualquier GPU consumer, incluida una gráfica integrada.
- Para producción puede servirse con ONNX Runtime o con el pipeline de inferencia del repositorio de entrenamiento (Python), usando lotes por línea.
- Latencia y throughput en imágenes no están publicados; el cálculo es trivial frente a modelos de lenguaje, pero depende del número de líneas y del tamaño de lote.
- No se reportan requisitos específicos de VRAM; la huella de memoria (VRAM) es muy reducida y compatible con despliegues en servidor o en portátiles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La comparativa con otros modelos HTR coptos (por ejemplo, otros motores de reconocimiento de escritura histórica) no se puede elaborar con datos fiables porque no hay valores de parámetros, contexto ni benchmarks públicos en el material consultado.

## Limitaciones y advertencias

- Requiere obligatoriamente el preprocesado con normalización centrada de tinta; sin él, el rendimiento cae considerablemente.
- Solo procesa líneas ya segmentadas; no realiza detección de líneas ni análisis de maquetación.
- Entrenado exclusivamente en copto; no se espera capacidad de generalización a otras escrituras.
- Licencia no disponible: conviene verificar las condiciones de uso comercial antes de redistribuir o integrar en productos.
- Riesgo de alucinación inherente a los sistemas CTC/HTR: el modelo puede insertar o omitir caracteres en pasajes de baja calidad; se recomienda flujo con revisión humana.
- Los resultados de benchmark son declarados por el autor (`verified: false`) y no han sido validados por terceros.
- El repositorio mide ~0,1 GB y la documentación disponible es escueta; el modelo tiene 114 descargas y 0 likes, lo que indica un ecosistema de uso todavía muy pequeño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nomikos-project/coptic-htr-calamari
- Tag v1 archivado: https://huggingface.co/nomikos-project/coptic-htr-calamari/tree/v1-archived
- Repositorio de entrenamiento (rama `training-pipeline`): https://github.com/kkkamur07/nomikos (rama `training-pipeline` según la model card)
- Ejecución de W&B: https://forge.coreweave.com/personal-space-astha/krrishu-mari/runs/69gjdliy
