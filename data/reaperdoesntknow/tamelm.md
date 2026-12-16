# reaperdoesntknow/TameLM

## Resumen

TameLM es un checkpoint de lenguaje de tipo "concepto de investigación" publicado por el usuario reaperdoesntknow en Hugging Face. Implementa una arquitectura propia denominada TAMELM (model type `tamelm_two_axis`) que combina atención enrutada (routed attention), atención de profundidad (depth attention) y un mezcla de expertos (MoE) sin descarte de tokens (dropless). El modelo tiene 1.431.506.840 parámetros totales según los metadatos del Hub, 12 capas, dimensión de embedding 768, 32 cabezas de consulta y 2 cabezas clave/valor, con 16 expertos y top-k 2.

El artefacto incluye pesos en safetensors, tokenizador, `config.json` y código de modelo personalizado (`modeling_tamelm.py`), con una longitud máxima de secuencia configurada de 8192 tokens y vocabulario de 49152 entradas. Su relevancia es puramente exploratoria: el autor no documenta receta de entrenamiento, datos, duración ni evaluación, y advierte explícitamente de que los nombres de arquitectura no demuestran capacidad de razonamiento ni rendimiento en benchmarks.

Se trata, por tanto, de un modelo para estudiar una configuración arquitectónica concreta (atención flex, expertos agrupados, fold/unfold con 3 pasos de razonamiento), no de un modelo listo para producción. La licencia no está declarada y los idiomas soportados no están especificados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TAMELM (`tamelm_two_axis`), transformer con routed attention, depth attention y MoE dropless |
| Parámetros totales | 1.431.506.840 |
| Parámetros activos | no disponible (MoE con 16 expertos y top-k 2; no se publica el recuento de activos) |
| Longitud de contexto | 8192 tokens (máximo de secuencia configurado, sin calidad de contexto largo verificada) |
| Tipos de cuantización | no disponible (solo se publican pesos en safetensors; dtype configurado float32) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (no declarada en los metadatos del repositorio) |
| Formato de pesos | safetensors (con `config.json`, tokenizador y `modeling_tamelm.py` con código personalizado) |

Otros parámetros publicados en `config.json`: 12 capas, dimensión de embedding 768, 32 cabezas de consulta, 2 cabezas clave/valor, 16 expertos, top-k 2, dimensión oculta de experto 1536, modo de profundidad `attention`, dimensión de profundidad 256, 8 cabezas de profundidad, 4 slots de profundidad, backend de atención `flex`, backend de expertos `grouped`, vocabulario 49152, versión de Transformers registrada 5.5.0 y `use_cache: false`.

## Arquitectura y entrenamiento

La arquitectura es un transformer denominado TAMELM con dos ejes de procesamiento: por un lado, atención enrutada y atención de profundidad; por otro, una capa MoE dropless con 16 expertos, top-k 2 y dimensión oculta de experto 1536. La atención usa backend `flex` (FlexAttention de PyTorch) y el MoE usa backend `grouped` (GEMM agrupado de Triton), con alternativas densas de referencia incluidas en la implementación. El export incluye además `FoldUnfoldReasoning`, con `reasoning_mode="fold_unfold"`, 3 pasos de razonamiento, 2 slots, 4 cabezas, lectura directa, fold inicial, revisita completa y sesgo de posición relativo; también activa embeddings sinusoidales y 2 bancos de expertos con bank top-k 2.

No hay información sobre entrenamiento: el autor indica que el repositorio no documenta receta completa ni informe de evaluación reproducible, y que se desconocen los datasets y sus licencias, el preprocesado, la duración o número de tokens de entrenamiento, el optimizador, el hardware y los criterios de selección de checkpoint. No se menciona RLHF, DPO ni ninguna otra fase de alineamiento. El dtype configurado (float32) es configuración, no precisión de entrenamiento.

## Capacidades

