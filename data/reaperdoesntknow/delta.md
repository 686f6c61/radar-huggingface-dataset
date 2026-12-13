# reaperdoesntknow/delta

## Resumen

delta es un checkpoint de investigación de la familia TAMELM publicado por el usuario reaperdoesntknow en Hugging Face. Se trata de un modelo de lenguaje causal con arquitectura propia (`tamelm_two_axis`) que combina atención enrutada (routed attention), atención de profundidad (depth attention) y una mezcla de expertos (MoE) sin descarte de tokens (dropless). El repositorio incluye pesos, configuración, tokenizer y el código de modelado personalizado (`modeling_tamelm.py`), lo que lo convierte en un artefacto orientado a explorar una configuración arquitectónica concreta más que a un uso productivo inmediato.

El modelo tiene 410.256.184 parámetros totales según los safetensors publicados, 28 capas, dimensión de embedding de 512 y una ventana de contexto configurada de 1024 tokens. La configuración declara 4 expertos con top-k 2, 16 cabezas de consulta y 2 cabezas de clave/valor, además de un mecanismo de profundidad con 4 cabezas y 16 slots. El vocabulario es de 49.152 tokens.

La relevancia de delta es fundamentalmente investigadora: permite examinar una implementación concreta de atención enrutada y MoE con backend FlexAttention y GEMM agrupado en Triton. No obstante, la model card no documenta receta de entrenamiento, datos utilizados, número de tokens, evaluación reproducible ni licencia, por lo que cualquier evaluación de calidad debe realizarse de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM (`tamelm_two_axis`), transformer con atención enrutada, atención de profundidad y MoE dropless |
| Parametros totales | 410.256.184 |
| Parametros activos | no disponible (MoE con 4 expertos y top-k 2; el autor no publica el recuento activo) |
| Longitud de contexto | 1024 tokens (máximo configurado) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (no se declara licencia en el repositorio) |
| Formato de pesos | safetensors, con código de modelado personalizado (`modeling_tamelm.py`) |

## Arquitectura y entrenamiento

delta implementa la arquitectura TAMELM en su variante `tamelm_two_axis`. La configuración publicada describe 28 capas con dimensión de embedding 512, 16 cabezas de consulta y 2 cabezas de clave/valor (atención con GQA), y un bloque de mezcla de expertos con 4 expertos, top-k 2 y dimensión oculta de experto de 2048. Además incorpora un mecanismo de "depth attention" con dimensión 512, 4 cabezas y 16 slots, que constituye el eje adicional que da nombre a la variante de dos ejes. El backend de atención es `flex` (FlexAttention de PyTorch) y el de expertos es `grouped` (GEMM agrupado, con aceleración opcional en Triton y CUDA). La implementación incluye alternativas densas de referencia para los componentes acelerados.

El autor no documenta la receta de entrenamiento: no se especifican datasets ni sus licencias, preprocesado, número de tokens, duración, optimizador, hardware ni criterios de selección de checkpoints. Tampoco se indica si hubo RLHF, DPO u otra fase de alineamiento. La model card advierte explícitamente que los nombres de arquitectura y los campos de configuración describen la implementación, no una capacidad de razonamiento demostrada ni un rendimiento medido. El campo `use_cache` está a `false` y la versión de Transformers registrada es 5.5.0, dato que debe tratarse como metadato de exportación y no como bloqueo de dependencias probado.

## Capacidades

- Generación de texto causal: es la única tarea declarada en el pipeline (`text-generation`).
- Mezcla de expertos con enrutamiento top-k 2 sobre 4 expertos, lo que en teoría permite especialización por token, aunque no se documenta evidencia empírica.
- Atención con FlexAttention y backend de expertos agrupado, con alternativas densas de referencia para ejecución sin aceleración.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe; el vocabulario de 49.152 tokens es compatible con tokenizers multilingües habituales, pero no hay confirmación.
- No se documentan capacidades especiales como modo de razonamiento, visión o audio.
- No se documenta ningún modo de pensamiento ni etiquetas think.

## Casos de uso

