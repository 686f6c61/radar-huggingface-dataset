# netprojects/Inkling-2-Mini-hermes-adapted-LayerFit-MLX-4bit

## Resumen

Inkling-2-Mini-hermes-adapted-LayerFit-MLX-4bit es una compilación cuantizada en 4 bits para MLX del modelo multimodal Inkling-2-Mini, en su variante adaptada con el LoRA Hermes de Harness Hub. Lo publica el usuario netprojects como artefacto derivado: parte del modelo base `harness-hub/Inkling-2-Mini-hermes-adapted`, fusiona el adaptador LoRA y aplica una receta de cuantización LayerFit mixta sobre las matrices de atención, preservando el resto de tensores y activos del modelo original.

El modelo resuelve el problema de ejecutar un modelo de imagen-texto de aproximadamente 26.400 millones de parámetros en Apple Silicon con un peso de repositorio de 17,2 GB, algo inviable en BF16. La cuantización LayerFit no es uniforme: mezcla precisiones según la sensibilidad de cada capa, lo que permite mantener calidad en atención mientras reduce el coste de memoria.

Es relevante ahora porque permite probar el pipeline multimodal y el soporte de tool calling del ecosistema Hermes/Inkling en hardware de consumo Mac, aunque el propio autor advierte de que solo se han realizado pruebas de humo y que la release de referencia es la compilación mixta 4/8 bits. La licencia es Apache-2.0 y la librería objetivo es `mlx-vlm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; la model card no detalla la arquitectura interna) |
| Parametros totales | 26.388.641.280 (26,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits mixto (LayerFit, precision mixta por capa; las matrices de atencion adaptadas se cuantizan al layout stock) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá de su naturaleza multimodal (pipeline `image-text-to-text`) y de que incorpora un adaptador LoRA de tipo Hermes fusionado en los pesos. El proceso de construcción consistente en: tomar `harness-hub/Inkling-2-Mini-hermes-adapted`, fusionar el LoRA, cuantizar las matrices de atención adaptadas en BF16 al layout LayerFit stock y conservar el resto de tensores sin tocar. Se trata, por tanto, de una cuantización de precisión mixta y no uniforme.

El repositorio incluye un `autoquant-recipe.json` heredado que describe el layout original, no una calibración nueva sobre el modelo adaptado; el autor lo señala explícitamente como caveat. No se dispone de información sobre volumen de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base. Tampoco se valida el draft de decodificación especulativa incluido, que procede del modelo upstream sin adaptar.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del ajuste Hermes.
- Procesamiento de imagen y texto de forma conjunta (pipeline `image-text-to-text`): el modelo acepta entradas visuales además de texto.
- Soporte de tool calling / function calling mediante API compatible con OpenAI, verificado en las pruebas de humo del autor (llamada a herramienta y seguimiento usando el resultado).
- Capacidades de agente de un solo paso con uso de resultados de herramientas; no se documenta razonamiento multi-paso encadenado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modos especiales como thinking mode, audio u otras modalidades.

## Casos de uso

- Prototipado local de asistentes multimodales en Mac: el modelo puede recibir imágenes y texto y responder en conversación, lo que permite validar flujos de visión-lenguaje en un portátil con Apple Silicon sin GPU dedicada.
- Integración de tool calling en aplicaciones de escritorio: al exponer una API compatible con OpenAI vía `mlx_vlm.server`, se puede conectar a clientes existentes que ya implementan function calling para tareas como consultar APIs o ejecutar acciones.
- Evaluación de pipelines de agentes antes de pasar a producción: sirve para probar la lógica de orquestación (selección de herramienta, uso del resultado) en local antes de desplegar el modelo completo en servidor.
- Experimentación con cuantización mixta: investigadores pueden comparar este build LayerFit 4 bits con la release 4/8 bits para medir el impacto de la precisión en tareas concretas.
- Generación de descripciones o análisis de imágenes en herramientas internas: por ejemplo, catalogar capturas o documentos escaneados en un flujo por lotes ejecutado en Mac.
- Docencia y demos de modelos multimodales: el tamaño de 17,2 GB y la licencia Apache-2.0 facilitan su uso en entornos educativos y talleres sin restricciones comerciales.
- Base para ajuste fino adicional: al ser un artefacto MLX con licencia permisiva, puede servir como punto de partida para LoRAs específicos de dominio en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que las pruebas realizadas son de humo (fixture de visión local, una llamada a herramienta y un seguimiento) y no una reproducción de las puntuaciones publicadas del modelo Hermes.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 17,2 GB en pesos de 4 bits; se recomienda al menos 20-24 GB de memoria unificada para inferencia con margen para el contexto y la caché KV.
- Hardware objetivo: Apple Silicon (MLX). Probado con `mlx-vlm==0.8.2`.
- Cabe en equipos Mac con 24 GB o más de memoria unificada (por ejemplo, MacBook Pro M2/M3 Pro, Mac Studio); en configuraciones de 16 GB es probable que no quepa con contexto razonable.
- GPU NVIDIA: no es el objetivo de este build; requeriría conversión a otro formato (GGUF, safetensors estándar) y no se documenta.
- Despliegue: `mlx_vlm.server` con API compatible con OpenAI; no se documentan opciones vLLM, llama.cpp, Ollama o TGI para este artefacto MLX.
- Latencia y throughput: no disponibles. El autor recomienda usar decodificación simple en primera instancia porque el draft especulativo incluido no fue validado para esta adaptación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Inkling-2-Mini-hermes-adapted-LayerFit-MLX-4bit) | 26,4 B | no disponible | MLX safetensors 4 bits mixto | Apache-2.0 | Solo Apple Silicon, pruebas de humo |
| harness-hub/Inkling-2-Mini-hermes-adapted (base) | 26,4 B | no disponible | BF16 | Apache-2.0 (heredada) | Referencia de calidad, mayor huella de memoria |
| netprojects/Inkling-2-Mini-hermes-adapted-MLX-4-8bit | 26,4 B | no disponible | MLX 4/8 bits mixto | Apache-2.0 | Release de referencia según el autor |
| Otros modelos multimodales de ~26 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Cuantización no calibrada: el `autoquant-recipe.json` heredado describe el layout stock, no una calibración nueva sobre el modelo adaptado; la calidad puede diferir de la del modelo base en BF16.
- Pruebas insuficientes: solo se han realizado pruebas de humo (visión local, una llamada a herramienta y un seguimiento); no hay evaluación sistemática de calidad ni de regresiones.
- Decodificación especulativa no validada: el draft incluido procede del upstream sin adaptar y el autor recomienda no usarlo en primera instancia.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan tasas ni mitigaciones específicas.
- Sesgos: no disponibles en la información proporcionada.
- Idiomas: no se especifican los idiomas soportados; el rendimiento fuera del inglés (si el ajuste Hermes es principalmente inglés) no está verificado.
- Contexto: no se documenta la longitud máxima de contexto, lo que dificulta planificar despliegues con conversaciones largas.
- Plataforma: artefacto específico para MLX/Apple Silicon; no es portable directamente a CUDA sin conversión.
- Uso comercial: permitido por Apache-2.0, pero deben conservarse `LICENSE` y `NOTICE` con la atribución y las modificaciones indicadas.
- Madurez: 34 descargas y 0 likes en el momento de la consulta; no es una release estable ni ampliamente validada.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-hermes-adapted-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/harness-hub/Inkling-2-Mini-hermes-adapted
- Release de referencia 4/8 bits: https://huggingface.co/netprojects/Inkling-2-Mini-hermes-adapted-MLX-4-8bit
