# ox-ox/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo Mixture-of-Experts desarrollado por Mistral AI, con 95.192.439.439 parámetros totales y aproximadamente 6,7 mil millones de parámetros activos por token, según indica la model card. Se distribuye como pesos base en el repositorio `mistralai/NemoChonk-Nano-95B-A7B-Preview` y esta ficha corresponde a la conversión a GGUF realizada por el usuario `ox-ox` para su uso con llama.cpp.

La relevancia de esta conversión radica en que preserva bit a bit los códigos MXFP4 de los expertos enrutados del checkpoint oficial y mantiene el tronco en BF16, lo que permite ejecutar el modelo completo en una única máquina Apple Silicon de 128 GB a velocidades de entre 23 y 29 tokens por segundo en un M3 Max. La model card declara una longitud de contexto de 1 millón de tokens para el modelo base.

El modelo está orientado a generación de texto conversacional con modo de razonamiento configurable (low, high y max), soporte de tool calling y decodificación especulativa mediante una cabeza MTP. La licencia es la Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención dispersa y cabeza MTP; 28 capas MoE y 512 expertos enrutados por capa |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 6,7B (aproximadamente, según model card) |
| Longitud de contexto | 1M tokens en el modelo base; en GGUF con el PR #35028 el contexto queda limitado a 2048 tokens, sin límite con el PR #35025 |
| Tipos de cuantizacion | MXFP4 para expertos enrutados (4 bits con escala E8M0 por bloque de 32), BF16 para el tronco; sin recuantización adicional |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF (dos variantes: con cabeza MTP, 59,9 GB en 2 partes; sin cabeza MTP, 58,0 GB en 2 partes) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 28 capas MoE y 512 expertos enrutados por capa, que representan el 76 % del checkpoint. Los expertos enrutados se distribuyen en formato MXFP4 (códigos de 4 bits con una escala E8M0 por cada bloque de 32 pesos), mientras que el tronco se almacena en BF16. La model card menciona atención dispersa con top-k configurable (se validó con top-k 8) y una cabeza MTP (multi-token prediction) utilizada para decodificación especulativa.

La conversión a GGUF no recuantiza: los códigos MXFP4 se trasladan bit a bit al tipo de bloque equivalente de GGML. Para el tronco, el conversor redondea los pesos a la rejilla E4M3 en lugar de tratar `qscale_weight` como escala de dequantización, lo que evita un error de escala de aproximadamente 4000x que produciría salidas degeneradas. La validación se realizó contra un forward de referencia en PyTorch derivado del fork de vLLM de Mistral, con diferencias máximas de logits entre 7,4e-04 y 1,7e-03 y coincidencia de argmax en todos los tokens probados. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional con plantilla de chat embebida que reproduce el formato de `mistral-common` del tokenizador v15 (system prompt, herramientas, llamadas a herramientas y bloques de razonamiento con etiquetas think).
- Modo de razonamiento configurable mediante el campo `reasoning_effort` con valores `low`, `high` (por defecto) y `max`.
- Soporte de tool calling y function calling, con parseo de llamadas a herramientas verificado en la model card (`get_weather {"city": "Paris"}`).
- Recuperación de información en contexto largo: la model card reporta aciertos correctos en pruebas de key retrieval con 968, 3900 y 10846 tokens.
- Decodificación especulativa mediante cabeza MTP (`--spec-type draft-mtp`), con incremento de rendimiento del 20 % con un token de borrador.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponible; la model card indica que el modelo es solo de texto.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo cabe íntegramente en 128 GB de memoria unificada y se ejecuta con llama-server a 23-29 tok/s en un M3 Max, lo que permite desplegar un asistente privado sin conexión a servicios externos.
- Razonamiento con esfuerzo ajustable: el campo `reasoning_effort` permite usar `low` para consultas simples (menor latencia) y `high` o `max` para problemas que requieren cadenas de razonamiento más largas, como análisis técnicos o resolución de problemas matemáticos.
- Agentes con tool calling: la plantilla de chat embebida y el parseo de llamadas a herramientas permiten integrar el modelo en flujos de agentes que invocan APIs externas, con separación entre el bloque de razonamiento y la respuesta final.
- Procesamiento de documentos largos: con el PR #35025 el contexto no está limitado a 2048 tokens y el modelo base declara 1M de tokens, lo que habilita tareas de recuperación de información y resumen sobre entradas extensas, respaldado por las pruebas de key retrieval hasta 10846 tokens.
- Generación de código asistida en local: el soporte de tool calling y la plantilla compatible con el formato de Mistral permiten usar el modelo como backend de asistentes de código en entornos sin acceso a la nube.
- Evaluación e investigación de arquitecturas MoE: al preservar los códigos MXFP4 originales y validarse contra una referencia en PyTorch, el GGUF sirve como banco de pruebas para estudiar el comportamiento de atención dispersa y decodificación especulativa con MTP en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye únicamente mediciones de rendimiento de inferencia en Apple M3 Max de 128 GB con Metal, decodificación greedy y `reasoning_effort` en `low`:

