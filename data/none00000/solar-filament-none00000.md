# None00000/Solar-Filament-None00000

## Resumen

Solar-Filament-None00000 es un paquete de inferencia y pesos entrenados para la segmentación de instancias de filamentos solares en imágenes de disco completo en H-alpha. Lo desarrollan Phạm Đức Công y Lê Anh Đức (FPT University, Hanói, Vietnam) como solución al Solar Filament Segmentation Challenge 2026 (IEEE BigData Cup 2026), organizado sobre anotaciones MAGFiLO en imágenes GONG H-alpha. El problema que resuelve es la detección y delineado preciso de cada filamento solar como una máscara binaria independiente, una tarea de segmentación de instancias con una sola clase y objetos alargados y poco contrastados.

La arquitectura combina un backbone DINOv3 ConvNeXt-B congelado con una cabeza de segmentación semántica y un pipeline de refinamiento recurrente con prompts (propuesta, filtrado y refinador). El paquete incluye los pesos entrenados, el código de entrenamiento de cada etapa aprendida, un cuaderno de extremo a extremo y el informe técnico. El repositorio ocupa 1,8 GB y se distribuye en formato safetensors y joblib junto con código PyTorch.

La relevancia actual es doble: por un lado, establece un resultado de referencia en un reto científico abierto (PQ 0,4405 fuera de fold, frente a 0,34 de un anotador experto contra otro); por otro, demuestra que un backbone auto-supervisado congelado más un refinamiento iterativo ligero puede superar a una cabeza semántica estándar entrenada de forma densa en un dominio científico especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOv3 ConvNeXt-B congelado con piramide de caracteristicas de 4 niveles (strides 4-32) y pipeline de propuesta, filtrado y refinador recurrente con prompts |
| Parametros totales | no disponible (la cabeza FPN tiene 1,58 M parametros entrenables; el total del backbone no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de 768 x 768 px por recorte, inferencia sobre imagenes de 2048 x 2048 px con mosaico 3 x 3) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades de texto) |
| Licencia | other (MIT y DINOv3, con enlace a la licencia de DINOv3 en el repositorio) |
| Formato de pesos | safetensors y joblib |

## Arquitectura y entrenamiento

El modelo parte de un backbone DINOv3 ConvNeXt-B auto-supervisado y congelado, del que se extrae una pirámide de características de cuatro niveles con strides de 4 a 32. Sobre esa representación se entrena únicamente la cabeza, con 1,58 M de parámetros en la variante FPN. La entrada son recortes de 768 x 768 píxeles en escala de grises repetidos a tres canales con normalización ImageNet, y la aumentación se limita al grupo D4 (las ocho rotaciones y reflexiones del cuadrado), justificado porque el Sol no tiene orientación preferente en estas imágenes.

El entrenamiento se hace sobre un split de 209 imágenes por día de captura (semilla 42), con 4910 recortes por registro de anotación: uno centrado en cada filamento, cuatro aleatorios que contienen filamentos y tres sin ellos. Se usa AdamW durante 20 épocas y se selecciona el punto de control cada 5 épocas evaluando las 74 imágenes de `quick74` con la regla de los organizadores en umbrales de 0,3 a 0,7. La inferencia se hace con mosaico solapado de 3 x 3 recortes de 768 px (desplazamientos 0, 640 y 1280). La innovación destacable es el refinamiento recurrente con prompts: una etapa de propuesta genera candidatos, una etapa de filtrado los descarta y un refinador los ajusta de forma iterativa, lo que evita los fallos típicos de la segmentación semántica con componentes conexas (filamentos partidos en dos o fusionados en una sola máscara).

## Capacidades

- Segmentación de instancias de filamentos solares en imágenes GONG H-alpha de disco completo de 2048 x 2048 px y 8 bits.
- Generación de una máscara binaria independiente por filamento, exportable como codificación run-length COCO con una fila por filamento.
- Segmentación semántica binaria de la clase filamento como etapa intermedia del pipeline.
- Refinamiento recurrente de propuestas de máscara mediante prompts, que corrige contornos y separa instancias contiguas.
- Filtrado de propuestas falsas para reducir falsos positivos en la métrica PQ.
- Inferencia por mosaico solapado para cubrir imágenes de resolución completa.
- No soporta tool calling, agentes, texto, visión general, audio ni capacidades multilingües: es un modelo especializado de un solo dominio.

## Casos de uso

