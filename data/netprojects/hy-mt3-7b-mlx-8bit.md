# netprojects/Hy-MT3-7B-MLX-8bit

## Resumen

Hy-MT3-7B en formato MLX 8-bit es una conversión del modelo de traducción multilingüe tencent/Hy-MT3-7B, publicada por NetProjects (Internet Projects Ltd, sin afiliación con Tencent). El modelo original forma parte de la familia Hy-MT3 de Tencent, presentada el 24 de noviembre de 2026 en tres tamaños (1.8B, 7B y 30B-A3B), orientada a traducción automática y disponible bajo licencia Apache-2.0.

Esta build concreta convierte la revisión `f83bea8` del modelo base mediante `mlx-lm` y la cuantiza a 8 bits con cuantización afín y tamaño de grupo 64, generando un repositorio de 8,0 GB pensado para ejecución en Apple Silicon (macOS). La arquitectura declarada en los metadatos es `hunyuan_v1_dense`, con 32 capas densas. El modelo traduce entre aproximadamente 100 idiomas y dialectos, y sobre datos reales Tencent reporta un 43 % menos de errores de traducción y un 74 % menos de omisiones o adiciones respecto a Hy-MT2.

Su relevancia práctica radica en que permite ejecutar localmente en un Mac un modelo de traducción de 7B con una pérdida de fidelidad mínima frente a bf16 (99,5 % de coincidencia en el siguiente token sobre 217 posiciones evaluadas), sin depender de GPU dedicada ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `hunyuan_v1_dense` (transformer denso, 32 capas) |
| Parametros totales | Indicado como 7B en el nombre; recuento de parámetros no verificado (el autor advierte de que no se infiera el tamaño a partir de las etiquetas) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Entradas de hasta aproximadamente 8K tokens; recomendación de hasta 4.096 tokens nuevos de salida |
| Tipos de cuantizacion | MLX 8-bit afín con grupo de tamaño 64 (también existen builds 4-bit y 6-bit del mismo autor) |
| Idiomas soportados | Aproximadamente 100 idiomas y dialectos (incluye los 33 idiomas de Hy-MT2, cinco lenguas y dialectos minoritarios chinos y 64 idiomas añadidos como griego, rumano, húngaro, lenguas nórdicas y bálticas); el campo `language` de la ficha está vacío |
| Licencia | Apache-2.0 (se mantiene `LICENSE.txt` original de Tencent) |
| Formato de pesos | Safetensors (MLX), repositorio de 8,0 GB |

## Arquitectura y entrenamiento

La arquitectura declarada es `hunyuan_v1_dense`, un transformer denso de 32 capas, identificado como el tamaño medio de la familia Hy-MT3: Tencent la sitúa entre el modelo on-device de 1,8B y el modelo insignia 30B-A3B (MoE de 30B con 3B activos). La conversión se ha realizado con `mlx-lm` (versión 0.32.2 o superior) desde la revisión `f83bea8` de tencent/Hy-MT3-7B, aplicando cuantización 8-bit afín con grupo 64.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF o DPO en la información proporcionada. El informe técnico original (arXiv 2611.27673) se referencia en la model card como fuente de resultados completos. En cuanto a innovaciones en la conversión, el autor documenta verificación de integridad SHA-256 de todos los archivos del upstream, comprobación de coincidencia del token más probable frente a bf16 en cada posición generada (99,5 % de 217 posiciones en 8-bit) y una prueba de humo de traducción (10/10 prompts superados). La model card no menciona decodificación especulativa ni atención lineal.

## Capacidades

- Traducción multilingüe entre aproximadamente 100 idiomas y dialectos, incluidos los idiomas de Hy-MT2, lenguas y dialectos minoritarios chinos y 64 lenguas recientemente añadidas (griego, rumano, húngaro, nórdicas, bálticas).
- Traducción con plantillas de prompt específicas proporcionadas por Tencent: listas de terminología (`term` translates to `translation`), estilo obligatorio, preferencias personales, preservación de delimitadores y traducción de datos estructurados (JSON, XML).
- Instrucciones de salida estricta ("solo el texto traducido, sin explicaciones adicionales"), útil para pipelines automatizados.
- Ajuste de decodificación configurable según recomendaciones del autor: temperatura 0,7, top_p 0,6, top_k 20, penalización de repetición 1,05.
- Capacidad de chat con plantilla de conversación (`apply_chat_template`).
- No se dispone de información sobre soporte de tool calling, capacidades de agente, visión o audio.
- Ejecución local en Apple Silicon mediante MLX, incluido un servidor compatible con la API de OpenAI (`mlx_lm.server`).

## Casos de uso

- Traducción de documentación técnica local en Mac: procesar manuales y guías largas (entradas de hasta unas 8K tokens, salida de hasta 4.096 tokens) sin salir del equipo, aprovechando la fidelidad del 8-bit frente a bf16 (99,5 % de coincidencia).
- Localización de aplicaciones y contenidos web: traducir cadenas y recursos entre aproximadamente 100 idiomas con plantillas de lista de terminología para mantener vocabulario de producto consistente.
- Traducción de datos estructurados JSON o XML: utilizar la plantilla de preservación de delimitadores para traducir valores de campos sin romper la estructura del archivo.
- Atención al cliente multilingüe en el propio dispositivo: desplegar el servidor OpenAI-compatible de `mlx_lm` en un Mac para traducir conversaciones entre operadores y clientes en tiempo real.
- Traducción de documentos de lenguas minoritarias: cubrir idiomas poco frecuentes (lenguas y dialectos chinos minoritarios y lenguas nórdicas y bálticas añadidas en Hy-MT3) que a menudo tienen poca cobertura en modelos generalistas.
- Trabajo editorial y corrección de estilo: usar las plantillas de estilo obligatorio y preferencias personales para imponer normas de estilo (tono formal, terminología de casa) en la traducción de artículos.
- Prototipado de investigación en traducción automática: con 8,0 GB de pesos y 16 GB+ de memoria sugerida en Mac, permite iterar sobre prompts y evaluación sin necesidad de GPUs dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, BLEU/COMET, etc.) en la información disponible. Los únicos datos cifrados presentes son los reportados por Tencent frente a Hy-MT2 en datos reales y las verificaciones del autor de la conversión MLX:

