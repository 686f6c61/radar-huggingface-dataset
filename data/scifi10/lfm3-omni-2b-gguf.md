# scifi10/LFM3-Omni-2B-GGUF

## Resumen

LFM3-Omni-2B es un modelo multimodal (texto e imagen) de 1.728.801.600 parámetros desarrollado por Liquid AI, distribuido aquí como espejo no oficial en formato GGUF cuantizado Q4_K_M por el usuario scifi10. El repositorio replica los ficheros `LFM3-Omni-2B-Q4_K_M.gguf` y `mmproj-LFM3-Omni-2B-Q4_K_M.gguf` del repositorio original `LiquidAI/LFM3-Omni-2B-GGUF`, en la revisión `d508b88f08a5b4286f2d2805a6a8d69a0ff44c72`, y se mantiene como fuente de aprovisionamiento del almacenamiento local de modelos de la aplicación Nevail.

El modelo pertenece a la familia LFM3 (Liquid Foundation Models, tercera generación) de Liquid AI, diseñada para ejecución local en dispositivos con recursos limitados. Su tamaño de aproximadamente 1,7 mil millones de parámetros lo sitúa en la categoría de modelos pequeños capaces de correr en GPU de consumo, y el formato GGUF con un fichero `mmproj` separado indica soporte de entrada visual a través de un proyector multimodal en llama.cpp.

La relevancia de este repositorio es doble: por un lado, ofrece una vía práctica de obtener los pesos cuantizados para inferencia local con llama.cpp; por otro, su carácter de espejo implica que la información técnica detallada (arquitectura exacta, datos de entrenamiento, benchmarks) debe consultarse en la model card del repositorio original de Liquid AI, no en este. La licencia es la LFM Open License v1.0, con restricciones para uso comercial según el umbral descrito en su sección 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia LFM3 de Liquid AI; multimodal texto-imagen con proyector mmproj) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp), con fichero mmproj separado para vision |
| Tamano del repositorio | 1,4 GB |
| Revision upstream | d508b88f08a5b4286f2d2805a6a8d69a0ff44c72 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna en la información proporcionada. El repositorio es un espejo de pesos cuantizados, no una model card técnica del modelo base, por lo que no se detallan el tipo de transformer, el mecanismo de atención, la composición del dataset ni si hubo fases de RLHF o DPO. La presencia de un fichero `mmproj-LFM3-Omni-2B-Q4_K_M.gguf` confirma una arquitectura multimodal con un proyector que alinea representaciones visuales con el espacio del modelo de lenguaje, tal como se implementa habitualmente en llama.cpp para modelos visión-lenguaje.

El nombre "Omni" sugiere capacidades multimodales amplias, pero no se especifica en la información disponible si incluye audio además de imagen. El tamaño de 1,7 mil millones de parámetros y la cuantización Q4_K_M apuntan a un diseño orientado a inferencia en hardware modesto, coherente con la línea de Liquid AI de modelos eficientes para dispositivo. Cualquier detalle sobre innovaciones técnicas (atención lineal, decodificación especulativa, etc.) debe verificarse en el repositorio original de Liquid AI.

## Capacidades

- Generación de texto conversacional: el tag `conversational` y el pipeline de chat indican uso previsto para diálogo multi-turno.
- Entrada multimodal de imagen: el fichero `mmproj` habilita el procesamiento de imágenes junto a texto en llama.cpp.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede servirse a través de la infraestructura de inferencia de Hugging Face.
- Ejecución local con llama.cpp: el formato GGUF permite inferencia en CPU y GPU sin dependencias de frameworks pesados.
- Capacidades de tool calling, agentes, matemáticas o código: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles.

## Casos de uso

