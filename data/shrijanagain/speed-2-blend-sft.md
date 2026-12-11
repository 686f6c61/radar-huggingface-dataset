# Shrijanagain/SPEED-2-BLEND-SFT

## Resumen

SPEED-2-BLEND-SFT es un checkpoint de ajuste supervisado (SFT) publicado por el desarrollador independiente Shrijanagain bajo el identificador SPEED-2. Se trata de un modelo de lenguaje de aproximadamente 746 millones de parámetros (746.280.448 según los pesos en safetensors), entrenado desde cero sobre un corpus de en torno a mil millones de tokens y posteriormente sometido a una fase de ajuste supervisado sobre una mezcla de datos (de ahí el sufijo BLEND-SFT). El modelo se distribuye con licencia Apache 2.0 y pesos en formato safetensors con código personalizado, lo que exige confiar en la implementación del autor para cargarlo.

El modelo se presenta como un ejercicio de investigación de entrenamiento desde cero a pequeña escala, documentado en el enlace de investigación del autor (sktailabs.in). No es un modelo orientado a producción: la propia model card advierte de que puede alucinar, entrar en bucles de generación y mostrar razonamiento. Su relevancia es principalmente didáctica y experimental, útil para estudiar el comportamiento de modelos pequeños entrenados con presupuestos reducidos.

La información pública disponible es muy limitada: no se detallan la arquitectura interna, la longitud de contexto, la composición exacta del dataset ni resultados de benchmarks. La model card incluye únicamente capturas de pantalla de salidas de ejemplo, sin métricas cuantitativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, segun el formato de pesos; no confirmado en la model card) |
| Parametros totales | 746.280.448 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con codigo personalizado (custom_code) |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectonicos en la informacion proporcionada. El modelo se distribuye con safetensors y la etiqueta custom_code, lo que implica que la carga requiere código propio del autor y no una clase estándar de Transformers. El recuento de parámetros (746,28 millones) es coherente con un transformer denso de escala pequeña, pero no se confirma el tipo de atención, la profundidad ni el tamaño del vocabulario.

Según la model card, el modelo fue preentrenado sobre aproximadamente mil millones de tokens y después ajustado de forma supervisada sobre una mezcla de datos (BLEND-SFT). No se especifica la composición del corpus de preentrenamiento, si hubo fases de RLHF o DPO, ni la metodología de alineación. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés, según la declaración de idioma de la model card.
- Producción de trazas de razonamiento, según la propia model card ("can show reasoning").
- Salidas de ejemplo incluidas en la model card en forma de capturas de pantalla (diez imágenes), sin transcripción textual.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; la model card solo menciona capacidad de mostrar razonamiento.
- Capacidades multilingües: no disponibles; solo se declara inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre entrenamiento desde cero: el modelo sirve como caso de estudio reproducible de un pipeline de preentrenamiento y SFT con un presupuesto de mil millones de tokens, útil para comparar curvas de aprendizaje en modelos pequeños.
- Experimentos académicos de razonamiento: permite analizar hasta qué punto un modelo de 746 millones de parámetros desarrolla trazas de razonamiento y en qué condiciones aparecen bucles, un fenómeno que la model card reconoce explícitamente.
- Generación de texto en inglés para prototipos: adecuado para pruebas de concepto locales donde el requisito de calidad es bajo y se prioriza el tamaño reducido del checkpoint (1,5 GB en el repositorio).
- Evaluación de robustez y alucinación: su tendencia declarada a alucinar y a entrar en bucles lo convierte en un sujeto útil para estudiar técnicas de detección de repetición y mitigación de alucinaciones.
- Docencia y formación: sirve para ilustrar el ciclo completo de publicación de un modelo (pesos, model card, licencia) y las diferencias entre un checkpoint de investigación y uno de producción.
- Pruebas de integración con código personalizado: al requerir custom_code para cargarse, es útil para validar flujos de despliegue con implementaciones no estándar antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye capturas de pantalla de salidas cualitativas, sin métricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 1,5 GB solo para pesos; en fp32, unos 3 GB. Con overhead de activaciones y caché KV, un presupuesto de 2-4 GB es razonable, aunque la longitud de contexto no está documentada.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente por capacidad de memoria. Para lotes grandes o servicio concurrente, una A10G o A100 resultan holgadas.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs con 4 GB o más de VRAM.
- Opciones de despliegue: al usar custom_code, la carga estándar con vLLM, llama.cpp, Ollama o TGI no está garantizada; es probable que requiera el código propio del autor con Transformers. No se documentan conversiones a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SPEED-2-BLEND-SFT | 746 M | no disponible | Apache 2.0 | Hugging Face, custom_code |
| Qwen2.5-0.5B | 494 M | 32 768 tokens | Apache 2.0 | Hugging Face, Transformers estándar |
| SmolLM2-1.7B | 1,7 B | 8 192 tokens | Apache 2.0 | Hugging Face, Transformers estándar |
| TinyLlama-1.1B | 1,1 B | 2 048 tokens | Apache 2.0 | Hugging Face, Transformers estándar |

La comparación con Qwen2.5-0.5B, SmolLM2-1.7B y TinyLlama-1.1B es pertinente por escala, pero SPEED-2-BLEND-SFT carece de benchmarks publicados y de integración estándar, lo que limita la comparación cuantitativa. No se dispone de datos de rendimiento para contrastar.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el modelo puede alucinar ("can hallucinate too").
- Puede producir salidas en bucle ("can produce be in loop"), un riesgo relevante en cualquier despliegue automatizado.
- Solo declara soporte de inglés; no hay evidencia de capacidades multilingües.
- No se documentan sesgos conocidos, pero un modelo entrenado con mil millones de tokens sin filtrado descrito presenta riesgo elevado de sesgos no caracterizados.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de garantías de calidad desaconseja su uso en producción.
- El uso de custom_code implica ejecutar código del autor al cargar el modelo; conviene auditar dicho código antes de desplegarlo.
- No se especifica la longitud de contexto, lo que impide planificar aplicaciones con ventanas largas.
- El repositorio tiene 123 descargas y ningún "like", lo que indica una validación comunitaria prácticamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shrijanagain/SPEED-2-BLEND-SFT
- Enlace de investigación del autor: https://www.sktailabs.in/research/speed-2-from-zero
