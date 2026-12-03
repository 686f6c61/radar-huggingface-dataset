# treesoft-si/josie-3-0.8b-gguf

## Resumen

JOSIE-3-0.8B-OSS GGUF es la versión cuantizada en formato GGUF de JOSIE-3-0.8B-OSS, un modelo compacto de visión y lenguaje desarrollado por Gökdeniz Gülmez (publicado bajo la organización josie-labs) y convertido a GGUF por treesoft-si. Está construido sobre la arquitectura Qwen3.5 y acepta entradas de imagen y texto, devolviendo respuestas conversacionales. Con 772.845.888 parámetros reales, se posiciona como un checkpoint de bolsillo pensado para inferencia local en hardware modesto.

El paquete incluye cinco variantes del modelo de lenguaje (Q4_K_M, Q5_K_M, Q6_K, Q8_0 y BF16) más un proyector de visión compartido en F16 que debe cargarse junto al modelo de lenguaje para procesar imágenes. La conversión se realizó con llama.cpp b12870 y se validó con pruebas CUDA en una RTX 5060 Ti con contexto de 4.096 tokens.

Su relevancia radica en la combinación de tamaño reducido, licencia Apache 2.0 y soporte multimodal dentro del ecosistema llama.cpp, lo que permite desplegar un modelo visión-lenguaje en una GPU de consumo o incluso en CPU. Ahora bien, el propio autor advierte de que es un checkpoint compacto con calidad limitada y propenso a errores en tareas básicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 con codificador y proyector de visión (vision-language) |
| Parametros totales | 772.845.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No especificada en la información disponible; los ejemplos de uso emplean 4.096 tokens |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16; proyector de visión en F16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.5 adaptada a modalidad visión-lenguaje: un modelo de lenguaje transformer combinado con un codificador visual y un proyector que traduce las representaciones de imagen al espacio del modelo de lenguaje. La conversión a GGUF conserva la plantilla de chat original del checkpoint fuente y separa el proyector de visión en un archivo independiente (`mmproj-JOSIE-3-0.8B-OSS-F16.gguf`, 205 MB) que se carga junto al modelo de lenguaje.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. Del mismo modo, no se documentan innovaciones técnicas específicas más allá de las inherentes a la familia Qwen3.5. La conversión se realizó a partir de la revisión `ee2d7c138173914a38c8a19822737c34dd22d1fa` del checkpoint original, generando primero un GGUF BF16 y derivando de él las cuatro cuantizaciones enteras mediante `llama-quantize`.

## Capacidades

- Generación de texto conversacional en inglés.
- Comprensión de imágenes y respuesta a preguntas sobre ellas (image-text-to-text) mediante el proyector de visión.
- Descripción de imágenes y tareas básicas de reconocimiento visual (el autor valida la identificación de colores en imágenes sintéticas).
- Modo de razonamiento configurable (`--reasoning off` / `enable_thinking`), heredado de la plantilla Qwen3.5.
- Compatibilidad con la API de chat completions de llama.cpp, incluyendo partes de contenido `image_url` con imágenes en base64.
- Despliegue local en GPU o CPU dentro del ecosistema llama.cpp.

## Casos de uso

