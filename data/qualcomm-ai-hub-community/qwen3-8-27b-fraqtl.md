# qualcomm-ai-hub-community/Qwen3.8-27B-fraQtl

## Resumen

Qwen3.8-27B-fraQtl es una cuantización Q4_0 en formato GGUF del modelo base Qwen/Qwen3.8-27B, publicada por el contribuidor fraQtl bajo el espacio de comunidad qualcomm-ai-hub-community. El modelo conserva la licencia Apache 2.0 del original y está pensado para inferencia con llama.cpp y derivados (Ollama, LM Studio, etc.). Su rasgo diferencial no es el modelo en sí, sino el método de cuantización: en lugar de redondeo al vecino más cercano (RTN), emplea redondeo GPTQ ponderado por Hessiana con una importance matrix construida a partir de conversaciones de chat y de uso de herramientas renderizadas con la plantilla de chat de Qwen.

El resultado, según la model card, es una mayor fidelidad al modelo original que la cuantización Q4_0 de referencia publicada por unsloth, manteniendo exactamente el mismo tamaño de archivo (16.056.478.528 bytes frente a 16.056.478.688 del comparador, 160 bytes menos). Sobre MMLU-Pro completo (12.032 preguntas), el archivo cambia 1.213 respuestas del original frente a 1.555 del comparador, y rompe 380 respuestas correctas frente a 473.

El modelo tiene 27.320.697.856 parámetros y ocupa 16,1 GB en el repositorio. Está etiquetado como text-generation, sin capacidades multimodales declaradas, y no se especifican los idiomas soportados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B; la model card no detalla arquitectura) |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_0 (GGUF, llama.cpp) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único Qwen3.8-27B-fraQtl-Q4_0.gguf) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Qwen3.8-27B en la documentación proporcionada; la model card de esta cuantización se centra exclusivamente en el proceso de cuantización y en la evaluación de fidelidad respecto al original. No se detallan número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO en el modelo base.

La innovación técnica de este repositorio reside en el método de cuantización: se aplica redondeo GPTQ ponderado por Hessiana (Frantar et al., 2022) en lugar de round-to-nearest, con una importance matrix derivada de una mezcla de calibración de conversaciones de chat y de uso de herramientas, renderizadas con la plantilla de chat propia de Qwen. Todos los tensores se fijan al mapa de tipos Q4_0 de unsloth, de modo que el archivo resultante tiene los mismos bytes que el comparador. El build se validó con una puerta de calidad sobre la mitad par de MMLU-Pro (6.020 preguntas) que se mantuvo sellada hasta que el build la superó.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Uso de herramientas (tool calling / function calling): evaluado con BFCL v4 live sobre 2.251 prompts en modo greedy y con thinking desactivado.
- Razonamiento y conocimiento general: evaluado con MMLU-Pro en modo thinking off y respuesta de primera letra.
- Modo thinking: la model card menciona explícitamente la configuración "thinking off" en sus evaluaciones, lo que implica que el modelo base dispone de un modo de razonamiento con etiquetas think, aunque esta cuantización no documenta su comportamiento en ese modo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio u otras modalidades: no disponibles; la model card indica explícitamente "Text model only".

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: al ser un GGUF Q4_0 de 16 GB, puede ejecutarse con llama.cpp u Ollama en equipos con 16-24 GB de VRAM o con offload parcial a CPU, lo que permite prototipar con un modelo de 27B sin infraestructura de datacenter.
- Agentes con tool calling en entornos con recursos limitados: la evaluación BFCL v4 live muestra un rendimiento a la par del Q4_0 de unsloth (1.756 frente a 1.743 en total, con 64 llamadas rotas frente a 85), lo que lo hace adecuado para pipelines de agentes que invocan APIs externas en hardware modesto.
- Evaluación comparativa de métodos de cuantización: el repositorio incluye resultados reproducibles (sha256 del archivo, conjunto MMLU-Pro completo, prueba de McNemar apareada) que sirven como referencia para investigadores que comparan GPTQ frente a RTN en modelos de ~27B.
- Asistente conversacional multi-turno autoalojado: la calibración incluye conversaciones de chat renderizadas con la plantilla de Qwen, lo que preserva el comportamiento conversacional del original en un archivo de 16 GB apto para despliegues on-premise con requisitos de privacidad.
- Generación de texto en pipelines por lotes: al ser un GGUF compatible con llama.cpp, puede integrarse en flujos de procesamiento por lotes en CPU o GPU mixtas donde no se dispone de vLLM ni de GPUs de datacenter.
- Base para ajuste fino o destilación con recursos limitados: un Q4_0 de 16 GB permite experimentar con técnicas de post-entrenamiento ligero o evaluación de prompts sobre un modelo de 27B en una sola máquina.

## Benchmarks y rendimiento

