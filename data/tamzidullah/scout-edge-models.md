# tamzidullah/scout-edge-models

## Resumen

Scout edge models es un paquete de investigación publicado por el usuario tamzidullah (bajo la marca Quantura) que contiene tres cabezas de clasificación INT8 especializadas, construidas sobre modelos base de Google: Gemma 4 E2B, EmbeddingGemma 2 y FunctionGemma 270M. No se trata de un modelo generativo completo, sino de tres artefactos de clasificación de tareas concretas (planificación, búsqueda de temas de ayuda e intenciones móviles) que se cargan mediante un runner Python propio junto con llama.cpp en la versión b13171 y las variantes exactas de los modelos base indicadas en el manifiesto.

El paquete está orientado a experimentación local en dispositivos de borde (on-device) y clasificación de texto. Cada cabeza utiliza características con mean-pooling extraídas de modelos base congelados y cuantizados, y se ha optimizado sobre conjuntos sintéticos de 1.501, 368 y 616 ejemplos respectivamente. El repositorio no incluye pesos upstream ni datos personales; el runner descarga el modelo base seleccionado por separado y verifica su digest.

La relevancia de este lanzamiento es limitada y experimental: las propias notas del autor advierten que los resultados son solo para experimentos personales, que no deben conectarse las etiquetas de salida directamente a herramientas, aprobaciones o publicación, y que las pruebas en CPU Linux no establecen compatibilidad con teléfonos ni preparación para lanzamiento de aplicaciones. La licencia es un conjunto de términos propios del componente (scout-component-terms) que remite además a los Términos de Uso de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de clasificación sobre características mean-pooled de modelos base congelados (Gemma 4 E2B, EmbeddingGemma 2, FunctionGemma 270M) |
| Parametros totales | No disponible (el repositorio ocupa 0.0 GB y no incluye pesos upstream) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 en las cabezas; modelos base en Q4 (Gemma 4 E2B) y Q8 (EmbeddingGemma 2, FunctionGemma 270M) |
| Idiomas soportados | Inglés (en) |
| Licencia | scout-component-terms (other), con remisión a los Términos de Uso de Gemma |
| Formato de pesos | JSON (tres archivos de cabezas de clasificación); no son pesos safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El paquete no entrena un transformer generativo desde cero, sino que adapta tres modelos base de Google mediante cabezas de clasificación. Las cabezas operan sobre características con mean-pooling extraídas de los modelos base congelados y cuantizados: Gemma 4 E2B en Q4 para la tarea de planificación (E2B planning), EmbeddingGemma 2 en Q8 para la búsqueda de temas de ayuda local (Local help) y FunctionGemma 270M en Q8 para la detección de intenciones móviles (Mobile intents). Los tres artefactos son archivos JSON con pesos INT8 y requieren el runner Python incluido junto con llama.cpp b13171 y las variantes exactas de los modelos base listadas en el manifiesto.

Los datos de entrenamiento son sintéticos y de tamaño reducido: 1.501 ejemplos para la cabeza de planificación, 368 para la de ayuda local y 616 para la de intenciones móviles. No se documenta el número de tokens ni la composición detallada del dataset, ni si hubo RLHF o DPO. La innovación técnica se limita al enfoque de adaptación ligera sobre modelos base congelados y cuantizados, con verificación de digest del modelo base descargado por el runner. No se mencionan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de planificación (E2B planning): devuelve una categoría corta de planificación a partir de una entrada de texto.
- Búsqueda de temas de ayuda local (Local help): identifica el tema de ayuda de Scout correspondiente a una consulta.
- Detección de intenciones móviles (Mobile intents): clasifica intenciones para escenarios de aplicación móvil.
- Clasificación de texto en inglés y variantes de fraseo relacionadas.
- Ejecución local en CPU Linux mediante el runner Python incluido y llama.cpp b13171.
- No soporta generación de texto libre, tool calling, razonamiento multi-paso ni capacidades multimodales.
- No se proporciona endpoint de inferencia alojado.

## Casos de uso

