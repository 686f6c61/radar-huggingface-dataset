# pipestream-ai/north-micro-vision-instruct-gguf

## Resumen

North Micro Vision Instruct es un modelo multimodal de tipo image-text-to-text desarrollado por Cohere Labs, distribuido en este repositorio por pipestream-ai en formato GGUF para su uso con llama.cpp. El modelo base, CohereLabs/North-Micro-Vision-Instruct, combina un decodificador de texto Cohere2 con una torre de visión, lo que le permite procesar imágenes y texto conjuntamente y generar respuestas en lenguaje natural. Con aproximadamente 1.946 millones de parámetros, se posiciona como un modelo compacto orientado a tareas de comprensión visual y respuesta conversacional.

La relevancia de esta ficha radica en que los ficheros GGUF publicados introducen una arquitectura nueva, `cohere_compass`, que el llama.cpp upstream todavía no soporta. Esto significa que los ficheros no cargan en ninguna versión estable de llama.cpp y requieren ramas específicas del proyecto. Es un detalle crítico para cualquier equipo que quiera desplegar el modelo en producción, ya que condiciona toda la infraestructura de inferencia.

El repositorio incluye dos ficheros: el modelo de texto cuantizado a Q8_0 (~2,08 GB) y el proyector de visión en f16 (~1,08 GB), sumando un total de 3,2 GB. La licencia Apache 2.0 del modelo original se mantiene, lo que facilita su uso comercial con las obligaciones habituales de atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador Cohere2 con torre de visión; arquitectura GGUF `cohere_compass`) |
| Parámetros totales | 1.946.216.448 (~1,95 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana deslizante de 4096 tokens en el modelo base; el README recomienda configurar 20480 tokens en llama.cpp para cubrir una página completa con 16384 tokens de imagen |
| Tipos de cuantización | Q8_0 (modelo de texto), f16 (proyector de visión) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base emplea un decodificador Cohere2 con atención de ventana deslizante (sliding window attention) e incorpora M-RoPE intercalado en sus capas de ventana deslizante, además de entradas DeepStack para la integración multimodal. La torre de visión se integra a través del proyector Qwen3-VL, con marcadores de visión en mayúsculas propios del modelo. La conversión a GGUF añade el tokenizador mapeado a su pre-tokenizador correspondiente y una ventana deslizante contada en tokens, no en posiciones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El README del repositorio GGUF se centra en el proceso de conversión y verificación, no en los detalles del entrenamiento original.

## Capacidades

- Generación de texto conversacional a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Comprensión de imágenes, incluyendo gráficos, tablas y páginas completas de documentos, según los casos de prueba mencionados en el README (imágenes de gráficos con prompts CSV y páginas de más de 4500 tokens).
- Procesamiento de prompts multimodales con hasta 16384 tokens de imagen, límite del procesador propio del modelo.
- Razonamiento sobre datos visuales estructurados (por ejemplo, extracción de información de gráficos).
- Capacidad conversacional multi-turno (etiqueta `conversational`).
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- **Análisis de gráficos y dashboards**: el modelo puede recibir una imagen de un gráfico junto con un prompt en formato CSV y extraer los datos representados. El README verifica este escenario con cuatro imágenes de gráficos, lo que lo hace adecuado para automatizar la digitalización de informes visuales.
- **Procesamiento de documentos escaneados**: con hasta 16384 tokens de imagen por página, puede procesar páginas completas de documentos y responder preguntas sobre su contenido. El README confirma pruebas con páginas de 4502 tokens, por encima de la ventana deslizante de 4096.
- **Atención al cliente con soporte visual**: un asistente conversacional que recibe capturas de pantalla o imágenes de productos y responde en lenguaje natural, aprovechando la naturaleza instructiva del modelo y su capacidad multi-turno.
- **Extracción de información de imágenes en pipelines de datos**: integrado en un flujo de preprocesamiento que clasifica o describe imágenes automáticamente, gracias a su tamaño compacto (~1,95B parámetros) que permite ejecución en CPU con velocidades de 22 a 27 tokens por segundo en generación.
- **Prototipado rápido en entornos sin GPU**: al ejecutarse en llama.cpp sobre CPU (verificado en un AMD Ryzen 9 9950X3D con 12 hilos), es adecuado para pruebas de concepto y desarrollo local sin infraestructura de GPU.
- **Asistencia en documentación técnica**: el modelo puede describir diagramas, capturas de interfaz o esquemas incluidos en documentación, ayudando a generar descripciones textuales accesibles.
- **Verificación de contenido visual en moderación**: análisis de imágenes para detectar contenido no deseado o clasificar elementos visuales, aunque requiere validación adicional por el riesgo de alucinación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El README únicamente reporta verificaciones de equivalencia numérica frente a transformers y medidas de velocidad en CPU:

| Métrica | Valor |
|---|---|
| Velocidad de prompt (CPU, Ryzen 9 9950X3D, 12 hilos) | 190–230 tokens/s |
| Velocidad de generación (CPU, mismas condiciones) | 22–27 tokens/s |
| Equivalencia con transformers (f32, 5 prompts) | Token ids idénticos en 4 gráficos con prompt CSV y 1 prompt solo texto |
| Equivalencia Q8_0/f16 vs f32 | 3 de 4 gráficos idénticos; el cuarto difiere en números dentro del mismo ranking; el texto solo diverge en el token 12 |

## Requisitos de hardware

- **VRAM estimada**: el modelo de texto Q8_0 ocupa ~2,08 GB y el proyector f16 ~1,08 GB, totalizando ~3,2 GB de pesos. Con overhead de contexto (hasta 20480 tokens recomendados), se estima un uso de memoria de aproximadamente 4–6 GB en GPU, aunque no se ha verificado en ningún backend de GPU.
- **GPU recomendadas**: no verificadas. Por tamaño, cabría en GPUs consumer con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070), pero el README indica explícitamente que no se ha probado ningún backend CUDA, SYCL ni Metal.
- **CPU**: verificado en AMD Ryzen 9 9950X3D con 12 hilos, con 190–230 tokens/s en prompt y 22–27 tokens/s en generación.
- **Opciones de despliegue**: exclusivamente llama.cpp, y solo con las ramas `cohere-compass-swa-by-order` (commit `86a498882`, recomendada) o `model-cohere-compass` (commit `e3e780c17`) de krickert. No carga en llama.cpp upstream ni en versiones publicadas.
- **Comando de ejecución recomendado**: `llama-server -m North-Micro-Vision-Instruct-Q8_0.gguf --mmproj mmproj-North-Micro-Vision-Instruct-f16.gguf --image-max-tokens 16384 -c 20480`.
- **Latencia y throughput**: solo medidos en CPU; no hay datos de GPU ni de otros servidores.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo que permitan una comparación cuantitativa rigurosa. A continuación se ofrece una comparación estructural con alternativas de tamaño similar en la categoría de modelos multimodales compactos:

