# strangelab/table-transformer-structure-recognition-v1.1-all-fp16-onnx

## Resumen

Table Transformer v1.1 All en formato ONNX FP16 es una exportación optimizada del modelo de reconocimiento de estructura de tablas de Microsoft, publicada por el usuario strangelab. El modelo original resuelve la tarea de detectar filas, columnas y cabeceras dentro de una imagen de tabla ya recortada, devolviendo cajas delimitadoras normalizadas que después se combinan con el texto extraído del PDF o mediante OCR para reconstruir la estructura tabular completa.

La aportación de esta ficha concreta no es arquitectónica sino de empaquetado: reduce el grafo ONNX de 115,9 MB a 58,3 MB almacenando los tensores de pesos grandes en FP16 y casteándolos a FP32 durante la inferencia, manteniendo según el autor resultados idénticos al checkpoint PyTorch de Microsoft en las 37 tablas digitales del conjunto ICDAR-2013.c. Es relevante para despliegues en CPU y entornos con poca memoria, ya que elimina la dependencia de PyTorch y permite ejecutar con onnxruntime en un único fichero.

El modelo se distribuye con licencia MIT, ocupa 0,1 GB en el repositorio y está pensado para pipelines de extracción documental donde el coste de inferencia y el tamaño del artefacto importan. No es un modelo generativo ni conversacional: es un detector de objetos especializado en estructura de tablas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo DETR (Table Transformer), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen; lado largo redimensionado a 1.000 px en la evaluación) |
| Tipos de cuantizacion | Pesos grandes en FP16 con cast a FP32 en inferencia; el modelo base permite exportaciones FP32 |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma del texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (model.onnx de 58,3 MB) más config.json |

## Arquitectura y entrenamiento

El modelo subyacente es Table Transformer v1.1 All de Microsoft, una adaptación de la arquitectura DETR (transformer encoder-decoder con predicción de conjuntos y matching bipartito) especializada en detección de objetos sobre imágenes de tablas. Detecta las clases estructurales de fila, columna y cabecera, y devuelve logits por clase y cajas normalizadas en coordenadas de centro y tamaño dentro del recorte. La variante "All" se entrenó sobre el conjunto agregado de tablas de Microsoft, que combina datos de PubTables-1M y otros corpus anotados.

Esta exportación concreta no aporta entrenamiento nuevo: reproduce el checkpoint original y aplica una transformación de pesos a FP16 para reducir el tamaño del grafo. El autor indica que los tensores grandes se almacenan en FP16 y se castean a FP32 en tiempo de inferencia, de modo que el resultado numérico se mantiene alineado con el modelo FP32. No se documentan en la información disponible detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF, ya que no es un modelo de lenguaje.

## Capacidades

- Detección de estructura de tablas: identifica filas, columnas y cabeceras en una imagen de tabla recortada.
- Salida de cajas delimitadoras normalizadas (centro y tamaño) con etiquetas de clase y probabilidades.
- Umbral de confianza configurable (0,5 en el ejemplo de la model card) y clase "no objeto" para descartar detecciones.
- Ejecución en CPU mediante onnxruntime, sin necesidad de GPU ni de PyTorch.
- Integración con postprocesado de Microsoft para reconstruir celdas combinando las cajas con el texto del PDF o de un motor OCR.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- Capacidades multilingües no aplicables: el modelo opera sobre píxeles y no procesa lenguaje.

## Casos de uso

- Extracción de tablas en pipelines documentales: se recorta cada tabla de un PDF, se ejecuta el modelo ONNX para obtener filas y columnas y se cruza con la capa de texto del PDF para reconstruir celdas, tal como valida el autor en ICDAR-2013.c.
- Digitalización de facturas y albaranes: el detector localiza la rejilla de la tabla y el postprocesador asigna cada importe a su fila y columna, permitiendo alimentar sistemas contables.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse con onnxruntime en CPU con una mediana de 144 ms por recorte en la extensión de 24 documentos, encaja en colas de trabajo de alto volumen donde no hay aceleradores disponibles.
- Contenedores ligeros y edge computing: el grafo de 58,3 MB y la ausencia de dependencia de PyTorch facilitan su inclusión en imágenes Docker pequeñas o en dispositivos con memoria limitada.
- Enriquecimiento de bases de conocimiento: extracción de tablas de informes financieros o científicos para convertirlas en CSV o JSON estructurado antes de indexarlas.
- Preprocesado para OCR: usar las cajas de filas y columnas para segmentar la imagen antes de pasar cada celda a un motor OCR, mejorando la precisión en tablas densas.
- Auditoría y control de calidad documental: verificación automática de que un PDF mantiene su estructura tabular tras una conversión o reimpresión.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan esta exportación compacta con la exportación ONNX FP32 pública, usando el mismo texto de PDF y el mismo postprocesador:

