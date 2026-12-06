# ShoaibAhmadSiddiqui/semantra-siglip2-base-256

## Resumen

Semantra SigLIP 2 base 256 es una conversión a ONNX y cuantización int8 del modelo multimodal google/siglip2-base-patch16-256 de Google, publicada por ShoaibAhmadSiddiqui. No se trata de un modelo nuevo ni de un fine-tuning, sino de un artefacto de despliegue pensado para Semantra, una aplicación on-device que permite buscar fotos describiéndolas en lenguaje natural. El paquete incluye dos grafos ONNX separados (codificador de imagen y codificador de texto), el tokenizer de SigLIP 2 y un manifiesto con tamaños, hashes SHA-256 y parámetros de configuración.

La relevancia de esta ficha es acotada pero concreta: demuestra cómo llevar un modelo de visión-lenguaje de tipo dual-encoder a un entorno sin servidor, ejecutándose íntegramente en teléfono u ordenador personal y sin subir imágenes a la nube. El repositorio ocupa 0,4 GB y la cuantización se ha hecho con weight-only int8 (MatMulNBits de 8 bits con bloque 32, y int8 por fila para la tabla de embeddings), preservando una similitud coseno de al menos 0,999 en los vectores de imagen y 0,98 en los de texto respecto al modelo original.

Arquitectónicamente hereda de SigLIP 2 base: un transformer dual-encoder con parches de 16 píxeles a resolución 256×256, que proyecta imagen y texto a un espacio compartido de 768 dimensiones. El codificador de texto acepta hasta 64 tokens. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer dual-encoder (SigLIP 2, ViT con parches 16x16 a 256x256 + encoder de texto) |
| Parametros totales | no disponible (modelo base SigLIP 2 base; el repo ONNX no desglosa recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens de texto; imagen de entrada 256x256 px |
| Tipos de cuantizacion | int8 weight-only (MatMulNBits 8 bits, bloque 32; int8 por fila en la tabla de embeddings) |
| Idiomas soportados | no disponible (el modelo base SigLIP 2 es multilingue, pero la model card no lo detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (image.onnx, text.onnx) + tokenizer.json + model.json |

## Arquitectura y entrenamiento

El artefacto no aporta entrenamiento propio: es una conversión del checkpoint google/siglip2-base-patch16-256. SigLIP 2 sigue la estela de SigLIP con una función de pérdida sigmoidea sobre pares imagen-texto, en lugar del contraste softmax de CLIP, lo que permite entrenar con lotes más grandes y mejorar la calidad del espacio compartido. La variante base usa un Vision Transformer con parches de 16×16 sobre imágenes de 256×256 y un codificador de texto transformer que en este paquete se limita a 64 tokens.

La innovación técnica de esta publicación concreta está en el pipeline de exportación y cuantización: dos grafos ONNX independientes que se ejecutan con ONNX Runtime, cuantización weight-only que reduce el tamaño del repo a 0,4 GB y verificación empírica de la degradación mediante similitud coseno (≥0,999 en imagen, ≥0,98 en texto). El manifiesto model.json incluye los hashes SHA-256 de cada fichero y los ajustes que la app necesita, lo que facilita la verificación de integridad en la descarga inicial. No se documentan datos de entrenamiento, número de tokens, ni etapas de RLHF o DPO en la información disponible.

## Capacidades

- Clasificación de imágenes zero-shot: empareja una imagen con un conjunto de etiquetas de texto arbitrarias y devuelve puntuaciones de similitud.
- Búsqueda semántica de fotos por descripción en lenguaje natural, que es el caso de uso principal de Semantra.
- Recuperación imagen-texto e texto-imagen en un espacio compartido de 768 dimensiones.
- Ejecución on-device: los dos grafos ONNX corren en teléfono u ordenador sin subir datos a ningún servidor.
- Verificación de integridad mediante hashes SHA-256 incluidos en model.json.
- No soporta tool calling, function calling, agentes, generación de texto libre ni razonamiento multi-paso: es un dual-encoder, no un modelo generativo.
- Capacidades multilingües: no disponible en la model card (el modelo base SigLIP 2 es multilingüe, pero el paquete no lo especifica).

## Casos de uso

- Buscador de fotos personal en el móvil: la app indexa las imágenes del carrete calculando embeddings con image.onnx y responde a consultas de texto como "perro en la playa" mediante similitud coseno con text.onnx, sin enviar ninguna foto fuera del dispositivo.
- Clasificación zero-shot en aplicaciones de escritorio: etiquetar lotes de imágenes con categorías definidas por el usuario sin reentrenar, usando el pipeline zero-shot-image-classification de Hugging Face o directamente ONNX Runtime.
- Moderación y filtrado local de contenido: puntuar imágenes contra un conjunto de etiquetas de política (por ejemplo, "captura de pantalla", "documento", "foto de persona") antes de subirlas a un servicio, con la ventaja de que el material sensible no sale del equipo.
- Organización automática de bibliotecas fotográficas: agrupar y etiquetar colecciones grandes por descripciones semánticas, aprovechando la inferencia por lotes con ONNX Runtime y el bajo tamaño del modelo (0,4 GB).
- Prototipado de búsqueda multimodal en entornos con recursos limitados: servir como baseline ligero en un portátil o en una Raspberry Pi para validar una idea de producto antes de invertir en un modelo mayor.
- Aplicaciones de accesibilidad: describir o localizar imágenes mediante comandos de voz transcritos a texto, ya que el codificador de texto acepta consultas cortas de hasta 64 tokens.
- Preetiquetado en pipelines de anotación: generar etiquetas candidatas zero-shot para que un humano las revise, reduciendo el coste de curación de datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de fidelidad de la cuantización: similitud coseno ≥0,999 para vectores de imagen y ≥0,98 para vectores de texto respecto al modelo original google/siglip2-base-patch16-256.

## Requisitos de hardware

- VRAM estimada: el repo completo pesa 0,4 GB en int8; en ejecución, el codificador de imagen y el de texto se cargan por separado, por lo que el pico de memoria ronda unos cientos de MB, aunque la cifra exacta no está publicada.
- GPU recomendadas: no disponible; al ser ONNX Runtime, funciona en CPU sin GPU dedicada, que es el escenario previsto (teléfono u ordenador personal).
- Cabe en GPU consumer: sí, con margen amplio, en cualquier GPU con al menos 1-2 GB de VRAM libre (GTX 1050, RTX 3050, RTX 4090, etc.), aunque no se documentan requisitos oficiales.
- Opciones de despliegue: ONNX Runtime (principal), integración en la app Semantra; no se distribuyen pesos en GGUF ni safetensors, por lo que llama.cpp, Ollama, vLLM o TGI no son aplicables directamente a este paquete.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Resolucion imagen | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Semantra SigLIP 2 base 256 (este) | no disponible (base SigLIP 2) | 64 tokens | 256x256 | ONNX int8 | Apache 2.0 | Cuantizado, pensado para on-device |
| google/siglip2-base-patch16-256 | no disponible (base SigLIP 2) | 64 tokens | 256x256 | safetensors | Apache 2.0 | Modelo original sin cuantizar |
| CLIP ViT-B/32 (OpenAI) | ~151 M | 77 tokens | 224x224 | safetensors, ONNX | MIT | Alternativa clasica de dual-encoder |
| SigLIP base (v1) | no disponible | 64 tokens | 224x224 o 384x384 segun variante | safetensors | Apache 2.0 | Predecesor directo de SigLIP 2 |

La comparación se limita a características publicadas; no hay datos de benchmarks comunes en la información disponible para comparar rendimiento entre estos modelos.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni razonamiento; solo calcula embeddings y similitudes.
- El codificador de texto está limitado a 64 tokens, lo que restringe consultas largas o descripciones muy detalladas.
- La cuantización int8 introduce una degradación pequeña pero real: coseno ≥0,98 en texto implica que algunas consultas pueden cambiar de ranking frente al modelo original.
- Riesgo de sesgo heredado del dataset de entrenamiento de SigLIP 2 (pares imagen-texto de web), no evaluado en esta conversión.
- Riesgo de alucinación en el sentido de falsos positivos: el modelo puede asignar alta similitud a etiquetas incorrectas cuando la imagen es ambigua o el vocabulario de etiquetas es muy solapado.
- Idiomas soportados no documentados en la model card; conviene validar el comportamiento en castellano antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribución a Google y al autor de la conversión.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de mantenimiento continuado.
- Depende de ONNX Runtime y de la app Semantra; no hay garantía de compatibilidad con otros stacks sin adaptar los grafos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ShoaibAhmadSiddiqui/semantra-siglip2-base-256
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-256
- Repositorio de la app Semantra: https://github.com/ShoaibAhmadSiddiqui/semantra
- Paper de SigLIP 2: no disponible en la información proporcionada
- Demo o blog del autor: no disponible en la información proporcionada
