# Nico39/papiertheque-4b-v8-GGUF

## Resumen

Papierthèque 4B v8 (GGUF) es un modelo de vision-lenguaje de 4.326 millones de parámetros desarrollado por Nico39 como ajuste fino de Qwen/Qwen3.5-4B, orientado a la lectura y clasificación de documentos franceses (facturas, recibos, cartas, certificados, extractos bancarios). El modelo recibe una o dos páginas como imagen y devuelve un JSON estructurado con título, fecha, emisor, importe, conceptos, objeto y categoría elegida de una lista proporcionada por el usuario. Forma parte de la aplicación Papierthèque, que renombra y archiva documentos localmente en el ordenador del usuario sin enviar datos a la nube.

La relevancia de este lanzamiento radica en su enfoque de privacidad y despliegue local: se distribuye en cuantización Q4_K_M (2,8 GB) junto con un proyector visual en FP16 (0,7 GB), y funciona con Ollama 0.30 o superior con un consumo máximo de 5,6 GB de memoria durante la lectura de una página con contexto de 12.288 tokens. El entrenamiento se realizó mediante LoRA de rango 16 sobre 6.801 ejemplos completamente sintéticos (páginas generadas por programa con nombres, direcciones e importes inventados), sin emplear documentos reales.

No es un asistente conversacional general: está especializado en tareas concretas de la aplicación (lectura de imagen, análisis de texto sin imagen, selección de artículo principal, resúmenes breves de wiki personal y detección de contenido sensible) y responde directamente sin etiquetas think visibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + proyector visual), base Qwen3.5-4B con ajuste LoRA |
| Parametros totales | 4.326.350.848 (4,33 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12.288 tokens (configuracion de referencia en la aplicacion); longitud maxima nativa no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje en GGUF); proyector visual en F16 |
| Idiomas soportados | Frances (fr) |
| Licencia | Apache 2.0 (Copyright 2026 Alibaba Cloud) |
| Formato de pesos | GGUF (Ollama-compatible) |
| Modalidad de entrada | Imagen + texto (image-text-to-text), 1-2 paginas por consulta |
| Tamano del repositorio | 3,5 GB |
| Tamano de ficheros | Modelo Q4_K_M: 2,8 GB; proyector mmproj F16: 0,7 GB |
| Resolucion de imagen de entrenamiento | Primera pagina: 1.500 px lado mayor; segunda pagina: 1.100 px lado mayor |
| Fecha de creacion | 2026-12-28 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B de Alibaba Cloud, un transformer multimodal de 4.326 millones de parámetros. Sobre ese modelo base se aplicó un ajuste fino mediante LoRA de rango 16, manteniendo los pesos originales congelados, seguido de fusión de adaptadores, conversión al formato GGUF y compresión a Q4_K_M. El repositorio incluye además un proyector visual independiente en F16 (`mmproj-papiertheque-4b-v8-f16.gguf`) necesario para la lectura de imágenes, al estilo de los modelos vision de llama.cpp/Ollama.

Los datos de entrenamiento consisten en 6.801 ejemplos íntegramente fabricados: páginas dibujadas por programa con nombres, direcciones e importes inventados, sin ningún documento real. No se menciona en la información disponible el uso de RLHF o DPO. El modelo aprendió las tareas específicas de la aplicación junto con sus consignas, y está entrenado para responder de forma directa sin mostrar razonamiento (etiquetas think desactivadas mediante `think: false`).

## Capacidades

- Lectura de imagen de documentos: a partir de una o dos páginas, devuelve JSON con título, fecha, emisor, importe, artículos, objeto y categoría seleccionada de una lista proporcionada por el usuario.
- Clasificación y etiquetado documental dentro de un conjunto de categorías definido por el usuario.
- Análisis de texto sin imagen: tareas de la aplicación como análisis de un documento en formato texto.
- Selección del artículo principal de una factura.
- Resúmenes breves de un wiki personal.
- Detección de contenidos sensibles en documentos.
- Generación de nombres de archivadores/clasificadores (benchmark propio de 65 casos: 97,7/100 en la v8).
- Salida estructurada en JSON de forma fiable (la propia aplicación usa `"format": "json"` en Ollama).
- Multilingüismo: solo francés; no hay resultados anunciados para otras lenguas.
- No es un asistente conversacional multiturno ni un agente autónomo; está especializado en tareas puntuales con instrucciones de la aplicación.

## Casos de uso

- Archivado automático de documentos personales en local: integrado en la aplicación Papierthèque, lee la imagen de una factura, recibo o carta y devuelve un JSON con título, fecha, emisor, importe y categoría para renombrar y clasificar el fichero sin salida a Internet. Es adecuado porque toda la inferencia se hace en local con 5,6 GB de memoria máximo y el modelo está entrenado específicamente para ese flujo.
- Extracción estructurada de facturas y tickets: para pipelines contables, se envía la página como imagen y se obtiene un JSON con importe, fecha, emisor y artículos. Es adecuado porque la v8 logra un 82 % de nombres completamente correctos sobre 97 documentos no vistos leyendo únicamente la imagen.
- Clasificación de correspondencia entrante (association, organismos públicos, documentos ficticios): el modelo elige la categoría en el conjunto ofrecido por el usuario, útil en aplicaciones de gestión documental personal y de pequeñas asociaciones.
- Resúmenes breves de una wiki personal: con 96,7/100 en la prueba propia sobre 60 casos, es adecuado para generar descripciones cortas y consistentes de entradas internas sin salir a servicios externos.
- Detección de contenido sensible antes de archivar o compartir: el modelo marca documentos con información sensible para revisión humana, como paso previo en flujos de gestión documental.
- Asistencia a pequeñas empresas y autónomos con datos privados: dado que no envía datos a la nube y la licencia es Apache 2.0, encaja en entornos regulados donde los documentos no pueden salir del equipo del usuario.
- Selección del artículo principal en facturas: en sistemas de conciliación o revisión de gastos, indicar cuál es el concepto principal de una factura a partir de la imagen, con controles humanos en el resultado.

