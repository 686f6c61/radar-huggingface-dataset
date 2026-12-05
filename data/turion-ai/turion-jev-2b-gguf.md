# turion-ai/turion-jev-2b-GGUF

## Resumen

Turion Jev 2B es un modelo de decisión desarrollado por Turion AI. A diferencia de un modelo generativo convencional, recibe un estado (texto libre) y un conjunto de preguntas tipadas (elección múltiple, sí/no, puntuación 0-5) y devuelve, en un único forward pass, una probabilidad calibrada para cada opción. No genera texto: su salida son logits sobre los códigos de opción, lo que lo convierte en un componente de enrutamiento y clasificación de baja latencia.

La versión aquí descrita es la cuantización GGUF del modelo base `turion-ai/turion-jev-2b`, pensada para llama.cpp y distribuida junto con el paquete Python `turion_jev`, que construye el prompt fijo, lee los logits y aplica una temperatura de calibración por tipo de pregunta. El modelo cuenta con 1.881.825.088 parámetros y una ventana de contexto por defecto de 16.384 tokens, ampliable mediante el parámetro `--n-ctx`.

Su relevancia práctica está en el coste: con Q4_K_M ocupa 1,29 GB y responde en unos 32 ms por petición en una NVIDIA H200, con una calidad (Proxy Full) de 75,75 frente a 75,82 del modelo en BF16. Esto permite desplegar decisiones estructuradas en pipelines de producción donde un LLM generativo sería demasiado lento o caro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decisión tipo system-one; no se detalla en la información disponible) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens por defecto (configurable con `--n-ctx`; las peticiones más largas se rechazan, no se truncan) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 en GGUF; BF16 como referencia; MLX 4-bit en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); MLX 4-bit en `turion-ai/turion-jev-2b-MLX-4bit`; safetensors para el modelo base |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (tipo de transformer, atención, número de capas o dimensión oculta). El modelo se presenta como un «decision model» o «system-one»: la respuesta se obtiene leyendo los logits de los códigos de opción tras un prompt fijo, y después se escala con una temperatura específica por tipo de pregunta según `calibration.json`. No se documentan en la información proporcionada el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación destacable es el formato de interacción: en lugar de generar texto y parsearlo, el modelo expone una API `POST /v1/systemone` compatible con TypeSafe que acepta un estado y un diccionario de preguntas con tipos `choice` y `noul` (sí/no), y devuelve probabilidades por opción. El repositorio incluye `prompt_config.json`, `calibration.json`, el tokenizer de entrenamiento y el paquete `turion_jev` que gestiona la construcción del prompt y la lectura de logits mediante llama-cpp-python.

## Capacidades

- Clasificación y enrutamiento: asignación de un estado a una categoría entre un conjunto cerrado de opciones (`choice`).
- Preguntas booleanas: respuesta sí/no con probabilidad asociada (`noul`).
- Puntuación ordinal: preguntas con escala 0-5.
- Salida probabilística en un único forward pass, sin muestreo de tokens, lo que preserva la distribución completa sobre las opciones.
- Procesamiento de estados en texto libre con contexto de hasta 16.384 tokens.
- API de servicio integrada (`turion_jev.serve`) y uso desde Python mediante `Predictor`.
- No soporta generación de texto, tool calling, agentes multi-paso, visión ni audio según la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Enrutamiento de tickets de soporte: el ejemplo de la model card clasifica una reclamación («me han cobrado dos veces en octubre») en los equipos billing, tech, sales u other, y evalúa urgencia con una pregunta sí/no. Adecuado por su latencia de decenas de milisegundos.
- Triaje de urgencia en atención al cliente: preguntas booleanas como «¿necesita respuesta hoy?» permiten priorizar colas sin un LLM generativo.
- Moderación y etiquetado de contenido: clasificación de textos en categorías predefinidas con probabilidad por clase, útil para umbrales configurables.
- Encuestas y feedback: conversión de comentarios abiertos en puntuaciones 0-5 sobre criterios definidos (satisfacción, claridad, tono).
- Filtrado previo en pipelines RAG: decidir si una consulta requiere recuperación externa o puede responderse con conocimiento interno, reduciendo llamadas a modelos mayores.
- Enrutamiento de modelos (model routing): seleccionar qué LLM generativo atenderá una petición según su complejidad o dominio, usando la probabilidad de cada opción como señal.
- Clasificación por lotes en CPU o GPU de gama baja: con Q4_K_M (1,29 GB) puede ejecutarse en entornos con recursos limitados mediante llama.cpp.