| Prueba | Resultado | Prompt | Generación |
|---|---|---|---|
| "What is the capital of France? Answer in one word." | `Paris` | 27 tokens | 23 a 27 tok/s |
| Key retrieval, 968 tokens | clave correcta | 787 tok/s | 14,2 tok/s |
| Key retrieval, 3900 tokens | clave correcta | 479 tok/s | 16,3 tok/s |
| Key retrieval, 10846 tokens | clave correcta | 413 tok/s | 21,9 tok/s |
| llama-server, system prompt + pregunta | correcto, razonamiento separado de la respuesta | | 28,9 tok/s |
| llama-server, tool call | `get_weather {"city": "Paris"}` parseado | | |

Rendimiento con decodificación especulativa MTP (`--spec-type draft-mtp`, 220 tokens, mismo texto que sin borrador):

| Configuración | Generación | Borradores aceptados |
|---|---:|---:|
| sin borrador | 28,3 tok/s | |
| `--spec-draft-n-max 1` | 34,1 tok/s | 86 de 136 (63 %) |
| `--spec-draft-n-max 2` | 33,4 tok/s | 109 de 227 (48 %) |
| `--spec-draft-n-max 3` | 31,0 tok/s | 117 de 319 (37 %) |

El tiempo de carga reportado es de 6 a 12 segundos.

## Requisitos de hardware

- VRAM/memoria estimada: los archivos GGUF ocupan 59,9 GB (con cabeza MTP) o 58,0 GB (sin ella), repartidos en dos partes por el límite de 50 GB del Hub; se necesita una máquina con al menos 128 GB de memoria unificada para mantener el modelo residente completo, según la model card.
- GPU recomendadas: Apple Silicon con 128 GB (probado en M3 Max con Metal); no se reportan pruebas en GPU NVIDIA o AMD.
- Cabe en GPU de consumo: no hay datos para GPUs de consumo; el tamaño de los pesos (unos 58-60 GB) supera la VRAM de las RTX 4090 (24 GB) y similares en una sola tarjeta.
- Opciones de despliegue: llama.cpp (rama del autor, PR #35025, fijada al commit `374b0e32a84b8d34a7c839bdf9bc000312013628`) con `llama-server` y `llama-cli`; el modelo no está en llama.cpp master todavía. La model card no menciona otras opciones de despliegue para estos GGUF.
- Latencia y throughput: 23-29 tok/s en generación en M3 Max; hasta 34,1 tok/s con un token de borrador MTP; prompt processing entre 413 y 787 tok/s según longitud; carga de 6 a 12 s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada. La única referencia disponible es el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, del que esta conversión GGUF deriva directamente:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales, 6,7B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face (mistralai) |
| NemoChonk-Nano-95B-A7B-Preview-GGUF (esta ficha) | 95,2B totales, 6,7B activos | 1M con PR #35025; 2048 con PR #35028 | Mistral 5 Ecosystem Open-Weight License | Hugging Face (ox-ox) |

## Limitaciones y advertencias

- El modelo no está en llama.cpp master: los archivos requieren compilar la rama del autor (PR #35025) fijada a un commit concreto; el formato GGUF puede cambiar antes del merge y obligar a reconvertir.
- Con el PR #35028 únicamente, el contexto queda limitado a 2048 tokens, lo que invalida los casos de uso de contexto largo.
- La model card advierte de que un conversor que trate `qscale_weight` como escala de dequantización produce salidas degeneradas (`O le le le le le ...`) aunque el modelo cargue y genere a 25 tok/s; hay que usar la conversión correcta.
- El modelo es solo de texto; no hay capacidades de visión ni audio.
- No hay información sobre sesgos conocidos, idiomas soportados ni riesgo de alucinación en la documentación disponible.
- La licencia es la Mistral 5 Ecosystem Open-Weight License: es necesario revisar `LICENSE.md` antes de cualquier uso comercial, ya que la model card no detalla las restricciones.
- El autor de la conversión no está afiliado a Mistral; los pesos son propiedad de Mistral.
- Las mediciones de rendimiento proceden de un único hardware (M3 Max 128 GB) y no se han verificado en otras plataformas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-17, por lo que se trata de una conversión reciente y poco validada por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ox-ox/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Pull request #35025: https://github.com/ggml-org/llama.cpp/pull/35025
- Rama del conversor: https://github.com/eauchs/llama.cpp
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Licencia: https://huggingface.co/ox-ox/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/main/LICENSE.md
