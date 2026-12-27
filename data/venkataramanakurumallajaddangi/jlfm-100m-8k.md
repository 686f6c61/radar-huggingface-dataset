# VenkataRamanaKurumallajaddangi/jlfm-100m-8k

## Resumen

JLFM-100M Base es un modelo de lenguaje de 106,61 millones de parametros desarrollado por VenkataRamanaKurumallajaddangi. Se trata de un decoder de arquitectura hibrida que combina bloques ShortConv con doble compuerta causal y atencion Grouped-Query Attention (GQA) con RoPE y QK-Norm, junto con FFN SwiGLU. El modelo se ha entrenado desde cero sobre ingles, telugu, hindi y codigo Python con licencia permisiva.

El modelo resuelve el problema del modelado de lenguaje multilingue de bajo coste computacional para lenguas indias poco representadas (telugu e hindi) combinadas con ingles y codigo. Su relevancia ahora reside en que es un checkpoint base completamente abierto (licencia MIT, pesos en formato PyTorch) entrenado con un tokenizer propio de 32K, lo que permite experimentacion y fine-tuning en entornos con recursos limitados.

Con 106,61M de parametros con pesos atados y una ventana de contexto de 8.192 tokens, el modelo se posiciona en la categoria de modelos pequenos orientados a pretraining reproducible. El entrenamiento alcanzo el paso 2.500 de la etapa `stage2_8k`, con 163,8M de tokens vistos y una perdida media de validacion de 2,5933.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder hibrido: ShortConv (doble compuerta causal) en capas `[0, 1, 3, 4, 6, 7, 9, 10]` y GQA en capas `[2, 5, 8, 11]` |
| Parametros totales | 106,61M (weight-tied) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (RoPE con `rope_mode=yarn`, `mscale=1.2079`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), telugu (te), hindi (hi) y codigo Python |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`): `jlfm_100m_best.pt` y `jlfm_100m_latest.pt` |

## Arquitectura y entrenamiento

El modelo utiliza una arquitectura de decoder hibrida con `d_model=768`, `num_layers=12`, `num_heads=12`, `num_kv_heads=3` y `vocab_size=32.768`. Las capas alternan de forma no uniforme entre ShortConv (bloques convolucionales causales con doble compuerta) y Grouped-Query Attention con RoPE y QK-Norm, situandose la atencion en las capas 2, 5, 8 y 11. Los FFN emplean activacion SwiGLU. El modelo usa pesos atados entre la matriz de embedding y la cabeza de salida, lo que reduce el conteo de parametros hasta los 106,61M.

El entrenamiento se realizo desde cero con el tokenizer propio `jlfm-32k-tokenizer` (32K de vocabulario), sobre datos de ingles, telugu, hindi y Python permisivamente licenciado. Se alcanzo el paso 2.500 de 2.500 de la etapa `stage2_8k`, con 163,8M de tokens procesados, `shuffle_buffer=2000`, semilla `20261231` y DDP de tamano de mundo 2. La mejor perdida media de validacion fue 2,5933. Las perdidas por dominio en el ultimo registro son: ingles 3,1447, telugu 3,1533, hindi 2,8297 y codigo 1,2456. Por buckets de posicion: 0-1K obtiene 2,6197 y 1K-end obtiene 2,5895. La model card no informa de etapas de RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles, telugu e hindi mediante prefijos de idioma (`<|en|>`, `<|te|>`, `<|hi|>`).
- Generacion de codigo Python mediante el prefijo `<|code|>`, con soporte para docstrings y estructura de funciones.
- Modelado de lenguaje autorregresivo base, apto como punto de partida para fine-tuning.
- Contexto largo de hasta 8.192 tokens gracias a RoPE con escalado YaRN.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a los tres idiomas y codigo declarados.
- Capacidad especial: no disponible (no hay modo thinking ni vision/audio).

## Casos de uso

- Fine-tuning para asistencia en telugu: el modelo dispone de perdida de validacion especifica en telugu (3,1533) y un tokenizer de 32K entrenado para ese idioma, por lo que es un punto de partida economico para tareas de generacion o clasificacion en telugu.
- Generacion de texto en hindi en entornos con recursos reducidos: el modelo alcanza 2,8297 de perdida en hindi, lo que permite desplegarlo en GPUs de consumo para prototipos de chatbots o resumenes.
- Continuacion de codigo Python en herramientas de autocompletado: con `<|code|>` y perdida de 1,2456, es adecuado para experimentar con completado de funciones o docstrings en editores ligeros.
- Experimentacion academica en arquitecturas hibridas: combina ShortConv y GQA de forma explicita, por lo que sirve para estudiar el impacto de mezclar convolucion gated con atencion agrupada en modelos de ~100M.
- Pretraining reproducible: al publicarse checkpoint resumible (`jlfm_100m_latest.pt`) con optimizador, escalar y estado de RNG y stream, permite reproducir o continuar el entrenamiento en configuraciones multi-GPU.
- Evaluacion de multilingue de bajos recursos: util como linea base en benchmarks que comparan cobertura de telugu e hindi frente a modelos de tamano similar entrenados solo en ingles.
- Clasificacion o etiquetado de texto en ingles: el modelo produce representaciones utiles para tareas sencillas de transferencia con pocos datos, dado su formato base y contexto de 8K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento reportados son las perdidas de validacion por dominio:

| Dominio | Perdida de validacion |
|---|---|
| Ingles | 3,1447 |
| Telugu | 3,1533 |
| Hindi | 2,8297 |
| Codigo Python | 1,2456 |
| Media global | 2,5933 |

| Bucket de posicion | Perdida de validacion |
|---|---|
| 0-1K | 2,6197 |
| 1K-end | 2,5895 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,43 GB solo de pesos; en BF16/FP16: ~0,22 GB; en cuantizacion de 8 bits: ~0,11 GB (estimacion a partir de 106,61M de parametros, sin contar cache KV).
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) es suficiente; tambien A100 o H100 para lotes grandes, aunque estan sobredimensionadas para un modelo de este tamano.
- Cabe en GPU de consumo y en CPU: si, ampliamente; incluso en portatiles con 4-8 GB de RAM.
- Opciones de despliegue: los pesos estan en formato PyTorch (`.pt`), por lo que la ruta directa es carga con PyTorch personalizado segun la `config.json` del repositorio. No se proporcionan conversiones a GGUF, ni soporte confirmado en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.
- Nota: la cache KV es pequena dado que solo 4 de 12 capas usan atencion; las demas son ShortConv, lo que reduce la huella en contextos largos.

## Comparativa con modelos similares

No se han publicado comparativas directas en la informacion disponible. Como referencia estructural de modelos de ~100M con vocabulario 32K y arquitectura hibrida, se indica a continuacion la ausencia de datos comparativos verificados:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| JLFM-100M Base | 106,61M | 8.192 | MIT | Hugging Face (`jlfm-100m-8k`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base de pretraining, no ajustado con instrucciones (sin SFT ni RLHF/DPO): no debe esperarse comportamiento de asistente ni seguimiento fiable de instrucciones.
- Alucinacion: con solo 163,8M de tokens vistos, el modelo tiene un conocimiento del mundo muy limitado; las generaciones son plausibles pero con alto riesgo de contenido incorrecto.
- Perdidas de validacion en ingles y telugu (~3,15) indican capacidad aun limitada incluso en los dominios principales; hindi (2,83) y codigo (1,25) estan mejor ajustados relativamente.
- Limitaciones de idioma: solo ingles, telugu e hindi; no se reporta rendimiento en otras lenguas.
- El tokenizer y la arquitectura son personalizados, lo que puede dificultar la integracion con librerias estandar que no conocen los bloques ShortConv ni el esquema de prefijos `<|en|>`, `<|te|>`, `<|hi|>`, `<|code|>`.
- Uso comercial: permitido por la licencia MIT, pero el modelo no es apto para produccion sin fine-tuning y evaluacion propia.
- Las muestras generadas en la model card incluyen ejemplos de codigo con errores logicos (`is_prime` recursivo e incorrecto), lo que ilustra que la generacion de codigo no es fiable sin verificacion.
- No hay datos sobre sesgos conocidos ni sobre composicion detallada del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/VenkataRamanaKurumallajaddangi/jlfm-100m-8k
- Tokenizer: https://huggingface.co/VenkataRamanaKurumallajaddangi/jlfm-32k-tokenizer
- Paper, blog, repositorio o demo adicionales: no disponible
