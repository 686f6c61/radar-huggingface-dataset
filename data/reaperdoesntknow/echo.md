# reaperdoesntknow/echo

## Resumen

echo es un checkpoint de lenguaje de la familia TAMELM publicado por el usuario reaperdoesntknow en Hugging Face. Se trata de un modelo de investigación que explora una configuración arquitectónica concreta: atención enrutada, atención de profundidad y mezcla de expertos (MoE) sin descarte de tokens. El repositorio incluye pesos, configuración, tokenizer y el código de implementación personalizado (`modeling_tamelm.py`), lo que lo convierte en un artefacto orientado al estudio de arquitecturas más que a un uso productivo inmediato.

El modelo tiene 707.140.400 parámetros totales según los safetensors publicados, 12 capas, dimensión de embedding de 1024 y una ventana de contexto configurada de 1024 tokens. La configuración declara 4 expertos con top-k 2 y una dimensión oculta de experto de 4096. La arquitectura no es una variante integrada en Transformers, sino código personalizado que requiere ejecución remota y revisión previa.

Su relevancia actual es acotada y de carácter exploratorio: el autor no documenta receta de entrenamiento, datos, número de tokens ni evaluación reproducible, y no declara licencia. Por tanto, debe tratarse como un banco de pruebas arquitectónico, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM (`tamelm_two_axis`), transformer con atención enrutada, atención de profundidad y MoE sin descarte |
| Parametros totales | 707.140.400 |
| Parametros activos | no disponible (MoE con 4 expertos y top-k 2; el numero de parametros activos no se publica) |
| Longitud de contexto | 1024 tokens (máximo configurado) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en float32; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (no se declara licencia en el repositorio) |
| Formato de pesos | safetensors, con código de modelo personalizado en Python |

## Arquitectura y entrenamiento

La arquitectura declarada es TAMELM, un transformer de 12 capas con dimensión de embedding 1024, 16 cabezas de consulta y 4 cabezas de clave/valor (GQA). Incorpora tres mecanismos propios: atención enrutada, atención de profundidad (con dimensión 768, 8 cabezas y 16 slots) y una capa MoE de 4 expertos con top-k 2 y dimensión oculta de 4096 por experto, sin descarte de tokens. El backend de atención seleccionado en esta exportación es `flex` (FlexAttention), con backend de expertos `grouped` (GEMM agrupado), y se ofrece una alternativa densa de referencia. La configuración registra `use_cache: false`, lo que afecta al rendimiento en generación autoregresiva.

No se documenta la receta de entrenamiento: no hay datos sobre el conjunto de datos, su composición, licencias, número de tokens, duración, optimizador, hardware ni criterios de selección de checkpoints. Tampoco se indica si hubo RLHF, DPO u otra fase de alineamiento. La model card advierte explícitamente que los nombres de arquitectura y los campos de configuración describen la implementación, no una capacidad de razonamiento demostrada ni resultados de benchmarks.

## Capacidades

