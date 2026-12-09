# NeoFlo-AI/NeoFlo-Invoice-Extraction-Qwen2.5-VL-3B-LoRA

## Resumen

NeoFlo-Invoice-Extraction-Qwen2.5-VL-3B-LoRA es un adaptador LoRA publicado por NeoFlo-AI sobre el modelo base Qwen/Qwen2.5-VL-3B-Instruct, un modelo de lenguaje y visión de 3.000 millones de parámetros desarrollado por Alibaba Qwen. El adaptador está especializado en la extracción de información estructurada a partir de facturas, dentro del ámbito de la inteligencia documental (document intelligence). El repositorio contiene únicamente los pesos del adaptador en formato safetensors (0,2 GB), no el modelo completo.

El modelo resuelve el problema de convertir facturas en formato imagen a datos estructurados (campos como emisor, receptor, importes, fechas o líneas de detalle) sin necesidad de reentrenar un VLM completo. Al apoyarse en un modelo base de 3B, el coste de inferencia y de despliegue es bajo en comparación con alternativas de mayor tamaño, lo que lo hace atractivo para pipelines de procesamiento documental de alto volumen.

La relevancia de esta ficha es limitada por la escasez de información pública: el repositorio no registra descargas ni interacciones, la model card es mínima y no se han publicado benchmarks ni detalles del dataset de entrenamiento. La licencia es qwen-research, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un transformer vision-language (Qwen2.5-VL-3B-Instruct) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 3.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, sin confirmar) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | qwen-research (uso no comercial) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye mediante PEFT (LoRA) sobre Qwen2.5-VL-3B-Instruct, un modelo vision-language que combina un codificador visual con un transformer de lenguaje. El adaptador modifica un subconjunto de pesos del modelo base para especializarlo en la tarea de extracción de facturas, manteniendo congelado el resto del modelo. El repositorio solo distribuye los pesos del adaptador, por lo que es necesario cargar el modelo base Qwen/Qwen2.5-VL-3B-Instruct para su uso.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de facturas, el uso de RLHF/DPO ni innovaciones técnicas específicas del adaptador. La model card no documenta hiperparámetros de entrenamiento (rango LoRA, alpha, capas objetivo) ni el procedimiento de anotación de datos.

## Capacidades

- Extracción de información estructurada de facturas en formato imagen (image-text-to-text).
- Procesamiento de documentos con componente visual, apoyado en el codificador de visión del modelo base.
- Generación de texto descriptivo o estructurado a partir de la imagen de una factura.
- Capacidades heredadas del modelo base Qwen2.5-VL-3B-Instruct (no verificadas específicamente para este adaptador).
- Soporte de tool calling y agentes: no documentado para este adaptador.
- Capacidades multilingües: la model card declara únicamente inglés.
- Modo thinking, visión general o audio: no documentado.

## Casos de uso

- Digitalización de facturas de proveedores: el adaptador procesa la imagen de la factura y devuelve los campos clave (número, fecha, importes, NIF) para su volcado en un ERP, reduciendo la introducción manual.
- Automatización de cuentas por pagar: integración en un pipeline que recibe facturas por correo, extrae los datos y los valida contra órdenes de compra, aprovechando el bajo coste de un modelo de 3B para alto volumen.
- Extracción de líneas de detalle: obtención de conceptos, cantidades y precios por línea para conciliación contable, tarea que requiere comprensión de tablas en la imagen.
- Gestión de gastos: procesamiento de tickets y facturas simplificadas en aplicaciones de reembolso, con el adaptador como extractor previo a la revisión humana.
- Enriquecimiento de archivos documentales: indexación de facturas históricas escaneadas para búsqueda posterior por campos estructurados.
- Prototipado rápido de soluciones de inteligencia documental: al ser un adaptador LoRA pequeño (0,2 GB), permite experimentar con un VLM de 3B en entornos con recursos limitados antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica para el adaptador; el modelo base de 3B requiere aproximadamente 6-8 GB en FP16 y menos en cuantizaciones de 8 o 4 bits (estimación general, no confirmada por el autor).
- GPU recomendadas: no documentadas por el autor. Por el tamaño del modelo base, cabría en GPUs consumer como RTX 3060 de 12 GB o superiores en FP16, y en RTX 4090 con margen amplio.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del modelo base de 3B, aunque no está confirmado por el autor.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base con librerías compatibles (transformers + peft). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI con este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeoFlo-Invoice-Extraction-Qwen2.5-VL-3B-LoRA | 3B (base) + adaptador | No disponible | Extraccion de facturas | qwen-research (no comercial) | Hugging Face, 0 descargas |
| Qwen2.5-VL-3B-Instruct (base) | 3B | No disponible en esta ficha | Vision-language general | qwen-research | Hugging Face, ampliamente usado |
| Alternativas de extraccion documental | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar con otros adaptadores especializados en extracción de facturas.

## Limitaciones y advertencias

- La licencia qwen-research restringe el uso comercial; es imprescindible revisar los términos del modelo base antes de cualquier despliegue en producción.
- El adaptador solo se distribuye como pesos LoRA; requiere descargar y cargar el modelo base Qwen2.5-VL-3B-Instruct.
- La model card declara únicamente inglés, lo que limita su uso con facturas en castellano u otros idiomas sin validación adicional.
- No hay información sobre el dataset de entrenamiento, por lo que se desconoce la cobertura de formatos de factura, países o tipos de documento.
- Riesgo de alucinación inherente a los modelos generativos: los campos extraídos deben validarse contra reglas de negocio antes de su uso contable.
- Sin benchmarks ni métricas de precisión publicadas; no se puede evaluar su fiabilidad frente a alternativas.
- Repositorio sin descargas ni interacciones: no hay evidencia de uso en producción ni de mantenimiento activo.
- Sesgos conocidos: no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/NeoFlo-AI/NeoFlo-Invoice-Extraction-Qwen2.5-VL-3B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE
