# reaperdoesntknow/echo

## Resumen

**echo** es un checkpoint de modelo de lenguaje de la arquitectura experimental TAMELM, publicado por el usuario `reaperdoesntknow` en Hugging Face. Se trata de un modelo de concepto orientado a la investigación que implementa atención enrutada (routed attention), atención de profundidad (depth attention) y una mezcla de expertos sin descarte (dropless MoE). El repositorio incluye los pesos, la configuración, el tokenizador y el código de modelo personalizado (`modeling_tamelm.py`).

Con 707,14 millones de parámetros totales, 12 capas, dimensión de embedding de 1024 y una ventana máxima de 1024 tokens, el modelo se posiciona como un artefacto de I+D para estudiar configuraciones arquitectónicas alternativas, no como un modelo listo para producción. La model card advierte explícitamente de que los valores de configuración describen la implementación y no una capacidad de razonamiento demostrada.

Su relevancia actual reside en el interés por arquitecturas MoE de bajo número de expertos (4, top-2) combinadas con mecanismos de atención a dos ejes (secuencia y profundidad) y backend FlexAttention. El autor no documenta receta de entrenamiento, datos ni evaluación, lo que limita la reproducibilidad de resultados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TAMELM (`tamelm_two_axis`), transformer con atención enrutada y atención de profundidad |
| Parámetros totales | 707.140.400 |
| Parámetros activos | No disponible (MoE con 4 expertos y top-k = 2; no se publica el recuento de parámetros activos) |
| Longitud de contexto | 1024 tokens (máximo configurado) |
| Tipos de cuantización | No disponible (dtype configurado: float32; no se publican checkpoints cuantizados) |
| Idiomas soportados | No disponible (vocabulario de 49.152 tokens; no se declaran idiomas) |
| Licencia | No disponible (no se declara licencia en el repositorio) |
| Formato de pesos | safetensors |

Otros parámetros de configuración publicados:

| Parámetro | Valor |
|---|---|
| Capas | 12 |
| Dimensión de embedding | 1024 |
| Cabezas de query | 16 |
| Cabezas clave/valor | 4 |
| Expertos | 4 |
| Expert top-k | 2 |
| Dimensión oculta del experto | 4096 |
| Modo de profundidad | `attention` |
| Dimensión de profundidad | 768 |
| Cabezas de profundidad | 8 |
| Ranuras de profundidad | 16 |
| Backend de atención | `flex` |
| Backend de expertos | `grouped` |
| Vocabulario | 49152 |
| Versión de Transformers registrada | 5.5.0 |
| Uso de caché | `false` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TAMELM en su variante de dos ejes (`tamelm_two_axis`). Incluye atención enrutada, atención de profundidad con 16 ranuras, 8 cabezas y dimensión de 768, y una mezcla de expertos sin descarte con 4 expertos de dimensión oculta 4096 y selección top-2. Esta exportación selecciona el backend de atención `flex` (FlexAttention de PyTorch), mientras que la exportación separada `Echo_R` selecciona el backend `dense`. La model card aclara que esta diferencia de configuración no establece un linaje de entrenamiento ni equivalencia entre pesos.

La implementación (`modeling_tamelm.py`) es código personalizado, no una arquitectura integrada en Transformers, e incluye alternativas densas de referencia y aceleración opcional mediante CUDA FlexAttention y Triton grouped-GEMM. La compatibilidad del backend depende del entorno de ejecución, el hardware y los paquetes instalados. No se documenta receta de entrenamiento completa: se desconocen los datasets y sus licencias, el preprocesado, el número de tokens, la duración, el optimizador, el hardware y los criterios de selección de checkpoints. Tampoco se indica si hubo RLHF, DPO u otra fase de alineación.

## Capacidades

- Generación de texto autoregresiva con Transformers (pipeline `text-generation`).
- Atención de profundidad y atención enrutada como mecanismos propios de la arquitectura TAMELM.
- Mezcla de expertos con enrutamiento top-2 sobre 4 expertos.
- Soporte de backend FlexAttention y de grouped-GEMM en Triton (aceleración opcional en CUDA).
- Capacidad multilingüe: no disponible; no se declaran idiomas ni se documenta evaluación lingüística.
- Tool calling, function calling, uso de agentes, modo de razonamiento, visión y audio: no disponible.
- No se ha validado una receta de carga y generación de extremo a extremo para esta model card.

## Casos de uso

