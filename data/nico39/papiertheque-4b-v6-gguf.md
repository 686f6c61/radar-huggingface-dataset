# Nico39/papiertheque-4b-v6-GGUF

## Resumen

Papierthèque 4B (v6) GGUF es un ajuste fino (fine-tuning) mediante LoRA del modelo Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario Nico39 bajo licencia Apache 2.0. Su propósito es muy concreto: leer el texto extraído de documentos administrativos franceses (facturas, extractos bancarios, avisos de impuestos, nóminas) y devolver una respuesta estructurada en JSON con campos como categoría, emisor, fecha, importe con IVA incluido y objeto del documento. Está pensado para integrarse en la aplicación local Papierthèque, que clasifica y renombra automáticamente este tipo de documentos.

El modelo se distribuye únicamente en formato GGUF cuantizado en Q4_K_M (unos 2,5 GB), listo para ejecutarse con Ollama o llama.cpp en equipos con 8 GB de memoria o más, sin enviar ningún documento a servicios en la nube. La relevancia actual reside en su enfoque de privacidad por diseño: un modelo pequeño (4.022.468.096 parámetros) especializado en una tarea de extracción estructurada en francés, ejecutable en hardware de consumo.

Al tratarse de un checkpoint muy especializado y con escaso respaldo comunitario (5 descargas, 0 likes en el momento de la consulta), debe evaluarse como un componente de la aplicación Papierthèque más que como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507); el detalle interno no se especifica en la model card |
| Parametros totales | 4.022.468.096 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (generada con llama.cpp); el repositorio contiene la variante GGUF Q4_K_M |
| Idiomas soportados | Frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Ollama / llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer de 4.022 millones de parámetros con licencia Apache 2.0. Sobre esa base se aplicó un ajuste fino LoRA durante 1,5 épocas utilizando exclusivamente documentos sintéticos generados por programa, sin documentos reales, y con control de solapamiento frente a los documentos de test. El checkpoint final se seleccionó midiendo el rendimiento por tarea. Posteriormente se fusionaron los pesos y se comprimió a Q4_K_M con llama.cpp.

La model card no detalla hiperparámetros del LoRA (rango, alpha, tasa de aprendizaje), la composición exacta del dataset sintético, ni si se emplearon técnicas de RLHF o DPO adicionales. Tampoco se documenta ninguna innovación técnica específica más allá del propio proceso de ajuste y cuantización.

## Capacidades

- Generación de texto conversacional en francés, heredada del modelo base.
- Clasificación de documentos administrativos franceses en categorías predefinidas.
- Extracción estructurada de campos: emisor, fecha, importe TTC y objeto del documento.
- Salida en formato JSON, pensada para ser consumida por la aplicación Papierthèque.
- Ejecución local mediante Ollama o llama.cpp, sin conexión a servicios externos.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Clasificación automática de documentos administrativos: la aplicación Papierthèque envía el texto extraído de una factura o un aviso de impuestos y el modelo devuelve la categoría y los campos estructurados en JSON, lo que permite archivar y renombrar el documento sin intervención manual.
- Renombrado automático de archivos: a partir de los campos devueltos (fecha, emisor, importe), la aplicación construye nombres de archivo coherentes y ordenados.
- Procesamiento local con privacidad reforzada: al ejecutarse en el equipo del usuario con Ollama, ningún documento administrativo sensible sale de la máquina, lo que encaja con requisitos de confidencialidad.
- Extracción de importes y fechas para contabilidad personal: el campo de importe TTC y la fecha permiten alimentar hojas de cálculo o herramientas de finanzas personales.
- Filtrado y organización de buzones de correo o carpetas de documentos: el modelo puede procesar lotes de textos extraídos y devolver la categoría de cada uno para su enrutado.
- Prototipado de pipelines de extracción documental en francés: sirve como base para desarrolladores que quieran partir de un modelo ya ajustado a una tarea concreta y ampliarlo con sus propias categorías.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que el checkpoint se seleccionó "par mesure par tâche" (midiendo por tarea), sin ofrecer cifras concretas de precisión, exactitud de campos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB para la cuantización Q4_K_M incluida en el repositorio; el modelo base en precisión completa requeriría del orden de 8 GB.
- GPU recomendadas: no se especifican; por tamaño, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores con 8 GB o más de VRAM.
- Cabe en GPU de consumo: sí, con 8 GB de memoria o más, según indica la propia model card ("machines de 8 Go de mémoire et plus").
- Opciones de despliegue: Ollama (`ollama pull hf.co/Nico39/papiertheque-4b-v6-GGUF:Q4_K_M`) y llama.cpp; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints tipo API.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Papierthèque 4B (v6) GGUF | 4.022 M | No disponible | Clasificación de documentos administrativos franceses, salida JSON | Apache 2.0 | GGUF en Hugging Face (5 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 | 4.022 M | No disponible en esta ficha | Modelo generalista multilingüe | Apache 2.0 | Ampliamente disponible |
| Otros modelos de extracción documental en francés | No disponible | No disponible | No disponible | No disponible | No disponible |

El único comparable claro es el propio modelo base Qwen3-4B-Instruct-2507: Papierthèque 4B añade especialización en extracción de campos de documentos administrativos franceses con salida JSON, a costa de un alcance mucho más restringido y de una comunidad prácticamente inexistente. No se dispone de datos de rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La model card advierte explícitamente de que, fuera de la aplicación Papierthèque y de sus propias instrucciones, las respuestas del modelo no están garantizadas.
- Entrenado solo con documentos sintéticos generados por programa, lo que puede provocar un rendimiento inferior ante documentos reales con formatos, ruido OCR o variaciones no representadas.
- Solo soporta francés; no se documenta capacidad multilingüe.
- Riesgo de alucinación en la extracción de campos: al no publicarse métricas de exactitud, no hay evidencia cuantitativa de fiabilidad en producción.
- Licencia Apache 2.0 permite uso comercial, pero el fichero LICENSE corresponde al modelo base Qwen3-4B-Instruct-2507 y las modificaciones (LoRA, fusión y cuantización) deben atribuirse correctamente.
- Longitud de contexto no documentada, lo que impide planificar el procesamiento de documentos extensos.
- Repositorio con muy poca tracción (5 descargas, 0 likes): sin mantenimiento ni soporte comunitario demostrado.
- No se documentan sesgos conocidos ni evaluación de robustez.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nico39/papiertheque-4b-v6-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
