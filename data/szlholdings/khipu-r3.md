# SZLHOLDINGS/khipu-r3

## Resumen

khipu-r3 es un adaptador LoRA publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B, un transformer de 0,8 mil millones de parámetros. El repositorio incluye tanto el adaptador PEFT como un checkpoint fusionado en precisión completa (`model.safetensors` + `config.json`), generado mediante una fusión en CPU documentada en `merge_receipt.json`. Está orientado a generación de texto conversacional y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha no reside en sus capacidades —el modelo base es pequeño y el adaptador no declara mejoras medibles— sino en su transparencia documental. La model card emplea un sistema propio de "evidence lattice" que marca explícitamente qué evidencias están presentes (licencia, base, entrenamiento, evaluación) y cuáles faltan (firma criptográfica, GitHub con commit fijado, benchmarks estándar). El propio autor etiqueta el modelo como "gated" y "unpromoted", y reconoce que la compuerta de validación held-out falla.

El único resultado declarado es un pass rate de 0,2 (1 de 5) en una compuerta held-out canónica propia, con `verified: false`. No hay benchmarks estándar ejecutados. Se trata, por tanto, de un artefacto experimental de un ecosistema de publicación con trazabilidad parcial, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-0.8B), adaptador LoRA (PEFT) |
| Parametros totales | 752.393.024 (checkpoint fusionado en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en precisión completa y adaptador; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT + checkpoint fusionado), config.json |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 0,8 mil millones de parámetros. Sobre él se aplica un adaptador LoRA de bajo rango, que es el artefacto de referencia para todas las cifras de la model card. El repositorio añade además un checkpoint fusionado en precisión completa obtenido mediante una fusión en CPU registrada en `merge_receipt.json`; según la propia card, esos bytes fusionados no llevan una validación held-out independiente y no añaden ninguna afirmación nueva.

El entrenamiento está documentado en `training_receipt.laptop-blackwell.json`, lo que sugiere que se realizó en hardware de consumo (una GPU portátil de la generación Blackwell). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado más allá del propio LoRA. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal. La evidencia de entrenamiento figura como PRESENT en el lattice, pero sin firma criptográfica (SIGNED: GAP) y sin commit de GitHub fijado (GITHUB: GAP).

## Capacidades

- Generación de texto conversacional en modo `text-generation`, heredada del modelo base Qwen3.5-0.8B.
- Ajuste fino mediante LoRA, cargable con la librería `peft` y con `transformers` en su versión fusionada.
- No se documentan capacidades específicas de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- No se documentan capacidades multimodales (visión, audio) ni modo de razonamiento extendido.
- El soporte multilingüe no está declarado; la card no lista idiomas.
- El nombre quechua "Amawta" es únicamente una etiqueta de visualización procedente del registro Chakana y no implica capacidades lingüísticas en quechua.

## Casos de uso

- Experimentación con adaptadores LoRA: sirve como ejemplo reproducible de cómo publicar un adaptador PEFT junto con su receta de fusión y sus recibos de entrenamiento, útil para equipos que diseñan sus propios flujos de trazabilidad.
- Pruebas de infraestructura de inferencia: al ser un modelo de 0,8B, permite validar pipelines con `transformers`, `peft` y servidores ligeros en entornos de desarrollo sin consumo elevado de VRAM.
- Evaluación de metodologías de evidencia: la card documenta un sistema de lattice y recibos que puede estudiarse como plantilla para auditar artefactos de modelos pequeños.
- Docencia y formación: adecuado para demostrar el ciclo completo de ajuste fino de bajo rango sobre un modelo base abierto, incluida la fusión de pesos en CPU.
- Prototipado conversacional de bajo coste: para generar respuestas de prueba en interfaces de chat donde no se requiera calidad de producción ni benchmarks certificados.
- Investigación sobre fallos de validación: el resultado held-out de 1/5 lo convierte en un caso de estudio sobre cómo documentar y comunicar resultados negativos o insuficientes en la publicación de modelos.

## Benchmarks y rendimiento