| Modelo | Parámetros | Contexto | Licencia | Formato GGUF disponible | Notas |
|---|---|---|---|---|---|
| North Micro Vision Instruct (este) | ~1,95B | Ventana deslizante 4096; configurable a 20480 en llama.cpp | Apache 2.0 | Sí, pero requiere rama no fusionada de llama.cpp | Arquitectura `cohere_compass` no soportada upstream |
| Qwen2.5-VL-3B | ~3B | 32768 tokens | Apache 2.0 | Sí, soporte upstream en llama.cpp | Mayor contexto y soporte estable |
| SmolVLM2-2.2B | ~2,2B | 8192 tokens | Apache 2.0 | Sí, soporte en llama.cpp | Orientado a vídeo e imagen |

La comparación con Qwen2.5-VL-3B y SmolVLM2-2.2B se basa en características estructurales conocidas; no se dispone de resultados de benchmarks del modelo North Micro Vision Instruct para contrastar rendimiento real.

## Limitaciones y advertencias

- **No carga en llama.cpp estándar**: los ficheros usan la arquitectura `cohere_compass`, ausente en llama.cpp upstream. Una versión publicada rechaza los ficheros con un error de arquitectura desconocida. Es imprescindible compilar una de las dos ramas indicadas, ninguna fusionada todavía.
- **Ventana deslizante de 4096 tokens**: el modelo base tiene una ventana deslizante de 4096 tokens. Para procesar páginas completas con 16384 tokens de imagen es necesario configurar el contexto a 20480 tokens en llama.cpp, pero el comportamiento más allá de la ventana deslizante depende de la rama `cohere-compass-swa-by-order`.
- **Límite de tokens de imagen**: el procesador del modelo admite hasta 16384 tokens de imagen. El valor por defecto de llama.cpp (2116) reduce la imagen y produce respuestas distintas a las del modelo original; hay que pasar `--image-max-tokens 16384` explícitamente.
- **Verificación limitada**: solo se ha verificado en CPU con decodificación greedy. No hay verificación en GPU (CUDA, SYCL, Metal), ni frente a otros servidores, ni con conjuntos de prueba amplios.
- **Divergencia en cuantización**: el texto solo diverge del f32 en el token 12, y uno de los cuatro gráficos produce números distintos (aunque en el mismo ranking). Para aplicaciones que requieran exactitud numérica estricta, conviene validar con f32.
- **Riesgo de alucinación**: no se documentan evaluaciones de fidelidad; como todo modelo generativo, puede inventar contenido visual no presente en la imagen.
- **Sesgos**: no se dispone de información sobre sesgos conocidos en la documentación proporcionada.
- **Idiomas**: no se especifican los idiomas soportados; no se puede garantizar un rendimiento adecuado en castellano sin evaluación previa.
- **Licencia**: Apache 2.0 permite uso comercial, pero se debe conservar la atribución y el aviso de licencia. El repositorio GGUF deriva del modelo de Cohere Labs, cuya licencia se mantiene.

## Enlaces

- Repositorio GGUF: https://huggingface.co/pipestream-ai/north-micro-vision-instruct-gguf
- Modelo base: https://huggingface.co/CohereLabs/North-Micro-Vision-Instruct
- Rama recomendada de llama.cpp: https://github.com/krickert/llama.cpp/tree/cohere-compass-swa-by-order (commit `86a498882`)
- Rama alternativa de llama.cpp: https://github.com/krickert/llama.cpp/tree/model-cohere-compass (commit `e3e780c17`)
- llama.cpp upstream: https://github.com/ggerganov/llama.cpp
