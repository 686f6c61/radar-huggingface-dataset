# qikp/kite-10.1-13m-cpt1

## Resumen

Kite 10.1 CPT Snapshot 1 (identificador en el Hub: `qikp/kite-10.1-13m-cpt1`) es un modelo de lenguaje de 13,7 millones de parámetros publicado por el usuario `qikp`, consistente en una continuación del preentrenamiento (CPT, *continued pre-training*) del modelo base `qikp/kite-10.1-13m-base`. Está orientado exclusivamente a la generación de texto en inglés y se distribuye bajo licencia CC0-1.0, lo que lo hace utilizable sin restricciones para cualquier propósito, incluido el comercial.

El modelo se ha entrenado sobre el segundo *shard* de la mezcla de datos `nvidia/Nemotron-ClimbMix`, una única época, con tamaño de lote 10 y tasa de aprendizaje 0,001, empleando el tokenizador `pika-6` del mismo autor. El artefacto pesa 0,1 GB y se publica en formato safetensors para la librería `transformers`, con compatibilidad declarada con text-generation-inference y *endpoints* al estilo de la API de inferencia.

Su relevancia es experimental y docente: se trata de un modelo de escala muy reducida (13M de parámetros) útil para probar canalizaciones de entrenamiento, tokenizadores propios, cuantización y despliegue ligero, no para cargas de producción. La propia model card advierte de que, por su tamaño, no es adecuado para entornos productivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de tipo Qwen3 (etiqueta `qwen3` en el Hub); detalles de capas y dimensiones no disponibles |
| Parametros totales | 13.707.920 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; la cuantizacion dependera de la herramienta de despliegue) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC0-1.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

La etiqueta de arquitectura del Hub es `qwen3`, por lo que se trata de un transformer causal con los componentes habituales de esa familia (atención con RoPE, normalización RMSNorm y MLP con activación tipo SwiGLU), aunque la model card no detalla el número de capas, la dimensión oculta ni el número de cabezas de atención. El modelo cuenta con 13.707.920 parámetros según los metadatos del Hub y deriva del punto de control `qikp/kite-10.1-13m-base`, sobre el que se aplica una fase de continuación de preentrenamiento.

El entrenamiento de esta instantánea (CPT Snapshot 1) se realizó sobre el segundo *shard* de la mezcla de datos `nvidia/Nemotron-ClimbMix`, con una época, tamaño de lote 10 y tasa de aprendizaje 0,001, utilizando el tokenizador `pika-6`. No se dispone de información sobre el número total de tokens procesados, la composición exacta del subconjunto empleado ni sobre fases posteriores de ajuste (RLHF, DPO o SFT). Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o mecanismos de atención lineal.

## Capacidades

- Generación de texto autoregresiva en inglés mediante el pipeline `text-generation` de `transformers`.
- Compatibilidad declarada con text-generation-inference y con *endpoints* compatibles con la API de inferencia del Hub.
- Capacidad muy limitada de razonamiento, código y matemáticas, condicionada por los 13,7 millones de parámetros.
- No se documenta soporte de *tool calling* ni de *function calling*.
- No se documenta soporte para flujos de agentes o razonamiento multi-paso.
- No se documenta modo de razonamiento (*thinking*) ni etiquetas think.
- No se documentan capacidades de visión, audio ni multimodalidad.
- Monolingüe en inglés según los metadatos del Hub.

## Casos de uso