Resultados de MMLU-Pro (12.032 preguntas, thinking off, respuesta de primera letra, todos los archivos verificados por sha256 y puntuados en la misma ejecución):

| Archivo | Bytes | Respuestas cambiadas vs original (mitad par) | Cambiadas (total 12.032) | Respuestas correctas rotas (total) | Correctas (total) |
|---|---|---|---|---|---|
| Original bf16 (Qwen/Qwen3.8-27B) | — | — | — | — | 7.590 |
| unsloth Q4_0 | 16.056.478.688 | 789 | 1.555 | 473 | 7.475 |
| fraQtl Q4_0 (este repo) | 16.056.478.528 | 605 | 1.213 | 380 | 7.483 |

Prueba de McNemar exacta, bilateral, apareada frente a unsloth Q4_0: mitad par 227 solo-nuestros frente a 411 solo-suyos, p = 3 × 10⁻¹³; total 477 frente a 819, p = 1,6 × 10⁻²¹. En respuestas correctas no hay diferencia significativa.

Resultados de tool calling con BFCL v4 live (bfcl-eval, 2.251 prompts live, greedy, thinking off):

| Archivo | Total | Llamadas rotas vs original |
|---|---|---|
| Original bf16 | 1.776 | — |
| unsloth Q4_0 | 1.743 | 85 |
| fraQtl Q4_0 (este repo) | 1.756 | 64 |

Comparación apareada frente a unsloth Q4_0 (cota inferior unilateral al 95 %): total +13 [−7,1]; llamadas a herramientas con cota inferior −21,6 frente a un margen permitido de −22,2 (nivel, dentro del margen); rechazos +22 [+6,6]. El autor califica el resultado como "nivel en tool calling, no una ganancia".

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB solo para los pesos en Q4_0; con overhead de contexto y caché KV, se recomienda prever 18-24 GB para ventanas de contexto moderadas.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para carga completa en una sola GPU; A100 40 GB, H100 o L40S para despliegues con contexto largo o concurrencia.
- GPU de consumo: sí, cabe en GPUs de 24 GB (RTX 4090, RTX 3090, RTX A6000). En GPUs de 16 GB (RTX 4080, RTX 4070 Ti Super) requeriría offload parcial de capas a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. No es compatible directamente con vLLM ni TGI en su formato GGUF Q4_0 sin conversión previa.
- Latencia y throughput: no disponibles; la model card indica explícitamente "not measured on device".

## Comparativa con modelos similares

| Modelo | Parámetros | Formato / cuantización | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-fraQtl (este repo) | 27,3 B | GGUF Q4_0, 16,06 GB | no disponible | Apache 2.0 | 1.213 respuestas cambiadas en MMLU-Pro; 1.756 en BFCL v4 live |
| unsloth Q4_0 de Qwen3.8-27B | 27,3 B | GGUF Q4_0, 16,06 GB | no disponible | Apache 2.0 | 1.555 cambiadas en MMLU-Pro; 1.743 en BFCL v4 live |
| Qwen/Qwen3.8-27B (original) | 27,3 B | bf16 (safetensors) | no disponible | Apache 2.0 | 7.590 correctas en MMLU-Pro; 1.776 en BFCL v4 live |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La model card declara explícitamente que las mediciones se hicieron sobre MMLU-Pro y BFCL v4 live con un único build del archivo, y que no se midió en dispositivo; el rendimiento real en producción puede diferir.
- Modelo solo de texto: no hay soporte de visión ni audio.
- No se especifican los idiomas soportados; el comportamiento multilingüe del modelo base no está documentado en esta ficha.
- No se detalla la longitud de contexto del modelo base; planificar despliegues con contexto largo requiere consultar la documentación de Qwen3.8-27B.
- La cuantización Q4_0 introduce degradación respecto al original: 1.213 respuestas cambiadas y 380 respuestas correctas rotas sobre 12.032 preguntas de MMLU-Pro, y 64 llamadas a herramientas rotas sobre 2.251 prompts de BFCL v4 live.
- El resultado en tool calling se declara "nivel" respecto a unsloth Q4_0, no una mejora; la cota inferior del total (+13 [−7,1]) incluye el cero.
- Riesgo de alucinación inherente al modelo base: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y de la licencia del runtime (llama.cpp) por separado.
- El repositorio tiene 420 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-11-30; se trata de una contribución de comunidad sin el respaldo directo del equipo de Qwen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm-ai-hub-community/Qwen3.8-27B-fraQtl
- Repositorio canónico del contribuidor: https://huggingface.co/fraQtl/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Imagen de la model card: https://huggingface.co/fraQtl/Qwen3.8-27B-GGUF/resolve/main/Qwen3.8-27B-GGUF.png
- Referencia del método de cuantización: Frantar et al., 2022 (GPTQ), https://arxiv.org/abs/2210.17323
- Formato GGUF / llama.cpp: https://github.com/ggerganov/llama.cpp
