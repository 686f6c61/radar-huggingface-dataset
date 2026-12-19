# reaperdoesntknow/TameLM

## Resumen

TameLM es un checkpoint de lenguaje de tipo experimental publicado por el usuario reaperdoesntknow en Hugging Face bajo el identificador `reaperdoesntknow/TameLM`. Implementa una arquitectura propia denominada TAMELM (tipo `tamelm_two_axis`), que combina atención enrutada, atención de profundidad (*depth attention*) y un mezclador de expertos sin descarte (*dropless MoE*). El repositorio incluye los pesos en safetensors, el `config.json`, los activos del tokenizador y el código de modelo personalizado `modeling_tamelm.py`.

El modelo tiene 1.431.506.840 parámetros totales según los metadatos del Hub, 12 capas, dimensión de embedding 768, 16 expertos con top-k 2 y una longitud máxima de secuencia configurada de 8192 tokens. Se trata de un concepto de investigación sobre una configuración arquitectónica concreta, no de un modelo con receta de entrenamiento ni evaluación reproducible documentada. Su relevancia radica en el interés arquitectónico (MoE sin descarte, atención de profundidad, mecanismo *fold/unfold* de razonamiento) más que en un rendimiento demostrado.

La model card advierte explícitamente de que los nombres de arquitectura y los campos de configuración describen la implementación, no capacidades de razonamiento ni resultados de benchmarks. No se declara licencia ni idiomas soportados, y no se ha validado una receta de carga y generación extremo a extremo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM (`tamelm_two_axis`), transformer con atención enrutada, depth attention y MoE dropless |
| Parametros totales | 1.431.506.840 |
| Parametros activos | no disponible (MoE con 16 expertos y top-k 2; no se publica el recuento de parámetros activos) |
| Longitud de contexto | 8192 tokens (máximo configurado) |
| Tipos de cuantizacion | no disponible (dtype configurado: float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (no se declara licencia en el repositorio) |
| Formato de pesos | safetensors (repo de 11,5 GB; incluye `config.json`, tokenizador y `modeling_tamelm.py`) |

Otros parámetros de configuración publicados: 12 capas, dimensión de embedding 768, 32 cabezas de query, 2 cabezas key/value, 16 expertos, top-k 2, dimensión oculta de experto 1536, depth mode `attention`, depth dimension 256, 8 cabezas de profundidad, 4 slots de profundidad, backend de atención `flex`, backend de experto `grouped`, vocabulario 49152, `use_cache: false` y versión de Transformers registrada 5.5.0.

## Arquitectura y entrenamiento

La arquitectura es un transformer de 12 capas y dimensión 768 con atención enrutada y atención de profundidad (*depth attention*, 256 dimensiones, 8 cabezas, 4 slots). El componente MoE tiene 16 expertos con top-k 2 y dimensión oculta de 1536, configurado como *dropless* (sin descarte de tokens). El backend de atención puede usar FlexAttention y el de expertos grouped-GEMM con Triton, con alternativas densas/de referencia en la implementación. El repositorio incluye además `FoldUnfoldReasoning`, con `reasoning_mode="fold_unfold"`, 3 pasos de razonamiento, 2 slots, 4 cabezas, lectura directa, plegado inicial, revisita completa, sesgo de posición relativa y embeddings sinusoidales, más 2 bancos de expertos con bank top-k 2.

No se documenta receta de entrenamiento: no se especifican datasets ni sus licencias, preprocesado, número de tokens, duración, optimizador, hardware ni criterios de selección de checkpoint. Tampoco se indica si hubo RLHF, DPO u otro ajuste. La model card subraya que un límite de secuencia configurado no es evidencia de calidad en contexto largo y que un dtype configurado no informa de la precisión de entrenamiento.

## Capacidades

- Generación de texto autoregresiva mediante `AutoModelForCausalLM` (clase `TAMELM`).
- Atención enrutada y atención de profundidad como mecanismos arquitectónicos propios.
- Mezclador de expertos dropless con 16 expertos y top-k 2.
- Mecanismo `FoldUnfoldReasoning` configurado para razonamiento en varios pasos (3 pasos, 2 slots), sin resultados medidos publicados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad demostrada; solo existe la configuración `fold_unfold`.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- `use_cache` está configurado como `false`, lo que afecta al rendimiento en generación autoregresiva.

## Casos de uso

- Investigación arquitectónica sobre MoE dropless: el modelo sirve para estudiar el comportamiento de un MoE con 16 expertos y top-k 2 sin descarte de tokens, comparando su implementación con alternativas densas incluidas en el propio código.
- Estudio de atención de profundidad y atención enrutada: útil para experimentar con depth attention (256 dimensiones, 8 cabezas, 4 slots) y evaluar su efecto frente a atención estándar en tareas controladas.
- Experimentos con `FoldUnfoldReasoning`: permite probar el modo `fold_unfold` con 3 pasos y 2 slots en tareas de razonamiento sintético, siempre con evaluación propia.
- Pruebas de backend de atención y expertos: el código incluye FlexAttention y grouped-GEMM con Triton, por lo que puede emplearse para validar compatibilidad de backends en distintos entornos CUDA.
- Reproducción de configuraciones: al fijar una revisión del repositorio, se puede reproducir exactamente la configuración `tamelm_two_axis` para estudios comparativos internos.
- Evaluación de seguridad y sesgos en modelos de investigación: antes de cualquier uso aplicado, el modelo puede someterse a pruebas de memorización, sesgo y alucinación, tal como recomienda la propia model card.
- Docencia y formación: como ejemplo práctico de implementación de un transformer con MoE y código de modelo personalizado en Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se afirman puntuaciones de benchmark, mejoras comparativas ni garantías de preparación para producción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 1.431.506.840 parámetros, en float32 (dtype configurado) los pesos ocupan aproximadamente 5,7 GB; en float16/bfloat16 rondarían 2,9 GB; en cuantización de 8 bits, unos 1,4 GB, y en 4 bits, unos 0,7 GB. Estas cifras son estimaciones a partir del recuento de parámetros, no datos publicados.
- GPU recomendadas: no disponible. El código contempla FlexAttention y grouped-GEMM con Triton, lo que requiere CUDA y paquetes compatibles; la compatibilidad depende del runtime, el hardware y las versiones instaladas.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8-16 GB en cuantizaciones bajas, pero no hay validación publicada.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (código personalizado, no arquitectura integrada). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. `use_cache` está configurado como `false`, lo que previsiblemente penaliza la generación autoregresiva.
- No se ha validado una receta de carga y generación extremo a extremo para esta model card.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información disponible. Como referencia de categoría, el modelo se sitúa en el rango de ~1,4 mil millones de parámetros con contexto de 8192 tokens, pero no hay datos de rendimiento que permitan una comparación rigurosa con alternativas.

## Limitaciones y advertencias

- No se declara licencia en el repositorio; la model card indica que no asigna una nueva licencia ni la infiere de backbone, framework o dependencia. Confirmar términos con el propietario antes de redistribuir o desplegar.
- No hay receta de entrenamiento ni evaluación reproducible: se desconocen datasets, licencias de datos, número de tokens, optimizador y hardware.
- No se han publicado benchmarks ni métricas de calidad; no hay evidencia de capacidad de razonamiento ni de rendimiento en contexto largo.
- El límite de 8192 tokens es una configuración, no una garantía de calidad en secuencias largas.
- Riesgo de alucinación, sesgo y contenido inseguro: la model card recomienda evaluar precisión, sesgo, memorización y seguridad antes de usar la salida en aplicaciones.
- Código de modelo personalizado: requiere `trust_remote_code=True`; revisar `modeling_tamelm.py` antes de habilitar la ejecución remota y fijar una revisión del repositorio para reproducibilidad.
- La versión de Transformers registrada (5.5.0) es metadato de exportación, no un lockfile de dependencias probado.
- `use_cache: false` limita el rendimiento en generación.
- No se declaran idiomas soportados ni capacidades de tool calling, agentes o multimodalidad.
- No usar para decisiones consecuentes sin verificación independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/TameLM
- Archivos del repositorio: https://huggingface.co/reaperdoesntknow/TameLM/tree/main
- Configuración publicada: https://huggingface.co/reaperdoesntknow/TameLM/blob/main/config.json
- Implementación del modelo: https://huggingface.co/reaperdoesntknow/TameLM/blob/main/modeling_tamelm.py
- Avisos de terceros: https://huggingface.co/reaperdoesntknow/TameLM/blob/main/THIRD_PARTY_NOTICES.txt
