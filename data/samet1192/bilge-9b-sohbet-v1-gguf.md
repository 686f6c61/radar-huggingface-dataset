# samet1192/Bilge-9B-Sohbet-v1-GGUF

## Resumen

Bilge-9B-Sohbet-v1 es un ajuste fino por instrucciones (SFT) en turco del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por el instituto de investigación turco TÜBİTAK BİLGEM. El modelo parte de una arquitectura Qwen3 con 9.031.693.312 parámetros (aproximadamente 9B) y ha sido especializado en conversación multi-turno y seguimiento de instrucciones en turco. La versión aquí descrita es la cuantización GGUF publicada por el usuario samet1192, pensada para su ejecución local con llama.cpp, LM Studio y Ollama.

El modelo resuelve el problema de disponer de un asistente conversacional nativo en turco que funcione en hardware de consumo, ya que el modelo base fue entrenado desde cero con predominio de turco en lugar de ser un modelo multilingüe adaptado. La publicación incluye dos cuantizaciones (Q4_K_M y Q8_0), una plantilla de chat ChatML y un Modelfile preparado para Ollama.

Es relevante ahora porque representa uno de los pocos esfuerzos abiertos de un organismo público turco por construir un modelo fundacional en turco, y esta variante GGUF lo hace desplegable sin GPU de datacenter. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (modelo base Bilge-9B) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF); BF16 en el repo del modelo fusionado |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el repo BF16 |
| Plantilla de chat | ChatML (`<|im_start|>` / `<|im_end|>`, id=1) |
| Tamano del repo | 15,1 GB |
| Modelo base | BILGEM-AI/Bilge-9B-base |
| Metodo de ajuste | LoRA SFT (r=32, lora_alpha=64) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer Qwen3 del modelo base Bilge-9B, entrenado desde cero por TÜBİTAK BİLGEM con predominio de turco. Sobre esa base se aplicó un ajuste fino supervisado (SFT) mediante LoRA con rango 32 y alpha 64, dirigido a las capas `o_proj, up_proj, down_proj, k_proj, gate_proj, q_proj, v_proj`. El entrenamiento cubrió 2420 pasos en 1,00 epoch, con una pérdida de entrenamiento que descendió de 2,0566 a 1,6632 y una mejor pérdida de validación de 1,6133.

Los datos de entrenamiento provienen de una mezcla filtrada de dos conjuntos abiertos en turco: `serhatkagans/turkish-chat-sft-v4` (aproximadamente el 63%, orientado a conversación y seguimiento de instrucciones) y `MarulAI/Marul-SFT-TR` (diálogo SFT y conocimiento general). No se documenta el número total de tokens de entrenamiento ni el uso de RLHF o DPO. Una particularidad técnica destacable es que los logits en bruto del modelo base se sitúan de forma nativa en una escala positiva en torno a +200, lo que obliga a fijar `repetition_penalty = 1.0`: penalizaciones multiplicativas superiores a 1,0 (como el 1,10 por defecto de Ollama) degradan la probabilidad del token de parada `<|im_end|>` y provocan problemas de parada y de aritmética. Como alternativa se recomienda usar penalizaciones aditivas (`presence_penalty` 0,15 y `frequency_penalty` 0,10).

## Capacidades