- Monitorización operativa de la actividad solar: el pipeline procesa imágenes de disco completo de GONG H-alpha y devuelve una máscara por filamento, lo que permite inventariar y seguir filamentos a lo largo de una secuencia temporal de observaciones.
- Investigación en meteorología espacial: la detección sistemática de filamentos alimenta estudios sobre eyecciones de masa coronal y su relación con estructuras de filamento en la baja corona.
- Validación y curación de anotaciones científicas: con PQ 0,4405 el modelo supera el acuerdo entre expertos (0,34), por lo que sirve como preanotador que reduce el coste de etiquetado manual de nuevos conjuntos MAGFiLO.
- Procesamiento por lotes de archivos históricos: el paquete de inferencia permite recorrer series de 2011 a 2022 y generar catálogos de máscaras de filamento reutilizables en estudios de clima espacial.
- Comparación de instrumentos y calibraciones: al ser un pipeline reproducible con código de entrenamiento incluido, se puede reentrenar la cabeza sobre imágenes de otro instrumento o canal y comparar el rendimiento con la referencia publicada.
- Docencia y reproducción de retos: el cuaderno de extremo a extremo y el informe técnico permiten reproducir el resultado del reto IEEE BigData Cup 2026 y usarlo como caso práctico de segmentación de instancias con backbone congelado.
- Detección de estructuras alargadas de bajo contraste en otros dominios científicos: la receta de propuesta, filtrado y refinamiento con backbone DINOv3 congelado es trasladable a fibras, grietas o vasos en imágenes de microscopía o teledetección.

## Benchmarks y rendimiento

| Sistema | Panoptic Quality |
|---|---|
| Pipeline final, out-of-fold sobre las 707 imagenes etiquetadas | 0,4405 |
| Pipeline final, leaderboard publico (aproximadamente la mitad de las 180 imagenes de test) | 0,39 |
| Baseline: cabeza semantica DDP estandar entrenada en los mismos folds, out-of-fold | 0,389 |
| Misma baseline, leaderboard publico | 0,34 |
| Referencia: un anotador experto evaluado contra otro (296 imagenes multi-anotadas) | 0,34 |

La metrica PQ se calcula contra cada registro de anotación por separado, con emparejamiento húngaro uno a uno en la variante estricta del autor; según la model card, la regla de los organizadores difiere como máximo en 0,0001 PQ y 1 verdadero positivo. El oráculo semántico (unir las máscaras de un registro y separarlas con componentes conexas de área mayor o igual a 8 px) alcanza PQ 0,9989 con 8189 verdaderos positivos, 2 falsos positivos y 10 falsos negativos, lo que sitúa el margen de mejora en la predicción de la máscara semántica y no en el paso de píxeles a instancias.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio pesa 1,8 GB y el backbone es un ConvNeXt-B, por lo que la inferencia cabe holgadamente en GPUs de consumo actuales, pero no se publica una cifra concreta.
- GPU recomendadas: no disponibles de forma explícita; por el tamaño del backbone (ConvNeXt-B) y los recortes de 768 px, una RTX 4090 o una A100 son suficientes, aunque el autor no lo especifica.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo y del repositorio, aunque no se confirma en la model card.
- Opciones de despliegue: el paquete de inferencia propio en PyTorch con pesos en safetensors y joblib; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto o resolucion | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Solar-Filament-None00000 | Segmentacion de instancias con DINOv3 ConvNeXt-B congelado y refinamiento recurrente | Cabeza FPN de 1,58 M entrenables; total no disponible | Imagenes de 2048 x 2048 px, recortes de 768 px | PQ 0,4405 out-of-fold | MIT y DINOv3 |
| Baseline semantica DDP del mismo autor | Segmentacion semantica con componentes conexas | no disponible | Misma entrada | PQ 0,389 out-of-fold | MIT y DINOv3 |
| Anotador experto (referencia humana) | Anotacion manual | no aplica | Misma tarea | PQ 0,34 entre anotadores | no aplica |

No se dispone de comparación con otros modelos públicos de segmentación de filamentos solares en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo procesa imágenes GONG H-alpha de disco completo de 2048 x 2048 px y 8 bits; no es un modelo de visión general ni acepta texto.
- Rendimiento por debajo del oráculo semántico: el pipeline final obtiene PQ 0,4405 frente al 0,9989 del oráculo, por lo que los errores provienen de la predicción de la máscara, no del paso a instancias.
- Sensibilidad a la métrica: PQ penaliza de forma severa filamentos partidos en dos máscaras, filamentos fusionados en una sola o máscaras que cubren solo la mitad del filamento.
- Acuerdo entre expertos limitado: la referencia humana es PQ 0,34, lo que indica ambigüedad intrínseca en la tarea y un techo práctico para cualquier modelo.
- Licencia compuesta: MIT y DINOv3; el uso comercial exige revisar la licencia de DINOv3 enlazada en el repositorio, que puede imponer restricciones adicionales.
- Riesgo de alucinación en sentido figurado: el filtrado de propuestas puede generar falsos positivos en regiones de bajo contraste o descartar filamentos tenues; la model card no cuantifica este comportamiento por separado.
- Sin datos publicados sobre cuantización, latencia, throughput ni requisitos de VRAM, lo que dificulta planificar un despliegue en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso independiente ni de validación externa más allá del reto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/None00000/Solar-Filament-None00000
- Licencia de DINOv3: https://github.com/Cdshf01230/Solar-Filament-None00000/blob/main/third_party/DINOv3_LICENSE.md
- Competicion Solar Filament Segmentation Challenge 2026: https://www.kaggle.com/competitions/filament-segmentation-2026
- Informe tecnico: report/main.pdf (dentro del repositorio del modelo)
- Cuaderno de extremo a extremo y codigo de entrenamiento: incluidos en el repositorio del modelo