- Generación de texto autoregresiva mediante `AutoModelForCausalLM` con código personalizado.
- Exploración de mecanismos de atención alternativos (atención enrutada y de profundidad) en un entorno controlado.
- Ejecución de una capa MoE con 4 expertos y top-k 2, útil para estudiar enrutamiento y balanceo de carga.
- Soporte de backends acelerados opcionales: CUDA FlexAttention y Triton grouped-GEMM, sujeto a compatibilidad de runtime y hardware.
- Alternativa de backend denso de referencia para comparación.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación de arquitecturas MoE: el modelo permite estudiar el comportamiento de 4 expertos con top-k 2 y sin descarte de tokens en un checkpoint pequeño, útil para analizar enrutamiento y utilización de expertos.
- Estudio de atención de profundidad: los 16 slots y 8 cabezas de profundidad permiten experimentar con mecanismos de cómputo adaptativo por capa en un entorno de laboratorio.
- Comparación de backends de atención: la existencia de variantes `flex` y `dense` (en el export Echo_R) facilita medir diferencias de latencia y estabilidad entre FlexAttention y atención densa.
- Reproducción de experimentos académicos: con pesos y configuración publicados, un grupo de investigación puede cargar el checkpoint y contrastar hipótesis sobre atención enrutada, siempre que valide el código remoto.
- Pruebas de integración de código personalizado en Transformers: sirve para evaluar flujos de `auto_map` y ejecución remota en pipelines internos de investigación.
- Docencia y formación: un modelo de 707 M de parámetros con arquitectura no estándar es un caso práctico para explicar MoE, GQA y atención alternativa sin requerir clústeres grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se afirman puntuaciones de benchmark, mejoras comparativas ni garantías de preparación para producción.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 2,8 GB solo para pesos (707 M × 4 bytes), más activaciones, caché y overhead del runtime; en la práctica, se recomienda reservar al menos 6-8 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para float32; una RTX 3060 de 12 GB o superior es suficiente. Para aprovechar FlexAttention y Triton conviene una GPU Ampere o posterior (RTX 3090, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en la mayoría de GPU con 8 GB o más, dado el tamaño reducido del checkpoint.
- Opciones de despliegue: al ser código personalizado, no hay soporte confirmado en vLLM, llama.cpp, Ollama o TGI; el despliegue requiere Transformers con `trust_remote_code=True` y revisión del código. No hay pesos GGUF publicados.
- Latencia y throughput: no disponibles. La configuración declara `use_cache: false`, lo que previsiblemente penaliza la generación autoregresiva, pero no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de una definición clara de la categoría (arquitectura de investigación con MoE y atención alternativa). Se ofrece una comparación estructural con alternativas de tamaño similar, sin datos de rendimiento:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| echo (TAMELM) | 707 M | 1024 | no disponible | Hugging Face, código personalizado |
| Qwen2.5-0.5B | 494 M | 32 768 | Apache 2.0 | Hugging Face, Transformers nativo |
| SmolLM2-360M | 362 M | 8192 | Apache 2.0 | Hugging Face, Transformers nativo |
| TinyLlama-1.1B | 1,1 B | 2048 | Apache 2.0 | Hugging Face, Transformers nativo |

La comparación de rendimiento no está disponible porque echo no publica evaluaciones. Las alternativas citadas cuentan con benchmarks públicos y soporte nativo en herramientas de inferencia, ventajas que echo no ofrece.

## Limitaciones y advertencias

- No se declara licencia: no está permitido asumir uso comercial sin confirmación explícita del propietario del repositorio.
- No hay receta de entrenamiento ni evaluación reproducible; se desconoce la calidad real del modelo.
- La ventana de contexto de 1024 tokens es muy reducida para aplicaciones actuales y no hay evidencia de calidad en contexto largo.
- `use_cache: false` en la configuración puede degradar gravemente la latencia en generación.
- Requiere ejecución de código remoto (`trust_remote_code=True`), con el riesgo de seguridad asociado; hay que revisar `modeling_tamelm.py` y fijar una revisión del repositorio.
- La compatibilidad de los backends FlexAttention y Triton depende del runtime, hardware y paquetes instalados; no hay garantía de inferencia independiente del hardware.
- Riesgo de alucinación, sesgos y contenido inseguro no evaluado; la model card recomienda verificación independiente antes de cualquier uso consecuente.
- No hay información sobre idiomas soportados ni sobre calidad multilingüe.
- El número de parámetros activos del MoE no se publica, lo que impide estimar con precisión el coste computacional real por token.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/echo
- Archivos del repositorio: https://huggingface.co/reaperdoesntknow/echo/tree/main
- Configuración publicada: https://huggingface.co/reaperdoesntknow/echo/blob/main/config.json
- Implementación del modelo: https://huggingface.co/reaperdoesntknow/echo/blob/main/modeling_tamelm.py