- Asistente conversacional local en escritorio: al ser un GGUF de 1,7 B parámetros en Q4_K_M, puede desplegarse en un portátil con GPU integrada o CPU para un chatbot de uso personal sin conexión, con la ventana de contexto que determine el modelo base.
- Descripción de imágenes en aplicaciones de accesibilidad: el proyector multimodal permite generar texto descriptivo a partir de capturas o fotos, integrándose en herramientas que necesiten alt-text automático en local.
- Procesamiento de documentos escaneados: combinando entrada de imagen y salida de texto, puede extraer y resumir contenido de facturas, formularios o capturas, siempre que la calidad del OCR implícito sea suficiente para el caso.
- Prototipado de aplicaciones multimodales: sirve como modelo de referencia para desarrolladores que quieran validar pipelines de visión-lenguaje con llama.cpp antes de escalar a modelos mayores.
- Filtrado y moderación de contenido visual: clasificación y descripción de imágenes en flujos de moderación con requisitos de privacidad, al ejecutarse íntegramente en local sin enviar datos a la nube.
- Provisión para aplicaciones de escritorio: el propio repositorio se mantiene como fuente de aprovisionamiento para el almacenamiento local de modelos de la aplicación Nevail, lo que ilustra su uso como dependencia empaquetada en un producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 1,73 B parámetros en Q4_K_M (aproximadamente 4,5 bits por peso), los pesos ocupan en torno a 1 GB; sumando el proyector multimodal y el contexto, se estima un uso de 1,5 a 2,5 GB de VRAM según longitud de contexto.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; tarjetas como RTX 3050, RTX 4060, RTX 4090 o superiores funcionan sin problema. También es viable en GPU integradas con memoria unificada.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU de consumo actuales y en muchos portátiles.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (tras importar el GGUF), servidores compatibles con la API de llama.cpp y la infraestructura de endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B (este) | 1,73 B | no disponible | Sí (imagen) | LFM Open License v1.0 | GGUF en este espejo |
| Qwen2-VL-2B | 2,2 B | no disponible en esta ficha | Sí (imagen y vídeo) | Apache 2.0 | GGUF y safetensors oficiales |
| SmolVLM-2B | 2,2 B | no disponible en esta ficha | Sí (imagen) | Apache 2.0 | GGUF y safetensors oficiales |
| Gemma 3 4B | 4 B | no disponible en esta ficha | Sí (imagen) | Gemma Terms | GGUF y safetensors oficiales |

La comparación se limita a tamaño y modalidad porque no hay datos de benchmarks ni de contexto para el modelo de este repositorio. Frente a alternativas como Qwen2-VL-2B o SmolVLM-2B, la diferencia principal es la licencia: la LFM Open License v1.0 impone un umbral de uso comercial que las licencias Apache 2.0 no tienen, lo que puede ser determinante en producción.

## Limitaciones y advertencias

- Es un espejo no oficial: la autoridad sobre el modelo y su licencia recae en Liquid AI; conviene verificar la integridad de los ficheros contra el repositorio original.
- Licencia restrictiva: la LFM Open License v1.0 condiciona el uso comercial al umbral de la sección 5; es obligatorio revisar el texto completo antes de desplegar en producto.
- Sin datos de benchmarks, contexto ni idiomas: no es posible evaluar su calidad relativa frente a alternativas sin consultar el repositorio original.
- Riesgo de alucinación: inherente a modelos de este tamaño; en tareas de descripción de imágenes puede inventar detalles no presentes.
- Capacidad multimodal limitada por el tamaño: 1,7 B parámetros restringen la precisión en OCR, razonamiento visual complejo y matemáticas.
- Sin garantías de mantenimiento: el repositorio tiene cero descargas y cero likes en el momento de la consulta, y su función es servir a una aplicación concreta (Nevail), no a un público general.
- Idiomas no declarados: no se puede asumir un rendimiento uniforme en castellano sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/scifi10/LFM3-Omni-2B-GGUF
- Repositorio original de Liquid AI (referenciado): https://huggingface.co/LiquidAI/LFM3-Omni-2B-GGUF
- Revisión upstream de los pesos: d508b88f08a5b4286f2d2805a6a8d69a0ff44c72
- Licencia LFM Open License v1.0: incluida en el fichero LICENSE del repositorio
- llama.cpp: https://github.com/ggml-org/llama.cpp
