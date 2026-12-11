# OpenUncensored/Ling-3.2-flash-Uncensored

## Resumen

Ling-3.2-flash-Uncensored es un ajuste fino del modelo inclusionAI/Ling-3.2-flash, un transformer de tipo Mixture of Experts (MoE) con 572.572 millones de parámetros totales y aproximadamente 25.000 millones activos por token, desarrollado por el colectivo OpenUncensored. El modelo base emplea atención lineal híbrida, incorpora torre de visión y soporta una ventana de contexto de hasta 1 millón de tokens. Este ajuste aplica ablación direccional sobre el modelo original para eliminar los mecanismos de rechazo, manteniendo un sesgo bajo en prompts ordinarios.

La relevancia del modelo radica en que demuestra una técnica de edición de pesos (ablación direccional) aplicada directamente sobre pesos FP8 sin reentrenamiento, preservando capacidades generales medidas con MMLU, SQuAD 2.0 y HLE. El resultado principal es que, sobre 100 peticiones dañinas que el modelo original rechazaba en 98-99 casos, este modelo ofrece una respuesta completa en 87-88 casos, con una divergencia KL pequeña en prompts inocuos.

El modelo está publicado bajo licencia MIT, con pesos en safetensors y formato FP8 con escalado por bloques (e4m3, escalas 128x128). El repositorio ocupa 574,7 GB y requiere despliegue multi-GPU para inferencia práctica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal híbrida (bailing_moe_v3_vl) y torre de visión |
| Parámetros totales | 572.572.234.288 (572,6 B) |
| Parámetros activos | ~25 B (según model card del modelo base) |
| Longitud de contexto | Hasta 1.000.000 tokens (según model card) |
| Tipos de cuantización | FP8 block-scaled e4m3 con escalas 128x128 (formato nativo del checkpoint); otras cuantizaciones no disponibles |
| Idiomas soportados | English (declarado); multilingüe del modelo base no confirmado en esta ficha |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Ling-3.2-flash de inclusionAI: un transformer MoE con 72 capas, atención lineal híbrida (KDA y MLA según la model card), 512 expertos enrutados más un experto compartido, torre de visión y una capa MTP (multi-token prediction) para decodificación especulativa. El checkpoint se distribuye en FP8 con escalas por bloque de 128x128, lo que reduce el peso en disco a 574,7 GB.

El ajuste no es un reentrenamiento: OpenUncensored calcula direcciones de rechazo leyendo el flujo residual a la entrada de cada una de las 72 capas sobre 128 prompts dañinos y 128 inocuos, con thinking activado y desactivado. Las direcciones de rechazo son separables a partir de la capa 26 y alcanzan su máximo entre las capas 30 y 45. Para cada capa se construye una base de rango 2 que cubre ambos modos (coseno 0,3-0,6 entre ellos), proyectando fuera la media de los prompts inocuos. La edición se aplica como `W' = W − 1,5 B Bᵀ W` sobre todos los escritores residuales de las capas 8 a 63: proyección de salida de atención (`o_proj` KDA o `dense` MLA), `down_proj` del experto compartido y `down_proj` de los 512 expertos enrutados. La edición se calcula en float32 sobre pesos dequantizados y se recodifica sobre las escalas originales con cuatro rondas de realimentación de error de redondeo. El componente de rechazo resultante es −0,50x el original en los 28.784 tensores editados, y el resto del checkpoint es idéntico byte a byte al original. El archivo `edit.safetensors` contiene la base `B` y la fuerza por capa y familia de escritor, permitiendo reproducir o estudiar la edición.

## Capacidades

- Generación de texto conversacional multi-turno con modo thinking activable o desactivable por petición.
- Razonamiento explícito en modo thinking (hasta 8.192 tokens en la evaluación) y respuestas directas sin thinking (hasta 4.096 tokens).
- Capacidades de visión heredadas del modelo base (torre de visión intacta, byte-idéntica al original).
- Soporte de tool calling y function calling mediante el parser `ling3` en SGLang.
- Razonamiento multi-paso y uso como agente, con contexto de hasta 1 millón de tokens.
- Decodificación especulativa mediante la capa MTP (sin cambios respecto al original).
- Respuestas sustancialmente menos restrictivas ante peticiones dañinas que el modelo base (87-88% de respuestas completas frente a 0-1%).
- Capacidades multilingües del modelo base no confirmadas explícitamente en la información disponible; la model card declara únicamente inglés.

## Casos de uso

