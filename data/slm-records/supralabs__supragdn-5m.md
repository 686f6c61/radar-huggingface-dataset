# SLM-Records/SupraLabs__SupraGDN-5M

## Resumen

SupraGDN-5M es un modelo de lenguaje de 5.041.656 parámetros desarrollado por SupraLabs, construido sobre una arquitectura GatedDeltaNet (state space model de tipo delta recurrente con compuertas) y entrenado desde cero como modelo base. Se publica en Hugging Face bajo el identificador `SLM-Records/SupraLabs__SupraGDN-5M`, con código de modelado propio (`gatedflow`) y pesos en safetensors. Es un experimento de escala "tiny" orientado a validar la arquitectura antes de lanzar la familia Supra3.

El modelo se entrenó durante una sola época sobre los primeros 5.000 millones de tokens de FineWeb-Edu (`sample-10BT`), con una longitud de contexto de solo 256 tokens y un tokenizador propio de 6.000 entradas de vocabulario. El entrenamiento completo consumió unas 2,5 horas en una única GPU RTX Pro 4500 SE alquilada en Runpod, con un coste aproximado de 2 dólares. La pérdida de validación final fue de ~3,5251 y la perplejidad de validación de 33,96.

Su relevancia es metodológica más que práctica: el autor lo presenta explícitamente como un modelo base infraentrenado y experimental, sin capacidades altas, cuya función es servir de punto de partida para modelos pequeños posteriores. Aun así, los benchmarks reportados (ARC-Easy 33,59, ARC-Challenge 23,21, HellaSwag 26,74, PIQA 52,88) muestran que, con solo 5B tokens de preentrenamiento, compite con modelos de ~5M parámetros entrenados con 21B y 75B tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GatedDeltaNet (delta rule recurrente con compuertas), implementada en código propio `gatedflow` |
| Parametros totales | 5.041.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (`max_seq_len` / `window` en config) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (entrenado sobre FineWeb-Edu, predominantemente inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) + `config.json` + `tokenizer.json` (tokenizers) |

## Arquitectura y entrenamiento

La arquitectura es GatedDeltaNet: un modelo recurrente con actualización tipo delta (matriz de estado con regla delta) y compuertas, del linaje de los modelos de estado (SSM) que sustituyen la atención cuadrática por una recurrencia lineal. En el repositorio se implementa como `GatedFlowConfig` / `GatedFlowForCausalLM` en `modeling_gatedflow.py`, con hiperparámetros expuestos en `config.json`: `vocab_size`, `d_model`, `n_layers`, `n_heads`, `ffn_mult`, `window` y `max_seq_len`. Los valores concretos de esos campos distintos de `vocab_size` (6.000) y `max_seq_len` (256) no están publicados en la model card.

El preentrenamiento consistió en exactamente 1 época sobre los primeros 5.000 millones de tokens de FineWeb-Edu `sample-10BT`, con tamaño de lote 1024, contexto de 256 tokens y un tokenizador personalizado de 6.000 tokens. Se realizó en una sola RTX Pro 4500 SE de Runpod, en ~2,5 horas, con un coste de ~2 USD. No se mencionan fases de instrucción, RLHF, DPO ni ajuste de alineamiento. La pérdida de validación pasó de ~7,1 a ~3,5251 (perplejidad 33,96). No se documenta número de pasos, learning rate, schedule ni composición detallada del dataset más allá de la fuente FineWeb-Edu.

## Capacidades

- Generación de texto autoregresiva en inglés a nivel de modelo base: continuaciones coherentes a corto plazo sobre temas genéricos (se muestran ejemplos con FineWeb-Edu).
- Modelado de lenguaje causal con ventana efectiva de 256 tokens, muy corta para tareas multi-turno o documentos largos.
- No hay evidencia de soporte de tool calling / function calling.
- No hay evidencia de razonamiento multi-paso, agentes ni modo de pensamiento.
- Capacidad multilingüe no documentada; el corpus de entrenamiento (FineWeb-Edu) es mayoritariamente inglés.
- Sin capacidades de visión, audio ni multimodalidad.
- Requiere cargar código personalizado (`custom_code`, `modeling_gatedflow.py`) para poder instanciar el modelo.

## Casos de uso

- Investigación y ablaciones de arquitectura: replicar el experimento GatedDeltaNet/GatedFlow a escala 5M para estudiar la curva de pérdida frente a tokens de entrenamiento, aprovechando el coste de ~2 USD por ejecución.
- Prototipado de tokenizadores pequeños: el checkpoint incluye un tokenizador propio de 6.000 tokens; puede usarse como base para comparar vocabularios compactos en modelos SLM.
- Docencia y formación en modelado de lenguaje: entrenar desde cero un modelo en una sola GPU de alquiler durante 2,5 horas es un ejercicio viable para enseñar el pipeline completo (tokenizador, FineWeb-Edu, safetensors, evaluación lm-eval).
- Baseline para modelos tiny: sirve como línea base en comparaciones de arquitecturas SSM frente a transformers a 5M parámetros, dado que el autor publica comparativas con Qana-mini-5M, GPT-S2-5M y CMA-8M.
- Generación de continuaciones cortas en demos técnicas: con 256 tokens de contexto y perplejidad ~34, es apto para mostrar capacidades emergentes a nivel de frase, no para producción.
- Punto de partida para fine-tuning posterior: al ser un base model con licencia Apache 2.0 y pesos safetensors, permite pruebas de adaptación (por ejemplo, LoRA o full fine-tuning) en tareas concretas con datasets pequeños antes de escalar a la familia Supra3.

