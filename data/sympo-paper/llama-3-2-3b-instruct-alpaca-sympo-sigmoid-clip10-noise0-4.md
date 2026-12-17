# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-clip10-noise0.4

## Resumen

Este modelo es un fine-tune de `meta-llama/Llama-3.2-3B-Instruct` publicado por el grupo de investigación `sympo-paper` como artefacto reproducible del artículo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). Se ha entrenado sobre los datos de comparación Alpaca (GPT-4-LLM) aplicando SymPO con pérdida sigmoide, clipping del recompensa implícita en [-10, 10] y un 40% de etiquetas de preferencia invertidas aleatoriamente, con el objetivo de estudiar la robustez de los métodos de optimización de preferencias frente a ruido en las etiquetas.

El modelo parte del checkpoint `Llama-3.2-3B-Instruct-Alpaca-SFT` (también del mismo autor) y conserva la plantilla de chat de Llama 3. Tiene 3.212.749.824 parámetros en precisión completa, se distribuye en `safetensors` y `bfloat16`, y su licencia es la Llama 3.2 Community License. Su relevancia es principalmente metodológica: sirve como referencia empírica para investigar cómo afecta el ruido de etiquetas en DPO y variantes, y como punto de partida para reproducir los experimentos del paper.

No está pensado como un modelo de producción generalista, sino como un checkpoint de investigación con un pipeline de generación de texto estándar en `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el entrenamiento usó max length 512 y max prompt 256; el contexto nativo de Llama 3.2 3B es 128K, pero no se documenta aquí) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponibles |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3.2 con 3.212.749.824 parámetros, inicializado desde `sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT` y, en última instancia, desde `meta-llama/Llama-3.2-3B-Instruct`. El entrenamiento de preferencias utiliza SymPO con pérdida sigmoide, β = 0.1 y clipping de la recompensa implícita β·log(π/π_ref) al intervalo [-10, 10].

Los datos son los `comparison_data_v2.json` de GPT-4-LLM: para cada instrucción Alpaca se comparan las respuestas de tres modelos puntuadas por GPT-4, formando el par de preferencia con la respuesta mejor y peor puntuada (se descartan empates). Se reservan 2.000 prompts como test split. El ruido se introduce invirtiendo etiquetas de forma independiente con probabilidad 0.4 (seed 0) en el 40% de los pares de entrenamiento. Hiperparámetros: 1 época, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, max length 512, max prompt length 256, precisión bfloat16 y seed 0.

La innovación principal no es arquitectónica, sino metodológica: evaluar una pérdida simétrica (sigmoid) para policy optimization en presencia de preferencias ruidosas, un escenario frecuente cuando las anotaciones humanas o las puntuaciones automáticas contienen errores.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas heredados de Llama 3.2 (no se documenta la lista exacta).
- Razonamiento de múltiples pasos y seguimiento de instrucciones, heredados del modelo base Instruct.
- Generación de código y resolución de problemas matemáticos básicos, en línea con Llama 3.2 3B Instruct.
- Soporte de chat template de Llama 3 (roles system/user/assistant).
- Capacidad de tool calling y function calling: no documentada explícitamente en la model card; el modelo base Llama 3.2 3B Instruct sí la soporta, pero no se verifica en este fine-tune.
- Capacidades de agente y multi-step reasoning: no documentadas.
- Capacidades de visión: no (Llama 3.2 3B Instruct es solo texto; la variante 11B sí tiene visión).
- Modo "thinking": no disponible.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite reproducir los resultados del paper sobre SymPO con ruido de etiquetas, cargándolo con el código del repositorio `nissymori/SymPO` mediante `python -m train.sample sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-clip10-noise0.4`.
- Línea base en estudios de robustez a ruido: sirve como referencia para comparar otras pérdidas (DPO, IPO, sigmoid con distintos clipping) bajo el mismo 40% de etiquetas invertidas.
- Evaluación de métodos de preferencia en entornos académicos: útil para validar empíricamente la hipótesis de que pérdidas simétricas mitigan el efecto de etiquetas ruidosas.
- Generación de texto conversacional de bajo coste: con 3.2B parámetros en bfloat16, cabe en GPUs de consumo y puede usarse para prototipado de chatbots o asistentes.
- Fine-tuning posterior: al estar en `safetensors` y `transformers`, se puede usar como punto de partida para nuevos experimentos de alineación o SFT.
- Comparación de checkpoints intermedios: el autor publica variantes con distintos valores de clipping y ruido, lo que permite estudiar la sensibilidad a hiperparámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB de pesos más overhead de activaciones y KV cache; en la práctica, entre 7 y 8 GB para secuencias cortas.
- En cuantización de 4 bits (si se generara con herramientas externas) cabría en torno a 2-3 GB, aunque el autor no publica cuantizaciones.
- GPU recomendadas: RTX 4090, RTX 3090, A100, H100; también cabe en GPUs de consumo como RTX 4070 o RTX 3080 en bfloat16/fp16 con secuencias moderadas.
- Opciones de despliegue: `transformers` (soporte oficial), `text-generation-inference` (etiqueta `text-generation-inference` presente en el repo), endpoints compatibles, y potencialmente `llama.cpp`/Ollama tras conversión a GGUF (no publicada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-clip10-noise0.4` | 3.212.749.824 | No disponible (entrenado con 512) | Llama 3.2 Community License | Hugging Face, safetensors |
| `meta-llama/Llama-3.2-3B-Instruct` | 3.212.749.824 | 128K | Llama 3.2 Community License | Hugging Face, safetensors |
| `sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT` | 3.212.749.824 (heredado) | No disponible | Llama 3.2 Community License | Hugging Face |
| `Qwen/Qwen2.5-3B-Instruct` | ~3.1B | 32K | Apache 2.0 | Hugging Face |

El modelo comparte arquitectura y tamaño con Llama 3.2 3B Instruct, pero se diferencia por el procedimiento de alineación con ruido controlado. Frente a Qwen2.5-3B-Instruct, este último ofrece licencia Apache 2.0 más permisiva y contexto de 32K documentado; el modelo SymPO está atado a la Llama 3.2 Community License y no documenta contexto.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de Llama 3.2 3B Instruct y de los datos Alpaca/GPT-4-LLM, que están dominados por inglés y por respuestas generadas por modelos.
- Riesgo de alucinación: presente, como en cualquier modelo de 3B parámetros; no se ha evaluado específicamente en este checkpoint.
- Limitaciones de contexto e idioma: la model card no documenta idiomas soportados ni longitud de contexto; el entrenamiento usó max length 512, por lo que el comportamiento más allá de esa longitud no está validado.
- Ruido de etiquetas: el checkpoint se entrenó con un 40% de etiquetas invertidas de forma intencional; su comportamiento en producción puede diferir del de un modelo alineado con etiquetas limpias.
- Restricciones de licencia: Llama 3.2 Community License y Acceptable Use Policy de Llama 3.2; el uso comercial está sujeto a esas condiciones.
- Caveat para producción: es un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay garantías de calidad ni evaluación de seguridad publicada.
- No se publican cuantizaciones ni versiones GGUF, lo que limita el despliegue en entornos con poca VRAM sin conversión manual.

## Enlaces

- Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-clip10-noise0.4
- Modelo base original: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT inicial: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Paper (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Código SymPO: https://github.com/nissymori/SymPO
- Datos GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