- Experimentación personal con clasificación de planificación: útil para probar cómo un modelo base cuantizado puede etiquetar solicitudes en categorías de planificación, siempre que las etiquetas no se conecten directamente a acciones.
- Prototipado de asistentes de ayuda: la cabeza de ayuda local puede emplearse para enrutar consultas hacia temas de ayuda predefinidos en un entorno de pruebas controlado.
- Investigación sobre adaptación ligera de modelos base congelados: sirve como ejemplo de cómo extraer características mean-pooled y entrenar cabezas INT8 sobre ellas.
- Evaluación de clasificadores de intenciones en entornos de borde: permite medir el comportamiento de FunctionGemma 270M Q8 en tareas de clasificación de intenciones con datos sintéticos.
- Docencia y demostraciones de cuantización: el paquete ilustra el flujo de trabajo con llama.cpp b13171 y modelos base en Q4/Q8.
- Pruebas de regresión de clasificadores: los paneles de regresión reportados por el autor pueden reproducirse como referencia para validar cambios en las cabezas.
- No es adecuado para producción, atención al cliente real, generación de código ni pipelines de CI/CD, dado que el autor restringe su uso a experimentos personales.

## Benchmarks y rendimiento

| Tarea | Conjunto | Resultado |
|---|---|---|
| E2B planning | Casos rutinarios sintéticos | 115/124 |
| E2B planning | Panel de comparación | 30/30 |
| E2B planning | Prompts nuevos | 22/24 (una solicitud insegura clasificada como sugerencia de herramienta) |
| Local help | Panel de regresión | 64/64 |
| Local help | Casos adicionales | 16/16 |
| Mobile intents | Ejemplos de regresión ordinarios | 34/48 |
| Mobile intents | Denegaciones conocidas | 12/12 |
| Mobile intents | Conjunto más reciente | 19/22 (una sugerencia incorrecta en un ejemplo negativo) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base seleccionado (Gemma 4 E2B Q4, EmbeddingGemma 2 Q8, FunctionGemma 270M Q8) y de llama.cpp b13171.
- GPU recomendadas: no disponibles; las pruebas del autor se realizaron en CPU Linux.
- Compatibilidad con GPU de consumo: no establecida; el autor indica que las pruebas en CPU Linux no demuestran compatibilidad con teléfonos ni preparación para lanzamiento.
- Opciones de despliegue: runner Python incluido con llama.cpp b13171; no se admite un pipeline estándar de generación de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scout edge models (este paquete) | Cabezas de clasificación INT8 sobre modelos base de Google | No disponible | No disponible | scout-component-terms | Hugging Face, experimental |
| Gemma 4 E2B-it (base) | Modelo generativo | No disponible | No disponible | Términos de Gemma | Hugging Face |
| EmbeddingGemma 2 (base) | Modelo de embeddings | No disponible | No disponible | Términos de Gemma | Hugging Face |
| FunctionGemma 270M-it (base) | Modelo para function calling | 270M | No disponible | Términos de Gemma | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Uso restringido a experimentos personales; el autor prohíbe conectar las etiquetas de salida directamente a herramientas, aprobaciones o publicación.
- No es un modelo generativo: un pipeline estándar de generación de texto no puede cargar estos archivos.
- Solo admite inglés y variantes de fraseo relacionadas.
- Entrenado sobre conjuntos sintéticos pequeños (1.501, 368 y 616 ejemplos), lo que limita la generalización.
- Se documentan errores concretos: una solicitud insegura clasificada como sugerencia de herramienta en planificación y una sugerencia incorrecta en un ejemplo negativo de intenciones móviles.
- Las pruebas en CPU Linux no establecen compatibilidad con teléfonos ni preparación para lanzamiento de aplicaciones.
- Riesgo de alucinación y sesgos: no documentados explícitamente, pero inherentes a modelos base y datos sintéticos.
- Restricciones de licencia: scout-component-terms remite a los Términos de Uso de Gemma, incluida la Sección 3.2 y la política de usos prohibidos para el componente FunctionGemma; debe revisarse antes de cualquier uso comercial.
- No se proporciona endpoint de inferencia alojado; el runner descarga el modelo base por separado y verifica su digest.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tamzidullah/scout-edge-models
- Paquete de investigación (ZIP): https://huggingface.co/tamzidullah/scout-edge-models/resolve/main/scout-edge-research-v0.2.0.zip
- Código fuente e instrucciones: https://github.com/tamzid2001/scout-edge-models/tree/research-v0.2.0
- Términos del componente: LICENSE.md (en el repositorio)
- Términos de Uso de Gemma: terms.txt (en el repositorio)
- Política de usos prohibidos: prohibited-use.md (en el repositorio)
- Manifiesto de variantes base: manifest.json (en el repositorio)
- Modelo base Gemma 4 E2B-it: https://huggingface.co/google/gemma-4-E2B-it
- Modelo base EmbeddingGemma 2: https://huggingface.co/google/embeddinggemma-2
- Modelo base FunctionGemma 270M-it: https://huggingface.co/google/functiongemma-270m-it