| Benchmark / suite | Resultado | Notas |
|---|---|---|
| SZL canonical held-out gate (n=5) | pass rate 0,2 (1/5) | `verified: false`; fuente: SZL receipt en la revisión `b584c62c6844` |
| Benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) | NOT_RUN | No ejecutados según la propia model card |

No se han publicado resultados de benchmarks estándar en la información disponible. El único dato es una compuerta interna de cinco ejemplos, con un acierto, marcada como no verificada y con estado HELD-OUT: FAIL en el lattice de evidencias.

## Requisitos de hardware

- VRAM estimada para inferencia: con 752 millones de parámetros en precisión completa (fp32) se requieren aproximadamente 3 GB solo para pesos; en fp16/bf16, alrededor de 1,5 GB; en cuantizaciones de 8 bits o 4 bits, por debajo de 1 GB, aunque no se publican versiones cuantizadas oficiales.
- GPU recomendadas: cualquier GPU de consumo moderna con al menos 4-6 GB de VRAM es suficiente para fp16; para fp32 conviene disponer de 6-8 GB. No se requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o equivalentes; también en GPUs integradas con suficiente memoria compartida para cuantizaciones agresivas.
- Opciones de despliegue: `transformers` con `peft` para el adaptador, o `transformers` directamente para el checkpoint fusionado. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y al no haber GGUF publicado, llama.cpp requeriría conversión manual.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado de evidencia |
|---|---|---|---|---|
| khipu-r3 (este) | 752 M (fusionado) | no disponible | Apache 2.0 | Benchmarks estándar NOT_RUN; held-out 1/5 no verificado |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible en esta ficha | Apache 2.0 | Modelo base oficial, sin adaptador |
| Alternativas de ~0,8B de la familia Qwen | ~0,8 B | no disponible | Apache 2.0 | No disponible en la información proporcionada |

La comparación con otras alternativas de la misma categoría no puede completarse con datos verificables a partir de la información disponible. El único punto de referencia sólido es el propio modelo base, del cual este repositorio es una derivación mediante LoRA.

## Limitaciones y advertencias

- El único resultado declarado es un pass rate de 0,2 sobre cinco ejemplos, marcado como no verificado y con estado HELD-OUT: FAIL. No debe interpretarse como evidencia de calidad.
- No se han ejecutado benchmarks estándar (STD BENCH: NOT_RUN), por lo que no existen métricas comparables con otros modelos.
- La evidencia de firma criptográfica está ausente (SIGNED: GAP) y el código fuente en GitHub figura como repositorio nombrado sin commit fijado (GITHUB: GAP).
- El autor describe el modelo como "gated" y "unpromoted" mientras persista una condición de abstención restringida no resuelta; no debe tratarse como un lanzamiento estable.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación; al ser un modelo de 0,8B, es esperable una capacidad limitada de razonamiento y factualidad, aunque no se aportan mediciones.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de validación held-out desaconseja su uso en producción sin una evaluación propia.
- El checkpoint fusionado no lleva recibo held-out independiente; cualquier cifra de la card se refiere al adaptador, no a los pesos fusionados.
- El nombre quechua "Amawta r3" es solo una etiqueta de visualización de un registro propuesto y no implica ninguna capacidad lingüística adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/khipu-r3
- Revisión concreta citada: https://huggingface.co/SZLHOLDINGS/khipu-r3/tree/b584c62c6844d1dcd9097e780221939115d755b6
- Recibo de fusión: https://huggingface.co/SZLHOLDINGS/khipu-r3/blob/b584c62c6844d1dcd9097e780221939115d755b6/merge_receipt.json
- Recibo de evaluación: https://huggingface.co/SZLHOLDINGS/khipu-r3/blob/b584c62c6844d1dcd9097e780221939115d755b6/receipts/eval/khipu-r3-exact-bytes-eval-20261107.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/khipu-r3/blob/b584c62c6844d1dcd9097e780221939115d755b6/training_receipt.laptop-blackwell.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
