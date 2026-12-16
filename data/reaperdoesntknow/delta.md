# reaperdoesntknow/delta

## Resumen

**delta** es un checkpoint de lenguaje experimental de la familia TAMELM, publicado por el usuario `reaperdoesntknow` en Hugging Face. Se trata de un modelo de tipo `tamelm_two_axis` con 28 capas, dimensión de embedding de 512, 16 cabezas de consulta y 2 cabezas clave/valor, que incorpora mecanismos propios de atención enrutada, atención de profundidad y un MoE sin descarte (dropless) con 4 expertos y top-k 2. El repositorio incluye pesos, tokenizador, `config.json` y código de modelo personalizado (`modeling_tamelm.py`).

El modelo se presenta explícitamente como un concepto de investigación sobre una configuración arquitectónica concreta, no como un modelo listo para producción. El autor advierte en la model card que los nombres de arquitectura y los campos de configuración describen la implementación, no capacidades de razonamiento demostradas ni resultados de benchmarks. Con 410.256.184 parámetros totales según los metadatos del Hub y un tamaño de repositorio de 4,9 GB, es un modelo pequeño en términos de parámetros pero con un peso en disco elevado, coherente con el dtype configurado en `float32`.

Su relevancia actual es limitada pero real para quienes investigan arquitecturas alternativas de atención y MoE: ofrece una implementación funcional de atención de profundidad y enrutado de expertos sobre la que experimentar, aunque carece de receta de entrenamiento documentada, evaluación reproducible y licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM (`tamelm_two_axis`), con atención enrutada, atención de profundidad y MoE dropless |
| Parametros totales | 410.256.184 (metadatos del Hub) |
| Parametros activos | no disponible (MoE con 4 expertos y top-k 2, pero sin recuento de activos publicado) |
| Longitud de contexto | 1024 tokens (máximo configurado) |
| Tipos de cuantizacion | no disponible (dtype configurado: float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (sin licencia declarada en el repositorio) |
| Formato de pesos | safetensors (librería transformers, con código personalizado) |

Datos adicionales de configuración: 28 capas, dimensión de embedding 512, 16 cabezas de consulta, 2 cabezas clave/valor, dimensión de experto 2048, modo de profundidad `attention` con dimensión 512, 4 cabezas de profundidad y 16 slots de profundidad, backend de atención `flex`, backend de expertos `grouped`, vocabulario de 49152 tokens, versión de Transformers registrada 5.5.0 y `use_cache` en `false`.

## Arquitectura y entrenamiento

La arquitectura es un transformer personalizado de tipo TAMELM con dos ejes de procesamiento: por un lado, atención enrutada con 16 cabezas de consulta y 2 cabezas clave/valor (configuración de atención agrupada); por otro, atención de profundidad con 4 cabezas y 16 slots, que introduce un mecanismo de mezcla entre capas distinto de la atención secuencial estándar. La capa de expertos es un MoE dropless con 4 expertos, top-k 2 y dimensión oculta de 2048, implementado con backend `grouped`. El código incluye alternativas densas de referencia y aceleración opcional mediante CUDA FlexAttention y Triton grouped-GEMM.

No hay información sobre el entrenamiento: la model card indica que el repositorio no documenta receta de entrenamiento completa, conjuntos de datos ni sus licencias, preprocesado, duración o número de tokens, ajustes de optimizador, hardware ni criterios de selección de checkpoint. Tampoco se especifica si hubo RLHF, DPO u otra fase de alineamiento. La configuración registra `use_cache: false` y dtype `float32`, pero el autor aclara que el dtype configurado no es un informe de precisión de entrenamiento.

## Capacidades

- Generación de texto autorregresiva mediante `AutoModelForCausalLM` con código personalizado (`modeling_tamelm.TAMELM`).
- Arquitectura MoE con enrutado top-k sobre 4 expertos, orientada a explorar eficiencia computacional en modelos pequeños.
- Atención de profundidad como mecanismo experimental de mezcla entre capas.
- No se documentan capacidades de razonamiento, código, matemáticas, visión, audio ni modo de pensamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el vocabulario es de 49152 tokens pero no se declaran idiomas.
- No se ha validado una receta de carga y generación de extremo a extremo para esta model card.

## Casos de uso

- Investigación de arquitecturas de atención: el modelo permite experimentar con atención de profundidad y atención enrutada en un checkpoint pequeño (410 M de parámetros) que cabe en una GPU de consumo, útil para comparar curvas de pérdida frente a transformers densos equivalentes.
- Estudio de MoE dropless: con 4 expertos y top-k 2, sirve para analizar el comportamiento del enrutado y el equilibrio de carga de expertos sin necesidad de infraestructura distribuida.
- Benchmarking de backends de atención: la implementación incluye alternativas densas y aceleración con CUDA FlexAttention y Triton grouped-GEMM, lo que permite medir diferencias de rendimiento entre backends en el mismo modelo.
- Reproducción de configuraciones: al publicar `config.json`, tokenizador y código, el repositorio permite reproducir la configuración exacta (28 capas, 512 de dimensión, contexto 1024) para estudios de ablación.
- Docencia y formación: como ejemplo didáctico de implementación de un transformer con MoE y atención de profundidad en código legible y de tamaño manejable.
- Evaluación de riesgos de modelos no alineados: al no documentarse datos de entrenamiento ni evaluación, puede usarse en estudios sobre sesgo, memorización y seguridad en checkpoints de investigación sin garantías.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma explícitamente que no se reportan puntuaciones de benchmark, mejoras comparativas ni afirmaciones de preparación para producción.

## Requisitos de hardware

- VRAM estimada para inferencia: con 410 M de parámetros en `float32` (4 bytes por parámetro) se necesitan aproximadamente 1,6 GB solo para pesos, más overhead de activaciones y KV cache; en `float16`/`bfloat16` bajaría a unos 0,8 GB, aunque no se publican cuantizaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM debería poder cargar los pesos en float32; para aprovechar FlexAttention y Triton grouped-GEMM se recomienda una GPU NVIDIA con soporte CUDA moderno (por ejemplo, RTX 4090, A100 o H100), aunque no hay datos de rendimiento publicados.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, siempre que el runtime soporte el código personalizado.
- Opciones de despliegue: al ser un modelo con código personalizado y `auto_map`, requiere `trust_remote_code=True` en Transformers; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors con arquitectura no estándar dificulta su conversión directa a GGUF.
- Latencia y throughput estimados: no disponibles. El autor indica que no se ha validado una receta de carga y generación de extremo a extremo y que no se ofrece garantía de inferencia independiente del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| delta (TAMELM) | 410 M | 1024 | no disponible | Hugging Face, código personalizado | MoE dropless, atención de profundidad, sin benchmarks |
| Qwen2.5-0.5B | 494 M | 32 768 | Apache 2.0 | Hugging Face, transformers nativo | Transformer denso estándar, benchmarks publicados |
| SmolLM2-360M | 362 M | 8192 | Apache 2.0 | Hugging Face, transformers nativo | Transformer denso, evaluación publicada |
| TinyLlama-1.1B | 1,1 B | 2048 | Apache 2.0 | Hugging Face, transformers nativo | Transformer denso, ampliamente soportado |

La comparativa es aproximada: delta se diferencia por su arquitectura experimental y su falta de licencia y evaluación, mientras que los alternativas son modelos densos estándar con soporte nativo en las principales herramientas de despliegue.

## Limitaciones y advertencias

- Sin licencia declarada: el repositorio no asigna licencia, por lo que no se permite asumir términos de uso comercial; hay que confirmar con el propietario antes de redistribuir o desplegar.
- Sin receta de entrenamiento ni datos documentados: se desconocen los conjuntos de datos, su composición y sus licencias, lo que impide evaluar sesgos y memorización.
- Sin benchmarks ni evaluación reproducible: no hay evidencia de calidad de generación, razonamiento ni multilingüismo.
- Contexto limitado a 1024 tokens, insuficiente para muchas aplicaciones de producción; además, el autor advierte que un límite configurado no es evidencia de calidad en contexto largo.
- Riesgo de alucinación y salidas incorrectas, sesgadas o inseguras: la model card recomienda evaluación independiente antes de usar la salida en aplicaciones.
- Código personalizado: requiere ejecución remota (`trust_remote_code=True`), con el riesgo de seguridad asociado; se recomienda revisar `modeling_tamelm.py` y fijar una revisión del repositorio.
- Dependencias no bloqueadas: la versión de Transformers registrada (5.5.0) es metadato de exportación, no un lockfile probado.
- `use_cache: false` en la configuración, lo que puede penalizar la generación autoregresiva en latencia.
- Sin garantía de inferencia independiente del hardware; la compatibilidad de backends (FlexAttention, Triton) depende del runtime y de los paquetes instalados.
- Sin idiomas declarados: no se puede asumir un rendimiento multilingüe fiable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/delta
- Archivos del repositorio: https://huggingface.co/reaperdoesntknow/delta/tree/main
- Configuración publicada: https://huggingface.co/reaperdoesntknow/delta/blob/main/config.json
- Implementación del modelo: https://huggingface.co/reaperdoesntknow/delta/blob/main/modeling_tamelm.py