| Metrica | Resultado |
|---|---|
| Reduccion de errores de traduccion vs Hy-MT2 (Tencent) | 43 % menos errores |
| Omisiones o adiciones vs Hy-MT2 (Tencent) | 74 % menos |
| Errores de seguimiento de instrucciones vs Hy-MT2 (Tencent) | 40 % menos |
| Coincidencia del siguiente token con bf16 (8-bit, 217 posiciones) | 99,5 % |
| Coincidencia del siguiente token con bf16 (6-bit / 4-bit) | 100,0 % / 97,7 % |
| Prueba de humo de traduccion (10 prompts) | 10/10 (bf16 tambien 10/10) |

## Requisitos de hardware

- Memoria unificada sugerida en Mac: 16 GB o mas (8,0 GB de pesos, aproximadamente el 60 % o menos de la memoria total).
- Mac compatibles segun la guia del autor: Mac de 16 GB tambien puede ejecutar el build de 6-bit (6,1 GB); con 32 GB o mas el autor recomienda la variante 30B-A3B 4-bit (16,9 GB).
- VRAM estimada para inferencia en GPU dedicada: no disponible; el modelo esta empaquetado para Apple Silicon, por lo que el despliegue en GPU NVIDIA usaría la versión original bf16 de tencent/Hy-MT3-7B, no esta build.
- Cabe en GPU consumer: si, en placas Apple Silicon con 16 GB o mas; no aplica a RTX 4090, A100 o H100 al no existir pesos para esos formatos en este repositorio.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate`, Python y `mlx_lm.server` como servidor OpenAI-compatible), con `mlx-lm>=0.32.2`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; las pruebas se realizaron en un MacBook Pro M5 Max (128 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Memoria sugerida | Licencia |
|---|---|---|---|---|---|
| netprojects/Hy-MT3-7B-MLX-8bit (esta build) | 7B, denso | Entradas ~8K; salida hasta 4.096 tokens | 8-bit MLX (grupo 64) | 16 GB+ | Apache-2.0 |
| netprojects/Hy-MT3-7B-MLX-6bit | 7B, denso | Igual que la anterior | 6-bit MLX | 16 GB+ (6,1 GB) | Apache-2.0 |
| netprojects/Hy-MT3-7B-MLX-4bit | 7B, denso | Igual que la anterior | 4-bit MLX | 16 GB+ (4,2 GB) | Apache-2.0 |
| netprojects/Hy-MT3-1.8B-MLX-8bit | 1,8B, denso | No disponible | 8-bit MLX | 8 GB (1,9 GB) | Apache-2.0 |
| tencent/Hy-MT3-7B | 7B, denso | No disponible | bf16 | No disponible | Apache-2.0 |

Entre las builds de 7B, la 8-bit ofrece la mayor fidelidad a bf16 (99,5 % frente a 97,7 % de la 4-bit) a costa de mas memoria (8,0 GB frente a 4,2 GB).

## Limitaciones y advertencias

- El repositorio esta empaquetado exclusivamente para MLX y Apple Silicon; no es directamente utilizable en GPU NVIDIA ni en frameworks como vLLM o TGI (para ello debe usarse el modelo base bf16).
- El autor indica explicitamente que el recuento de parametros no esta verificado; no deben inferirse tamanos de peso o VRAM a partir del nombre del modelo.
- El modelo esta diseñado para traduccion; no se documenta soporte de tool calling, agentes ni vision, y no debe asumirse comportamiento convivencial general.
- Riesgo de alucinacion y errores de traduccion: aunque Tencent reporta mejoras frente a Hy-MT2, persisten errores; en textos criticos se recomienda revision humana.
- Contexto limitado: las entradas se recomiendan de hasta aproximadamente 8K tokens y la salida de hasta 4.096 tokens; los documentos largos requieren segmentacion.
- La lista de idiomas soportados no aparece en el campo `language` de la ficha; debe consultarse la model card original de Tencent.
- Licencia Apache-2.0 permite uso comercial, pero se pide citar el trabajo de Tencent; NetProjects no esta afiliado a Tencent.
- Los datos de la ficha son de diciembre de 2026 y el repositorio puede actualizarse; las comprobaciones de integridad se refieren a la revision `f83bea8` en la fecha de publicacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Build 6-bit: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-6bit
- Build 4-bit: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-4bit
- Build 1.8B 8-bit: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-8bit
- Build 1.8B 4-bit: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-4bit
- Build 30B-A3B 4-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-4bit
- Build 30B-A3B 6-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-6bit
- Build 30B-A3B 8-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-8bit
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
- Informe tecnico de Tencent: arXiv 2611.27673 (referenciado en la model card; no se proporciona enlace directo)
