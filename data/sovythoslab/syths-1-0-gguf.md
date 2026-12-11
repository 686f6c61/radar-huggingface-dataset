# sovythoslab/SYTHS-1.0-GGUF

## Resumen

SYTHS-1.0 es un ajuste fino mediante LoRA del modelo base Qwen3.5-2B, desarrollado por sovythoslab (Mahmoud Yasser) para conversación en árabe egipcio e inglés. El repositorio que nos ocupa, `sovythoslab/SYTHS-1.0-GGUF`, contiene las conversiones a formato GGUF del modelo original para su ejecución local con llama.cpp, con doce niveles de cuantización, un archivo BF16 de precisión completa y un proyector visual (mmproj) heredado del modelo base.

El modelo resuelve el caso de uso de asistentes conversacionales ligeros en árabe dialectal egipcio, un registro poco cubierto por los modelos generalistas, manteniendo un tamaño reducido (1.881.825.088 parámetros, aproximadamente 1,88 mil millones) que permite su despliegue en hardware de consumo. Es relevante ahora por su licencia Apache-2.0, su compatibilidad con llama.cpp y su ventana de contexto nativa de 262.144 tokens heredada de Qwen3.5-2B, aunque el autor advierte que el ajuste fino se entrenó con conversaciones cortas y no se han probado contextos largos.

