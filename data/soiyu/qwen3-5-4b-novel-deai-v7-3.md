# soiyu/Qwen3.5-4B-Novel-DeAI-v7.3

## Resumen

Qwen3.5-4B-Novel-DeAI-v7.3 es un modelo derivado de Qwen/Qwen3.5-4B, publicado por el autor soiyu dentro del proyecto "改笔 Gaibi", especializado en reescribir texto en chino para eliminar rasgos de escritura generada por IA ("des-AI") y pulir borradores de novela web china. No es un modelo de propósito general: está ajustado con instrucciones y datos para reescribir y humanizar prosa en chino manteniendo fidelidad a entidades, trama, cifras y formato del original.

Técnicamente se obtiene mediante ajuste fino LoRA sobre el modelo base Qwen3.5-4B, con un proceso declarado de SFT seguido de dos etapas de ORPO (una para evitar copiar literalmente el original y otra de destilación on-policy para preservar fidelidad), y posterior fusión en precisión Float32. El repositorio distribuye pesos BF16 completos, el adaptador PEFT y un LoRA en formato GGUF F16 para usarse con llama.cpp sobre un Qwen3.5-4B cuantizado.

Su relevancia radica en un nicho muy concreto: la industria de novela web y contenido en chino, donde los borradores generados por IA se detectan por fórmulas repetitivas, ritmo uniforme y prosa excesivamente pulida. El modelo incluye un pipeline de troceado por párrafos y parámetros de muestreo recomendados, orientados a ejecución local en GPU de 6 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5, con módulos Attention, Gated DeltaNet y SwiGLU) con ajuste LoRA `r=32, alpha=64` en 12 tipos de módulo |
| Parametros totales | Etiquetado como 4B en el nombre; cifra exacta no disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | El autor recomienda configurar 4096 en despliegue (`--max-model-len 4096`, `-c 4096`); contexto máximo nativo del base no disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` y `Q8_0` (comunitarias o a generar por el usuario); pesos BF16 completos; LoRA PEFT y LoRA GGUF F16 |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 fusionado y PEFT), GGUF (LoRA F16) |
| Tamano del repositorio | 9,7 GB (pesos completos aproximadamente 9,32 GB) |
| Modalidad | Texto a texto (el tag de Hugging Face incluye image-text-to-text por herencia del base, no se documenta uso multimodal) |
| Temperatura recomendada | 0,62 (0,62-0,72) |
| Top-p recomendado | 0,90 |
| Repetition penalty | 1,08 |
| Modo thinking | Desactivado obligatoriamente (`enable_thinking=False`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y aplica LoRA sobre 12 categorías de módulo que abarcan capas de atención, módulos Gated DeltaNet y capas SwiGLU, con `r=32` y `alpha=64`. El autor describe tres fases: SFT con datos de "alta refundición" orientados a reescribir en lugar de sustituir sinónimos; una primera etapa de ORPO para penalizar la copia literal del borrador; y una segunda etapa de ORPO combinando pérdidas de fidelidad y destilación on-policy, que constituye la versión v7.3. El resultado se fusiona en Float32 y se publica en BF16.

El ajuste se realizó con corpus en chino de novela web y prosística, con modo thinking desactivado en entrenamiento, lo que explica la instrucción de no habilitar cadena de razonamiento en inferencia. El autor indica que no se trata de un modelo de sustitución sinonímica, sino de un reordenador de sintaxis, ritmo, registro y diálogo. No hay datos públicos sobre número de tokens de entrenamiento, composición exacta del dataset, uso de RLHF adicional ni detalles de decodificación especulativa.

Como complemento, el proyecto publica una canalización de reescritura "Clean-Chunk" (`clean_chunk.py` y `deai_novel.py`) que trocea capítulos largos en bloques de 280-350 caracteres chinos, reescribe cada bloque y reconstruye la maquetación original, mitigando los fallos típicos de un modelo de 4B al procesar textos de miles de caracteres.

## Capacidades

- Reescritura profunda de prosa en chino: reordena sintaxis, fraseo, ritmo y registro, en lugar de sustituir términos uno a uno.
- Eliminación de marcadores de texto generado por IA: fórmulas negativas en paralelo, guiones explicativos, sinónimos tópicos repetidos, cierres de párrafo reflexivos y prosa uniforme.
- Conservación de entidades: nombres, lugares, tiempos, cifras, habilidades y pistas argumentales, con un 50/50 (100 %) de retención declarado en el benchmark del autor.
- Reescritura de diálogo: ajuste de voz por personaje, tics, pausas, elisiones e interrupciones.
- Control de longitud: mantiene el 85-105 % del original por defecto y permite comprimir al 60-85 % en párrafos claramente inflados sin perder contenido.
- Preservación de formato: número de párrafos, saltos de línea, líneas en blanco y sangría inicial.
- Compatible con el stack estándar: `transformers` (con `Qwen3_5ForConditionalGeneration`), `vLLM` con API compatible OpenAI, `llama.cpp`/`llama-server` con LoRA GGUF, y despliegue en endpoints.
- No documentado: tool calling, function calling, razonamiento multi-paso visible, uso de agentes, visión, audio o matemáticas. El modo thinking está explícitamente desactivado en entrenamiento.

## Casos de uso

- Limpieza de borradores de novela web: se trocea el capítulo en bloques de 280-350 caracteres y se pasa cada bloque con el prompt de sistema del modelo, que reescribe la prosa manteniendo trama y personajes; es el caso de uso principal y para el que existe pipeline publicado.
- Reducción de "AI feel" en capítulos generados por LLM: si un autor usa otro modelo para redactar capítulos y quiere que la prosa no parezca sintética, este modelo actúa como segunda pasada editorial con detección de fórmulas repetidas.
- Edición con restricción de longitud: para regiones de pago o formatos con cupo fijo de caracteres, el modelo permite comprimir párrafos inflados al 60-85 % conservando hechos y citas.
- Reescritura de diálogos o personajes: cuando los propios lectores o editores señalan voces planas, el modelo reescribe las líneas con distinto ritmo verbal por personaje.
- Editoriales y freelancers con GPU de consumo: en una RTX 2060, con base Q4_K_M y LoRA GGUF F16, el autor reporta 43-50 tokens por segundo, lo que permite un flujo local sin servicios cloud ni envío de manuscritos a terceros.
- Integración como API en herramientas internas: desplegado con `vLLM` o servidor compatible OpenAI, puede consumirse desde un backoffice editorial o desde un editor web para revisiones bajo demanda.
- Detección y prueba cruzada de estilo: combinado con detectores de "sabor a IA" en chino, sirve para validar si una reescritura realmente reduce la señal de máquina.

## Benchmarks y rendimiento

El autor reporta las siguientes métricas en su benchmark propio, evaluado con la API de Tencent Zhuque sobre 10 capítulos completos de 2.128-3.815 caracteres en géneros distintos (policíaco, xianxia, contemporáneo romántico, intriga política, ciencia ficción, renacimiento, fantasía, roman histórico, paranormal, post-apocalíptico):

| Metrica | Valor | Notas |
|---|---|---|
| Tasa de capítulos completamente humanizados | 86,52 % | Según el autor, con la API Tencent Zhuque |
| Retención de entidades clave | 50/50 (100 %) | En 10 capítulos |
| Rendimiento local | 43-50 tok/s | RTX 2060, 6 GB VRAM, base Q4_K_M + LoRA GGUF F16 |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni otros estándares generales, y no hay comparación directa con modelos similares publicada. Los datos anteriores proceden exclusivamente de la evaluación propia del autor y no han sido verificados por terceros.

## Requisitos de hardware

- Pesos BF16 completos: el repositorio ocupa 9,7 GB (aproximadamente 9,32 GB de pesos), lo que requiere del orden de 10-12 GB de VRAM o descarga en CPU con memoria RAM suficiente; no es apto para una GPU de 6-8 GB en BF16.
- Cuantización Q4_K_M del base Qwen3.5-4B más LoRA GGUF F16 (129,9 MB): aproximadamente 6 GB de VRAM, con un caso probado por el autor en RTX 2060 a 43-50 tokens por segundo.
- GPUs recomendadas: RTX 2060 (6 GB) para el caso mínimo documentado; RTX 3060/4060/4070, RTX 4090 y GPUs de datacenter (A100, H100) para servir con `vLLM` o `SGLang` y atender varios usuarios.
- Despliegue: `transformers` (BF16, `Qwen3_5ForConditionalGeneration`), `vLLM` (`--dtype bfloat16 --max-model-len 4096`) con API compatible OpenAI, `llama.cpp`/`llama-server` con `-ngl 99 -c 4096 --reasoning off --reasoning-budget 0` y LoRA GGUF F16, y `SGLang` mencionado en la model card.
- Latencia y throughput: únicamente el dato del autor de 43-50 tok/s en RTX 2060 con cuantización Q4_K_M; no hay datos de latencia, concurrencia o throughput para configuraciones de servidor.
- Configuración de inferencia recomendada: `temperature=0.62`, `top_p=0.90`, `min_p=0.0`, `repetition_penalty=1.08`, `max_new_tokens=640`, modo thinking desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| soiyu/Qwen3.5-4B-Novel-DeAI-v7.3 | 4B (base) | 4096 recomendado | Reesritura y humanización en chino, sin modos de razonamiento | Apache-2.0 | Hugging Face, LoRA GGUF, PEFT |
| Qwen/Qwen3.5-4B | 4B | No disponible en esta ficha | Modelo base generalista chino/multilingüe | Según el repositorio del base, no disponible en esta ficha | Hugging Face |
| Modelos de reescritura de estilo en chino (no específicos de novela) | No disponible | No disponible | Parafraseo y transferencia de estilo | No disponible | No disponible |

En la información disponible no aparece ninguna comparativa con modelos equivalentes del mismo nicho ni de tamaño parecido. La única referencia segura es el propio modelo base Qwen3.5-4B frente a la variante ajustada; el autor menciona también un servicio online de 27B del mismo proyecto para artículos de WeChat, sin publicar métricas ni pesos comparables.

## Limitaciones y advertencias

- Solo chino: el modelo está ajustado y evaluado únicamente en `zh`; su comportamiento en otros idiomas no está documentado y cabría esperar degradación o salida en chino tras textos en otros idiomas.
- Pensamiento desactivado: el autor exige `enable_thinking=False`; habilitar razonamiento interno empeora la salida, porque el entrenamiento se hizo sin él. No usar como modelo de razonamiento.
- Longitud por bloque: por encima de 280-350 caracteres chinos el modelo tiende a "trampear", copiando literalmente tramos y repitiéndose al final del bloque; no recomendado para capítulos completos en una única generación.
- Riesgo de deriva en reescrituras agresivas: aunque el autor publica un 100 % de retención de entidades en su propio test, no hay validación independiente; se recomienda revisión humana en textos con cronologías, cifras o nombres críticos.
- Sesgo y estilo del corpus: el modelo refuerza convenciones de novela web china (focalización en acción y diálogo), por lo que aplanaría prosa literaria deliberadamente formal o experimental.
- Licencia Apache-2.0 declarada, con base Qwen, lo que permite uso comercial según la ficha; aun así, debe verificarse la licencia del modelo base y de los datos de entrenamiento antes de uso comercial.
- LoRA en GGUF: la versión en llama.cpp no está documentada con resultados equivalentes de calidad al BF16 fusionado; la calidad del adaptador bajo cuantización Q4_K_M del base no se ha medido de forma independiente.
- La evaluación del 86,52 % de humanización usó la API de Tencent Zhuque, un detector concreto; otros detectores pueden ofrecer otro sesgo y el resultado no debe extrapolarse a todos los evaluadores.
- Metadatos contradictorios: el pipeline declarado es `text-generation` y el idioma `zh`, pero los tags incluyen `image-text-to-text`; no hay documentación de capacidades multimodales, por lo que debe asumirse solo texto.
- No se aportan datos sobre cuantizaciones Q2/Q3/Q5/Q6 ni sobre el comportamiento en CPU, por lo que el despliegue en entornos sin GPU no tiene cifras de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/soiyu/Qwen3.5-4B-Novel-DeAI-v7.3
- Repositorio del pipeline Clean-Chunk: https://github.com/soiyu/Qwen3.5-Novel-DeAI
- Estudio online 27B (artículos y novela): https://no.aishownow.cn/
- Detector de "sabor a IA" gratuito: https://no.aishownow.cn/checker.html
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