- Pruebas de extremo a extremo de canalizaciones de inferencia: sirve para validar despliegues con `transformers`, text-generation-inference o `llama.cpp` (tras conversión a GGUF) en entornos de desarrollo antes de escalar a modelos mayores, dado su tamaño de 0,1 GB.
- Validación de tokenizadores propios: al emplear el tokenizador `pika-6`, permite comprobar la tasa de compresión, el comportamiento de los identificadores especiales y la coherencia de la decodificación en un modelo entrenado con ese vocabulario.
- Experimentación académica sobre escalado y continuación de preentrenamiento: su reducido coste de cómputo facilita reproducir experimentos de CPT con distintos *shards* de Nemotron-ClimbMix y comparar curvas de pérdida.
- Benchmarking de cuantización: con 13,7 millones de parámetros cabe en cualquier GPU de consumo e incluso en CPU, por lo que es útil para medir el impacto de cuantizaciones de 4 y 8 bits en latencia y perplejidad sin requerir hardware especializado.
- Educación y divulgación: permite inspeccionar pesos, activaciones y logits de un transformer real con un coste de memoria mínimo en talleres y materiales didácticos.
- Pruebas de integración continua: al ser un artefacto de 0,1 GB y licencia CC0-1.0, puede incluirse en repositorios de test para verificar tuberías de carga de modelos y de generación de texto sin restricciones de licencia ni de tamaño.
- Prototipado de aplicaciones de texto en inglés con requisitos mínimos de calidad: únicamente para demos internas, dado que el autor desaconseja su uso en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 30-60 MB con pesos en fp32 (13,7 M de parámetros x 4 bytes ≈ 55 MB), aproximadamente 28 MB en fp16/bf16 y alrededor de 7-15 MB con cuantización de 4-8 bits, más la memoria de activaciones y del contexto, que será pequeña.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe holgadamente en tarjetas de gama de entrada como GTX 1050, RTX 3050 o superiores, así como en GPUs de centro de datos (A100, H100, L4, T4) donde quedará infrautilizada.
- Cabe en GPU de consumo: sí, en todas las GPU de consumo actuales y también en CPU y en dispositivos con poca memoria.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference, *endpoints* compatibles con la API de inferencia del Hub; conversión a GGUF para `llama.cpp` u Ollama y despliegue con vLLM o TGI son viables, aunque no se documentan explícitamente en la ficha.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera una latencia muy baja incluso en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qikp/kite-10.1-13m-cpt1 | 13,7 M | No disponible | Sin benchmarks publicados | CC0-1.0 | Hugging Face |
| qikp/kite-10.1-13m-base | No disponible (modelo base del anterior) | No disponible | Sin benchmarks publicados | No disponible en la informacion | Hugging Face |
| Alternativas de 10-20 M de parametros | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con otros modelos de la misma categoría; los dos únicos modelos relacionados identificados son el modelo base y el tokenizador `pika-6` del mismo autor.

## Limitaciones y advertencias

- Tamaño muy reducido (13,7 M de parámetros): la coherencia a largo plazo, el conocimiento factual y el seguimiento de instrucciones serán muy limitados. El propio autor indica que no es adecuado para cargas de producción.
- Riesgo elevado de alucinación: al no haberse documentado fases de ajuste con retroalimentación humana (RLHF/DPO/SFT), el modelo no está alineado con preferencias humanas.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre un subconjunto de Nemotron-ClimbMix en inglés, heredará los sesgos presentes en esos datos.
- Limitación de idioma: declarado exclusivamente en inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto no documentada: no es posible planificar aplicaciones que requieran ventanas largas sin verificarla empíricamente.
- Restricciones de licencia: la licencia CC0-1.0 no impone restricciones de uso comercial ni requiere atribución; debe comprobarse igualmente que los datos de entrenamiento de origen (Nemotron-ClimbMix) permitan el uso pretendido.
- Ausencia de benchmarks y de documentación de arquitectura detallada: cualquier decisión basada en el modelo debe validarse con evaluaciones propias.
- Sin soporte documentado de *tool calling*, agentes ni multimodalidad: no debe asumirse ninguna de estas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qikp/kite-10.1-13m-cpt1
- Modelo base: https://huggingface.co/qikp/kite-10.1-13m-base
- Tokenizador pika-6: https://huggingface.co/qikp/pika-6
- Dataset de entrenamiento (Nemotron-ClimbMix): https://huggingface.co/datasets/nvidia/Nemotron-ClimbMix