- Asistente conversacional local de bajo coste: el modelo puede mantener diálogos multi-turno en inglés con un consumo de memoria muy reducido, adecuado para prototipos y entornos de escritorio sin GPU dedicada.
- Descripción automática de imágenes en pipelines ligeros: cargando el proyector F16 junto al modelo de lenguaje, se pueden generar pies de foto o resúmenes visuales en lote mediante `llama-server` y la API de chat completions.
- Pruebas de concepto de aplicaciones visión-lenguaje: sirve para validar arquitecturas multimodales y flujos de integración antes de migrar a modelos mayores, gracias a su reducido tamaño de descarga (547 MB en Q4_K_M).
- Clasificación y etiquetado asistido de imágenes: preguntas dirigidas sobre el contenido visual (color, presencia de objetos simples) en herramientas internas de catalogación.
- Educación y demostraciones: ejemplo práctico de cuantización GGUF y despliegue multimodal con llama.cpp en talleres o material docente.
- Inferencia en CPU o dispositivos de borde: con `-ngl 0` el modelo funciona íntegramente en CPU, lo que permite integrarlo en entornos sin acelerador gráfico.
- Backend compatible con endpoints: la etiqueta `endpoints_compatible` sugiere su uso tras una API compatible con OpenAI para aplicaciones cliente ligeras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente documenta pruebas de humo (smoke tests) en una RTX 5060 Ti con contexto de 4.096 tokens, en las que las cinco variantes generaron una respuesta de texto corta e identificaron el color de una imagen sintética. Como muestra cualitativa, con temperatura 0 y razonamiento desactivado, la variante Q5_K_M respondió correctamente a una pregunta sobre las fases de la Luna, pero contestó `2` a `2 + 2`.

## Requisitos de hardware

- VRAM estimada para el modelo de lenguaje: aproximadamente 0,6 GB en Q4_K_M, 0,65 GB en Q5_K_M, 0,7 GB en Q6_K, 0,9 GB en Q8_0 y 1,6 GB en BF16 (tamaños en disco; el consumo en ejecución crece con el contexto).
- Proyector de visión: 205 MB adicionales en F16 cuando se procesan imágenes.
- GPU validadas por el autor: RTX 5060 Ti con offload completo de capas (`-ngl all`) y uso de CUDA por parte del proyector.
- Cabe holgadamente en cualquier GPU de consumo con 4 GB o más de VRAM; también es viable en CPU con `-ngl 0`.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) en la versión b12870 o superior con soporte Qwen3.5; no se documentan integraciones con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JOSIE-3-0.8B-OSS GGUF | 772,8 M | No disponible (ejemplos a 4.096) | Texto + imagen | Apache 2.0 | GGUF en Hugging Face |
| Modelos Qwen3.5 pequeños (familia base) | No disponible | No disponible | Texto (la familia base) | No disponible | No disponible |
| Alternativas visión-lenguaje sub-1B | No disponible | No disponible | Texto + imagen | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Modelo compacto con calidad limitada: el autor reconoce respuestas incorrectas o incompletas; el fallo documentado en aritmética básica (`2 + 2`) evidencia escasa fiabilidad en razonamiento.
- La comprensión de imágenes y la calidad de salida varían según la entrada y el nivel de cuantización.
- Soporte exclusivo de inglés; no se documentan capacidades multilingües.
- Riesgo de alucinación inherente a modelos pequeños, agravado en tareas de razonamiento y matemáticas.
- La longitud de contexto no está especificada; los ejemplos oficiales usan 4.096 tokens, y ampliarla incrementa el consumo de memoria.
- Requiere una build de llama.cpp con soporte Qwen3.5 (b12870 o superior); versiones anteriores pueden no cargar el modelo.
- Para prompts de imagen es obligatorio descargar y cargar el proyector `mmproj` F16 por separado.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar la model card del checkpoint original para detalles de atribución y limitaciones de entrenamiento.
- No apto para producción crítica sin evaluación previa en el dominio concreto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/treesoft-si/josie-3-0.8b-gguf
- Modelo base: https://huggingface.co/josie-labs/JOSIE-3-0.8B-OSS
- Revisión del checkpoint fuente: https://huggingface.co/josie-labs/JOSIE-3-0.8B-OSS/tree/ee2d7c138173914a38c8a19822737c34dd22d1fa
- Release de llama.cpp con soporte Qwen3.5: https://github.com/ggml-org/llama.cpp/releases/tag/b12870
- Documentación multimodal de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/b12870/docs/multimodal.md
- Licencia Apache 2.0: https://huggingface.co/treesoft-si/josie-3-0.8b-gguf/blob/main/LICENSE