- Investigación de arquitecturas MoE: el repositorio permite inspeccionar y ejecutar una implementación concreta de MoE dropless con enrutamiento top-k 2 y comparar su comportamiento con alternativas densas de referencia incluidas en el propio código.
- Estudio de atención enrutada y atención de profundidad: los investigadores pueden analizar cómo interactúan el eje de secuencia y el eje de profundidad en un modelo de 28 capas con dimensión 512, un tamaño manejable para experimentos controlados.
- Reproducción de experimentos académicos: al incluir `config.json`, tokenizer y código de modelado, sirve como base para replicar configuraciones y medir el efecto de variaciones en número de expertos, top-k o slots de profundidad.
- Pruebas de backend y kernel: la implementación con FlexAttention y GEMM agrupado en Triton permite evaluar el rendimiento de estos backends frente a las alternativas densas en distintas GPU.
- Docencia y formación: un modelo de 410 millones de parámetros con código legible es adecuado para explicar mecanismos de MoE y atención personalizada en cursos avanzados de aprendizaje profundo.
- Evaluación de robustez y sesgos en modelos de investigación: permite medir alucinación, sesgo y memorización en un checkpoint sin alineamiento documentado, como paso previo a cualquier uso en aplicaciones sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 1,6 GB solo para pesos (410 M de parámetros a 4 bytes), más memoria para activaciones y caché; con contexto de 1024 tokens el consumo adicional es moderado.
- VRAM estimada en float16/bfloat16: alrededor de 0,8 GB para pesos, aunque el autor publica los pesos en float32 y no documenta conversión.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM debería poder cargar el modelo en precisión nativa; para aprovechar FlexAttention y el GEMM agrupado en Triton se recomienda hardware CUDA moderno (por ejemplo, A100, H100, RTX 4090, RTX 3090).
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090), aunque no se ha validado una receta de carga end-to-end según la model card.
- Opciones de despliegue: transformers con código remoto (`trust_remote_code=True`) es la vía prevista por el autor; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF o cuantizados limita estas alternativas.
- Latencia y throughput: no disponibles; el autor no publica mediciones y advierte que la compatibilidad de backends depende del runtime, el hardware y los paquetes instalados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| delta (reaperdoesntknow) | 410 M | 1024 | TAMELM con MoE y depth attention | no disponible | Hugging Face, código remoto |
| Qwen2.5-0.5B | 494 M | 32.768 | Transformer denso con GQA | Apache 2.0 | Hugging Face, amplio ecosistema |
| SmolLM2-360M | 362 M | 8.192 | Transformer denso | Apache 2.0 | Hugging Face, integración transformers |
| TinyLlama-1.1B | 1,1 B | 2.048 | Transformer denso (Llama) | Apache 2.0 | Hugging Face, amplio ecosistema |

La comparación es únicamente estructural: delta no publica benchmarks, por lo que no puede establecerse una comparación de rendimiento con estas alternativas. Frente a ellas, delta destaca por su arquitectura experimental y su contexto reducido (1024 tokens), mientras que los modelos citados ofrecen licencias claras, contextos mayores y soporte consolidado en herramientas de despliegue.

## Limitaciones y advertencias

- Ausencia de licencia: el repositorio no declara licencia, por lo que no se autoriza explícitamente la redistribución ni el uso comercial; debe confirmarse con el propietario antes de cualquier despliegue.
- Sin receta de entrenamiento documentada: se desconocen datasets, número de tokens, optimizador y criterios de selección, lo que impide evaluar la procedencia y calidad de los datos.
- Sin evaluación reproducible: no hay benchmarks, comparativas ni métricas de calidad publicadas; la model card advierte que la configuración no es evidencia de capacidad de razonamiento.
- Riesgo de alucinación y sesgo: al no documentarse alineamiento ni filtrado, la salida puede ser incorrecta, sesgada o insegura, y no debe usarse sin verificación independiente en decisiones relevantes.
- Contexto limitado: 1024 tokens es una ventana corta para tareas de contexto largo, conversaciones multi-turno extensas o análisis de documentos.
- Idiomas no especificados: no hay confirmación de cobertura multilingüe ni de calidad por idioma.
- Código personalizado: requiere `trust_remote_code=True` y revisión previa de `modeling_tamelm.py`; se recomienda fijar una revisión del repositorio para reproducibilidad.
- Dependencias no bloqueadas: la versión de Transformers registrada (5.5.0) es metadato de exportación, no un lockfile probado, y la compatibilidad de FlexAttention y Triton depende del entorno.
- Sin receta de carga validada: el autor indica que no se ha validado un flujo end-to-end de carga y generación, por lo que pueden aparecer errores en tiempo de ejecución.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/delta
- Archivos del repositorio: https://huggingface.co/reaperdoesntknow/delta/tree/main
- Configuración publicada: https://huggingface.co/reaperdoesntknow/delta/blob/main/config.json
- Implementación del modelo: https://huggingface.co/reaperdoesntknow/delta/blob/main/modeling_tamelm.py
