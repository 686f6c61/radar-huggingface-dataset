# Shokou1/Qwen3.5-4B-Twinkle-Stage1

## Resumen

Qwen3.5-4B-Twinkle-Stage1 es un adaptador LoRA (PEFT) desarrollado por el usuario Shokou1 sobre el modelo base Qwen/Qwen3.5-4B. No se trata de un modelo entrenado desde cero, sino de un ajuste fino ligero orientado a mejorar el razonamiento matemático, la generación de código y la recuperación de información en contextos largos sobre una arquitectura híbrida de atención lineal. El repositorio documenta un estudio empírico controlado de cinco rondas (`ab_v1` y `Twinkle-4B v1–v4`) cuyo objetivo es identificar la configuración de ajuste con mejor relación calidad-coste computacional, es decir, la frontera de Pareto del experimento.

El adaptador principal, denominado `A_LongMix`, es un LoRA de rango 8 aplicado a las 32 capas del modelo base, con 5.406.720 parámetros entrenables que se fusionan en los pesos del modelo base mediante `merge_and_unload()`, de modo que la inferencia resultante no añade latencia (1.000× respecto al modelo base). Se entrenó con 576 muestras sin fuga de datos: 512 de matemáticas y código (GSM8K y MBPP) más 64 muestras sintéticas de contexto largo construidas a partir de seis libros de Project Gutenberg disjuntos de todos los conjuntos de evaluación.

La relevancia del modelo reside en su doble valor: por un lado, ofrece un adaptador práctico y de coste cero en inferencia para tareas de matemáticas, código y contexto largo; por otro, el repositorio publica un análisis honesto de resultados negativos, señalando que las variantes con bucles de capas o arquitecturas de doble reloj no superan al LoRA estándar de una sola pasada bajo presupuestos pequeños de ajuste supervisado. El modelo base emplea una arquitectura híbrida de atención lineal con proporción 3:1 entre Gated DeltaNet y GQA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer híbrido de atención lineal (3:1 Gated DeltaNet + GQA), 32 capas |
| Parametros totales | 5.406.720 parámetros entrenables en el adaptador; el modelo base Qwen3.5-4B tiene 4B |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Evaluado hasta 16K tokens (pruebas de recuperación estricta 8K/16K); la longitud nativa del modelo base no se especifica en la información disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; el adaptador se fusiona con el modelo base en BF16) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer de 32 capas que combina atención lineal Gated DeltaNet con atención por grupos de consultas (GQA) en una proporción 3:1. El LoRA `A_LongMix` es de rango 8 y cubre las 32 capas completas del modelo base, con 5.406.720 parámetros entrenables. Se entrenó sobre 576 muestras: 512 de GSM8K y MBPP, más 64 muestras sintéticas de contexto largo de entre 1.5K y 2.0K tokens, generadas a partir de seis libros de Gutenberg estrictamente disjuntos de todos los conjuntos de evaluación, con el objetivo de enseñar una parada concisa (early stopping) en tareas de contexto largo.

El repositorio también incluye un subdirectorio `dual_clock_t2_fast_coda128/` con una variante arquitectónica denominada Dual-Clock Chunk Twinkle, que aplica bucles de chispa (spark_loops=2) con supresión de atención complementaria sobre los 64 tokens recientes (-2.0), puerta dividida precalculada y RMSNorm fusionada en FP32, sin bytes KV adicionales, más un LoRA de rango 4 en las capas 24 a 31. El hallazgo técnico destacable es que suprimir la atención sobre los 64 tokens recientes en las capas GQA mejora la recuperación de información remota en híbridos GDN+GQA (un aumento del 33.5% en la masa de atención en la sonda G0.2). No se menciona el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento matemático: resuelve problemas de matemáticas de nivel GSM8K con decodificación voraz sin modo de pensamiento (55/64 en el conjunto congelado).
- Generación de código: produce soluciones de programación evaluadas en un entorno sandbox WASI sobre MBPP (32/64, sin degradación respecto al modelo base).
- Recuperación en contexto largo: 7/8 en pruebas estrictas de recuperación a 8K y 16K tokens, y 32/32 en una prueba de estrés de múltiples restricciones y múltiples saltos a 4K y 8K con presupuesto de 256 tokens.
- Razonamiento multi-salto: resuelve cadenas de hasta tres saltos hacia atrás en el contexto (16/16 en la prueba de estrés).
- Parada limpia: 32/32 paradas EOS limpias en la prueba de estrés de contexto largo.
- Soporte de plantilla de chat con opción de desactivar el modo de pensamiento (`enable_thinking=False`).
- Capacidades multilingües limitadas a chino e inglés.
- No se documenta soporte de tool calling, function calling ni visión en la información disponible.

## Casos de uso

