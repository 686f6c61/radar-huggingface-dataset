# pratyayroy/Cyclops-Parse-v0.1

## Resumen
Cyclops-Parse-v0.1 es un modelo multimodal de tipo image-text-to-text, ajustado a partir de nvidia/Nemotron-3.5-Parse, orientado al análisis jerárquico de documentos (document parsing y document hierarchy). Lo publica el usuario pratyayroy en Hugging Face y se presenta como fine-tune del modelo base de NVIDIA, con arquitectura declarada como nemotron_parse y pesos en formato safetensors.

El caso de uso principal es convertir documentos en representaciones estructuradas, incluyendo el establecimiento de jerarquía entre secciones, el análisis de layout y el tratamiento de formatos como DOCX. El modelo declara compatibilidad con inferencia conversacional y despliegue con vLLM, y requiere código personalizado (custom_code), lo que condiciona su integración en pipelines.

El repositorio tiene un tamaño de 6,2 GB y contiene 750.965.649 parámetros de pesos según los metadatos del Hub. La licencia es openmdw-1.1 y el acceso está restringido (gated): es necesario aceptar las condiciones en la página del modelo antes de descargarlo. El modelo se creó el 15 de diciembre de 2026 y se actualizó el 18 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_parse (transformer multimodal image-text-to-text; detalles internos no disponibles) |
| Parametros totales | 750.965.649 (según metadatos de pesos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se enumeran cuantizaciones publicadas; pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (con custom_code y pipeline image-text-to-text) |

## Arquitectura y entrenamiento
El modelo se identifica con la arquitectura `nemotron_parse`, derivada de `nvidia/Nemotron-3.5-Parse`. El pipeline declarado es `image-text-to-text`, por lo que procesa imágenes (páginas o fragmentos de documento) junto con texto y genera texto, en un formato conversacional. Incorpora `custom_code`, es decir, requiere cargar código propio del repositorio en lugar de una configuración estándar de transformers.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni técnicas específicas de atención o decodificación. Los tags indican que es un fine-tune del modelo base y que está orientado a document parsing, document hierarchy, docx y layout. No se documentan innovaciones técnicas destacables en la información disponible.

## Capacidades
- Análisis de documentos con imagen y texto como entrada (image-text-to-text), orientado a extracción de contenido estructurado.
- Detección y establecimiento de jerarquía documental (document hierarchy), incluyendo niveles de sección y estructura.
- Análisis de layout de página.
- Tratamiento de documentos en formato DOCX, según los tags del repositorio.
- Uso conversacional (tag `conversational`), con soporte de interacción multi-turno en la medida en que la arquitectura lo permita.
- Compatibilidad declarada con vLLM para inferencia de alto rendimiento.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión genérica más allá del parsing, audio o modo de razonamiento explícito.

## Casos de uso
- Digitalización de facturas y albaranes: el modelo recibe la imagen de la página y devuelve una representación estructurada de campos y secciones; su foco en layout y jerarquía permite conservar la organización del documento original.
- Extracción de estructura de contratos y documentos legales: se usaría para identificar títulos, cláusulas y subapartados, aprovechando la capacidad de document hierarchy para construir un árbol de secciones.
- Ingesta de documentación técnica y manuales: el modelo convierte páginas escaneadas o DOCX en texto jerarquizado, adecuado para alimentar bases de conocimiento o índices de búsqueda.
- Procesamiento de informes financieros y memorias anuales: permite separar tablas, epígrafes y notas al pie mediante el análisis de layout y la salida estructurada.
- Preprocesado de expedientes administrativos: se integraría en un pipeline que clasifica y segmenta documentos antes de un paso de extracción de entidades o de revisión humana.
- Extracción de contenido de publicaciones científicas: con la detección de jerarquía se pueden recuperar título, autores, secciones y referencias en un entorno de revisión sistemática.
- Despliegue en servicios de parsing bajo demanda: la compatibilidad con vLLM permite servir el modelo en un endpoint de inferencia para procesos batch o interactivos de conversión documental.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo tiene 750.965.649 parámetros; en precisión completa (FP16/BF16) los pesos ocupan aproximadamente 1,5 GB, más el overhead de memoria del procesador de imagen y del código personalizado. Con cuantización de 8 bits se situaría en torno a 0,75-1 GB de pesos, y en 4 bits en torno a 0,4-0,6 GB, sin contar activaciones ni caché.
- GPU recomendadas: no hay recomendaciones oficiales publicadas. Por tamaño, es viable en GPU de consumo con al menos 8 GB de VRAM; para mayor throughput y soporte de vLLM se recomiendan GPU de centro de datos como A100, H100 o L40S.
- Cabe en GPU de consumo: sí, por el tamaño de pesos, siempre que se disponga del formato compatible; no se han publicado configuraciones verificadas.
- Opciones de despliegue: vLLM (mencionado en los tags); no se documentan integraciones con llama.cpp, Ollama ni TGI, y el uso de `custom_code` puede requerir pasos adicionales en frameworks estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyclops-Parse-v0.1 | 750.965.649 | no disponible | image-text-to-text, parsing de documentos | openmdw-1.1 | gated en Hugging Face |
| nvidia/Nemotron-3.5-Parse | no disponible | no disponible | parsing de documentos | no disponible | base de referencia |
| Otros modelos de document parsing de tamaño medio | no disponible | no disponible | parsing de documentos | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de los modelos comparables, por lo que la comparación se limita al modelo base declarado.

## Limitaciones y advertencias
- Riesgo de alucinación habitual en modelos generativos: las salidas estructuradas de parsing deben validarse, especialmente en campos numéricos y tablas.
- No se documentan idiomas soportados; el rendimiento multilingüe es desconocido.
- La longitud de contexto no está disponible, lo que limita la planificación de documentos largos.
- Acceso restringido (gated): es necesario aceptar las condiciones del repositorio en Hugging Face antes de la descarga.
- Uso de `custom_code`: la carga del modelo requiere confiar en el código del repositorio y puede no funcionar con herramientas estándar sin ajustes.
- Licencia openmdw-1.1: conviene revisar sus términos antes de un uso comercial en producción; no se detallan restricciones en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia pública de validación por terceros.
- No se han publicado benchmarks que permitan comprobar la calidad del fine-tune frente al modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/pratyayroy/Cyclops-Parse-v0.1
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
