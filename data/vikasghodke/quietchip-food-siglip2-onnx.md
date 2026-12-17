# vikasghodke/quietchip-food-siglip2-onnx

## Resumen

QuietChip Food Recognizer es un modelo de clasificación de imágenes de alimentos en modo zero-shot derivado de google/siglip2-base-patch16-224, publicado por el usuario vikasghodke. El repositorio no contiene pesos en formato estándar de Hugging Face, sino un export ONNX cuantizado a 4 bits del codificador de visión de SigLIP 2 Base (60 MB) junto con un fichero de embeddings de texto precalculados (186 KB) y un catálogo de platos con metadatos (5,4 KB).

El objetivo es ejecutar reconocimiento de alimentos completamente en el navegador mediante onnxruntime-web con backend WebAssembly, sin enviar imágenes a un servidor. La cuantización MatMulNBits reduce el peso del codificador de visión a 60 MB, lo que permite cargarlo en un entorno cliente típico. El repositorio ocupa 0,1 GB y está publicado con licencia Apache 2.0.

Es relevante para desarrolladores que necesitan inferencia de visión en el borde (edge) con requisitos de privacidad estrictos, o para aplicaciones web de nutrición y dietética que quieran clasificar platos sin infraestructura de servidor GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP 2 Base (vision transformer, patch 16, entrada 224x224) exportado a ONNX; codificador de texto no incluido (embeddings precalculados) |
| Parámetros totales | No disponible (modelo base google/siglip2-base-patch16-224; el repo solo contiene el codificador de visión cuantizado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen 224x224 píxeles) |
| Tipos de cuantización | 4 bits (MatMulNBits) para el codificador de visión; embeddings de texto en Float32 L2-normalizados |
| Idiomas soportados | No disponible (etiquetas de platos en inglés presumiblemente; no se especifica) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (siglip2_vision_q4.onnx, 60 MB) + food_embeddings.bin (186 KB) + foods.json (5,4 KB) |

## Arquitectura y entrenamiento

El modelo reutiliza el codificador de visión de SigLIP 2 Base patch16-224 de Google, una arquitectura de transformer de visión con parches de 16x16 y resolución de entrada de 224x224 píxeles. El autor no ha entrenado el modelo desde cero: ha tomado el checkpoint base, lo ha exportado a ONNX y lo ha cuantizado a 4 bits mediante el operador MatMulNBits, una técnica de cuantización de pesos que reduce el tamaño del fichero a 60 MB manteniendo la estructura de la red.

La clasificación zero-shot se realiza comparando el embedding de la imagen (generado por el codificador de visión ONNX) con embeddings de texto precalculados para cada plato, almacenados en food_embeddings.bin. Estos embeddings se han generado presumiblemente con el codificador de texto de SigLIP 2 Base, pero el autor no lo incluye en el repositorio, lo que fija el conjunto de clases al catálogo foods.json. No se documentan datos de entrenamiento adicionales, ajuste fino ni procesos de RLHF o DPO; el modelo hereda el entrenamiento original de SigLIP 2 Base.

## Capacidades

- Clasificación zero-shot de imágenes de alimentos contra un catálogo cerrado de platos definido en foods.json (incluye nombres de platos, cocinas y calorías estimadas).
- Inferencia 100 % en cliente mediante onnxruntime-web con WebAssembly, sin dependencia de servidor.
- Procesamiento de imágenes de 224x224 píxeles como entrada del codificador de visión.
- Salida con parámetros de logit SigLIP para combinar similitud imagen-texto y obtener probabilidades.
- No soporta generación de texto, razonamiento, código, matemáticas ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; el catálogo de platos está presumiblemente en inglés.
- No dispone de modo de pensamiento (thinking), visión general fuera del dominio de alimentos, audio ni otras modalidades.

## Casos de uso

