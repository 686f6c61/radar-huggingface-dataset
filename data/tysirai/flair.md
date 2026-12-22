# tysirai/FLAIR

## Resumen

FLAIR v1 es un modelo de extraccion de caracteristicas visuales para imagenes de fondo de ojo (retina), publicado por TysirAI como modelo "hosted" bajo la tarea `medical/retina/embedding`. Se trata del codificador de imagen del modelo FLAIR original (Silva-Rodriguez et al., Medical Image Analysis, 2025), un modelo fundacional vision-lenguaje para retina que codifica conocimiento experto mediante supervision textual. Esta version concreta deja fuera el codificador de texto (Bio_ClinicalBERT) y expone unicamente el embedding de imagen de 512 dimensiones.

El modelo tiene 24.609.728 parametros y un repositorio de 0,1 GB en formato safetensors. Su relevancia radica en que permite obtener representaciones visuales de retina listas para tareas de recuperacion, clasificacion o analisis aguas abajo, sin necesidad de cargar el modelo completo vision-lenguaje. La licencia es Apache-2.0 tanto para codigo como para pesos, y el autor indica explicitamente que es de uso exclusivo en investigacion y no para diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 sin clasificador, normalizacion L2, proyeccion lineal a 512 sin sesgo y normalizacion L2 |
| Parametros totales | 24.609.728 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es el codificador de imagen de FLAIR: una ResNet-50 a la que se le ha eliminado el clasificador, seguida de normalizacion L2, una proyeccion lineal a 512 dimensiones sin sesgo y otra normalizacion L2. El codificador de texto original (Bio_ClinicalBERT) no se incluye, de modo que la salida es unicamente el embedding de imagen de 512 dimensiones.

El entrenamiento proviene del modelo FLAIR original, que se preentreno con los conjuntos publicos de fondos de ojo descritos en el paper de Silva-Rodriguez et al. (2025), utilizando supervision textual para incorporar conocimiento experto. No se dispone de mas detalles sobre el numero de tokens, composicion exacta del dataset ni si hubo etapas de ajuste adicional en esta version hosted.

El preprocesado debe replicar `FLAIRModel.preprocess_image`: intensidades en [0, 1], redimensionado del lado mayor a 512 con interpolacion bilineal con antialiasing, y relleno con ceros a la derecha y abajo. El autor reporta fidelidad numerica frente al modelo original: en 8 imagenes sinteticas de 256 x 320, las caracteristicas coinciden dentro de 0.0e+00.

## Capacidades

- Extraccion de embeddings de imagen de retina (fondo de ojo) de 512 dimensiones.
- Salida de caracteristicas normalizadas L2, adecuadas para similitud coseno y recuperacion.
- Interfaz simple: entrada `images` (tipo imagen) y salida `features` con forma `Tensor(B, F)`.
- No incluye generacion de texto, razonamiento, codigo, matematicas ni vision general.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplica (no procesa texto).
- Capacidad especial: fidelidad verificada frente al FLAIR original en el conjunto de fidelidad.

## Casos de uso

- Recuperacion de imagenes retinales similares: usar los embeddings de 512 dimensiones con similitud coseno para construir un indice vectorial y buscar casos clinicamente parecidos en un archivo historico.
- Clasificacion aguas abajo con modelos ligeros: congelar el encoder y entrenar un clasificador lineal o una regresion logistica sobre los embeddings para tareas como deteccion de retinopatia diabetica en un entorno de investigacion.
- Analisis de cohortes: extraer caracteristicas de miles de fondos de ojo para agrupar pacientes por fenotipo visual y estudiar subpoblaciones.
- Validacion de pipelines de investigacion: comparar los embeddings de esta version hosted con los del FLAIR original para verificar consistencia numerica antes de integrarla en un flujo experimental.
- Preprocesado para modelos multimodales: usar los embeddings como entrada visual de un sistema vision-lenguaje de investigacion que ya disponga de su propio codificador de texto.
- Deteccion de deriva o control de calidad de imagen: comparar embeddings de imagenes nuevas frente a una referencia para identificar fondos de ojo atipicos o mal capturados.
- Benchmarking de representaciones: servir como baseline de caracteristicas retinales frente a otros encoders en estudios comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la fidelidad numerica frente al FLAIR original: en 8 imagenes sinteticas de 256 x 320, las caracteristicas coinciden dentro de 0.0e+00, con tolerancias declaradas de atol 0.001 y rtol 0 en el conjunto de fidelidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 24,6 millones de parametros y el repositorio ocupa 0,1 GB; en precision completa (fp32) el peso ronda los 100 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; no requiere A100 ni H100.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: la model card usa la libreria `tysirai` (`tysirai.load("hf://tysirai/FLAIR@v1")`); al ser safetensors y una ResNet-50 estandar, tambien es viable cargarlo con PyTorch o ONNX Runtime si se reconstruye la arquitectura.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/FLAIR v1 | 24,6 M | no aplica | Embedding de retina | Apache-2.0 | Hugging Face (hosted) |
| FLAIR original (jusiro2/FLAIR) | no disponible | no aplica | Vision-lenguaje de retina | Apache-2.0 | Hugging Face |
| Bio_ClinicalBERT | no disponible | no aplica | Texto clinico | no disponible | Hugging Face |

La comparativa se limita a estos modelos porque no se dispone de datos de otros encoders retinales en la informacion proporcionada. Frente al FLAIR original, esta version elimina el codificador de texto y expone solo el embedding de imagen, lo que reduce el tamano y simplifica el despliegue.

## Limitaciones y advertencias

- Uso exclusivo en investigacion; el autor indica explicitamente que no es para diagnostico.
- No incluye el codificador de texto, por lo que no puede realizar tareas vision-lenguaje ni recuperacion texto-imagen.
- El preprocesado es critico: si no se replica exactamente `FLAIRModel.preprocess_image` (intensidades en [0, 1], lado mayor a 512, relleno con ceros a derecha y abajo), los embeddings no seran comparables con los del modelo original.
- Sesgos conocidos: no disponible; depende de los datasets publicos de fondos de ojo del paper original.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero los embeddings pueden producir falsos positivos en tareas de clasificacion si se usan sin validacion.
- Limitaciones de idioma: no aplica.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la advertencia de "research use only; not for diagnosis" debe respetarse en contextos clinicos.
- Caveat de produccion: el modelo tiene solo 19 descargas y 0 likes en Hugging Face, y la fecha de creacion es 2026-12-21; conviene validar su procedencia y fidelidad antes de integrarlo en un pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/FLAIR
- Paper: Silva-Rodriguez et al., A Foundation Language-Image Model of the Retina (FLAIR): encoding expert knowledge in text supervision, Medical Image Analysis 99, 103357, 2025
- Codigo original: https://github.com/jusiro/FLAIR
- Pesos originales: https://huggingface.co/jusiro2/FLAIR/resolve/5f6bdd0a068353dc41a896ba3abdd7c0f6d35938/model.safetensors
