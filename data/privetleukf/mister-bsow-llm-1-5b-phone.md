# privetleukf/Mister-BSOW-LLM-1.5B-Phone

## Resumen

Mister-BSOW-LLM-1.5B-Phone es un modelo de generacion de texto de 1.543.714.304 parametros (etiquetado como 1.5B) publicado por el usuario privetleukf bajo la marca WOSB INC y firmado por el autor Mister WOSB. Segun la model card, esta orientado a ejecucion en telefonos y dispositivos moviles, con un protocolo propio de busqueda en vivo denominado WOSB Search (`wbs`) que se invoca mediante la etiqueta `<wbs_search>`. El modelo se distribuye en formato safetensors y es compatible con la libreria transformers.

El respositorio se apoya en la arquitectura qwen2 declarada en los metadatos del Hub, lo que implica un transformer decoder-only. El modelo fue creado y actualizado el 29 de diciembre de 2026, no cuenta con descargas ni likes en el momento de redactar esta ficha, y su licencia es Apache 2.0. Los unicos idiomas declarados son ruso e ingles.

Su relevancia actual es limitada por la ausencia de documentacion tecnica verificable: la model card no detalla datos de entrenamiento, longitud de contexto, procesos de alineacion ni resultados de benchmarks. Se trata, por tanto, de un modelo cuyo interes practico depende de validar por cuenta propia el funcionamiento del protocolo `wbs` y la calidad real del modelo base subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen2 (transformer decoder-only, segun metadatos del Hub) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 segun la model card) |
| Idiomas soportados | ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los metadatos de Hugging Face identifican la arquitectura como qwen2, un transformer decoder-only con atencion causal. Con 1.543.714.304 parametros, el modelo encaja en la categoria de modelos pequenos pensados para inferencia en dispositivos con recursos limitados. La model card menciona que los pesos se publican en BF16 "para minimizar el consumo de memoria y bateria", aunque esa afirmacion se refiere al formato de distribucion y no a un esquema de entrenamiento concreto.

No se proporciona informacion sobre volumen de tokens de entrenamiento, composicion del corpus, uso de RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal. La unica peculiaridad tecnica declarada es la integracion del protocolo WOSB Search (`wbs`), que el modelo invoca mediante la etiqueta `<wbs_search>` para solicitar resultados de busqueda web actualizados; el autor incluye un script `run_phone_wbs.py` en el repositorio para su ejecucion.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, segun los idiomas declarados.
- Soporte de un protocolo propietario de busqueda web en vivo (`wbs`) mediante la etiqueta `<wbs_search>`, que permite al modelo solicitar informacion actualizada fuera de su ventana de conocimiento.
- Inferencia en dispositivos moviles: la model card la presenta explicitamente como optimizada para telefonos y dispositivos moviles.
- Compatibilidad con text-generation-inference y endpoints del Hub, segun los tags del respositorio.
- No se documentan capacidades de tool calling general, razonamiento multi-paso, vision, audio ni modos de pensamiento extendido.

## Casos de uso

- Asistente conversacional en movil: el modelo puede ejecutarse en un telefono con cuantizacion a 8 o 4 bits y gestionar dialogos basicos en ruso e ingles; su tamano de 1.5B permite cargarlo en memoria en dispositivos de gama alta.
- Respuestas con datos actualizados: la llamada a WOSB Search via `<wbs_search>` permite integrar resultados de busqueda recientes en respuestas conversacionales, util en preguntas sobre noticias, clima o precios donde el conocimiento previo del modelo seria insuficiente.
- Prototipado rapido de agentes conversacionales: al estar disponible en transformers y safetensors, puede integrarse en pipelines de prueba con pocos recursos de GPU para validar flujos de dialogo.
- Generacion de texto en aplicaciones offline: al no requerir conexion permanente salvo cuando se invoca la busqueda, puede servir para borradores, resumenes o respuestas cortas en entornos sin red.
- Pruebas de investigacion sobre protocolos de busqueda integrados: el esquema `<wbs_search>` y `run_phone_wbs.py` pueden servir como referencia para experimentos sobre tool use declarativo en modelos pequenos.
- Servicio de generacion de bajo coste: con text-generation-inference y endpoints compatibles, puede desplegarse como endpoint ligero para tareas de generacion de texto breves en ruso o ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,1 GB de pesos mas la memoria de activaciones; en FP16 o BF16 se recomienda al menos 4-6 GB de VRAM.
- Con cuantizacion a 8 bits: en torno a 1,5-2 GB de VRAM; con 4 bits, aproximadamente 0,8-1,2 GB.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para BF16 (RTX 3060, RTX 4070, A10, L4, A100, H100). Para cuantizacion a 4 bits es viable en GPUs integradas o moviles con 2-4 GB.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares con cuantizacion a 8 o 4 bits; en BF16 requiere al menos una GPU con 6 GB.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles segun los tags. No se documenta compatibilidad con llama.cpp, Ollama, vLLM ni GGUF.
- Latencia y throughput: no disponibles.
- El autor incluye el script `run_phone_wbs.py` para ejecucion en telefono, pero no se especifican requisitos de hardware en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mister-BSOW-LLM-1.5B-Phone | 1,54B | no disponible | ru, en | Apache 2.0 | Hugging Face |
| Qwen2-1.5B | 1,54B | 32 768 tokens (segun documentacion de Qwen2, a verificar) | multiplenguaje | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B | 1,54B | 32 768 tokens (segun documentacion de Qwen2.5, a verificar) | multiplenguaje | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B | 1,7B | 8 192 tokens (segun documentacion de SmolLM2, a verificar) | ingles principalmente | Apache 2.0 | Hugging Face |

Los datos de contexto de los modelos comparables se han tomado de su documentacion publica y deben verificarse antes de su uso en produccion. En rendimiento, no se dispone de benchmarks del modelo analizado para comparar.

## Limitaciones y advertencias

- Ausencia de benchmarks: no hay resultados publicados de MMLU, HumanEval, GSM8K ni evaluaciones multilingues, por lo que la calidad real del modelo no es verificable a priori.
- Documentacion incompleta: se desconoce la longitud de contexto, la composicion del entrenamiento y cualquier proceso de alineacion (RLHF, DPO), lo que impide estimar su fiabilidad.
- Riesgo de alucinacion desconocido: al no estar documentado el entrenamiento, no puede descartarse la generacion de contenido inventado, especialmente en un modelo de 1.5B.
- Cobertura linguistica limitada: solo ruso e ingles; no se declara soporte de castellano ni de otros idiomas.
- Dependencia de un protocolo propietario: la funcionalidad `wbs` y la etiqueta `<wbs_search>` dependen de la infraestructura de WOSB INC, cuya disponibilidad y condiciones no se documentan en el repositorio.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no obstante, la dependencia del servicio WOSB Search puede añadir restricciones ajenas a la licencia del modelo.
- Repositorio con cero descargas y cero likes: no existe validacion comunitaria ni casos de uso verificados.
- La model card esta mayoritariamente en ruso, lo que reduce el acceso a la documentacion para desarrolladores hispanohablantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/privetleukf/Mister-BSOW-LLM-1.5B-Phone
