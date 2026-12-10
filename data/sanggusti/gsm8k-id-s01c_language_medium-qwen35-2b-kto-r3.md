# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r3

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r3` es un ajuste fino (fine-tuning) de un modelo de la familia Qwen 3.5 de aproximadamente 1.880 millones de parametros, publicado por el usuario sanggusti en Hugging Face. El modelo se ha entrenado con KTO (Kahneman-Tversky Optimization), una variante de optimizacion por preferencias implementada en la libreria TRL, a partir de un dataset identificado en el nombre como `gsm8k-id`, lo que sugiere un conjunto de datos de razonamiento matematico (GSM8K) traducido o adaptado al indonesio.

La nomenclatura del identificador (`s01c_language_medium-qwen35-2b-kto-r3`) apunta a un experimento sistematico de ajuste fino: una semilla o escenario (`s01c`), una condicion de idioma (`language_medium`), el modelo base (`qwen35-2b`) y la ronda de entrenamiento (`r3`). El tag de arquitectura `qwen3_5_text` confirma que se trata de un transformer de la familia Qwen 3.5 orientado a texto.

Su relevancia es fundamentalmente experimental: es un artefacto de investigacion para estudiar como afecta el ajuste fino con KTO al razonamiento aritmetico en un modelo pequeno y en un idioma distinto del ingles. No dispone de model card sustantiva, benchmarks publicados ni licencia declarada, por lo que no debe considerarse un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen 3.5 (tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion GGUF/AWQ no publicada) |
| Idiomas soportados | No disponible (el identificador sugiere entrenamiento en indonesio, sin confirmar) |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen 3.5 con 1.880 millones de parametros, orientado a generacion de texto. El tag `qwen3_5_text` en los metadatos de Hugging Face confirma la arquitectura base, aunque no se detalla la configuracion interna (numero de capas, dimension oculta, cabezas de atencion) ni la longitud de contexto nativa.

El entrenamiento consiste en un ajuste fino supervisado mediante KTO, una tecnica de optimizacion por preferencias derivada de la teoria de perspectivas de Kahneman y Tversky, implementada en la libreria TRL. KTO permite entrenar con ejemplos etiquetados individualmente como deseables o indeseables, sin necesidad de pares de preferencia. El dataset de entrenamiento, inferido del identificador, parece ser `gsm8k-id`, una version en indonesio del benchmark GSM8K de problemas matematicos de primaria. No se dispone de informacion sobre el numero de tokens, la composicion exacta del dataset, hiperparametros ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Razonamiento aritmetico basico, presumiblemente reforzado por el ajuste sobre GSM8K en indonesio.
- Resolucion de problemas matematicos de nivel escolar (suma, resta, multiplicacion, division, problemas de varios pasos).
- Capacidad multilingue heredada del modelo base Qwen, aunque el grado de preservacion del castellano o el ingles tras el ajuste en indonesio no esta documentado.
- Soporte de tool calling: no disponible (no confirmado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no confirmado).
- Modo thinking explicito: no disponible.
- Vision o audio: no soportado (modelo de texto).

## Casos de uso

- Investigacion sobre KTO en modelos pequenos: el modelo sirve como punto de comparacion para estudiar el efecto de KTO frente a DPO o SFT en tareas de razonamiento aritmetico, dado que el identificador indica una ronda de entrenamiento concreta (`r3`).
- Evaluacion de transferencia linguistica en matematicas: permite medir si un modelo de ~2B ajustado en indonesio mantiene su capacidad de resolver problemas GSM8K en ese idioma y como degrada en otros.
- Prototipado de tutores matematicos en indonesio: con 1,88B de parametros cabe en una GPU de consumo y puede desplegarse para experimentar con asistencia educativa en ese idioma, siempre que se valide la calidad real.
- Generacion de datos sinteticos de problemas aritmeticos: util para aumentar datasets de entrenamiento en indonesio, con revision humana posterior.
- Baseline en pipelines de evaluacion de fine-tuning: al estar entrenado con TRL y KTO, encaja en flujos de experimentacion reproducibles para comparar hiperparametros y semillas.
- Despliegue en entornos con recursos limitados: su tamano permite ejecucion en CPU o GPU de gama media para pruebas de concepto, no para produccion critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,8-4,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 6-8 GB.
- VRAM estimada en cuantizacion de 8 bits: ~2 GB para pesos; en 4 bits (si se generan pesos GGUF, no publicados): ~1,2-1,5 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); en centro de datos, A100 o H100 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con 8 GB o mas.
- Opciones de despliegue: transformers (nativo), vLLM y TGI para servicio; llama.cpp u Ollama solo si se generan pesos GGUF, que no estan publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r3 | ~1,88B | No disponible | No disponible | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct | ~1,54B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | ~3,09B | 32.768 tokens | Qwen Research License | Hugging Face |
| SmolLM2-1.7B-Instruct | ~1,71B | 8.192 tokens | Apache 2.0 | Hugging Face |

La comparacion con los modelos base de Qwen es aproximada: se desconoce la configuracion exacta del modelo base `qwen35-2b` y no hay benchmarks publicados para este ajuste, por lo que no es posible comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: todos los campos estan marcados como "[More Information Needed]", incluidos sesgos, datos de entrenamiento e hiperparametros.
- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o tratar el modelo como no licenciado.
- Riesgo alto de alucinacion en matematicas: un modelo de ~2B ajustado sobre GSM8K puede memorizar patrones del dataset y fallar en problemas fuera de distribucion.
- Sesgos desconocidos: no hay evaluacion de sesgos ni de comportamiento en dominios sensibles.
- Limitacion idiomatica: el ajuste en indonesio puede degradar el rendimiento en castellano o ingles respecto al modelo base.
- Contexto desconocido: al no documentarse la ventana de contexto, no es seguro usar conversaciones largas.
- Cero descargas y cero likes: sin validacion comunitaria; la calidad real es incierta.
- Fecha de creacion futura (2026-12-10) en los metadatos: inconsistencia que sugiere que los metadatos no son fiables.
- No apto para produccion sin evaluacion propia exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r3
- TRL (libreria de entrenamiento): https://github.com/huggingface/trl
- Paper de KTO (Kahneman-Tversky Optimization): https://arxiv.org/abs/2402.01306
- Paper de GSM8K: https://arxiv.org/abs/2110.14168
- Calculadora de impacto ambiental (Lacoste et al., 2019): https://mlco2.github.io/impact
- Paper de Lacoste et al.: https://arxiv.org/abs/1910.09700
