# nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-NVFP4A16

## Resumen

Muse-Glimmer-1.5-30B-DoomQuant-NVFP4A16 es una version cuantizada del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por nexus-syntegra mediante su metodo DoomQuant. El modelo original tiene 29.776.626.688 parametros y una ventana de contexto de 1.048.576 tokens, lo que lo situa en la categoria de modelos de contexto extra-largo orientados a tareas de imagen-a-texto y conversacion.

La cuantizacion reduce el repositorio de 59,55 GB a 21,44 GB (un 64 % menos), con un promedio de 5,05 bits por parametro, manteniendo el mismo siguiente token que el original en el 95,3 % de las ocasiones segun las pruebas del autor. Usa el formato NVFP4A16 de `compressed-tensors`, disenado para GPU NVIDIA RTX 50 series y B200, y se sirve directamente con vLLM.

Es relevante porque permite ejecutar un modelo de casi 30 B con contexto de un millon de tokens en hardware consumer de ultima generacion, algo inviable con los pesos en precision completa (59,55 GB). El modelo conserva la cabeza visual del original, aunque el autor solo valido el rendimiento con texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles no disponibles |
| Parametros totales | 29.776.626.688 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4A16 (media de 5,05 bits por parametro); existe variante W4A16 en repo aparte |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (cuantizacion), repo de 21,44 GB |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base (tipo de atencion, composicion de capas, mecanismos de vision) en la informacion proporcionada. Se sabe que es un modelo multimodal del tipo image-text-to-text con 29.776.626.688 parametros y contexto de 1.048.576 tokens, y que la parte encargada de leer imagenes se conserva sin cambios en este repositorio cuantizado.

Respecto al proceso de cuantizacion, DoomQuant aplica una estrategia por modelo y por runtime (vLLM) que prioriza calidad, luego velocidad y finalmente tamano, en lugar de fijar un tamano objetivo. La validacion se realizo sobre 266.799 tokens de texto no visto durante la construccion de la cuantizacion, comparando la coincidencia del siguiente token con el modelo original (95,3 %) y una metrica propia llamada "drift" (24,8, donde 0 es copia perfecta). El autor indica que esta variante es mas fiel al original que tres versiones estandar de vLLM de tamano igual o menor, aunque esas comparaciones no se han publicado con detalle numerico.

## Capacidades

- Generacion de texto conversacional en formato chat completions.
- Entrada multimodal imagen-texto: la cabeza visual se incluye en el repo, pero el autor solo probo el rendimiento con texto.
- Contexto de 1.048.576 tokens, apto para documentos muy largos, repositorios de codigo extensos o conversaciones de larga duracion.
- Servido nativo en vLLM con kernel config especifico (`linear_backend_per_quant` con `humming` para `mixed_precision` y `nvfp4_w4a16`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Modo thinking, vision cuantizada especifica o audio: no disponible.

## Casos de uso

- Analisis de documentos largos: el contexto de 1.048.576 tokens permite cargar informes, expedientes o contratos completos en una sola pasada y hacer preguntas sobre ellos sin fragmentar el texto.
- Revision de codigo en repositorios grandes: el modelo puede recibir varios archivos o un proyecto entero dentro de la ventana y responder sobre dependencias, patrones o errores.
- Asistente conversacional de larga duracion: la ventana amplia permite mantener hilos extensos sin resumen ni perdida de contexto, adecuado para soporte tecnico o entrevistas.
- Procesamiento de imagen a texto: al conservar la cabeza visual, puede emplearse para describir imagenes, extraer texto de capturas o resumir diagramas, aunque el autor no ha publicado validacion de calidad en esta modalidad.
- Despliegue en estacion de trabajo con RTX 50 series: al ocupar 21,44 GB de pesos, cabe en tarjetas de 24 GB o superiores de esa generacion y permite ejecutar un modelo de 30 B en local con vLLM.
- Inferencia en servidor B200 con throughput alto: el formato NVFP4 esta soportado por arquitectura Blackwell, lo que facilita servir el modelo a varios usuarios mediante la API compatible con OpenAI de vLLM.
- Prototipado y evaluacion de modelos de contexto largo: util para investigadores que necesitan probar tecnicas sobre ventanas de un millon de tokens sin acceso a los pesos originales en precision completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas propias de fidelidad a la cuantizacion:

| Metrica | NVFP4A16 | W4A16 | Original |
|---|---:|---:|---:|
| Tamano de descarga | 21,44 GB | 20,20 GB | 59,55 GB |
| Mismo siguiente token (de 100) | 95,3 | 93,9 | 100 |
| Palabras cambiadas (de 100) | 4,7 | 6,1 | 0 |
| Drift | 24,8 | 39,7 | 0 |
| Bits por parametro (media) | 5,05 | no disponible | 16 |

Nota: el valor de "palabras cambiadas" de la variante W4A16 (6,1) se desprende de la tabla; el porcentaje de mismo siguiente token (93,9) se calcula como 100 menos ese valor.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 21,44 GB solo para pesos; con la cache KV para contexto largo la memoria total sera considerablemente mayor, especialmente cerca de 1.048.576 tokens.
- GPU recomendadas: NVIDIA RTX 50 series y B200, las plataformas indicadas por el autor para NVFP4.
- GPU consumer: cabe en tarjetas RTX 50 series con 24 GB o mas en el caso de los pesos; para contexto muy largo se necesita mayor capacidad o configuraciones de atencion optimizadas.
- Opciones de despliegue: vLLM (unica opcion indicada), probado con vLLM 0.36.0rc1.dev475+g83481a0be. No se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano repo | Contexto | Tipo | Licencia | Despliegue |
|---|---:|---:|---|---|---|
| Muse-Glimmer-1.5-30B-DoomQuant-NVFP4A16 | 21,44 GB | 1.048.576 | Cuantizado NVFP4A16 | apache-2.0 | vLLM (RTX 50, B200) |
| Muse-Glimmer-1.5-30B-DoomQuant-W4A16 | 20,20 GB | 1.048.576 | Cuantizado W4A16 | apache-2.0 | vLLM (RTX 30 o superior) |
| Muse-Glimmer-1.5-30B (original) | 59,55 GB | 1.048.576 | Original en precision completa | apache-2.0 | no disponible |

El autor compara internamente con tres versiones estandar de vLLM, pero no proporciona nombres, tamanos ni resultados concretos en la informacion disponible. Comparativas con modelos de otras familias no disponibles.

## Limitaciones y advertencias

- La cuantizacion introduce deriva: el modelo elige un token distinto al original en un 4,7 % de las posiciones evaluadas, lo que puede afectar a tareas de razonamiento o generacion de codigo sensibles a precision.
- La evaluacion se hizo solo con texto (266.799 tokens no vistos); el rendimiento en imagen-a-texto no esta validado.
- El formato NVFP4A16 requiere hardware NVIDIA RTX 50 series o B200; en tarjetas anteriores debe usarse la variante W4A16.
- La version de vLLM probada es un release candidate (0.36.0rc1.dev475); versiones anteriores pueden no reconocer el modelo.
- No se dispone de datos sobre sesgos, idiomas soportados ni riesgo de alucinacion especificos del modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo original.
- Advertencia operativa: no se han infierido requisitos de VRAM mas alla del peso de los ficheros; la cache KV con contexto de un millon de tokens puede superar ampliamente la capacidad de la GPU.

## Enlaces

- Hugging Face: https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-NVFP4A16
- Variante W4A16: https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-W4A16
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card, sin URL directa proporcionada)