| Metrica | ONNX FP32 publico | ONNX compacto (esta ficha) |
|---|---:|---:|
| Tamano del grafo | 115,9 MB | 58,3 MB |
| Celdas numericas anotadas en coordenadas correctas | 1.827 / 2.020 | 1.827 / 2.020 |
| Mediana de inferencia en CPU (extension de 24 documentos) | 142 ms | 144 ms |

El autor señala que los tres modelos comparados (compacto, FP32 ONNX y checkpoint PyTorch de Microsoft) produjeron celdas reconstruidas idénticas en las 37 tablas digitales de ICDAR-2013.c. No se han publicado en la información disponible resultados de benchmarks estándar como mAP o F1 sobre PubTables-1M para esta exportación concreta.

## Requisitos de hardware

- VRAM: no aplica en el modo documentado; la inferencia se ejecuta en CPU con onnxruntime. En GPU el consumo sería bajo por el tamaño del grafo (58,3 MB), aunque no se documentan cifras.
- GPU recomendadas: no disponibles; el autor solo valida CPUExecutionProvider.
- Cabe en cualquier GPU consumer e incluso en CPU sin aceleración, dado el tamaño reducido del modelo.
- Opciones de despliegue: onnxruntime (CPU o GPU), con posibilidad de servir el grafo desde cualquier runtime compatible con ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: mediana de 144 ms por recorte de tabla en CPU sobre la extensión de 24 documentos, con lado largo de 1.000 px.
- Almacenamiento: 0,1 GB de repositorio; el fichero model.onnx pesa 58,3 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/table-transformer-structure-recognition-v1.1-all-fp16-onnx | no disponible | imagen, lado largo 1.000 px | 1.827/2.020 celdas correctas; 144 ms mediana CPU | MIT | Hugging Face, ONNX |
| kavayam/table-transformer-structure-recognition-v1.1-all-onnx | no disponible | imagen, lado largo 1.000 px | 1.827/2.020 celdas correctas; 142 ms mediana CPU | no disponible en la información | Hugging Face, ONNX FP32 (115,9 MB) |
| microsoft/table-transformer-structure-recognition-v1.1-all | no disponible | imagen | referencia de los dos anteriores; celdas idénticas en ICDAR-2013.c | MIT | Hugging Face, PyTorch |

## Limitaciones y advertencias

- Solo procesa tablas ya recortadas: para un PDF completo hay que detectar o recortar cada tabla antes de invocar el modelo.
- Requiere combinar la salida con texto del PDF o de un OCR para reconstruir el contenido de las celdas; por sí solo no extrae texto.
- Los resultados de evaluación se limitan a 37 tablas digitales de ICDAR-2013.c y a una extensión de 24 documentos; no hay validación publicada en esta ficha sobre tablas escaneadas, manuscritas o con estructuras irregulares.
- La conversión a FP16 con cast a FP32 puede introducir diferencias numéricas mínimas frente al modelo original, aunque el autor reporta resultados idénticos en su conjunto de prueba.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos o negativos en la detección de filas y columnas cuando la tabla está deformada, rotada o tiene baja resolución.
- Sesgos: no documentados en la información disponible; al ser un detector visual, puede heredar los sesgos de composición del dataset de entrenamiento de Microsoft.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y verificar las condiciones del modelo base de Microsoft.
- No dispone de soporte multilingüe ni de procesamiento de lenguaje natural; cualquier tarea textual debe delegarse en otro componente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/table-transformer-structure-recognition-v1.1-all-fp16-onnx
- Modelo base: https://huggingface.co/microsoft/table-transformer-structure-recognition-v1.1-all
- Exportación ONNX FP32 de referencia: https://huggingface.co/kavayam/table-transformer-structure-recognition-v1.1-all-onnx
- Repositorio de Microsoft Table Transformer (código de postprocesado): https://github.com/microsoft/table-transformer
- Dataset ICDAR-2013.c: https://huggingface.co/datasets/bsmock/ICDAR-2013.c
