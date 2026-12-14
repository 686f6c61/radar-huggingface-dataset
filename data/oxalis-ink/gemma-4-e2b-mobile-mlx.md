# oxalis-ink/gemma-4-e2b-mobile-mlx

## Resumen

`oxalis-ink/gemma-4-e2b-mobile-mlx` es una versión cuantizada del modelo multimodal `google/gemma-4-E2B-it`, la variante instructiva de 2B efectivos de la familia Gemma 4 de Google. El autor del artefacto, oxalis-ink, parte de la conversión intermedia de Unsloth y aplica cuantización afín mixta de 4, 6 y 8 bits en formato MLX, pensada para carga en dispositivos Apple mediante `mlx-swift`. El resultado es un paquete de 2,5 GB en un único `model.safetensors` que cabe en memoria unificada de iPhone, iPad y Mac.

La relevancia del artefacto es operativa más que algorítmica: no entrena nada nuevo, sino que reempaqueta un modelo imagen-texto-a-texto para inferencia local en el ecosistema Apple. Para ello elimina componentes que no se usan en el caso móvil (torre de audio y proyecciones KV compartidas) y consolida los pesos. Es, por tanto, un artefacto de despliegue, no un modelo de investigación.

La model card es muy escueta y no documenta idiomas, contexto, composición del dataset ni resultados de evaluación, de modo que buena parte de las especificaciones de esta ficha quedan como "no disponible". Cualquier uso en producción debería validarse contra el modelo base original de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto-a-texto) de la familia Gemma 4; detalles internos no disponibles |
| Parametros totales | No disponible (el nombre E2B sugiere ~2B efectivos, dato no verificado en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Afín MLX mixta 4/6/8 bits, `group_size=128`, embeddings a 3 bits por capa |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` único (formato MLX), librería `mlx` |

## Arquitectura y entrenamiento

El artefacto hereda la arquitectura del modelo base `google/gemma-4-E2B-it`, un transformer multimodal que acepta entradas de imagen y texto y genera texto. La model card no detalla el número de capas, la atención, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original de Google y no se reproducen aquí.

La intervención de oxalis-ink consiste en tres cambios concretos: cuantización afín mixta con `group_size=128` (4, 6 y 8 bits según el tensor, con embeddings a 3 bits por capa), eliminación de la torre de audio (`audio_tower`/`embed_audio`) y de las proyecciones KV compartidas, y consolidación de todos los pesos en un único `model.safetensors`. El objetivo declarado es la carga en `mlx-swift` en dispositivos Apple. No se documenta ningún entrenamiento adicional ni ajuste fino.

## Capacidades

- Generación de texto conversacional en modo instructivo, heredado de `gemma-4-E2B-it`.
- Entrada de imagen y texto con salida de texto (pipeline `image-text-to-text`).
- Conversación multi-turno (tag `conversational`).
- Capacidades de audio: eliminadas en esta conversión, no disponibles.
- Soporte de tool calling o function calling: no documentado.
- Soporte de agentes o razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Modo thinking u otras capacidades especiales: no documentado.

## Casos de uso

- Asistente conversacional en apps iOS y macOS: el paquete MLX está pensado para `mlx-swift`, de modo que puede integrarse directamente en una app nativa y ejecutarse en memoria unificada sin servidor.
- Descripción de imágenes en el dispositivo: al ser un modelo imagen-texto-a-texto, permite generar pies de foto o respuestas sobre una imagen capturada por la cámara sin enviar datos a la nube, lo que ayuda a cumplir requisitos de privacidad.
- Prototipado rápido de funcionalidades de IA en Mac: con 2,5 GB de pesos, un Mac con Apple Silicon puede cargar el modelo para validar ideas antes de invertir en infraestructura mayor.
- Aplicaciones de accesibilidad: lectura y explicación de imágenes o texto en tiempo real en un iPhone o iPad, con latencia local y sin conexión.
- Filtrado y resumen de contenido en el borde: clasificar o resumir texto e imágenes capturadas por el usuario antes de sincronizar con un backend.
- Demos y pruebas de integración MLX: sirve como artefacto de referencia para verificar pipelines de cuantización mixta y carga en `mlx-swift` en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de calidad, latencia ni throughput, y el recuento de parámetros figura como no verificado.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 2,5 GB, por lo que se necesita al menos esa cantidad de memoria libre, más overhead de runtime; el dato exacto de pico no está disponible.
- GPU recomendadas: hardware Apple Silicon (M1 o posterior) por el uso de MLX; no se documenta soporte para CUDA.
- Cabe en GPU de consumo: sí, en el sentido de que está diseñado para memoria unificada de dispositivos Apple; no se especifican modelos concretos de iPhone, iPad o Mac.
- Opciones de despliegue: `mlx-swift` (objetivo declarado) y, presumiblemente, el stack MLX de Python; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| oxalis-ink/gemma-4-e2b-mobile-mlx | No disponible (~2B efectivos por nombre) | No disponible | MLX safetensors 4/6/8 bits | Apache 2.0 | Optimizado para `mlx-swift`, sin audio |
| google/gemma-4-E2B-it | No disponible | No disponible | Safetensors originales | Apache 2.0 | Modelo base completo, incluye audio |
| unsloth/gemma-4-E2B-it | No disponible | No disponible | Conversión intermedia | Apache 2.0 | Punto de partida de esta cuantización |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card no documenta sesgos, idiomas ni evaluación de calidad; no hay garantía de comportamiento alineado más allá de lo que ofrezca el modelo base.
- Riesgo de alucinación inherente a los modelos generativos; sin benchmarks publicados no puede acotarse.
- La eliminación de la torre de audio implica pérdida de capacidades multimodales de audio respecto al modelo original.
- La cuantización mixta a 3 bits en embeddings y 4 bits en parte de los tensores puede degradar la calidad frente al modelo en precisión completa; no se han publicado comparativas.
- El recuento de parámetros está marcado como no verificado; no deben inferirse requisitos de memoria a partir del nombre E2B.
- Aunque la licencia es Apache 2.0, conviene revisar la licencia de Gemma 4 enlazada por el autor para confirmar términos de uso comercial.
- El artefacto tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación comunitaria.
- Orientado a MLX; no es directamente utilizable en stacks CUDA sin reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oxalis-ink/gemma-4-e2b-mobile-mlx
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Conversión intermedia de Unsloth: https://huggingface.co/unsloth/gemma-4-E2B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
