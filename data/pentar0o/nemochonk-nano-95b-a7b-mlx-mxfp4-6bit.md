# Pentar0o/NemoChonk-Nano-95B-A7B-MLX-MXFP4-6bit

## Resumen

NemoChonk Nano 95B-A7B es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por Mistral AI, con 95,2 mil millones de parametros totales y 6,7 mil millones activos por token. Esta ficha corresponde a una conversion comunitaria a formato MLX realizada por Pentar0o, orientada a Apple Silicon, que preserva los expertos enrutados en su cuantizacion MXFP4 nativa (E2M1 de 4 bits con escala E8M0 por grupo de 32) y cuantiza el tronco denso a 6 bits con cuantizacion afina MLX.

La conversion es solo de texto: descarta el codificador de imagenes y la cabeza de prediccion multi-token del repositorio original. El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, del que esta variante hereda la licencia Mistral 5 Ecosystem Open-Weight License. Con un tamano de repositorio de 52,0 GB y un consumo de memoria de 49 GB en carga (pico de 63 GB), esta pensado para equipos Apple Silicon con al menos 96 GB de memoria unificada.

Su relevancia actual radica en que permite ejecutar un MoE de ~95B parametros en hardware de consumo de Apple con un rendimiento medido de 48,8 tokens/s en generacion y 95,1 % en HumanEval, algo inusual para modelos de esta escala en dicha plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), 28 bloques x 512 expertos enrutados, tronco denso |
| Parametros totales | 95,2 mil millones |
| Parametros activos | 6,7 mil millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados: MXFP4 nativo (E2M1 4 bits + escala E8M0 por grupo de 32); tronco denso: afina MLX 6 bits, grupos de 64; pesos de lectura/escritura/retencion del residuo grande en F32 |
| Idiomas soportados | no disponible (tokenizador Tekken v15 con 1.000 tokens especiales y 261.144 tokens ordinarios) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors (MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts con 28 bloques y 512 expertos enrutados por bloque, con 6,7 mil millones de parametros activos por token sobre un total de 95,2 mil millones. En esta conversion MLX, los expertos enrutados conservan los bytes MXFP4 originales de Mistral sin recuantizar (valores E2M1 de 4 bits y una escala E8M0 por grupo de 32, apilados por bloque), mientras que el tronco denso (capas lineales y embedding) se cuantiza a 6 bits con grupos de 64 a partir del BF16 original. Los pesos de lectura, escritura y retencion del residuo grande se precalculan en F32.

Segun la model card, el modelo base incluye un codificador de imagenes y una cabeza de prediccion multi-token que esta conversion descarta, por lo que el resultado es solo texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El chat template sigue el formato de instruccion v15 de `mistral-common` e incorpora el parametro `reasoning_effort` con valores `low`, `high` y `max`.

## Capacidades

- Generacion de texto conversacional en formato instructivo (chat template v15).
- Razonamiento con niveles de esfuerzo configurables (`reasoning_effort`: low, high, max).
- Generacion de codigo: 156/164 problemas resueltos en HumanEval (95,1 %) a temperatura 0 y esfuerzo "low".
- Soporte de llamadas a herramientas (tool calling): 91/96 en 32 casos jugados 3 veces.
- Capacidades de agente y razonamiento multi-paso mediante tool calling y niveles de esfuerzo.
- Capacidades multilingues: no disponible (no se especifican idiomas soportados).
- Capacidades de vision: no disponibles en esta conversion (el codificador de imagenes se descarta).
- Capacidades de audio: no disponibles.
- Prediccion multi-token: no disponible en esta conversion (se descarta la cabeza del repositorio original).

## Casos de uso

- Generacion de codigo asistida en local: con 95,1 % en HumanEval y soporte de tool calling, el modelo puede integrarse en un asistente de programacion sobre un Mac Studio para autocompletar, refactorizar y resolver problemas de programacion sin enviar codigo a la nube.
- Agentes autonomos con herramientas: el soporte verificado de function calling (91/96) permite construir agentes que invocan APIs, ejecutan comandos y encadenan pasos multi-turno en un entorno local.
- Atencion al cliente automatizada: el formato conversacional y el chat template v15 permiten gestionar dialogos multi-turno; la ventana de contexto exacta no esta disponible, pero la lectura medida de prompts de 16.000 tokens a ~2.100-2.200 tokens/s sugiere manejo practico de contextos largos.
- Asistente de investigacion local con privacidad: al ejecutarse integramente en Apple Silicon con 49 GB de memoria ocupada, permite procesar documentos sensibles sin salida a servicios externos.
- Generacion de codigo en pipelines de CI/CD: el modelo puede ejecutarse como servicio local con API compatible OpenAI o Anthropic (via Tohru AI Engine) para revisiones de codigo automatizadas y generacion de tests.
- Razonamiento con esfuerzo configurable: los niveles `low`, `high` y `max` permiten ajustar la profundidad de deliberacion segun la tarea, desde respuestas rapidas hasta analisis complejos de matematicas o logica.
- Prototipado de aplicaciones MLX/Swift: al ser una conversion MLX con portage Swift, sirve como referencia para desarrolladores que integran modelos MoE en apps de Apple Silicon.

## Benchmarks y rendimiento

Mediciones publicadas por el autor de la conversion en Mac Studio M5 Ultra 96 GB (Tohru AI Engine, 18/12/2026):

| Metrica | Resultado |
|---|---|
| Generacion | 48,8 tokens/s |
| Lectura de prompt de 16.000 tokens | ~2.100-2.200 tokens/s |
| HumanEval (164 problemas, temperatura 0, esfuerzo "low") | 156/164 (95,1 %) |
| Llamadas a herramientas (32 casos x 3 ejecuciones) | 91/96 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. El autor senala que el rendimiento es identico entre las tres variantes (BF16, 8 bits y 6 bits), ya que depende del numero de pesos activos por token y no de la precision del tronco.

## Requisitos de hardware

- Memoria unificada: 49 GB ocupados en carga, pico de 63 GB; el autor recomienda un minimo razonable de 96 GB (Mac Studio M5 Ultra 96 GB como referencia).
- Tamano en disco: 52,0 GB (repositorio).
- GPU recomendadas: Apple Silicon con 96 GB o mas de memoria unificada (Mac Studio M5 Ultra). No aplica a GPUs NVIDIA en este formato MLX.
- Cabe en GPU de consumo: si, en Apple Silicon de gama alta con 96 GB; no cabe en GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: `mlx-lm` (requiere la propuesta de integracion ml-explore/mlx-lm#2203, revision 2c56535), portage Swift para mlx-swift-lm usado por Tohru AI Engine (API compatible OpenAI y Anthropic, no publicado aun). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 48,8 tokens/s en generacion y ~2.100-2.200 tokens/s en lectura de prompts de 16.000 tokens en Mac Studio M5 Ultra 96 GB.
- Ajustes recomendados por Mistral: `temperature` 1.0, `top_p` 1.0, `min_p` 0.005. A temperatura 0 y esfuerzo "high" el modelo puede deliberar excesivamente en tareas de programacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Nano 95B-A7B MLX MXFP4 6bit (esta variante) | 95,2B totales / 6,7B activos | no disponible | HumanEval 95,1 %; 48,8 tok/s en M5 Ultra | Mistral 5 Ecosystem Open-Weight License | Hugging Face (Pentar0o) |
| NemoChonk Nano 95B-A7B MLX MXFP4 BF16 | 95,2B / 6,7B activos | no disponible | Mismo throughput que 6 bits; 6 GB mas de memoria | Mistral 5 Ecosystem Open-Weight License | Hugging Face (Pentar0o) |
| NemoChonk Nano 95B-A7B MLX MXFP4 8bit | 95,2B / 6,7B activos | no disponible | Mismo throughput que 6 bits | Mistral 5 Ecosystem Open-Weight License | Hugging Face (Pentar0o) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95,2B / 6,7B activos | no disponible | Incluye vision y prediccion multi-token | Mistral 5 Ecosystem Open-Weight License | Hugging Face (Mistral AI) |

No se dispone de datos comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La arquitectura `nemochonk` no esta integrada en una version publicada de `mlx-lm`; requiere la propuesta ml-explore/mlx-lm#2203 y la compatibilidad con su version final no esta garantizada.
- Los nombres de tensores siguen la propuesta #2203, aun abierta en la fecha de la conversion.
- Solo texto: se descartan el codificador de imagenes y la cabeza de prediccion multi-token del modelo original.
- Requiere al menos 96 GB de memoria unificada para un uso razonable; el pico de 63 GB puede provocar presion de memoria en configuraciones ajustadas.
- A temperatura 0 y esfuerzo "high" el modelo puede deliberar en exceso en tareas de programacion; se recomienda el muestreo aconsejado por Mistral.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni idiomas soportados.
- La licencia Mistral 5 Ecosystem Open-Weight License impone obligaciones que deben revisarse en `LICENSE.md`, que debe conservarse en toda copia; no se detallan aqui las restricciones de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento del registro, por lo que la validacion comunitaria es minima.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/Pentar0o/NemoChonk-Nano-95B-A7B-MLX-MXFP4-6bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante BF16: https://huggingface.co/Pentar0o/NemoChonk-Nano-95B-A7B-MLX-MXFP4-BF16
- Variante 8 bits: https://huggingface.co/Pentar0o/NemoChonk-Nano-95B-A7B-MLX-MXFP4-8bit
- Propuesta de integracion en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2203
