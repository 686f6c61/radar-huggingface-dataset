# Youssofal/Mistral-5-Nano-MTPLX-Optimized-Quality

## Resumen

Mistral 5 Nano MTPLX Optimized Quality es un empaquetado para macOS con Apple Silicon de los pesos originales sin modificar de Mistral 5 Nano (publicado por Mistral como NemoChonk-Nano-95B-A7B-Preview), un modelo de arquitectura Mixture-of-Experts (MoE) de 95.200 millones de parametros totales, de los cuales 6.700 millones se activan por token. El repositorio lo mantiene el usuario Youssofal y esta pensado para ejecutarse localmente en Macs con chip M3, M4 o M5 mediante el motor MTPLX, con un tamano de descarga de 63,33 GB.

El modelo esta orientado a generacion de codigo, agentes, tool calling y comprension de imagenes (pipeline image-text-to-text), con una ventana de contexto de 1.048.576 tokens. Es relevante ahora porque permite ejecutar un MoE de 95B en hardware de escritorio Apple Silicon con decodificacion especulativa (multi-token prediction) y vision integrada, ofreciendo un 97,5% de coincidencia top-1 con los pesos originales en 16 bits frente a alternativas mas agresivamente cuantizadas.

La ficha describe el paquete concreto de cuantizacion, no los pesos base de Mistral; conviene tener presente que los datos de rendimiento, requisitos de memoria y comparativas se refieren a este empaquetado para el runtime MTPLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con capacidad de vision |
| Parametros totales | 95.200 millones (95,2B); metadatos del Hub: 56.414.617.311 pesos en el repositorio |
| Parametros activos | 6.700 millones (6,7B) por token |
| Longitud de contexto | 1.048.576 tokens (1M) con 96 GB o mas de memoria unificada; 204.800 tokens en Macs de 48 GB; 270.336 tokens en Macs de 64 GB |
| Tipos de cuantizacion | Atencion y capas densas en 16 bits originales de Mistral; mezcla de formatos citada en tags (mxfp4, bf16, 8-bit) |
| Idiomas soportados | 51 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (campo `license: other` con `license_name` específico) |
| Formato de pesos | safetensors (libreria `mtplx`); tamano del repositorio 63,3 GB |
| Pipeline | image-text-to-text |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview (relacion: quantized) |
| Runtime / plataforma | MTPLX 3.2 o superior, macOS 14 o superior, Apple Silicon (M3, M4, M5; variantes FP16 para M1 y M2) |

## Arquitectura y entrenamiento

Se trata de un modelo Mixture-of-Experts con 95,2B parametros totales y 6,7B activos por token, con soporte de vision (image-text-to-text) y una ventana de contexto de 1M tokens. El modelo base fue preentrenado por Mistral junto con NVIDIA, segun la model card. El empaquetado emplea decodificacion especulativa basada en multi-token prediction (MTP) para acelerar la generacion en Apple Silicon, gestionada por el motor MTPLX.

En cuanto al entrenamiento, la informacion proporcionada no detalla el numero de tokens, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. La model card del paquete tampoco describe la arquitectura de atencion ni innovaciones mas alla del MTP y la decodificacion especulativa, por lo que esos datos se consideran no disponibles en esta fuente.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo ajustables: low, high (por defecto) y xhigh (equivalente al "max" de Mistral).
- Generacion de codigo y asistencia para agentes de programacion (integracion con Claude Code, Codex, OpenCode, Pi y Hermes).
- Vision: procesamiento de imagenes y preguntas sobre imagenes (pipeline image-text-to-text).
- Tool calling / function calling para integracion en agentes.
- Razonamiento multi-paso y flujos de agente.
- Multilingue en 51 idiomas, incluyendo espanol, ingles, frances, aleman, chino, arabe, hindi, entre otros.
- Decodificacion especulativa con multi-token prediction (MTP) para acelerar la inferencia.
- Muestreo por defecto de Mistral: temperatura 1,0, top-p 1,0, min-p 0,005.
- Exposicion de APIs compatibles con OpenAI y Anthropic en local (`127.0.0.1:8000`).

## Casos de uso

- Asistencia a la programacion local en macOS: el modelo puede servir como backend para Claude Code, Codex o OpenCode mediante `mtplx start claude-code --model ...`, aprovechando el tool calling y la ventana de 1M tokens para mantener el contexto de un repositorio completo.
- Agentes autonomos de multi-paso: con 6,7B parametros activos y soporte de razonamiento ajustable, es adecuado para tareas de planificacion y ejecucion iterativa que requieren llamadas a herramientas sin salir del Mac.
- Analisis de documentos e imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o PDF escaneados combinados con texto, con contexto largo para documentos extensos.
- Atencion al cliente automatizada: el soporte de 51 idiomas y 1M de contexto permite conversaciones multi-turno con historial largo; en Macs de 48 GB el limite baja a 204.800 tokens.
- Asistente de investigacion con contexto largo: la ventana de 1M tokens permite cargar articulos o bases de codigo extensas y hacer preguntas cruzadas, aunque en memoria reducida el limite se recorta.
- Analisis de codigo y revision de pull requests: la combinacion de generacion de codigo, tool calling y contexto de 1M tokens es util para revisar diffs grandes y sugerir pruebas.
- Prototipado offline en entornos sin conectividad o con requisitos de privacidad: el despliegue local en Apple Silicon evita enviar datos a la nube, usando los APIs emulados de OpenAI/Anthropic.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card proporciona, en cambio, metricas de fidelidad frente a los pesos originales y velocidades medidas.