## Benchmarks y rendimiento

Métricas publicadas por el autor sobre documentos no vistos durante el entrenamiento (diciembre de 2026, GGUF Q4_K_M para ambas versiones, Ollama 0.40, temperatura 0). Un nombre se considera correcto si lo son simultáneamente fecha, emisor, importe, objeto y categoría. El autor indica una marge de aproximadamente 10 puntos.

| Medida | Version 6 | Version 8 |
|---|---|---|
| Nombres completamente correctos (97 documentos; v6 lee texto en la app; v8 lee solo imagen) | 26 % | 82 % |
| Los mismos dentro de la aplicacion Papierthèque (con reglas y controles) | 26 % | 67 % |
| Analisis de documento por texto solo (150 casos fabricados, nota sobre 100) | 96,8 | 80,7 |
| Resumenes de wiki (60 casos fabricados, nota sobre 100) | 96,7 | 96,7 |
| Nombres de clasificadores (65 casos fabricados, nota sobre 100) | 100 | 97,7 |

No se han publicado resultado de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el autor reporta 5,6 GB de memoria máxima durante la lectura de una página con contexto de 12.288 tokens (255 documentos, Mac Apple Silicon). Estimación somera: modelo Q4_K_M (2,8 GB) + proyector visual F16 (0,7 GB) + caché KV con contexto largo, lo que sitúa el mínimo práctico alrededor de 5-6 GB.
- GPU recomendadas: no listadas explícitamente por el autor. Por tamaño, cabe en GPUs consumer con 6-8 GB de VRAM o más (por ejemplo RTX 4060 Ti, RTX 3060 de 12 GB, RTX 4070, RTX 4090) y en equipos Apple Silicon con 8 GB o más de memoria unificada.
- Cabe en GPU consumer: sí, con al menos ~6 GB libres para el conjunto modelo + visión + contexto de 12k tokens.
- Opciones de despliegue: Ollama 0.30 o superior (vía `ollama pull hf.co/Nico39/papiertheque-4b-v8-GGUF:Q4_K_M`); llama.cpp por ser GGUF; el formato GGUF con `mmproj` permite uso con `llama-cpp-python` o `llama-server`. No se documenta vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor indica que una página ocupa entre 1.000 y 2.000 tokens (de texto o imagen) y recomienda 12.288 de contexto.

## Comparativa con modelos similares

Comparativa con modelos de la misma categoría (pequeños VLM de lectura documental) a partir de datos públicos básicos. Los datos del resto de modelos no están en la información proporcionada; se indican los parámetros conocidos y se marcan "no disponible" donde procede.

| Modelo | Parametros | Contexto | Lectura de documentos franceses | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Papierthèque 4B v8 (este modelo) | 4,33 B | 12.288 tokens | Especializado en frances; 82 % nombres correctos sobre 97 documentos | Apache 2.0 | GGUF + Ollama |
| Qwen/Qwen3.5-4B (base) | 4,33 B | no disponible en la info | No es especializado; sin benchmarks disponibles aquí | Apache 2.0 | HF oficial |
| Otros pequenos VLM (p. ej. Qwen2.5-VL-3B, MiniCPM-V): no evaluados en esta ficha | no disponible | no disponible | no disponible | no disponible | no disponible |

En la información proporcionada no hay comparativas con modelos concretos de la misma categoría (documentos franceses); solo se compara con la versión 6 del mismo modelo.

## Limitaciones y advertencias

- Riesgo de alucinación: el autor advierte de que el modelo puede equivocarse y producir una respuesta aparentemente normal; cualquier acción debe verificarse antes de ejecutarse.
- Precisión de extracción: en las pruebas propias sobre 97 documentos no vistos, el 82 % de los nombres son completamente correctos leyendo solo la imagen, con una marge indicada de ±10 puntos, y baja al 67 % en la aplicación con reglas y controles.
- Lectura de texto: empeora respecto a la versión 6 al leer solo texto (80,7 frente a 96,8 sobre 100 en el set de prueba). El autor recomienda pasar la imagen de la página en lugar de solo el texto extraído; confunde a menudo bonos de pedido o confirmaciones de pedido con facturas.
- Idioma y dominio: entrenado principalmente con documentos franceses impresos; no hay resultados anunciados para otros idiomas ni para escritura manuscrita.
- Extensión: solo admite una o dos páginas por consulta.
- Uso prohibido o no recomendado: no está pensado para decidir solo; no es apto para contabilidad, asesoramiento jurídico, médico o fiscal sin supervisión humana.
- Inyección de prompt: el texto de un documento puede contener instrucciones falsas; nunca dejar que el modelo desencadene acciones de forma autónoma.
- Licencia: Apache 2.0, permisiva para uso comercial; obsérvese el `LICENSE` del modelo base (Copyright 2026 Alibaba Cloud).
- Configuración: no pasar un esquema JSON en la lectura de imagen, porque Ollama puede reordenar los campos alfabéticamente y el modelo, entrenado con otro orden, falla; usar `"format": "json"` y `think: false`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nico39/papiertheque-4b-v8-GGUF
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Descarga en Ollama: `ollama pull hf.co/Nico39/papiertheque-4b-v8-GGUF:Q4_K_M`
- Papers, blogs, repos o demos adicionales: no disponibles en la informacion proporcionada.