- Generación de texto autoregresiva mediante `AutoModelForCausalLM` (con `auto_map` a `modeling_tamelm.TAMELM`).
- Razonamiento arquitectónico mediante el módulo `FoldUnfoldReasoning` (3 pasos, 2 slots, 4 cabezas), si bien el autor aclara que son ajustes de arquitectura, no resultados de razonamiento medidos.
- Mezcla de expertos dropless con 16 expertos y top-k 2, con dos bancos de expertos configurables.
- Atención de profundidad con 8 cabezas, 4 slots y dimensión 256, como mecanismo adicional de procesamiento por capas.
- Contexto máximo configurado de 8192 tokens (sin evidencia de calidad en contexto largo).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad demostrada.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación de arquitecturas MoE con atención enrutada: el repositorio permite inspeccionar y ejecutar una implementación concreta de routed attention, depth attention y MoE dropless con backends `flex` y `grouped`, útil para experimentos comparativos frente a transformers estándar.
- Estudio de mecanismos de razonamiento por fold/unfold: `FoldUnfoldReasoning` con 3 pasos y 2 slots es un objeto de estudio reproducible para analizar cómo afectan los pasos de razonamiento y el sesgo de posición relativo a la salida generada.
- Experimentos de atención con FlexAttention y GEMM agrupado en Triton: la implementación incluye alternativas densas y aceleradas, lo que permite medir compatibilidad y rendimiento de estos backends según hardware y versiones instaladas.
- Prototipado de tokenizadores y pipelines de generación: al incluir tokenizador y `config.json` con vocabulario de 49152, sirve para probar cargas end-to-end con Transformers 5.5.0 en entornos de investigación.
- Evaluación de seguridad y sesgo en modelos no alineados: al no documentarse RLHF/DPO ni evaluación, el modelo es un caso de prueba para pipelines internos de evaluación de exactitud, sesgo, memorización y seguridad antes de cualquier uso.
- Docencia y formación en arquitecturas híbridas: con 12 capas, dimensión 768 y 1.431 M de parámetros, el checkpoint es manejable para explicar en detalle routed attention, depth attention y MoE con código legible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara explícitamente que no presenta puntuaciones de benchmarks, mejoras comparativas ni afirmaciones de preparación para producción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, 1.431.506.840 parámetros en float32 ocupan aproximadamente 5,7 GB solo en pesos; en float16/bfloat16 serían unos 2,9 GB. El tamaño del repositorio es de 11,5 GB, lo que sugiere artefactos adicionales (tokenizador, código, posibles copias de pesos).
- GPU recomendadas: no disponibles en la documentación. La implementación menciona aceleración opcional con CUDA FlexAttention y Triton grouped-GEMM, cuya compatibilidad depende del runtime, el hardware y los paquetes instalados.
- Cabe en GPU de consumo: no confirmado; por el recuento de parámetros, un checkpoint en float16 cabría teóricamente en GPUs de 8-12 GB, pero el autor no garantiza ninguna receta de inferencia.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (código personalizado, no arquitectura integrada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor aclara que no hay garantía de inferencia independiente del hardware y que no se ha validado una receta de carga y generación para esta model card.

## Comparativa con modelos similares

No disponible. No hay datos de benchmarks ni de rendimiento que permitan comparar TameLM con alternativas de su categoría, y el propio autor indica que los modelos concepto TAMELM varían en tamaño y configuración y deben evaluarse individualmente.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial ni redistribución; hay que confirmar términos con el propietario del repositorio. `THIRD_PARTY_NOTICES.txt` no constituye una licencia global del checkpoint.
- Sin receta de entrenamiento ni evaluación reproducible: se desconocen datasets, licencias de datos, número de tokens, hardware y criterios de selección de checkpoint.
- Riesgo de alucinación y salidas incorrectas, sesgadas o inseguras: el autor recomienda evaluación independiente de exactitud, sesgo, memorización y seguridad antes de usar la salida en aplicaciones.
- No apto para decisiones consecuenciales sin verificación independiente.
- Contexto configurado de 8192 tokens sin evidencia de calidad en contexto largo; `use_cache` está desactivado en la configuración, lo que puede afectar al rendimiento en generación.
- Código personalizado: requiere revisar `modeling_tamelm.py` antes de habilitar ejecución remota y fijar una revisión del repositorio para reproducibilidad.
- Dependencias no bloqueadas: la versión de Transformers registrada (5.5.0) es metadato de export, no un lockfile probado.
- Idiomas soportados no especificados; no hay garantía multilingüe.
- Backends `flex` y `grouped` dependen de CUDA, Triton y versiones de paquetes; pueden no funcionar en todos los entornos.
- Ausencia de alineamiento documentado (sin RLHF/DPO mencionado).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/TameLM
- Archivos del repositorio: https://huggingface.co/reaperdoesntknow/TameLM/tree/main
- Configuración publicada: https://huggingface.co/reaperdoesntknow/TameLM/blob/main/config.json
- Implementación personalizada: https://huggingface.co/reaperdoesntknow/TameLM/blob/main/modeling_tamelm.py