- Registro dietético en navegador: el usuario sube una foto de su comida y la aplicación clasifica el plato contra el catálogo y muestra las calorías estimadas, todo sin enviar la imagen a un servidor, lo que facilita el cumplimiento de normativas de privacidad.
- Aplicaciones web de nutrición offline: al ejecutarse con WebAssembly, el modelo funciona en dispositivos sin conexión estable una vez cargados los 60 MB del ONNX, útil en entornos con conectividad intermitente.
- Demos educativas de visión por computador: el modelo sirve para ilustrar clasificación zero-shot y cuantización a 4 bits en un espacio de Hugging Face Static Space, con coste de infraestructura nulo.
- Filtrado previo en pipelines de análisis de imágenes: como etapa rápida en cliente para descartar imágenes que no contienen alimentos antes de enviarlas a un modelo mayor en servidor.
- Prototipado de asistentes culinarios: integración en interfaces de recetas que sugieren platos alternativos según la cocina detectada (india, global) usando los metadatos de foods.json.
- Evaluación de cuantización MatMulNBits: el repositorio sirve como referencia para medir la degradación de precisión al cuantizar SigLIP 2 Base a 4 bits en un escenario real de clasificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no reporta métricas de precisión, latencia ni comparativas con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario previsto (WebAssembly en CPU del navegador); el fichero ONNX ocupa 60 MB y los embeddings 186 KB.
- GPU recomendadas: no se especifican; el diseño apunta a ejecución en CPU cliente. En servidor podría ejecutarse con onnxruntime en GPU, pero no hay datos de rendimiento.
- Cabe en GPU consumer: sí, con margen amplio, aunque el objetivo declarado es ejecución en navegador.
- Opciones de despliegue: onnxruntime-web (WASM) en navegador; onnxruntime en Python/C++ para servidor; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión ONNX).
- Latencia y throughput estimados: no disponibles; dependen del dispositivo cliente y del backend WASM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuietChip Food SigLIP2 ONNX (este) | Codificador de visión SigLIP 2 Base cuantizado a 4 bits (60 MB) | Imagen 224x224 | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| google/siglip2-base-patch16-224 | ~86 M (codificador de visión) + codificador de texto | Imagen 224x224 | Benchmarks publicados por Google en la model card original | Apache 2.0 | Hugging Face, ampliamente usado |
| CLIP ViT-B/32 (OpenAI) | ~151 M totales | Imagen 224x224 | Benchmarks públicos de zero-shot ImageNet | MIT (pesos con términos de uso) | Hugging Face, OpenCLIP |

El modelo de este repositorio es una variante cuantizada y empaquetada para navegador del primero; no aporta mejoras de precisión frente al base, sino reducción de tamaño y portabilidad. Frente a CLIP ViT-B/32, SigLIP 2 Base suele obtener mejores resultados en zero-shot, pero no hay datos en este repositorio que lo confirmen para el caso concreto de alimentos.

## Limitaciones y advertencias

- El catálogo de clases está cerrado a foods.json; cualquier plato no incluido se clasificará erróneamente en la clase más cercana.
- La cuantización a 4 bits puede degradar la precisión respecto al modelo base; no se documenta la pérdida.
- No se incluye el codificador de texto, por lo que no es posible añadir clases nuevas sin regenerar los embeddings con SigLIP 2 Base.
- Sesgos conocidos: no documentados; hereda los sesgos del dataset de entrenamiento de SigLIP 2 Base (posible sesgo geográfico y cultural en la representación de alimentos).
- Riesgo de alucinación: no aplica en sentido generativo, pero sí de falsos positivos en la clasificación cuando la imagen no contiene comida.
- Limitaciones de idioma: no se especifica; los nombres de platos de foods.json están presumiblemente en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base google/siglip2-base-patch16-224.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de validación externa ni mantenimiento.
- No se documenta el proceso de generación de los embeddings ni la versión exacta del checkpoint base utilizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vikasghodke/quietchip-food-siglip2-onnx
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Demo en Hugging Face Space: https://huggingface.co/spaces/vikasghodke/quietchip-food-siglip2-demo
- Sitio del proyecto QuietChip: https://quietchip.com/food-recognizer/
- Perfil del autor en X: https://x.com/vikasfrontend
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