- Resolución de problemas matemáticos en producción: el adaptador mejora el rendimiento en GSM8K (55/64) sobre el modelo base, por lo que puede emplearse en asistentes educativos o de cálculo que requieran pasos intermedios y respuestas concisas.
- Generación de código en pipelines de CI/CD: con 32/64 en MBPP sin degradación respecto al base, es adecuado para autocompletado y generación de funciones en entornos controlados, aunque requiere validación posterior.
- Análisis de documentos largos: la capacidad de recuperación a 8K y 16K tokens permite extraer información de contratos, informes o artículos extensos con una ventana de contexto amplia.
- Preguntas y respuestas sobre corpus técnicos: la prueba de estrés multi-salto (32/32) lo hace apto para responder preguntas que requieren encadenar información de distintas partes de un documento.
- Asistentes de atención al cliente con contexto largo: puede gestionar conversaciones multi-turno con historial extenso gracias a la recuperación remota verificada hasta 16K tokens.
- Investigación en eficiencia de ajuste fino: el repositorio documenta la frontera de Pareto de cinco rondas de experimentos, por lo que sirve como referencia para estudiar el impacto de LoRA, bucles de capas y arquitecturas de doble reloj en modelos híbridos.
- Despliegue con latencia cero adicional: al fusionarse con `merge_and_unload()`, el adaptador puede integrarse en servicios existentes de Qwen3.5-4B sin coste extra de inferencia (1.000× respecto al base).

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K (matemáticas) | 55/64 | Decodificación voraz sin modo de pensamiento, RTX 5090 Laptop BF16 |
| MBPP (código, sandbox WASI) | 32/64 | Sin degradación respecto al modelo base (32/64) |
| Benchmark congelado 136 ítems (matemáticas + código) | 87/128 | Suma de GSM8K y MBPP |
| Recuperación estricta 8K/16K | 7/8 | 8/8 en orden correcto |
| Prueba de estrés 4K/8K multi-restricción y multi-salto | 32/32 (100%) | 16/16 regla dura temprana, 16/16 cadena de 3 saltos, 0 capturas de señuelo, 32/32 paradas EOS |
| Latencia de decodificación (batch=1) | 1.000× Base_1x | Tras `merge_and_unload()` |
| Variante `T2_Fast_Coda128` (media de 3 semillas) | 84.33 ± 1.53 | Semilla 0: 86/128 (56/64 matemáticas + 30/64 código) |
| Latencia `T2_Fast_Coda128` (7 rondas) | 1.034× Base_1x | Reloj silencioso; 1.148× en reloj boost |

## Requisitos de hardware

- El adaptador LoRA en sí ocupa un espacio mínimo (el repositorio indica 0.0 GB), pero requiere cargar el modelo base Qwen3.5-4B completo en memoria.
- VRAM estimada para el modelo base en BF16: aproximadamente 8 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda al menos 12-16 GB para inferencia cómoda.
- GPU recomendadas: RTX 5090 Laptop (usada en las pruebas del autor), RTX 4090, A100, H100. Cabe en GPU de consumo con 16 GB o más en cuantización de 8 bits o inferior.
- Opciones de despliegue: el autor proporciona código con `transformers` y `peft`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible, aunque al ser un modelo de la familia Qwen es probable que herramientas compatibles con transformers puedan cargarlo.
- Latencia y throughput: la latencia de decodificación con batch=1 es 1.000× respecto al modelo base tras fusionar el adaptador; la variante de doble reloj presenta 1.034× en estado estable y 1.148× en modo boost.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Twinkle-Stage1 (`A_LongMix`) | 4B (base) + 5.4M adaptador | Hasta 16K evaluado | Apache 2.0 | Hugging Face | Adaptador LoRA con fusión sin latencia extra |
| Qwen/Qwen3.5-4B (base) | 4B | No especificado | Apache 2.0 (según el adaptador) | Hugging Face | Referencia sin ajuste; 32/64 en MBPP |
| `T2_Fast_Coda128` (variante del mismo repo) | 4B (base) + LoRA r=4 en capas 24-31 | Hasta 16K evaluado | Apache 2.0 | Hugging Face (subcarpeta) | Media de 84.33 ± 1.53 en 3 semillas; latencia 1.034× |
| Otros adaptadores LoRA sobre Qwen3.5-4B | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas comparables en la información disponible |

## Limitaciones y advertencias

- El adaptador solo cubre chino e inglés; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Los benchmarks se realizaron con decodificación voraz y sin modo de pensamiento; el comportamiento con muestreo o con modo de pensamiento puede diferir.
- El entrenamiento se hizo con solo 576 muestras, por lo que el riesgo de sobreajuste a los dominios de GSM8K y MBPP es relevante; el rendimiento en tareas fuera de esos dominios no está verificado.
- El repositorio reconoce que las variantes con bucles de capas no superan al LoRA estándar en la frontera de Pareto, lo que indica que las mejoras arquitectónicas propuestas no están validadas a gran escala.
- Riesgo de alucinación inherente al modelo base, no mitigado por el adaptador; no se documentan mecanismos de verificación de hechos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B debe cumplir su propia licencia, que no se detalla en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validación de la comunidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Shokou1/Qwen3.5-4B-Twinkle-Stage1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Space interactivo: https://huggingface.co/spaces/Shokou1/Twinkle-4B-Stage1-Explorer
