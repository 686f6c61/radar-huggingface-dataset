# Sandeep4235/cellgemma-e4b-GGUF

## Resumen

CellGemma E4B es un modelo de lenguaje especializado en biología computacional desarrollado por Google DeepMind, derivado de la familia Gemma 4. Su tarea principal es la predicción de respuesta a perturbaciones: dado un contexto de expresión génica de una célula, el modelo predice cómo cambiará su transcriptoma tras una perturbación (un knockdown por CRISPR o la aplicación de un fármaco) y devuelve una lista ordenada de genes diferencialmente expresados. Este repositorio concreto es una conversión comunitaria a formato GGUF realizada por el usuario Sandeep4235, pensada para su ejecución en llama.cpp.

El modelo parte de la arquitectura `gemma4` con aproximadamente 7.700 millones de parámetros (etiquetado como 8B en el Hub) y conserva un vocabulario especial de 20.256 tokens correspondientes a símbolos de genes, un elemento crítico para que la tokenización de genes coincida con la del tokenizador original de Hugging Face. No es un modelo conversacional: funciona como completación de texto en bruto siguiendo un formato de prompt muy específico.

La relevancia de esta conversión radica en que permite ejecutar un modelo biológico especializado en hardware de consumo mediante cuantización, manteniendo la fidelidad respecto a los pesos originales en BF16. Se ofrecen tres variantes (BF16, Q8_0 y Q6_K) validadas contra la referencia, y se descarta deliberadamente una cuantización de 4 bits por pérdida de calidad estadísticamente significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4 (transformer decoder-only, derivado de Gemma 4) |
| Parametros totales | 7.730.531.626 (etiquetado como 8B en el Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no especificada formalmente; los prompts completos rondan los 4.500 tokens y la generación llega hasta 1.024 tokens (se recomienda `-c 8192`) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K (no se incluye Q4_K_M por pérdida de calidad) |
| Idiomas soportados | no disponibles (el modelo opera sobre símbolos de genes y texto científico, principalmente en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `gemma4`, un transformer decoder-only de la familia Gemma 4 de Google. La cadena de linaje es `google/gemma-4-E4B` → `google/gemma-4-E4B-it` → `google/cellgemma-e4b` → esta conversión GGUF. El dato más relevante desde el punto de vista técnico es la preservación de 20.256 tokens de símbolos de genes, que en la conversión GGUF se marcan como `USER_DEFINED` para que llama.cpp los tokenice de forma idéntica al tokenizador de Hugging Face. Sin este ajuste, una conversión estándar rompería la correspondencia de tokens génicos y degradaría las predicciones.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO específicas para la tarea de predicción de perturbaciones. La conversión fue validada con la build `b9073e5` de llama.cpp.

## Capacidades

- Predicción de respuesta a perturbaciones: dado un contexto de expresión génica y una perturbación (knockdown CRISPR o fármaco), devuelve una lista ordenada de genes diferencialmente expresados con prefijos `+` (up-regulated) y `-` (down-regulated).
- Generación de listas de genes residuales ordenadas por relevancia, en formato de tokens separados por espacios.
- Tokenización fiel de símbolos de genes gracias a los 20.256 tokens especiales preservados.
- Completación de texto en bruto (no es un modelo de chat; debe enviarse al endpoint `/completion`, no al de chat).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- Predicción de efectos de knockdown CRISPR: el modelo recibe el contexto de expresión de una línea celular y una perturbación génica, y devuelve los genes que se espera que cambien, útil para priorizar experimentos de validación en laboratorio.
- Selección de fármacos y análisis de mecanismo de acción: dado un compuesto como perturbación, el modelo predice la firma transcriptómica resultante, lo que permite comparar con perfiles conocidos y generar hipótesis sobre su mecanismo.
- Priorización de dianas terapéuticas: la lista ordenada de genes diferencialmente expresados sirve para identificar candidatos antes de ensayos costosos.
- Análisis de transcriptómica de célula única: integrado en pipelines que alimentan el prompt con datos de scRNA-seq y consumen la salida para generar vectores de expresión y log-fold-change mediante los ExpressionDecoders publicados con el modelo original.
- Reproducción de experimentos in silico: ejecutar predicciones sobre perturbaciones ya medidas para contrastar con datos reales y evaluar la fiabilidad del modelo en un contexto biológico concreto.
- Despliegue en entornos con recursos limitados: la variante Q6_K (6,8 GB) permite ejecutar el modelo en GPU de consumo o incluso en configuraciones con memoria ajustada, manteniendo la misma calidad medida que Q8_0 en el conjunto de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí reporta una validación de calidad de cuantización frente a BF16 en el conjunto de evaluación del modelo:

| Variante | Tamano | Calidad frente a BF16 |
|---|---|---|
| Q8_0 | 8,6 GB | Indistinguible de BF16 dentro del ruido entre ejecuciones |
| Q6_K | 6,8 GB | Misma calidad medida que Q8_0 en el conjunto de evaluación |
| BF16 | 15,5 GB | Referencia sin cuantizar |
| Q4_K_M (no incluida) | 6,0 GB | Pérdida de −0,055 en Pearson residual, IC 95% [−0,088, −0,023] |

## Requisitos de hardware

- VRAM estimada: el tamaño de archivo es un límite inferior; hay que sumar la caché KV y los buffers de cómputo, que crecen con la longitud de contexto. Con `-c 8192` y prompts de ~4.500 tokens más hasta 1.024 de generación, conviene reservar margen adicional.
- Q6_K (6,8 GB): apta para GPU de consumo con 8-12 GB de VRAM.
- Q8_0 (8,6 GB): requiere 12 GB o más de VRAM para comodidad.
- BF16 (15,5 GB): requiere 24 GB o más (por ejemplo, RTX 3090/4090, A100, H100) o descarga parcial a CPU.
- Despliegue: llama.cpp mediante `llama-server` (validado con build `b9073e5`), con `-ngl 99` para descargar todas las capas en GPU.
- No se dispone de datos de latencia o throughput medidos en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (predicción de respuesta a perturbaciones biológicas) con parámetros, contexto o licencia contrastables.

## Limitaciones y advertencias

- No es un modelo de chat: debe enviarse un prompt en bruto al endpoint `/completion` con el formato exacto (preamble, perturbación, `Source:`, `Mean Global prediction:`, `Target:`); las interfaces de chat que aplican plantillas pueden romper el formato.
- No incluir `<bos>` en el prompt, ya que llama.cpp lo añade automáticamente y el modelo vería dos.
- La salida es una lista de genes ordenada; para obtener vectores de expresión y log-fold-change hay que usar los ExpressionDecoders, células control y archivos `mean_delta_global.json` del modelo original.
- La cuantización Q4_K_M no se incluye por pérdida de calidad estadísticamente significativa; no se recomienda generarla para uso en producción.
- Es una conversión comunitaria, no un lanzamiento oficial de Google DeepMind; la fidelidad depende de la build de llama.cpp utilizada.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible; al ser un modelo biológico especializado, las predicciones deben validarse experimentalmente.
- Licencia Apache-2.0, que permite uso comercial, pero conviene revisar los términos del modelo base `google/cellgemma-e4b` y de la familia Gemma de Google.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Sandeep4235/cellgemma-e4b-GGUF
- Modelo original: https://huggingface.co/google/cellgemma-e4b
- Licencia Apache-2.0 de Gemma: https://ai.google.dev/gemma/apache_2
- llama.cpp: https://github.com/ggml-org/llama.cpp
