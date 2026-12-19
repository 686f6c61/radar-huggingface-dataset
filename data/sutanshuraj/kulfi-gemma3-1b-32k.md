# SutanshuRaj/Kulfi-Gemma3-1B-32K

## Resumen

Kulfi-Gemma3-1B-32K es un ajuste fino (fine-tune) del modelo preentrenado Gemma 3 1B de Google, desarrollado por Sutanshu Saksena Raj. El modelo amplía la ventana de contexto efectiva hasta 32 768 tokens mediante entrenamiento continuado sobre documentos largos, manteniendo sin cambios el esquema de codificación posicional RoPE original de Gemma 3. Se trata del brazo de control (A-RoPE) de un estudio comparativo sobre capas globales libres de posición en arquitecturas híbridas con caché KV.

Con 999 885 952 parámetros (aproximadamente 1B) y una arquitectura transformer decoder-only de la familia Gemma 3, el modelo está orientado a investigación en contexto largo: recuperación de información en documentos extensos, evaluación con RULER y análisis de la interacción entre RoPE y ventanas de contexto largas. No está ajustado para chat ni para uso conversacional, y su licencia heredada es Gemma Terms of Use.

Su relevancia radica en que publica de forma transparente los resultados de un brazo de control reproducible (RULER a 32K de 85,73), lo que permite a investigadores comparar metodologías de extensión de contexto sin ambigüedades de línea base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text), con RoPE sin modificar |
| Parametros totales | 999 885 952 (~1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens (32K) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors, bfloat16 segun ejemplo de carga) |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma Terms of Use (heredada de Gemma 3 1B) |
| Formato de pesos | safetensors (repo de 2,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-3-1b-pt` (revision `34a98bf`) y se ajusta durante 2 862 pasos con secuencias de 32 768 tokens, tasa de aprendizaje 1e-5, 200 pasos de warmup, optimizador AdamW y atención con máscara a nivel de documento (document-masked attention). El conjunto de datos es una mezcla de documentos largos derivada de ProLong, con un total de 1 500 millones de tokens (1.5B). La codificación posicional RoPE se mantiene sin cambios respecto al modelo base, lo que convierte a este modelo en el brazo de control (A-RoPE) frente a una variante con cuatro capas globales libres de posición que no se incluye en esta publicación.

El ajuste no emplea RLHF ni DPO; es un fine-tune de continuación sobre texto. La innovación metodológica no está en la arquitectura sino en el protocolo experimental: se comparan dos órdenes de datos (se libera el de mayor puntuación, con RULER rankeado a 32K de 85,73 frente a 83,85 del otro, con diferencias de loss de 0,0001) y se documenta el efecto de YaRN x4 aplicado en tiempo de test sin entrenamiento (la tasa de copia a 30K pasa de 0,446 a 0,196 en este brazo, superando al brazo libre de posición).

## Capacidades

- Generación de texto autoregresiva en inglés con ventana de hasta 32 768 tokens.
- Recuperación de información en documentos largos (evaluada mediante ranking con RULER, no mediante generación).
- Procesamiento de libros y código extensos: el loss en ventanas de posiciones 16K-32K sobre libros y código reservados es de 1,6421.
- Modelado de lenguaje general: loss en FineWeb-Edu a 8K de 2,3995.
- Compatible con `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`) y con text-generation-inference / endpoints compatibles.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso de forma nativa (no está ajustado para chat).
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación en extensión de contexto: sirve como línea base reproducible (brazo de control A-RoPE) para comparar técnicas como YaRN, position-free layers o attention lineal en modelos de ~1B. Su valor es metodológico: permite aislar el efecto de la codificación posicional.
- Evaluación con RULER a 32K: el modelo está entrenado y evaluado específicamente en esta configuración (85,73 de puntuación rankeada), por lo que es adecuado para reproducir experimentos de recuperación en contexto largo.
- Análisis de documentos técnicos largos en inglés: con 32K tokens de contexto puede procesar artículos, informes o capítulos completos para tareas de ranking y recuperación de pasajes.
- Modelado de código en ventanas extensas: el entrenamiento incluye código y el loss en posiciones 16K-32K sobre código reservado está documentado (1,6421), útil para estudiar degradación de perplexity en contextos largos.
- Estudio de degradación posicional: al mantener RoPE intacto, permite medir empíricamente cómo decae el rendimiento más allá de 16K y comparar con variantes modificadas.
- Base para fine-tunes posteriores: al ser un checkpoint de 1B en safetensors y bfloat16, cabe en GPUs de consumo y puede servir como punto de partida para experimentos de contexto largo con presupuesto reducido.
- Evaluación de YaRN en tiempo de test: el modelo documenta el efecto de aplicar YaRN x4 sin entrenamiento (copia a 30K de 0,196), útil para validar pipelines de escalado posicional en inferencia.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| RULER (32K, rankeado) | 85,73 | Orden de datos 2; el otro orden obtuvo 83,85 |
| Loss en libros y código reservados (posiciones 16K-32K) | 1,6421 | Ventanas held-out |
| Loss en FineWeb-Edu (8K) | 2,3995 | Evaluación a 8K |
| Tasa de copia a 30K (sin escalar) | 0,446 | Frente a 0,315 del brazo libre de posición |
| Tasa de copia a 30K con YaRN x4 en test | 0,196 | Supera al brazo libre de posición |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2 GB para pesos, más caché KV para 32K tokens (el tamaño exacto de la caché depende de la configuración de capas y cabezas de Gemma 3 1B, no disponible en la información proporcionada).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para contexto moderado; para 32K completos se recomienda una GPU con 16 GB o más (RTX 4090, A100, H100) según la implementación de atención.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4070 o RTX 4090 con cuantización o contextos reducidos.
- Opciones de despliegue: `transformers` (soporte nativo documentado), text-generation-inference y endpoints compatibles; no se mencionan GGUF ni llama.cpp en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kulfi-Gemma3-1B-32K | ~1B | 32K | RULER 32K: 85,73 | Gemma Terms of Use | Hugging Face (SutanshuRaj) |
| Gemma 3 1B (base, `unsloth/gemma-3-1b-pt`) | ~1B | No disponible en la informacion | No disponible | Gemma Terms of Use | Hugging Face (unsloth) |
| Brazo libre de posición del estudio | ~1B | 32K | Copia a 30K: 0,315 (vs 0,446) | No disponible | No liberado en esta publicacion |

No se dispone de datos comparativos con otros modelos de contexto largo de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Es un fine-tune de investigación, no ajustado para chat: no debe usarse como asistente conversacional sin un ajuste posterior.
- Solo se libera un orden de datos (el de mayor puntuación); la diferencia entre órdenes se describe como mayoritariamente ruido, pero no se ofrece el segundo checkpoint.
- El brazo libre de posición con el que se compara no está incluido en esta publicación, lo que limita la reproducibilidad completa del estudio.
- Aproximadamente el 3 % de las ventanas reservadas de libros y código aparecen también en el flujo de fine-tuning; al eliminarlas ningún loss registrado cambió más de 0,0002.
- La recuperación se evalúa por ranking, no por generación: los resultados de RULER no garantizan calidad de respuesta generativa en contexto largo.
- Idioma limitado al inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación inherente a un modelo de 1B sin alineamiento conversacional (sin RLHF ni DPO).
- Licencia Gemma Terms of Use: existen restricciones y obligaciones de uso comercial que deben revisarse antes de desplegar en producción; el archivo `NOTICE` del repositorio incluye el aviso requerido y el enlace a los términos.
- Sin datos publicados de sesgos, seguridad o evaluaciones de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SutanshuRaj/Kulfi-Gemma3-1B-32K
- Modelo base: https://huggingface.co/unsloth/gemma-3-1b-pt
- Términos de licencia Gemma: enlazados en el archivo `NOTICE` del repositorio
- Preprint citado (en preparación): Raj, Sutanshu Saksena, "What Fair Baselines Do to Long-Context Claims: Position-Free Global Layers in KV-Cache Hybrids", 2026
