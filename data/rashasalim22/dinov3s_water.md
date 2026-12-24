# rashasalim22/dinov3s_water

## Resumen

`rashasalim22/dinov3s_water` es un modelo de segmentación de imágenes orientado a la detección de agua en fotografías satelitales y aéreas. Lo publica el usuario rashasalim22 en Hugging Face y se distribuye como artefacto temporal de pruebas ("test placeholder") dentro de la iniciativa fAIr, orientada a etiquetado asistido por IA para OpenStreetMap en contextos humanitarios.

Técnicamente es un segmentador binario que combina un codificador DINOv3 ViT-S/16 congelado en su mayor parte con un decodificador estilo UperNet. La entrada es una imagen RGB de 256×256 píxeles normalizada con estadísticas de ImageNet y la salida son logits de dos canales (fondo y agua). El modelo exportado en ONNX tiene 26.028.846 parámetros y el repositorio ocupa 0,2 GB.

Su relevancia radica en que demuestra un flujo completo y reproducible de ajuste fino parcial sobre un backbone de propósito general (DINOv3) para una tarea geoespacial concreta, con métricas de validación publicadas (IoU micro de 0,8359) y un contrato de entrada/salida bien definido para despliegue en producción. No obstante, el propio autor advierte de que se trata de un artefacto provisional y no de la versión final.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador DINOv3 ViT-S/16 congelado (últimos 4 bloques descongelados) + decodificador UperNet |
| Parametros totales | 26.028.846 en el ONNX exportado (batch-norm fusionada); 12,2 M entrenables durante el ajuste |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión); entrada fija de 256×256 píxeles, lote dinámico en ONNX |
| Tipos de cuantizacion | No disponible (solo se publican pesos ONNX opset 18 y checkpoint PyTorch) |
| Idiomas soportados | No aplica (modelo de imagen); no se declaran idiomas en la model card |
| Licencia | other (el autor indica: código del pipeline y pesos del decodificador Apache-2.0; codificador DINOv3 bajo DINOv3 License; etiquetas © OpenStreetMap contributors, ODbL; imágenes CC-BY-4.0 vía OpenAerialMap) |
| Formato de pesos | ONNX (opset 18, lote dinámico) y checkpoint PyTorch (`dinov3s_water.pt`, contrato de 2 canales, carga con `strict=True`) |

## Arquitectura y entrenamiento

El modelo emplea un codificador DINOv3 ViT-S/16 preentrenado sobre LVD-1689M del que se extraen características de los bloques 2, 5, 8 y 11. Durante el ajuste se descongelaron únicamente los últimos cuatro bloques del codificador, que se mantuvo en modo evaluación; el resto permaneció congelado. El decodificador es de tipo UperNet, con pirámide de pooling de bins 1/2/4/8, bloques laterales, de suavizado y de sobremuestreo, y 128 canales intermedios. La cabeza de entrenamiento tenía tres canales (máscara de agua, banda de frontera de 2 píxeles y distancia con signo recortada a ±15 píxeles) más una cabeza auxiliar sobre la tercera extracción de características; ambas se eliminan en el artefacto final de 2 canales.

Los datos consisten en 1.467 recortes RGB de 256×256 píxeles con máscaras binarias estrictas de agua (`dataset_clean_v4_strict_water.zip`), divididos mediante `StratifiedGroupKFold` con agrupación espacial por coordenadas de tesela (radio 2) en 1.043 recortes de entrenamiento y 424 de validación (semilla 42). Los píxeles sin datos en negro exacto (suma RGB ≤ 3) se excluyen de la pérdida y de las métricas. La función de pérdida combina BCE con suavizado de etiquetas 0,05 y Dice suave para la máscara, BCE para la banda de frontera, Huber (delta 1) sobre la tangente hiperbólica de la distancia y una pérdida multitarea auxiliar, con pesos 1, 0,268, 0,472 y 0,218 respectivamente. Se optimizó con AdamW (`weight_decay=0,01`), tasa de aprendizaje de 1e-3 para el decodificador y 1e-4 para los bloques descongelados, programación OneCycleLR, tamaño de lote 8, hasta 30 épocas con parada temprana de paciencia 8, recorte de gradiente 1,0 y EMA con decaimiento 0,995. El aumento de datos incluyó volteos horizontal y vertical, rotaciones de 90°, ColorJitter(0,2), GaussianBlur(3), autocontraste aleatorio y ajuste de nitidez aleatorio.

