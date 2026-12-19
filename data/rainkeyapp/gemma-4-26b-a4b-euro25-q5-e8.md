# RainKeyApp/gemma-4-26b-a4b-euro25-q5-e8

## Resumen

RainKey Core Max (`gemma-4-26b-a4b-euro25-q5-e8`) es un derivado de solo texto del modelo multimodal `google/gemma-4-26B-A4B`, publicado por RainKeyApp. Se trata de una poda (pruning) con vocabulario canonico "Euro-25" de 179.712 tokens y una cuantizacion mixta en formato MLX, orientada a ejecucion en Apple Silicon. El identificador sugiere una arquitectura MoE con 26.000 millones de parametros totales y 4.000 millones activos, aunque el autor no publica ficha tecnica detallada.

Su relevancia es limitada y experimental: el repositorio tiene 0 descargas y 0 likes, se creo en diciembre de 2026 y la model card solo documenta una certificacion de calidad interna ("Gate 1B Live BF16 Certification") con metricas de divergencia KL frente al modelo base. No hay informacion sobre datos de entrenamiento, benchmarks publicos ni idiomas soportados, por lo que debe tratarse como un artefacto de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferido del sufijo `26b-a4b`; no confirmado en la model card) |
| Parametros totales | 26.000 millones (segun nomenclatura del ID; no verificado) |
| Parametros activos | 4.000 millones (segun nomenclatura del ID; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX mixta, etiquetada como 6-bit (`q5-e8` en el ID) |
| Idiomas soportados | no disponible (la poda "Euro-25" sugiere foco europeo, sin detalle) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

La model card indica que el modelo deriva de `google/gemma-4-26B-A4B` mediante dos transformaciones: eliminacion de las cabezas multimodales (queda como modelo text-only) y poda del vocabulario al conjunto canonico "Euro-25" de 179.712 tokens con hash SHA-256 `d4b0f93613d4...`. Posteriormente se aplica una cuantizacion mixta en MLX. El sufijo `26b-a4b` del identificador es coherente con un transformer de tipo mixture-of-experts con 26.000 millones de parametros totales y 4.000 millones activos, pero la model card no lo confirma explicitamente ni detalla numero de expertos, capas o dimensiones.

No se documenta el proceso de entrenamiento: no hay informacion sobre tokens de preentrenamiento, composicion del dataset, fases de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica evidencia de calidad es una certificacion interna ("Gate 1B Live BF16 Certification") sobre 11.270 posiciones evaluadas, con divergencia KL top-64 media de 0,00612 nats (mediana 0,00291), acuerdo top-1 del 94,13 %, deriva top-3 de +0,2218 puntos porcentuales, paridad 14/14 en contracciones inglesas (rectas y tipograficas) y paridad del 95,0 % en ASR Layer D 16-best. Estos datos miden fidelidad respecto al modelo base, no capacidad absoluta.

## Capacidades

- Generacion de texto en ingles y, presumiblemente, en idiomas europeos cubiertos por el vocabulario Euro-25 (no detallado).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base `google/gemma-4-26B-A4B`, sin evaluacion publicada en este derivado.
- Multimodalidad eliminada: la model card indica explicitamente que es un derivado "text-only" tras quitar las cabezas multimodales.
- Tool calling y function calling: no disponible (no confirmado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no confirmado).
- Capacidades multilingues: no disponible; la poda de vocabulario a 179.712 tokens sugiere cobertura europea, sin lista de idiomas.
- Modo thinking: no disponible.
- Ejecucion nativa en Apple Silicon via MLX.

## Casos de uso

- Prototipado local en Mac con Apple Silicon: al estar empaquetado en MLX y cuantizado a 6 bits, puede cargarse con la libreria `mlx` de Apple para experimentar con un MoE de 26B en equipos con memoria unificada de 32-64 GB.
- Investigacion sobre poda de vocabulario: el modelo sirve como caso de estudio para medir el impacto de reducir el vocabulario a 179.712 tokens sobre la perplejidad y la fidelidad respecto al original.
- Evaluacion de cuantizacion mixta: util para comparar la degradacion de un esquema `q5-e8` frente a cuantizaciones uniformes en tareas de generacion de texto.
- Generacion de texto en ingles con foco europeo: si el vocabulario Euro-25 cubre idiomas de la UE, podria usarse para tareas de redaccion o traduccion en esos idiomas, aunque no hay evaluacion que lo respalde.
- Baseline para destilacion o fine-tuning: al ser un derivado Apache 2.0 de un MoE grande, puede servir como punto de partida para ajuste fino en dominios concretos.
- Pruebas de regresion de inferencia: las metricas de la certificacion Gate 1B permiten verificar que una instalacion MLX reproduce el comportamiento esperado frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la certificacion de fidelidad respecto al modelo base:

| Metrica | Valor | Umbral |
|---|---|---|
| Posiciones evaluadas | 11.270 | - |
| KL top-64 media / mediana | 0,00612 / 0,00291 nats | <= 0,04 |
| Acuerdo top-1 | 94,13 % | >= 93,0 % |
| Deriva top-3 | +0,2218 pp | <= +0,30 pp |
| Contracciones EN (rectas / tipograficas) | 14/14 / 14/14 | - |
| Paridad ASR Layer D 16-best | 95,0 % | - |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 19,1 GB, por lo que la inferencia requiere al menos ~20 GB de memoria unificada o VRAM en el formato publicado.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o superior (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max). En GPU NVIDIA no es el formato nativo, ya que los pesos estan en MLX.
- Cabe en GPU consumer: si, en Mac con 32 GB o mas de memoria unificada; en GPUs NVIDIA consumer requeriria conversion previa a GGUF o similar.
- Opciones de despliegue: libreria `mlx` de Apple (formato nativo); para otros entornos seria necesaria una conversion no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| RainKeyApp/gemma-4-26b-a4b-euro25-q5-e8 | 26B totales / 4B activos (segun ID) | no disponible | Apache 2.0 | MLX safetensors | 0 descargas |
| google/gemma-4-26B-A4B | 26B totales / 4B activos (segun ID) | no disponible | Apache 2.0 | safetensors | Modelo base oficial |
| Gemma 3 27B (referencia de la familia) | 27B densos | 128K (segun documentacion publica de Gemma 3) | Gemma Terms | safetensors, GGUF | Amplia |

La comparativa se limita al modelo base del que deriva; no hay datos publicados de este derivado frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion comunitaria.
- La model card no documenta datos de entrenamiento, idiomas, contexto ni benchmarks publicos; cualquier afirmacion sobre capacidades es inferencia a partir del modelo base.
- La poda de vocabulario a 179.712 tokens puede degradar el rendimiento en idiomas o dominios no cubiertos por el conjunto Euro-25.
- La cuantizacion mixta de 6 bits introduce perdida de precision adicional respecto al BF16 original, aunque la certificacion reporta KL bajo.
- Riesgo de alucinacion: no evaluado en este derivado; debe asumirse el comportamiento tipico de un modelo de su escala.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribucion y las condiciones del modelo base de Google.
- Formato MLX: no es directamente portable a vLLM, llama.cpp o TGI sin conversion.
- El recuento de parametros del identificador no esta verificado por el autor; no debe usarse para inferir VRAM sin comprobar los pesos reales.

## Enlaces

- Hugging Face: https://huggingface.co/RainKeyApp/gemma-4-26b-a4b-euro25-q5-e8
- Modelo base (referenciado en la model card): `google/gemma-4-26B-A4B` (sin URL directa proporcionada)