## Benchmarks y rendimiento

La model card reporta la métrica propia «Proxy Full» (0,6 × dominios vistos + 0,4 × dominios nuevos, corregida por azar, sobre 600 preguntas por conjunto) y el tiempo mediano de petición en una NVIDIA H200.

| Modelo / formato | Proxy Full | Tiempo de petición | Tamano |
|---|---:|---:|---:|
| turion-jev-2b Q4_K_M | 75,75 | 32 ms | 1,29 GB |
| turion-jev-2b Q8_0 | 76,30 | 29 ms | 2,01 GB |
| turion-jev-2b BF16 (referencia) | 75,82 | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica expresamente que Proxy Full es una medida propia y no el Decision Index.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,3 GB para Q4_K_M y 2,0 GB para Q8_0, más el overhead de contexto (hasta 16.384 tokens).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; el autor mide latencia en NVIDIA H200, pero el tamaño permite GPUs mucho menores.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060, RTX 4060 o superiores; también es viable en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp a través del servidor incluido (`python -m turion_jev.serve --backend gguf`), llama-cpp-python desde Python y MLX en Apple Silicon con el repo `turion-jev-2b-MLX-4bit`.
- Latencia y throughput: mediana de 32 ms por petición en Q4_K_M y 29 ms en Q8_0, una petición a la vez en una H200. No se dispone de datos de throughput concurrente.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (modelos de decisión con salida probabilística por opción) en la documentación proporcionada. Como referencia de tamaño, un transformer generativo de ~2 B parámetros ocuparía un orden de magnitud similar en VRAM, pero no es funcionalmente equivalente porque genera texto en lugar de devolver probabilidades por opción.

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| turion-jev-2b-GGUF | 1,88 B | 16.384 | Decisión probabilística por opción | Apache-2.0 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, por lo que no sirve para chat, redacción ni código.
- Las opciones deben definirse de antemano; el modelo no descubre categorías por sí mismo.
- Las peticiones que superan la ventana de contexto se rechazan (no se truncan), lo que exige controlar la longitud del estado en producción.
- La calibración depende de `calibration.json` y de la temperatura por tipo de pregunta; alterar el prompt fijo o el tokenizer invalida las probabilidades.
- Proxy Full es una métrica propia del autor y no equivale a benchmarks estándar; no hay datos independientes de MMLU, HumanEval u otros.
- No se documentan sesgos conocidos, idiomas soportados ni tasas de alucinación; al ser clasificación sobre opciones cerradas, el riesgo de alucinación se traslada a una asignación errónea de categoría.
- Licencia Apache-2.0, que permite uso comercial; deben respetarse `LICENSE` y `NOTICE` del repositorio.
- El modelo tiene pocas descargas (320) y ningún «like» en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/turion-ai/turion-jev-2b-GGUF
- Modelo base: https://huggingface.co/turion-ai/turion-jev-2b
- Versión MLX 4-bit: https://huggingface.co/turion-ai/turion-jev-2b-MLX-4bit
- Pesos Q4_K_M: https://huggingface.co/turion-ai/turion-jev-2b-GGUF/blob/main/turion-jev-2b-Q4_K_M.gguf
- Pesos Q8_0: https://huggingface.co/turion-ai/turion-jev-2b-GGUF/blob/main/turion-jev-2b-Q8_0.gguf