## Capacidades

- Segmentación binaria de agua (clase 0 = fondo, clase 1 = agua) sobre recortes RGB de 256×256 píxeles.
- Inferencia con lote dinámico mediante ONNX Runtime (opset 18).
- Probabilidad de agua calculada como `sigmoid(logits[:,1] - logits[:,0])`, con umbral recomendado de 0,5.
- Salida de logits por píxel, apta para posprocesado personalizado y umbralización ajustable.
- Exclusión explícita de píxeles sin datos (negro exacto, suma RGB ≤ 3) en máscaras y métricas.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión.
- No incorpora modo de razonamiento ni capacidades de audio o vídeo.

## Casos de uso

- Etiquetado asistido para OpenStreetMap: el modelo genera máscaras preliminares de agua que los colaboradores revisan y validan antes de subirlas a la base de datos, reduciendo el tiempo de digitalización manual de ríos y lagos.
- Cartografía humanitaria de inundaciones: ante una crecida, se procesan recortes aéreos o satelitales con ONNX Runtime para obtener máscaras binarias rápidas que orientan la priorización de recursos en campo.
- Monitorización de masas de agua en series temporales: al aceptar lote dinámico, se pueden inferir lotes de recortes de la misma zona en distintas fechas y comparar áreas de agua para detectar descensos de nivel o expansión de embalses.
- Integración en pipelines de teledetección: el contrato ONNX fijo (entrada `image` de forma B×3×256×256, salida `logits` de forma B×2×256×256) permite insertarlo como nodo de segmentación en flujos existentes de procesamiento de teselas, con normalización ImageNet ya documentada.
- Filtrado previo de teselas: descartar automáticamente recortes sin agua antes de enviarlos a etapas más costosas de anotación o superresolución, ahorrando cómputo y revisión humana.
- Extracción de fronteras costeras y de ribera: las probabilidades por píxel permiten trazar contornos de agua con umbral ajustable (por ejemplo, 0,3 frente a 0,5 según el coste de falsos positivos) para estudios de erosión o de ocupación de ribera.
- Aplicaciones de análisis geoespacial interno: análisis de ocupación de suelo en proyectos de investigación donde la clase "agua" es la variable de interés principal y el volumen de imágenes es moderado.

## Benchmarks y rendimiento

Métricas publicadas por el autor sobre el conjunto de validación (424 recortes retenidos con agrupación espacial, umbral 0,5, sin píxeles sin datos):

| Metrica | Valor |
|---|---|
| IoU micro | 0,8359 (0,837) |
| Precision | 0,9536 |
| Recall | 0,8713 |
| F1 | 0,9106 |
| Mejor época | 14 (de 30 máximas) |
| Pérdida de validación en la mejor época | 0,3938 |
| Pérdida final de entrenamiento | 0,3515 |
| Tiempo de entrenamiento | 23,2 minutos |
| Memoria GPU máxima | 2,93 GB |