- Investigación de arquitecturas MoE con bajo número de expertos: el checkpoint permite estudiar el comportamiento de un MoE de 4 expertos y top-2 con expertos de dimensión 4096, comparando el enrutamiento y la utilización de expertos frente a configuraciones densas de tamaño similar.
- Análisis de atención de profundidad: las 16 ranuras de profundidad y 8 cabezas con dimensión 768 permiten experimentos sobre cómo se reparte el cómputo entre pasos de profundidad, con la opción de alternar frente al backend `dense` de `Echo_R`.
- Evaluación de FlexAttention y Triton grouped-GEMM: sirve como banco de pruebas de compatibilidad y rendimiento de estos backends en CUDA frente a las rutas de referencia densas.
- Reproducción experimental en laboratorio: al incluir tokenizador, `config.json` y código de modelo, se puede fijar una revisión del repositorio y repetir experimentos de generación con `trust_remote_code` en entornos controlados.
- Estudio de dinámica de tokens con ventana de 1024: el límite configurado de 1024 tokens permite experimentos de perplejidad y coherencia a corto alcance sin pretensión de contexto largo.
- Base para trabajos académicos sobre "concept models": la model card remite a otros modelos conceptuales TAMELM de distinto tamaño y configuración, por lo que puede usarse como punto de partida de estudios comparativos individualizados.
- Prototipado de pipelines de generación en investigación: integrable vía API de Transformers con `AutoConfig` y `AutoModelForCausalLM` apuntando al módulo `modeling_tamelm.TAMEConfig` y `modeling_tamelm.TAMELM`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se documenta un informe de evaluación reproducible ni puntuaciones de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 2,8 GB solo para pesos (707,14 M × 4 bytes), más el estado de caché y activaciones; la configuración declara `use_cache: false`, lo que aumenta el recálculo pero reduce el estado de caché.
- No se publican checkpoints cuantizados, por lo que no hay estimaciones oficiales en int8 o int4; una cuantización a 8 bits reduciría los pesos a aproximadamente 0,7 GB y a 4 bits a aproximadamente 0,35 GB, aunque no hay validación publicada.
- GPU recomendadas: no disponibles; la compatibilidad con FlexAttention y Triton grouped-GEMM depende del runtime y las versiones de CUDA y PyTorch instaladas.
- Cabe en GPU de consumo por tamaño, pero el funcionamiento de los backends `flex` y `grouped` no está garantizado en GPUs no CUDA.
- Opciones de despliegue: Transformers con código personalizado (`trust_remote_code=True`), pipeline `text-generation`. No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card no ofrece garantía de inferencia independiente del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| echo (TAMELM two_axis) | 707,14 M | 1024 | TAMELM con atención enrutada, atención de profundidad y MoE top-2 (4 expertos) | No disponible | Hugging Face, código personalizado |
| Echo_R (mismo repositorio) | No disponible | No disponible | TAMELM con backend `dense` en lugar de `flex` | No disponible | Hugging Face, código personalizado |
| Otros modelos conceptuales TAMELM | No disponibles (la model card indica variaciones de tamaño y configuración) | No disponible | TAMELM | No disponible | No disponible |

No se dispone de alternativas de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; la model card recomienda evaluar sesgo antes de usar la salida en aplicaciones.
- Riesgo de alucinación: no cuantificado; la card advierte de que la salida puede ser incorrecta, sesgada o insegura y no debe usarse sin verificación independiente en decisiones consecuentes.
- Limitación de contexto: ventana máxima configurada de 1024 tokens; el propio autor advierte de que un límite configurado no evidencia calidad en contexto largo.
- Idiomas: no se declaran; no hay evaluación multilingüe.
- Licencia: no se declara licencia a nivel de repositorio; debe confirmarse con el propietario antes de redistribuir o desplegar, y no se infiere de la arquitectura base ni de las dependencias.
- Código personalizado: requiere ejecución remota; revisar `modeling_tamelm.py` antes de habilitar `trust_remote_code` y fijar una revisión del repositorio para reproducibilidad.
- Entrenamiento no documentado: sin datasets, recuento de tokens, optimizador, hardware ni criterios de selección de checkpoints; no es posible reproducir ni auditar el entrenamiento.
- Sin benchmarks ni validación de la receta de carga y generación de extremo a extremo.
- La versión de Transformers registrada (5.5.0) es metadato de exportación, no un lockfile de dependencias probado.
- Relación con `Echo_R`: la diferencia de backend (`flex` frente a `dense`) no implica linaje ni equivalencia de pesos.
- Uso en producción: no recomendado sin evaluación de precisión, sesgo, memorización y seguridad, y sin confirmación de términos de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/echo
- Árbol de ficheros del repositorio: https://huggingface.co/reaperdoesntknow/echo/tree/main
- Configuración publicada: https://huggingface.co/reaperdoesntknow/echo/blob/main/config.json
- Implementación de modelo personalizada: https://huggingface.co/reaperdoesntknow/echo/blob/main/modeling_tamelm.py
