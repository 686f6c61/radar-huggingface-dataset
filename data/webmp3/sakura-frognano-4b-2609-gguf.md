# webmp3/Sakura-FrogNano-4B-2609-GGUF

## Resumen

Sakura-FrogNano-4B-2609-GGUF es una cuantización comunitaria, publicada por el usuario webmp3, del modelo multimodal FrogNano-4B-2609 de Microsoft. El modelo original emplea la arquitectura Qwen3.5, tiene 4.326.350.848 parámetros (aproximadamente 4,3 mil millones) y está diseñado para tareas de imagen-a-texto, con soporte de tool calling y capas de predicción multi-token. La licencia del original es MIT, lo que permite uso comercial sin restricciones adicionales.

Este repositorio no contiene el modelo en precisión completa, sino dos archivos GGUF de distinto tamaño generados mediante una técnica propia de cuantización mixta con matriz de importancia. El archivo pequeño ocupa 1,89 GiB a 3,73 bits por peso, pensado para presupuestos de memoria muy ajustados, mientras que el grande ocupa 2,33 GiB a 4,60 bits por peso y es el más cercano al BF16 original. Ambos son compatibles con llama.cpp estándar.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo multimodal de 4B en hardware de consumo; por otro, ilustra una metodología de cuantización basada en asignación exacta de presupuesto por matriz (knapsack sobre bytes) en lugar de recetas fijas. El autor advierte explícitamente de que no se han ejecutado benchmarks downstream sobre los archivos actuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3.5, con capas de predicción multi-token |
| Parametros totales | 4.326.350.848 (aproximadamente 4,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Dos archivos GGUF: 3,73 bpw (IQ3_S 60%, Q3_K 14%, Q4_K 13%, Q8_0 7%, IQ4_XS 3%, IQ3_XXS 2%, Q5_K 1%) y 4,60 bpw (IQ4_XS 73%, Q5_K 21%, Q8_0 5%) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (compatible con llama.cpp estándar); el modelo base se distribuye en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo original FrogNano-4B-2609, desarrollado por Microsoft, se basa en la arquitectura Qwen3.5 y está etiquetado como image-text-to-text, es decir, acepta imágenes y texto como entrada y genera texto. Incorpora soporte de tool calling y capas específicas de predicción multi-token, una técnica que permite generar varios tokens por paso de decodificación y reducir la latencia. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

La contribución de este repositorio es exclusivamente de cuantización. El autor parte del GGUF en BF16 y de la matriz de importancia publicados por bartowski, y para cada matriz de pesos grande prueba diez tipos candidatos (Q2_K, IQ2_S, IQ3_XXS, IQ3_S, Q3_K, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0) con `llama-quantize`. Estima el error de cada opción de forma ponderada por importancia, con protección manual para las primeras y últimas capas, las proyecciones down y los embeddings, y resuelve una asignación exacta de presupuesto de bytes mediante un problema de mochila (knapsack) de elección múltiple. El modelo final se ensambla a partir de los tensores ya cuantizados, sin recuantizar. Las capas de normalización, los tensores pequeños y las capas de predicción multi-token se mantienen en alta precisión.

## Capacidades

- Generación de texto conversacional a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Comprensión de imágenes combinada con razonamiento en lenguaje natural.
- Tool calling y function calling, según la model card del modelo base.
- Predicción multi-token, orientada a reducir la latencia de decodificación.
- Razonamiento multi-paso y uso en flujos de agente, derivado de las capacidades del original.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.

## Casos de uso

- Asistente de atención al cliente con soporte de imágenes: el modelo puede recibir capturas de pantalla o fotos de producto junto con la consulta del usuario y responder en lenguaje natural, aprovechando su naturaleza multimodal y su formato GGUF para desplegarse en servidores modestos.
- Extracción de datos de documentos escaneados: dado que procesa imagen y texto conjuntamente, resulta adecuado para convertir facturas, albaranes o formularios fotografiados en campos estructurados mediante tool calling.
- Automatización de soporte técnico en escritorio: con 1,89 o 2,33 GiB de pesos, puede ejecutarse en un portátil con GPU integrada o CPU, ofreciendo un asistente local que analiza capturas de pantalla de errores y propone pasos de resolución.
- Moderación de contenido visual: clasificación y descripción de imágenes enviadas por usuarios en plataformas comunitarias, con la ventaja de que el modelo corre en local y evita enviar datos a terceros.
- Prototipado rápido de agentes multimodales: el soporte de tool calling permite conectarlo a APIs externas (calendario, correo, bases de datos) en fases de prueba, con un coste de infraestructura mínimo gracias a su tamaño reducido.
- Educación y accesibilidad: descripción de imágenes para personas con discapacidad visual o generación de explicaciones a partir de diagramas y figuras en entornos sin conexión, donde el despliegue en llama.cpp elimina la dependencia de servicios en la nube.
- Investigación en cuantización: el repositorio sirve como caso de estudio reproducible de asignación de tipos por matriz con presupuesto exacto, útil para comparar recetas de cuantización mixta frente a cuantizaciones uniformes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no ejecutó benchmarks downstream sobre los dos archivos actuales y que no emite ninguna afirmación sobre calidad de tarea. Las tablas de calidad que aparecían anteriormente en la model card correspondían a archivos sustituidos el 4 de octubre de 2026.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GiB con el archivo de 1,89 GiB y aproximadamente 3-4 GiB con el de 2,33 GiB, incluyendo caché KV y overhead del runtime (estimación orientativa; no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4-6 GiB de VRAM, como RTX 3050, RTX 4060, RTX 3060 o superiores; A100 y H100 no son necesarias y estarían sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GiB o más; también puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (soporte nativo, al ser tipos ggml estándar), Ollama y otros frontends basados en llama.cpp; vLLM y TGI no soportan GGUF de forma nativa en todos los casos y requerirían los pesos originales.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de si se activan las capas de predicción multi-token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Sakura-FrogNano-4B-2609-GGUF (esta ficha) | 4,3B | no disponible | imagen-texto | MIT | GGUF |
| FrogNano-4B-2609 (Microsoft, original) | 4,3B | no disponible | imagen-texto | MIT | safetensors/BF16 |
| bartowski/FrogNano-4B-2609-GGUF | 4,3B | no disponible | imagen-texto | MIT | GGUF (cuantización estándar) |

Las tres entradas corresponden al mismo modelo base; la diferencia principal es el formato y la receta de cuantización. No se dispone de datos de rendimiento comparativos entre las cuantizaciones de bartowski y las de este repositorio, por lo que no es posible establecer una comparación cuantitativa. Para alternativas de otros fabricantes en el rango de 4B multimodales, no hay información disponible en la documentación proporcionada.

## Limitaciones y advertencias

- No se han ejecutado benchmarks downstream sobre los archivos actuales; no hay garantía medida de calidad de tarea.
- La cuantización introduce pérdida de calidad inevitable, y el archivo de 1,89 GiB (3,73 bpw) presenta, según el autor, una pérdida visible frente al de 2,33 GiB (4,60 bpw).
- El autor no publica las elecciones por tensor ni los registros de medición de los archivos actuales, lo que dificulta la reproducibilidad exacta.
- Es una cuantización comunitaria, no una versión oficial de Microsoft; los problemas de calidad deben atribuirse con cautela al original o a la cuantización.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño, especialmente en tareas de razonamiento complejo o lectura de imágenes con texto denso.
- Idiomas soportados no documentados; el rendimiento en castellano no está verificado.
- Longitud de contexto no documentada en la información disponible.
- La licencia MIT del original permite uso comercial, pero conviene conservar el archivo LICENSE incluido y verificar las condiciones de los artefactos derivados (BF16 e importance matrix de bartowski).
- Para producción con imágenes de alta resolución o contextos largos, el tamaño reducido del modelo puede ser insuficiente; se recomienda validar con un conjunto propio antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-FrogNano-4B-2609-GGUF
- Modelo base: https://huggingface.co/microsoft/FrogNano-4B-2609
- GGUF BF16 y matriz de importancia de bartowski: https://huggingface.co/bartowski/FrogNano-4B-2609-GGUF
- Colección Sakura Mini: https://huggingface.co/collections/webmp3/sakura-mini-6aba73f6a5a41296a3540373
- llama.cpp: https://github.com/ggml-org/llama.cpp
