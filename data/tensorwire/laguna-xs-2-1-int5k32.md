# tensorwire/Laguna-XS-2.1-int5k32

## Resumen

Laguna-XS-2.1-int5k32 es una versión cuantizada a 5 bits del modelo poolside/Laguna-XS-2.1, publicada por el usuario tensorwire el 29 de diciembre de 2026. La cuantización emplea el formato propio int5k32, que comprime las matrices de pesos a 5,5 bits por parámetro y reorganiza el repositorio en un fichero safetensors por capa (40 capas) más un skeleton con los tensores que no pertenecen a ninguna capa. El modelo es de generación de texto conversacional y está orientado a inferencia en el motor Tensorwire, no en transformers ni vLLM.

La relevancia práctica es limitada: el repositorio cuenta con cero descargas y cero likes, y su utilidad depende por completo de disponer del motor Tensorwire. Además, el número de parámetros no está verificado en los metadatos y la model card no incluye scores de benchmark propios, por lo que cualquier evaluación debería hacerse contra el modelo original poolside/Laguna-XS-2.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de expertos y router MoE (inferida de la estructura de capas y del formato de cuantización; arquitectura exacta no disponible) |
| Parametros totales | no disponible (el recuento no está verificado y el autor de la ficha no debe inferirlo del tamaño del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int5k32 (5,5 bits por peso) con estructura de bloques de Q5_K de llama.cpp; tensores FP16 para embeddings, norm y bias del router |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | Safetensors (safetensors propietario de Tensorwire, 40 ficheros L00000-L00039 + skeleton.safetensors) |

## Arquitectura y entrenamiento

El modelo original es poolside/Laguna-XS-2.1, revisión c5f36269bbdbd3f27fddc9a9f9dbae0cf2cf57db. La model card de esta cuantización indica que el modelo contiene capas lineales, expertos, un router y una cabeza de salida, además de embeddings, norm y un bias pequeño del router, lo que corresponde a una arquitectura con mezcla de expertos. No se detallan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO).

La innovación del repositorio es exclusivamente la cuantización: cada fila de las matrices de pesos se divide en grupos de 256 pesos y estos en 8 bloques de 32. Cada peso se almacena en 5 bits, cada bloque dispone de una escala y un mínimo de 6 bits, y cada grupo tiene dos factores FP16. El resultado son 22,85 GB en int5k32 (30.312 tensores) más 0,41 GB en F16 (201 tensores), 23,62 GB en total. Además, los tensores originales en BF16 se truncaron a FP16.

## Capacidades

- Generación de texto conversacional (pipeline_tag: text-generation, etiqueta conversational).
- Razonamiento de varios pasos, código y matemáticas: no se detallan capacidades específicas en la información disponible.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: los idiomas no están declarados.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución restringida al motor Tensorwire: los ficheros safetensors se abren en cualquier lector safetensors, pero transformers y vLLM no pueden cargarlos como modelo.

## Casos de uso

- Inferencia local con el motor Tensorwire: el caso de uso principal disponible; el formato int5k32 está diseñado para ese motor, que decompone los bloques de 5 bits y los factores FP16 al vuelo.
- Investigación de la cuantización a 5 bits con bloque Q5_K: permite analizar la pérdida de calidad de un formato int5k32 frente al modelo original en BF16, comparando perplejidad y salidas sobre el mismo prompt.
- Integración en pipelines propietarios de Tensorwire: entornos que ya operan con este runtime y quieren sustituir el modelo BF16 por la versión comprimida sin cambiar el resto del stack.
- Alojamiento de artefactos en un servidor de modelos: el repositorio está dividido en un safetensors por capa, lo que permite descargas parciales y verificación de integridad con MANIFEST.md5 antes de servir el modelo.
- Evaluaciones comparativas de calidad bajo cuantización: comparar las respuestas del modelo original y de esta versión sobre tareas de conversación y código.
- Verificación de repositorios de terceros: el fichero MANIFEST.md5 y chain-freeze.json permiten auditar la procedencia, la forma y el formato de cada tensor antes de confiar en el artefacto.

No se recomienda su uso en producción con transformers, vLLM, llama.cpp u Ollama, porque el layout no es compatible con GGUF ni con el cargador estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card advierte explícitamente de que las puntuaciones del modelo original pertenecen al original en BF16 y no son aplicables a esta cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 23,62 GB en disco; la VRAM exacta no está disponible porque el recuento de parámetros no está verificado. Una cota inferior razonable es el tamaño de los pesos más el espacio de la caché de contexto y de activaciones, no cuantificada en la información disponible.
- GPU recomendadas: no disponibles en la información del repositorio. Por tamaño del artefacto serían necesarias GPU con más de 24 GB de VRAM (por ejemplo A100 de 40/80 GB, H100 o L40S), pero es una estimación basada en el tamaño del repo.
- GPU de consumo: no cabe en tarjetas de 16 GB ni en la mayoría de tarjetas de 24 GB si se quiere margen para contexto y activaciones.
- Opciones de despliegue: motor Tensorwire exclusivamente. No compatible con vLLM, llama.cpp, Ollama ni TGI; para esos runtimes debe utilizarse poolside/Laguna-XS-2.1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tensorwire/Laguna-XS-2.1-int5k32 | no disponible | no disponible | int5k32 (5,5 bits/peso) | OpenMDW-1.1 | HF, motor Tensorwire |
| poolside/Laguna-XS-2.1 (original) | no disponible | no disponible | BF16 | OpenMDW-1.1 | HF, transformers/vLLM |
| Otras cuantizaciones (GGUF Q5_K) de Laguna-XS-2.1 | no disponible | no disponible | Q5_K (llama.cpp) | OpenMDW-1.1 | no disponible en la información proporcionada |

No se dispone de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Los pesos de 5 bits son aproximados: las respuestas pueden diferir del modelo original y no existe garantía de equivalencia funcional.
- El truncado de BF16 a FP16 en los embeddings, norm y bias del router degrada los valores muy pequeños.
- Los ficheros safetensors no se pueden cargar con transformers ni vLLM; requieren el motor Tensorwire. Las herramientas de cuantización estándar esperan GGUF en llama.cpp, no este layout.
- No hay datos de parámetros, contexto ni idiomas declarados en los metadatos; evaluar sin comprobar esos datos es arriesgado.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; se remite a la model card original de poolside/Laguna-XS-2.1.
- La licencia OpenMDW-1.1 es la del modelo original; debe consultarse el fichero LICENSE para las condiciones exactas de uso comercial.
- tensorwire no está revisado por poolside, que no ha avalado esta versión.
- Repositorio sin descargas ni likes en el momento de la ficha; no hay evidencia de adopción ni de pruebas externas.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/tensorwire/Laguna-XS-2.1-int5k32
- Modelo base: https://huggingface.co/poolside/Laguna-XS-2.1
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
