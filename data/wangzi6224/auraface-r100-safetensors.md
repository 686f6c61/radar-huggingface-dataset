# wangzi6224/AuraFace-R100-safetensors

## Resumen

AuraFace-R100-safetensors es una conversión de formato del modelo de reconocimiento facial `glintr100.onnx` perteneciente a fal/AuraFace-v1, una red ResNet-100 con pérdida ArcFace. El repositorio, publicado por el usuario wangzi6224, reempaqueta los pesos originales en formato safetensors para poder cargarlos sin depender de un runtime ONNX. No se ha reentrenado ni cuantizado el modelo: los tensores se renombran y los pesos PReLU se remodelan de `[C, 1, 1]` a `[C]`, manteniendo los valores numéricos idénticos.

El modelo resuelve la tarea de verificación e identificación de rostros: recibe una imagen RGB de 112×112 píxeles alineada con los cinco puntos de referencia de ArcFace, normalizada como `(x - 127.5) / 127.5`, y devuelve un vector de embedding de 512 dimensiones que se normaliza a longitud 1 y se compara mediante producto escalar. Es relevante porque facilita la integración del reconocimiento facial de AuraFace en entornos Python y MLX sin necesidad de ONNX Runtime, algo útil en pipelines de visión por computador y aplicaciones de verificación biométrica.

El repositorio ocupa 0,3 GB e incluye un único archivo safetensors con 462 tensores y 65.156.288 valores en float32. No incluye los modelos de detección de rostro, puntos de referencia ni estimación de género y edad que acompañaban al repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-100 con pérdida ArcFace (red de reconocimiento facial) |
| Parametros totales | 65.156.288 valores en float32 (462 tensores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos en float32 sin cuantizar) |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`auraface-r100.safetensors`) |

## Arquitectura y entrenamiento

El modelo es una red neuronal convolucional ResNet-100 entrenada con la función de pérdida ArcFace, una variante de softmax angular que maximiza la separación entre embeddings de identidades distintas. La entrada es una imagen RGB de 112×112 píxeles alineada con los cinco puntos faciales de ArcFace y normalizada con media y desviación de 127,5. La salida es un embedding de 512 valores que debe normalizarse a longitud 1 antes de compararse mediante producto escalar.

Esta versión concreta no ha sido entrenada de nuevo: es una conversión directa del archivo `glintr100.onnx` de fal/AuraFace-v1 (commit `af6d057c9b0ec4071d4c49c80e3539258798b609`, sha256 `a7933ea5330113b01c9b60351d8f4c33003f145d8470ac5f0e52ee2effe25c60`). El único cambio estructural es el renombrado de tensores y la remodelación de los pesos PReLU de `[C, 1, 1]` a `[C]`. Según la model card, recalcular la red en PyTorch a partir de este archivo coincide con la salida oficial de ONNX con una tolerancia de 1e-5 en cuatro entradas fijas. Los autores originales declaran que el modelo se entrenó con datos comercialmente disponibles, pero no enumeran los conjuntos de datos.

## Capacidades

- Extracción de embeddings faciales de 512 dimensiones a partir de imágenes de 112×112 píxeles.
- Verificación de identidad (1:1) mediante comparación por producto escalar de embeddings normalizados.
- Identificación de rostros (1:N) mediante búsqueda por similitud en una base de embeddings.
- Reconocimiento facial invariante a ciertas variaciones de pose, iluminación y expresión, propio del entrenamiento con ArcFace.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No incluye detección de rostro, extracción de puntos de referencia ni estimación de género o edad; esas tareas requieren modelos adicionales no incluidos en el repositorio.

## Casos de uso

- Control de acceso biométrico en edificios: el modelo genera un embedding del rostro capturado y lo compara por producto escalar con el embedding registrado del usuario, verificando la identidad en milisegundos.
- Verificación de identidad en aplicaciones móviles (KYC): se compara el selfie del usuario con la fotografía de su documento de identidad usando la similitud coseno entre embeddings.
- Deduplicación de registros en bases de datos de clientes: se indexan los embeddings de todas las fotografías y se detectan duplicados por encima de un umbral de similitud.
- Búsqueda de personas en archivos fotográficos: se construye un índice vectorial de embeddings y se consulta con la foto de una persona para localizar apariciones en el archivo.
- Análisis demográfico en comercio minorista: combinado con un detector de rostros externo, se cuantifica el número de visitantes únicos en una tienda sin almacenar imágenes, solo embeddings.
- Integración en aplicaciones MLX y Python: al estar en safetensors, se carga directamente en entornos sin ONNX Runtime, lo que simplifica el despliegue en servidores de inferencia propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB para los pesos en float32, más el espacio de activaciones de una ResNet-100 a 112×112, que es reducido (del orden de decenas de MB por imagen).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no requiere aceleradores de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo GTX 1650, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: carga directa con la librería `safetensors` y PyTorch o MLX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Embedding | Licencia | Formato |
|---|---|---|---|---|---|
| AuraFace-R100-safetensors | ResNet-100 + ArcFace | 65,16 M | 512 | Apache-2.0 | safetensors |
| fal/AuraFace-v1 (original) | ResNet-100 + ArcFace | 65,16 M | 512 | Apache-2.0 | ONNX |
| ArcFace R100 (referencia) | ResNet-100 + ArcFace | ~65 M | 512 | Uso no comercial en la mayoría de variantes | ONNX / PyTorch |

La diferencia principal frente al original de fal/AuraFace-v1 es únicamente el formato de pesos: safetensors frente a ONNX, con números idénticos. Frente a otras implementaciones de ArcFace R100, la ventaja de AuraFace es su licencia Apache-2.0, que permite uso comercial, mientras que muchas variantes públicas de ArcFace restringen el uso comercial.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero los modelos de reconocimiento facial suelen presentar diferencias de precisión según demografía, iluminación y calidad de la imagen.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de falsos positivos y falsos negativos en la comparación de embeddings; el umbral de similitud debe calibrarse por caso de uso.
- Limitaciones de contexto o idioma: no aplica; el modelo solo procesa imágenes de 112×112 píxeles alineadas con los cinco puntos de ArcFace. Imágenes mal alineadas o de baja resolución degradan la calidad del embedding.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el reconocimiento facial está regulado en muchas jurisdicciones (RGPD en la UE, por ejemplo); es necesario obtener consentimiento cuando la ley lo exija.
- Caveats para producción: el repositorio no incluye detección de rostro ni puntos de referencia, por lo que hay que aportar un pipeline externo de detección y alineación. El autor original no enumera los datasets de entrenamiento, lo que dificulta auditar la procedencia de los datos. El repositorio tiene 0 descargas y 0 likes, por lo que no cuenta con validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/wangzi6224/AuraFace-R100-safetensors
- Modelo base: https://huggingface.co/fal/AuraFace-v1
- Repositorio original de AuraFace (referenciado en la model card): no disponible como enlace directo en la información proporcionada
- Script de conversión mencionado en la model card: `scripts/convert_auraface.py` (incluido en el repositorio, sin URL directa disponible)