El autor marca explícitamente el estado como preview: el modelo puede repetirse, cometer errores factuales y aritméticos, inventar citas o enlaces y dar respuestas inexactas sobre sí mismo. No está afiliado ni respaldado por el equipo de Qwen ni por Alibaba Cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5), con torre visual heredada del modelo base |
| Parametros totales | 1.881.825.088 (aproximadamente 1,88 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos según Qwen; no probado en este ajuste fino |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_K_S, Q4_K_M, Q5_0, Q5_K_S, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | Árabe (egipcio) e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base `sovythoslab/SYTHS-1.0`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen3.5-2B, un transformer denso de aproximadamente 1,88 mil millones de parámetros. El adaptador LoRA se fusionó con los pesos base en bf16 para generar el modelo completo en safetensors (`sovythoslab/SYTHS-1.0`), a partir del cual se produjeron las conversiones GGUF con `convert_hf_to_gguf.py` y las cuantizaciones con `llama-quantize` de llama.cpp. Para la conversión se usaron los ficheros de tokenizador de `Qwen/Qwen3.5-2B`, ya que la configuración guardada nombraba una clase de tokenizador que el conversor no podía cargar; el vocabulario es el del modelo base.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor indica que el ajuste fino se entrenó con conversaciones cortas y que la parte visual no fue entrenada durante el fine-tuning. La torre visual del modelo base se convirtió en un proyector mmproj separado (`mmproj-SYTHS-1.0-F16.gguf`, 0,67 GB), pero el autor no lo ha probado con imágenes, por lo que debe considerarse experimental. Los archivos se convirtieron y probaron con la build `758aae5` de llama.cpp (10 de diciembre de 2026); builds anteriores pueden fallar al cargarlos.

## Capacidades

- Generación de texto conversacional en árabe egipcio e inglés, con soporte de diálogo multi-turno.
- Razonamiento básico y respuesta a preguntas, con limitaciones reconocidas en precisión factual y aritmética.
- Modo no-thinking recomendado por Qwen para el modelo base (temperatura 1.0, top_p 1.0, top_k 20, presence_penalty 2.0), aunque el autor no ajustó estos parámetros para el fine-tune.
- Capacidad visual experimental mediante el proyector mmproj, no entrenada en el fine-tune y no probada por el autor.
- Compatibilidad con llama.cpp, incluyendo `llama-cli`, `llama-server` (API compatible con OpenAI) y `llama-mtmd-cli` para imágenes.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (no probado en formato GGUF).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a árabe e inglés.

## Casos de uso

- Asistente conversacional en árabe egipcio para atención al cliente local: el modelo puede mantener diálogos multi-turno en dialecto egipcio, un registro poco cubierto por modelos generalistas, y desplegarse en servidores modestos gracias a su tamaño de 1,88 mil millones de parámetros.
- Chatbot de soporte en inglés para pymes: con los archivos Q4_K_M o Q5_K_M (1,29 GB y 1,42 GB respectivamente) se puede ejecutar un servidor local compatible con OpenAI mediante `llama-server` e integrarlo en aplicaciones web existentes sin coste de API.
- Prototipado rápido de aplicaciones conversacionales en local: la disponibilidad de doce cuantizaciones permite ajustar el equilibrio entre tamaño y calidad según el hardware, desde Q2_K (0,99 GB) hasta Q8_0 (2,01 GB).
- Educación lingüística y práctica de dialecto egipcio: el modelo puede generar respuestas en árabe egipcio para ejercicios de conversación, aunque debe advertirse a los usuarios de sus posibles errores factuales.
- Investigación sobre ajuste fino de modelos pequeños: el repositorio documenta el proceso completo (fusión de LoRA, conversión a GGUF, cuantización) y sirve como referencia reproducible para experimentos con Qwen3.5-2B.
- Procesamiento de texto en entornos con recursos limitados o sin conectividad: al ejecutarse con llama.cpp en CPU o GPU de consumo, es adecuado para despliegues en dispositivos edge o entornos air-gapped.
- Exploración de capacidades visuales experimentales: mediante `llama-mtmd-cli` y el proyector mmproj se pueden realizar pruebas de descripción de imágenes, asumiendo que el autor no las ha validado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ejecutó ninguna evaluación de calidad ni medición de perplejidad sobre ninguna de las cuantizaciones; la única prueba realizada fue una conversación corta con Q4_K_M en `llama-cli` que generó texto en árabe correctamente. Tampoco se midieron latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo más la sobrecarga del runtime, que crece con la longitud de contexto. El autor no midió esta sobrecarga.
- Tamaños por cuantización: Q2_K 0,99 GB; Q3_K_S 1,02 GB; Q3_K_M 1,11 GB; Q3_K_L 1,18 GB; Q4_0 1,20 GB; Q4_K_S 1,21 GB; Q4_K_M 1,29 GB; Q5_0 1,37 GB; Q5_K_S 1,37 GB; Q5_K_M 1,42 GB; Q6_K 1,56 GB; Q8_0 2,01 GB; BF16 3,78 GB; proyector visual mmproj F16 0,67 GB.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cualquier GPU de consumo con al menos 4-6 GB de VRAM puede alojar las cuantizaciones Q4-Q8, y el modelo también puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer actuales, dado el reducido tamaño de los archivos.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli`), con builds recientes que soporten la arquitectura Qwen3.5 (probado con la build `758aae5` de diciembre de 2026).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SYTHS-1.0 GGUF | 1,88 mil millones | 262.144 tokens (no probado en el fine-tune) | Apache-2.0 | GGUF | Ajuste fino para árabe egipcio e inglés; estado preview |
| Qwen3.5-2B (base) | Aproximadamente 2 mil millones | 262.144 tokens | No disponible en la información proporcionada | Safetensors y GGUF | Modelo base sobre el que se construye SYTHS-1.0; cobertura multilingüe generalista |
| Alternativas de tamaño similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Estado preview declarado por el autor: el modelo puede repetirse, cometer errores factuales y aritméticos, inventar citas o enlaces y responder de forma inexacta sobre su propia identidad (en la prueba rápida se identificó como desarrollador en lugar de como modelo de IA).
- Riesgo de bucle bajo decodificación greedy: el autor recomienda usar muestreo con penalización de repetición en lugar de `--temp 0`.
- Contexto largo no probado: aunque el modelo base soporta 262.144 tokens, el fine-tune se entrenó con conversaciones cortas y no se han validado entradas largas ni en los pesos originales ni en los GGUF.
- Capacidad visual experimental: la torre visual no se entrenó durante el fine-tuning y el autor no la ha probado con imágenes.
- Tool calling no probado en formato GGUF.
- Sin evaluación de calidad ni perplejidad sobre ninguna cuantización; las cuantizaciones pequeñas (Q2_K, Q3_K_S) pierden calidad de forma notable en un modelo de 2B.
- Idiomas limitados a árabe (egipcio) e inglés; no se garantiza un rendimiento adecuado en otros idiomas.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías y recomienda revisar la model card principal para la lista completa de limitaciones.
- No afiliado ni respaldado por el equipo de Qwen ni por Alibaba Cloud.
- Requiere una build reciente de llama.cpp que soporte la arquitectura Qwen3.5; builds anteriores pueden fallar al cargar los archivos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/sovythoslab/SYTHS-1.0-GGUF
- Modelo base del fine-tune: https://huggingface.co/sovythoslab/SYTHS-1.0
- Modelo Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper, blog o demo adicionales: no disponible en la información proporcionada.