Metricas de calidad frente a los pesos originales de Mistral (evaluacion en 32 bits, 8.192 posiciones de texto):

| Paquete | Cuantizacion atencion/densas | Descarga | Divergencia KL media | Coincidencia top-1 |
|---|---|---:|---:|---:|
| Bare Speed | 4-bit | 56,54 GB | 0,0314 | 93,2% |
| Optimized Speed | 8-bit | 59,30 GB | 0,0059 | 97,2% |
| Optimized Quality (este) | 16-bit original | 63,33 GB | 0,0051 | 97,5% |

Velocidad en MacBook Pro M5 Max con 128 GB (25 de diciembre de 2026, muestreo de Mistral, drafting activado, tokens por segundo):

| Prueba | Bare Speed | Optimized Speed | Optimized Quality |
|---|---:|---:|---:|
| Pregunta tecnica | 87 | 78 | 52 |
| Siguiente mensaje en el chat | 90 | 83 | 57 |
| Pregunta sobre una imagen | 88 | 63 | 55 |

Con menos memoria que la requerida (medido con Bare Speed en M5 Max limitado a 36, 48 y 64 GB): 30, 49 y 54 tokens por segundo frente a 72 con todo en memoria (100%). Las proporciones estimadas: 48 GB aproximadamente 50% de velocidad (186 de 512 expertos por capa en memoria), 64 GB aproximadamente 70% (320 de 512 expertos), 96 GB o mas 100%.

## Requisitos de hardware

- Memoria unificada: 96 GB o mas para cargar el modelo completo en memoria (1.048.576 tokens de contexto); 48 GB (~50% de velocidad, 204.800 tokens de contexto) y 64 GB (~70% de velocidad, 270.336 tokens de contexto) cargan el resto de expertos desde el SSD.
- Con 36 GB el paquete puede arrancar en modo Bare Speed leyendo parte del SSD; por debajo no cabe en M3/M4/M5.
- Para M1 y M2 existen variantes FP16 (Optimized Quality FP16, entre otras) hasta 96 GB; con 64 GB se ejecuta parcialmente desde el SSD.
- Chips recomendados: M3, M4 y M5 (MacBook Pro, Mac Studio, M5 Max, M5 Ultra segun los tags).
- Software: macOS 14 o superior, MTPLX 3.2 o superior, instalable con `brew install youssofal/mtplx/mtplx` o `pip install mtplx`.
- Opciones de despliegue: aplicacion MTPLX, `mtplx start` (integra con Claude Code, Codex, OpenCode, Pi, Hermes) y `mtplx serve` que expone APIs compatibles con OpenAI y Anthropic en `127.0.0.1:8000`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: entre 52 y 57 tokens por segundo con Optimized Quality en M5 Max de 128 GB (segun pruebas); reduccion del 13% en el tiempo de una ronda de drafting tras la medicion.

## Comparativa con modelos similares

| Aspecto | Optimized Quality (este) | Optimized Speed | Bare Speed |
|---|---|---|---|
| Parametros totales (modelo base) | 95,2B MoE | 95,2B MoE | 95,2B MoE |
| Parametros activos | 6,7B | 6,7B | 6,7B |
| Contexto | 1M (96 GB+) | 1M (96 GB+) | 1M (96 GB+) |
| Cuantizacion atencion/densas | 16-bit original | 8-bit | 4-bit |
| Tamano de descarga | 63,33 GB | 59,30 GB | 56,54 GB |
| Divergencia KL media | 0,0051 | 0,0059 | 0,0314 |
| Top-1 frente a original | 97,5% | 97,2% | 93,2% |
| Tokens/s (M5 Max 128 GB, pregunta tecnica) | 52 | 78 | 87 |
| Licencia | mistral-5-ecosystem-open-weight-license | misma | misma |

No se dispone de comparacion con modelos de terceros de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks estandar no estan disponibles; el rendimiento se ha medido solo en M5 Max de 128 GB, y la model card indica que "no Mac of these sizes" (48 y 64 GB) ha sido medido aun, por lo que las cifras para esas configuraciones son estimaciones.
- En configuraciones de 48 GB o 64 GB se reduce el contexto efectivo (204.800 y 270.336 tokens respectivamente) y la velocidad cae aproximadamente al 50% y 70%.
- El paquete esta atado al runtime MTPLX y a macOS/Apple Silicon; no se indica compatibilidad con vLLM, llama.cpp u otros motores estandar, lo que limita su portabilidad.
- La licencia es "mistral-5-ecosystem-open-weight-license", con campo `license: other`; conviene revisar el archivo LICENSE.md antes de uso comercial en produccion.
- Existe riesgo de alucinacion habitual en modelos de lenguaje, no cuantificado en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no hay informacion sobre sesgos conocidos, datos de entrenamiento o evaluaciones de seguridad.
- La fidelidad del 97,5% top-1 y divergencia KL 0,0051 es frente a los pesos originales en 32 bits a 8.192 posiciones, no una garantia de calidad en todas las tareas.

## Enlaces

- Hugging Face: https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Optimized-Quality
- Modelo base (Mistral): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante Optimized Speed: https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Optimized-Speed
- Variante Bare Speed: https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Bare-Speed
- Variante Optimized Speed FP16: https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Optimized-Speed-FP16
- Variante Bare Speed FP16: https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Bare-Speed-FP16
- Variante Optimized Quality FP16: https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Optimized-Quality-FP16
- MTPLX: https://mtplx.com