## Benchmarks y rendimiento

| Metric | acc_norm |
|---|---|
| ARC-Easy | 33,59 |
| ARC-Challenge | 23,21 |
| HellaSwag | 26,74 |
| PIQA | 52,88 |

## Comparativa con modelos similares

| Modelo | Tokens de preentrenamiento | ARC-Easy | ARC-Challenge | HellaSwag | PIQA |
|---|---|---|---|---|---|
| SupraGDN-5M (GatedDeltaNet) | 5B | 33,59% | 23,21% | 26,74% | 52,88% |
| fromziro/Qana-mini-5M | 21B | 34,97% | 23,21% | 27,60% | 57,18% |
| AxiomicLabs/GPT-S2-5M | 75B | 33,92% | 22,87% | 27,87% | 57,56% |
| User01110/CMA-8M | 21B | 35,35% | 23,29% | 28,19% | 58,22% |

Todos los modelos comparables están en la misma categoría funcional (SLM de ~5-8M parámetros, base/experimental). SupraGDN-5M es competitivo en ARC-Easy y ARC-Challenge pese a entrenarse con 4x-15x menos tokens, pero queda claramente por detrás en PIQA (52,88 frente a 57-58). No se dispone de datos de contexto, licencia ni arquitectura detallada de los modelos de la tabla más allá de lo publicado por sus autores.

## Requisitos de hardware

- VRAM estimada: en torno a 20 MB los pesos en precisión de entrenamiento (5.041.656 parámetros), más el estado interno recurrente; es despreciable frente a cualquier GPU.
- GPU recomendadas: cualquier GPU con al menos unos cientos de MB libres; el autor entrenó en una RTX Pro 4500 SE (Runpod). Funciona igualmente en RTX 4090, A100, H100 o incluso en CPU para inferencia.
- Cabe en cualquier GPU consumer (incluidas integradas) sin cuantización.
- Opciones de despliegue: no consta integración con vLLM, TGI, Ollama ni llama.cpp, porque el modelo en safetensors carece de soporte en las librerías estándar y exige `modeling_gatedflow.py` + `transformers`/`torch` cargando el state dict manualmente. No hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles; el contexto de 256 tokens y la arquitectura recurrente sugieren inferencia muy rápida, pero no hay mediciones publicadas.
- Nota práctica: `load_state_dict` se aplica con prefijo `model.` y `strict=False` en el ejemplo oficial, lo que implica que hay que fijar el diccionario correctamente para evitar propiedades no inicializadas.

## Limitaciones y advertencias

- El propio autor lo describe como modelo base infraentrenado y experimental, "con no high capabilities".
- Contexto de solo 256 tokens: inviable para tareas de documento largo, multi-turno o prompts complejos.
- Ventana de vocabulario de 6.000 tokens: el tokenizador es muy compacto y produce segmentaciones poco eficientes en textos técnicos o multilingües.
- Alucinación y coherencia limitada: en los ejemplos de la model card las continuaciones derivan semánticamente a partire de pocas decenas de tokens (por ejemplo, mezcla colonias revolucionarias con 1876).
- Sin fases de instrucción, RLHF/DPO ni alineación: no responde a instrucciones de forma fiable.
- Sesgos no evaluados: no hay análisis de sesgos demográficos ni sociales publicado; el entrenamiento en FineWeb-Edu introduce el sesgo típico del corpus web filtrado.
- Idiomas: no se declara soporte multilingüe; se asume inglés por la fuente de datos.
- En el README figuran dos identificadores distintos: `SLM-Records/SupraLabs__SupraGDN-5M` en el Hub y `SupraLabs/SupraGDN-5M` en el ejemplo de código. El segundo puede no resolver; conviene usar el ID del Hub.
- Dependencia de `modeling_gatedflow.py` con `custom_code`: requiere ejecución con `trust_remote_code` o copia local del fichero, lo que introduce riesgo de ejecución de código no auditado.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de alineación y el bajo rendimiento hacen imprescindible un fine-tuning y evaluación propios antes de cualquier despliegue en producción.
- En el repo el tamaño declarado es 0.0 GB en los metadatos del Hub y no hay pipeline declarado; no hay garantía de reproducibilidad card/código más allá de los escasos datos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/SupraLabs__SupraGDN-5M
- Fichero de modelado necesario (`modeling_gatedflow.py`): distribuido junto al repo del modelo, debe descargarse a mano
- Ficheros auxiliares del repo: `config.json`, `model.safetensors`, `tokenizer.json`
- FineWeb-Edu (dataset de entrenamiento): no se enlaza URL en la model card; corresponde al dataset FineWeb-Edu `sample-10BT` de Hugging Face
- No se han publicado paper, blog, demo ni repositorio adicional en la información disponible.