El autor indica que en una evaluación fuera de dominio con 660 recortes repartidos en 7 áreas de interés de vehículos aéreos no tripulados geográficamente disjuntas las predicciones se revisaron manualmente en lugar de puntuarse contra las etiquetas dispersas de OpenStreetMap, por lo que no se publica un IoU fuera de dominio único. No se han publicado resultados de benchmarks en la información disponible para comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento alcanzó un pico de 2,93 GB, por lo que la inferencia con el ONNX y lote pequeño debería caber holgadamente por debajo de 2 GB; no se publica una cifra medida de inferencia.
- GPU recomendadas: no se indican modelos concretos; dada la magnitud del modelo (26,0 M de parámetros en ONNX) cualquier GPU con soporte de ONNX Runtime, incluidas tarjetas de consumo, es suficiente.
- Cabe en GPU de consumo: sí, por el tamaño de parámetros y el pico de memoria publicado para entrenamiento (2,93 GB); no se detallan modelos concretos verificados.
- Opciones de despliegue: ONNX Runtime (formato publicado, opset 18, lote dinámico); para el checkpoint PyTorch, el autor menciona integración en el andamiaje `models/dinov3s_water` de fAIr. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un segmentador de imágenes.
- Latencia y rendimiento estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible (ni parámetros, ni contexto, ni rendimiento, ni licencia de alternativas de segmentación de agua).

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rashasalim22/dinov3s_water | 26,0 M (ONNX); 12,2 M entrenables | 256×256 px | IoU micro 0,8359 en validación | other (Apache-2.0 + DINOv3 License + ODbL + CC-BY-4.0) | Hugging Face, ONNX y PyTorch |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Artefacto temporal de pruebas: el propio autor indica que se reemplazará por la versión final y que la model card y los detalles de licencia no están completos.
- Caída de recall conocida en agua turbia o fangosa (cita como ejemplos Shatt al-Arab y Kroo Bay), atribuida a una cobertura insuficiente del conjunto de entrenamiento.
- Conjunto de entrenamiento pequeño (1.467 recortes de 256×256) y sin datos de evaluación fuera de dominio cuantitativos; el rendimiento en regiones o sensores distintos al de entrenamiento no está medido de forma numérica.
- Entrada fija a 256×256 píxeles: las imágenes de mayor resolución deben recortarse o reescalarse, lo que puede degradar la detección de cuerpos de agua estrechos.
- Resolución espacial limitada por el parche de 16 píxeles del ViT; detalles finos como acequias o riberas estrechas pueden perderse.
- Licencia sujeta a múltiples términos: aunque el decodificador y el código se declaran Apache-2.0, el codificador DINOv3 se rige por la DINOv3 License, y los datos de entrenamiento incorporan ODbL (OpenStreetMap) y CC-BY-4.0 (OpenAerialMap), lo que puede condicionar el uso comercial y exige atribución.
- Riesgo de sesgo por la distribución geográfica de las imágenes y etiquetas de entrenamiento; las etiquetas de OSM no son exhaustivas, lo que puede producir falsos positivos en zonas sin anotación completa.
- No se declara cuantización ni soporte de aceleradores distintos de ONNX Runtime; el despliegue en hardware no x86/GPU requerirá conversión adicional no documentada.
- Los píxeles sin datos (negro exacto, suma RGB ≤ 3) deben excluirse explícitamente; no hacerlo contaminará las métricas y puede introducir falsos negativos.
- Riesgo de alucinación: al ser un modelo de segmentación por píxel, puede clasificar como agua superficies con firma espectral similar (sombras, superficies oscuras o techos reflectantes) sin que el autor haya documentado este tipo de errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rashasalim22/dinov3s_water
- OpenStreetMap (origen de las etiquetas, ODbL): https://www.openstreetmap.org/
- OpenAerialMap (origen de las imágenes, CC-BY-4.0): https://openaerialmap.org/
- iniciativa fAIr (andamiaje `models/dinov3s_water` citado en la model card): no se proporciona URL en la información disponible
- DINOv3 License: rige el codificador congelado; no se proporciona URL en la información disponible
- Resultado de búsqueda web recibido sobre el clima en Sevilla: https://www.espagne-visite.com/en/climate-spain/climate-sevilla.html (no guarda relación con el modelo; se incluye por procedencia de la búsqueda)
