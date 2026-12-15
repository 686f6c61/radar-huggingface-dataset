# shankuriakose/qwen25-7b_awq_w8a16_hi-en

## Resumen

`shankuriakose/qwen25-7b_awq_w8a16_hi-en` es una cuantización weight-only AWQ W8A16 del modelo base `Qwen/Qwen2.5-7B-Instruct`, calibrada sobre texto general en hindi e inglés en proporción 50/50. El modelo lo publica el usuario `shankuriakose` como artefacto de investigación, concretamente una celda de una malla experimental que estudia si la cuantización afecta de forma distinta a entradas con code-switching hindi-inglés frente a hindi monolingüe.

El interés técnico reside en el esquema de cuantización elegido: pesos en 8 bits con activaciones en 16 bits (W8A16), aplicado a todas las capas `Linear` excepto `lm_head`, mediante el modificador `AWQModifier` de `llm-compressor` con 512 muestras de calibración de hasta 2048 tokens cada una. La calibración en hindi-inglés es una decisión explícita del autor para alinear el proceso de cuantización con el dominio objetivo del estudio.

Se trata de un artefacto de investigación, no de un modelo ajustado ni evaluado para uso en producción. El repositorio ocupa 8,8 GB y se distribuye en formato `safetensors` compatible con `compressed-tensors` y con el motor vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia de Qwen2.5-7B-Instruct) |
| Parametros totales | 7B nominales segun el modelo base; recuento exacto no disponible |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct soporta hasta 131 072 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | AWQ W8A16 (pesos 8 bits, activaciones 16 bits); calibracion con 512 muestras de hasta 2048 tokens |
| Idiomas soportados | no disponibles en metadatos; la calibracion se realizo en hindi e ingles 50/50 |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con `compressed-tensors` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo `Qwen/Qwen2.5-7B-Instruct` de Alibaba Qwen, un transformer decoder-only denso de 7 000 millones de parámetros. Esta ficha no aporta detalles sobre la composición del dataset de preentrenamiento ni sobre las fases de ajuste (SFT, RLHF o DPO) del modelo base; solo se indica su identidad como `base_model`.

La innovación de esta variante es exclusivamente la cuantización. Se aplica AWQ (`AWQModifier`) con esquema W8A16 sobre todas las capas `Linear` salvo `lm_head`, usando 512 muestras de calibración de hasta 2048 tokens en condición `hi_en` (hindi-inglés 50/50) y carga en `torch.bfloat16`. El proceso se ejecutó con `llmcompressor 0.14.0.1`, `compressed-tensors 0.19.0`, `transformers 5.17.0`, `torch 2.13.0`, `datasets 5.2.0` y `accelerate 1.15.0`, sobre Python 3.10.22. No se documentan técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en hindi e inglés, heredada del modelo base Qwen2.5-7B-Instruct.
- Manejo de entradas con code-switching hindi-inglés, que es el dominio para el que se calibró la cuantización.
- Razonamiento, código y matemáticas: capacidades propias del modelo base, no verificadas específicamente en esta variante cuantizada.
- Soporte de tool calling y function calling: heredado del modelo base Instruct, no validado en el artefacto.
- Capacidades multilingües: el modelo base es multilingüe, pero los metadatos de esta ficha no enumeran idiomas soportados.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre cuantización y code-switching: el caso de uso declarado por el autor; sirve como celda experimental para comparar el impacto de AWQ W8A16 en entradas hindi-inglés frente a hindi monolingüe.
- Evaluación comparativa de esquemas de cuantización: permite contrastar W8A16 con otras configuraciones (W4A16, W8A8) sobre el mismo modelo base y el mismo corpus de calibración.
- Reproducción de experimentos de compresión: el recipe completo (modificador, esquema, muestras, versiones de librerías) está documentado, lo que facilita replicar el proceso.
- Despliegue experimental en vLLM: el modelo se carga directamente con `LLM(model="<repo id>")`, útil para pruebas de latencia y memoria en entornos de investigación.
- Análisis de degradación por cuantización en tareas conversacionales bilingües: comparar respuestas del modelo cuantizado frente al modelo base en diálogos hindi-inglés.
- Estudio de sesgos y alucinaciones inducidas por cuantización: al ser un artefacto controlado, permite aislar el efecto de la compresión sobre la fidelidad de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 8,8 GB en disco, lo que da una cota inferior aproximada del espacio de pesos en memoria, pero no se confirma el consumo real con activaciones y caché KV.
- GPU recomendadas: no disponibles. El autor solo documenta compatibilidad con vLLM.
- Cabe en GPU de consumo: no confirmado; el tamaño del repositorio (8,8 GB) sugiere que podría cargarse en GPUs con 12-16 GB de VRAM, pero es una estimación no verificada.
- Opciones de despliegue: vLLM (documentado en la model card); `transformers` con `compressed-tensors`; compatibilidad declarada con `text-generation-inference` y `endpoints_compatible` en los tags.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shankuriakose/qwen25-7b_awq_w8a16_hi-en` | 7B (nominal) | no disponible | AWQ W8A16 | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| `Qwen/Qwen2.5-7B-Instruct` | 7B | 131 072 tokens (segun documentacion de Qwen) | sin cuantizar | apache-2.0 | Hugging Face, ampliamente usado |
| Otras cuantizaciones AWQ de Qwen2.5-7B-Instruct | 7B | depende del modelo base | AWQ W4A16 o W8A8 | apache-2.0 | disponibles en la comunidad, no verificadas en esta ficha |

El modelo base es la referencia directa; no se dispone de datos de rendimiento del artefacto cuantizado para establecer comparaciones numéricas.

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que no está ajustado ni evaluado para uso en producción.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la degradación introducida por la cuantización W8A16.
- Calibración restringida a hindi-inglés 50/50: el comportamiento en otros idiomas o en inglés monolingüe puede diferir del esperado.
- Riesgo de alucinación: inherente al modelo base; no se ha medido el efecto de la cuantización sobre este riesgo.
- Sesgos conocidos: no documentados en la información proporcionada.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el estado de artefacto experimental desaconseja su despliegue sin validación previa.
- Metadatos incompletos: no se enumeran idiomas soportados ni longitud de contexto en la ficha.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/shankuriakose/qwen25-7b_awq_w8a16_hi-en
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
