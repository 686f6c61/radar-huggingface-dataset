# oguzhanercan/Mavera-9B-FLASH

## Resumen

Mavera-9B-FLASH es un modelo borrador (draft model) especializado en decodificación especulativa de tipo EAGLE-3, desarrollado por el usuario oguzhanercan como acelerador de inferencia para el modelo objetivo BILGEM-AI/Bilge-9B-base, creado por TÜBİTAK BİLGEM. No es un modelo de lenguaje autónomo: no puede generar texto por sí solo y requiere siempre el modelo objetivo para verificar cada token propuesto.

Técnicamente es un decoder de un único bloque Transformer (GQA con 32 cabezas de consulta y 8 de clave/valor, dimensión de cabeza 128, SwiGLU con tamaño intermedio 4096 y QK-norm) de 167,79 millones de parámetros entrenables, que se ejecuta de forma recurrente para proponer tokens. Se distribuye en dos variantes según el vocabulario de salida: 16K (por defecto, 467 MB en BF16) y 32K (598 MB en BF16). El repositorio ocupa 1,1 GB y soporta turco e inglés.

Su relevancia radica en que permite acelerar la inferencia del modelo objetivo sin modificarlo: Bilge-9B-base verifica cada token propuesto, de modo que en aritmética exacta las salidas greedy no cambian. Está integrado con vLLM 0.35.0 mediante el método `eagle3` y se ha probado en GPUs A100 (40 y 80 GB) y RTX 3090 (24 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EAGLE-3 drafter: un bloque decoder Transformer (GQA, 32 cabezas query / 8 KV, head dim 128, SwiGLU intermedio 4096, QK-norm), ejecución recurrente por token propuesto |
| Parametros totales | 167,79 M parámetros entrenables (no incluye embeddings, que se toman del modelo objetivo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como valor propio del drafter; en las pruebas se usó `max-model-len` de 8192 en A100 y 2048 en GPU de 24 GB |
| Tipos de cuantizacion | No disponible; solo se ha probado en BF16 |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (etiqueta `license: other`) |
| Formato de pesos | safetensors (BF16); variantes `16k/` y `32k/` |
| Modelo base | BILGEM-AI/Bilge-9B-base (revisión 80a1afcddd45b33cebad7924d3233316d33dde88) |
| Tamaño del repositorio | 1,1 GB |
| Motor probado | vllm==0.35.0 (torch 2.14.0+cu130, transformers 5.25.1) |

## Arquitectura y entrenamiento

El drafter sigue el diseño EAGLE-3: un único bloque decoder Transformer que se ejecuta recurrentemente para proponer cada token. Recibe como entrada las salidas del residual stream de las capas 12, 24 y 35 del decoder objetivo (indexadas desde 1; en vLLM se configura con `eagle_aux_hidden_state_layer_ids = [12, 24, 35]`), que se concatenan (3 × 4096) y se proyectan a 4096. La cabeza de salida es un subconjunto de filas del `lm_head` propio de Bilge-9B-base, seleccionado por frecuencia de tokens al estilo FR-Spec; las filas se copian sin reentrenar y los tensores índice `t2d`/`d2t` mapean los ids del borrador de vuelta a los ids del objetivo. Los tokens fuera del vocabulario del borrador no pueden proponerse, pero el objetivo sigue emitiéndolos durante la verificación. No se incluyen embeddings de tokens: vLLM usa los del modelo objetivo.

El entrenamiento mantuvo congelado el modelo objetivo. El drafter se entrenó con recuperación de gradiente KL de Soft-MTP (3 horizontes con pesos 0,5/0,3/0,2) y desenrollado de test en tiempo de entrenamiento de EAGLE-3, sobre continuaciones de Bilge-9B-base más un corpus de texto de destilación en línea. El checkpoint M2 corresponde a 1920 pasos de optimizador, con un pool de entrenamiento de 4,65 M de tokens (incluye prefijos de contexto largo no supervisados) y 4,63 M de posiciones supervisadas acumuladas en el horizonte 1.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa EAGLE-3 sobre Bilge-9B-base (no genera texto de forma autónoma).
- Propuesta de tokens verificados por el modelo objetivo; en aritmética exacta, las salidas greedy son idénticas a las del objetivo.
- Dos variantes de vocabulario de salida: 16K (recomendada) y 32K, con la misma cobertura de velocidad pero mayor cobertura de vocabulario en la de 32K.
- Integración con vLLM 0.35.0 tanto en servidor compatible con OpenAI (`vllm serve`) como en API offline de Python.
- Soporte de turco e inglés, heredado del modelo objetivo.
- Sin soporte de tool calling, agentes, visión ni audio propio (depende de las capacidades del modelo objetivo).
- Configuración de `num_speculative_tokens=3` en las pruebas publicadas.

## Casos de uso

- Servicio de inferencia de baja latencia con Bilge-9B-base: desplegar el par objetivo + drafter en vLLM con `speculative-config` para reducir el tiempo por token en cargas greedy, manteniendo la calidad del modelo objetivo.
- Chat y asistentes en turco e inglés: usar el drafter para acelerar respuestas multi-turno del modelo objetivo, con `max-model-len` de hasta 8192 en A100.
- Generación de código y matemáticas en producción: el ejemplo de la model card resuelve un problema aritmético paso a paso en turco con decodificación greedy, escenario donde la decodificación especulativa aporta ganancias de throughput.
- Evaluación comparativa de técnicas de aceleración: sirve como referencia reproducible para medir la relación entre número de tokens especulativos, tasa de aceptación y latencia en A100 40/80 GB.
- Investigación sobre decodificación especulativa: el código de entrenamiento, los protocolos de evaluación y las limitaciones están publicados en GitHub, lo que permite reproducir y extender el método.
- Despliegue en GPU de consumo: en una RTX 3090 de 24 GB se ha verificado la carga y generación de ambas variantes (16K y 32K) con `--max-model-len 2048 --gpu-memory-utilization 0.93`.
- Integración en pipelines existentes de vLLM: al ser un drafter compatible con `eagle3`, se añade a un despliegue ya existente de Bilge-9B-base sin modificar el modelo objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye cifras de aceleración, tasa de aceptación ni comparativas numéricas; solo documenta el entorno de pruebas (A100 40/80 GB y RTX 3090 24 GB, BF16, greedy, `num_speculative_tokens=3`) y remite a GitHub para los protocolos de evaluación.

## Requisitos de hardware

- VRAM del drafter: 467 MB (variante 16K) o 598 MB (variante 32K) en BF16, según el tamaño de pesos indicado en la model card.
- VRAM del modelo objetivo: aproximadamente 17,3 GiB solo para Bilge-9B-base, más la caché KV.
- GPU recomendadas: NVIDIA A100-SXM4 40 GB y 80 GB (sm_80), entorno donde se ejecutaron los benchmarks.
- GPU de consumo: NVIDIA RTX 3090 24 GB (sm_86) verificada para carga y generación con ambas variantes; requiere `--max-model-len 2048 --gpu-memory-utilization 0.93`.
- Opciones de despliegue: vLLM 0.35.0 con `speculative-config` método `eagle3` (servidor OpenAI-compatible u offline). No probado en SGLang, TensorRT-LLM ni llama.cpp.
- Limitaciones de despliegue: no se ha probado con objetivos cuantizados, tensor parallelism ni muestreo estocástico.
- Latencia y throughput: no disponibles; la model card no publica cifras concretas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mavera-9B-FLASH | Drafter EAGLE-3 para Bilge-9B-base | 167,79 M entrenables | No disponible (pruebas con 8192/2048) | bilge-community-1.0 | Hugging Face + GitHub |
| Modelo objetivo BILGEM-AI/Bilge-9B-base | LLM base | 9B (según nombre) | No disponible | No disponible | Hugging Face (gated) |
| Otros drafters EAGLE-3 | Drafter especulativo | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar rendimiento numérico con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: no puede generar texto sin Bilge-9B-base y no debe usarse como sustituto del mismo.
- En aritmética exacta las salidas greedy no cambian, pero en el servicio por defecto en BF16 no son bit-idénticas a las del objetivo; la model card remite a la sección "Numerical behaviour" para detalles.
- Los tokens fuera del vocabulario del drafter (16K o 32K) no pueden proponerse, aunque el objetivo sí puede emitirlos durante la verificación.
- Solo se ha probado en vLLM 0.35.0; no hay validación en SGLang, TensorRT-LLM ni llama.cpp.
- No se ha probado con objetivos cuantizados, tensor parallelism ni muestreo estocástico; el uso en esos escenarios queda sin verificar.
- El modelo objetivo BILGEM-AI/Bilge-9B-base está restringido (gated): hay que aceptar su licencia en Hugging Face e iniciar sesión antes de descargarlo.
- La licencia bilge-community-1.0 debe revisarse antes de cualquier uso comercial; la model card no detalla sus términos.
- El proyecto es un trabajo independiente no respaldado, aprobado, probado, certificado ni validado por TÜBİTAK ni por TÜBİTAK BİLGEM.
- El repositorio no registra descargas ni "likes" en el momento de la consulta, lo que indica una adopción muy limitada y ausencia de validación comunitaria.
- El aviso de archivos modificados (Apache-2.0 §4(b)) indica que `lm_head.weight` contiene 16.000 o 32.000 filas copiadas sin cambios de Bilge-9B-base; el resto de tensores son nuevos o índices.
- La lista completa de limitaciones está en GitHub y no se reproduce en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oguzhanercan/Mavera-9B-FLASH
- Repositorio GitHub: https://github.com/Oguzhanercan/Mavera-9B-FLASH
- Web del autor: https://oguzhanercan.github.io/
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Referencias arXiv citadas en las etiquetas: arxiv:2211.17192, arxiv:2302.01318, arxiv:2401.15077, arxiv:2503.01840, arxiv:2610.38331, arxiv:2502.14856