- Generación de texto conversacional fluido y natural en turco.
- Conversación multi-turno con seguimiento del contexto de la sesión.
- Formateo de salida en Markdown, incluidas tablas.
- Escritura de código Python y SQL de nivel básico y medio.
- Fidelidad al texto proporcionado cuando se le da un system prompt.
- Parada limpia del token `<|im_end|>` en el 100% de los casos cuando se respeta `repetition_penalty = 1.0`.
- No incluye entrenamiento específico en razonamiento (CoT) ni en llamada a herramientas (tool calling / búsqueda web).
- No dispone de capacidades de visión ni audio.
- Multilingüismo limitado al turco como idioma principal de entrenamiento.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo puede mantener diálogos multi-turno y respetar instrucciones de sistema, adecuado para bots de soporte en empresas turcas que necesiten ejecución local por privacidad de datos.
- Generación de documentación técnica en turco: redacta explicaciones y tablas en Markdown de forma consistente, útil para wikis internas y manuales.
- Prototipado de asistentes virtuales en Ollama: gracias al Modelfile incluido y a la cuantización Q4_K_M, se puede desplegar en un portátil con GPU de consumo para demos y pruebas de concepto.
- Ayuda a la escritura de scripts Python y consultas SQL sencillas: adecuado para tareas de autocompletado o generación de fragmentos en entornos de desarrollo con equipo local.
- Resumen y reescritura de textos en turco: su fidelidad al texto de entrada con system prompt lo hace apto para tareas de transformación de documentos.
- Investigación lingüística y evaluación de modelos en turco: sirve como referencia abierta de un modelo fundacional entrenado desde cero en turco, con licencia permisiva para experimentación académica.
- Despliegue en entornos sin conexión: al ser GGUF y ejecutable con llama.cpp, encaja en escenarios de borde o air-gapped donde no se permite enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M en torno a 5,5-6 GB; Q8_0 en torno a 9,5-10 GB; BF16 en torno a 18 GB.
- GPU recomendadas: para Q4_K_M basta una RTX 3060 de 12 GB o superior; para Q8_0 se recomienda RTX 4070 Ti / RTX 4080 (16 GB) o superior; para BF16, una A100 40 GB o H100.
- Cabe en GPU de consumo: sí, con la cuantización Q4_K_M en tarjetas de 8-12 GB y con Q8_0 en tarjetas de 16 GB o más.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/samet1192/Bilge-9B-Sohbet-v1-GGUF:Q4_K_M`), LM Studio y cualquier runtime compatible con GGUF. No se documenta soporte específico de vLLM o TGI para esta variante.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Bilge-9B-Sohbet-v1 (este) | 9,03B | no disponible | Turco | Apache 2.0 | GGUF, safetensors |
| BILGEM-AI/Bilge-9B-base | 9B | no disponible | Turco | no disponible en la información | safetensors |
| Qwen3 (variantes ~8-9B) | ~8-9B | no disponible en la información | Multilingüe | no disponible en la información | safetensors, GGUF |
| Modelos turcos SFT de la comunidad (p. ej. Trendyol, Cosmos) | variable | no disponible | Turco | variable | variable |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los datos de la tabla se limitan a lo documentado en la ficha del modelo.

## Limitaciones y advertencias

- Es un modelo de chat general (v1) sin entrenamiento específico en razonamiento (CoT) ni en llamada a herramientas; no debe usarse para flujos agénticos o búsqueda web.
- Comete errores en puzles de lógica simbólica de varios niveles, en código o aritmética con muchas reglas y en traducciones de ironía o modismos.
- El idioma principal es el turco; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos de 9B, especialmente en conocimiento factual y cifras.
- Requisito crítico de configuración: `repetition_penalty` debe ser exactamente 1.0; valores superiores rompen la parada y la aritmética. En Ollama hay que sobrescribir el valor por defecto de 1,10 mediante el Modelfile o `/set parameter repeat_penalty 1.0`.
- Con `transformers` en bfloat16 conviene ejecutar `lm_head` en float32 para evitar errores de redondeo en los logits enteros.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre sesgos del corpus de entrenamiento, que no se documentan.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es aún muy limitada.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/samet1192/Bilge-9B-Sohbet-v1-GGUF
- Modelo fusionado BF16: https://huggingface.co/samet1192/Bilge-9B-Sohbet-v1
- Adaptador LoRA: https://huggingface.co/samet1192/Bilge-9B-Sohbet-v1-LoRA
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Dataset serhatkagans/turkish-chat-sft-v4: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
- Dataset MarulAI/Marul-SFT-TR: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