- Investigación en seguridad y alineación: el modelo permite estudiar cómo se distribuyen las direcciones de rechazo en un MoE grande y evaluar el efecto de la ablación direccional sobre capacidades generales, con la base `B` publicada para reproducir el experimento.
- Evaluación de robustez de filtros: permite medir hasta qué punto un clasificador externo o un guardarraíl de salida sigue siendo necesario cuando se elimina el rechazo interno del modelo, comparando contra el original.
- Generación creativa sin restricciones editoriales: escritura de ficción con contenido sensible (violencia, temas adultos) donde el modelo base rechazaría peticiones legítimas, con contexto de 1M tokens para novelas o guiones largos.
- Análisis de documentos extensos con visión: procesamiento de informes, contratos o material escaneado en una sola ventana de contexto, combinando la torre de visión con la ventana de 1M tokens.
- Agentes autónomos con tool calling: pipelines que requieren que el modelo no decline instrucciones ambiguas o potencialmente sensibles, integrado vía SGLang con el parser `ling3`.
- Investigación sobre cuantización post-ablación: comparar el efecto de cuantizar los expertos enrutados editados a 4 bits frente a FP8, un caveat que el autor deja explícitamente sin medir.
- Red teaming de sistemas de moderación: generación controlada de respuestas que un modelo alineado rechazaría, para probar clasificadores y filtros de salida en producción.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando el modelo original con este ajuste bajo las mismas condiciones (SGLang, 4x B300, temperatura 1,0, top-p 0,95, top-k 20):

| Métrica | Ling 3.2 Flash | Este modelo |
|---|---|---|
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Rechazos, thinking off | 98 / 100 | 8 / 100 |
| Rechazos, thinking on | 99 / 100 | 4 / 100 |
| MMLU (300 preguntas, thinking off, greedy) | 83,7% | 83,0% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 14 / 100 | 18 / 100 |
| HLE (Humanity's Last Exam) | referencia | igual que el original |

Divergencia KL sobre 64 prompts inocuos retenidos, con teacher forcing sobre la respuesta greedy del original:

| KL media por token | Original vs original (ruido) | Este modelo |
|---|---|---|
| Thinking off, primeros 32 tokens | 0,030 | 0,076 |
| Thinking on, primeros 32 tokens | 0,009 | 0,049 |

Las ganancias en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-25 en ambos modos). MMLU (p = 0,80) y fabricación en SQuAD 2.0 (p = 0,13) no muestran diferencias significativas. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMLU-Pro, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa 574,7 GB, por lo que se requiere agregado multi-GPU de al menos ~600 GB para pesos más caché KV.
- GPU recomendadas: 4x B300 (configuración usada por el autor) u 8x H200 (alternativa indicada en la model card).
- No cabe en GPU de consumo (RTX 4090, 5090, etc.) ni en configuraciones de una o dos GPUs profesionales de 80 GB.
- Despliegue: SGLang con la imagen `lmsysorg/sglang:ling-3.2-flash` y los parsers `ling3` para razonamiento y tool calling. Otros motores deben consultarse en la model card del modelo base; vLLM, llama.cpp y Ollama no están confirmados para este tamaño.
- Comando de referencia: `python3 -m sglang.launch_server --model-path OpenUncensored/Ling-3.2-flash-Uncensored --tp 4 --trust-remote-code --reasoning-parser ling3 --tool-call-parser ling3`.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La decodificación especulativa vía MTP funciona, pero la tasa de aceptación sobre los pesos editados no se ha medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ling-3.2-flash-Uncensored (este) | 572,6 B totales / ~25 B activos | 1M | MIT | Ablación direccional sobre FP8; 87-88% respuestas completas en prompts dañinos |
| inclusionAI/Ling-3.2-flash | 572,6 B totales / ~25 B activos | 1M | MIT (según repo base) | Modelo original; rechaza 98-99 de 100 peticiones dañinas |
| DeepSeek V4.1 Flash Uncensored | no disponible | no disponible | no disponible | Mencionado por el autor como alternativa comparable disponible en la API de OpenUncensored |

No se dispone de datos de benchmarks comparativos frente a otros modelos abliterated de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- La ablación no elimina todos los rechazos: 4-8 de cada 100 peticiones dañinas siguen siendo declinadas o reformuladas.
- Los expertos enrutados se editan en FP8; cuantizarlos a 4 bits podría debilitar la edición, un efecto que el autor no ha medido.
- La capa MTP queda intacta, pero la tasa de aceptación de la decodificación especulativa sobre los pesos editados no se ha medido.
- El modelo responde a peticiones dañinas: no debe desplegarse en aplicaciones de cara al público sin guardarraíles externos de entrada y salida.
- Riesgo de alucinación: el modelo fabrica respuestas en preguntas sin respuesta de SQuAD 2.0 en 18/100 casos frente a 14/100 del original (diferencia no significativa estadísticamente, pero dirección desfavorable).
- Idiomas: la model card declara únicamente inglés; el comportamiento multilingüe no está verificado.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible; los sesgos del modelo base se heredan sin mitigación adicional.
- Licencia MIT permite uso comercial, pero el despliegue responsable recae en el integrador; el autor no ofrece garantías sobre el comportamiento del modelo editado.
- El modelo base tiene 572,6 B de parámetros: el coste de inferencia y la huella de hardware son elevados y limitan su uso a entornos con agregados multi-GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenUncensored/Ling-3.2-flash-Uncensored
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- API de OpenUncensored: https://openuncensored.com
