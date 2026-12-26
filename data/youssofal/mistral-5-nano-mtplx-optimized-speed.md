# Youssofal/Mistral-5-Nano-MTPLX-Optimized-Speed

## Resumen

Mistral 5 Nano MTPLX Optimized Speed es una cuantización de 8 bits, empaquetada en formato MLX por el usuario Youssofal, del modelo Mistral 5 Nano (publicado por Mistral como NemoChonk-Nano-95B-A7B-Preview). Se trata de un modelo Mixture-of-Experts (MoE) de 95.200 millones de parámetros totales y 6.700 millones activos por token, con capacidad de visión (image-text-to-text) y una ventana de contexto de 1.048.576 tokens. Resuelve el problema de ejecutar modelos MoE de gran tamaño y contexto muy largo en Macs con Apple Silicon (M3, M4 y M5), a través del motor MTPLX.

El pack ocupa 59,30 GB e incluye atención de 8 bits y los expertos originales de Mistral, con soporte de decodificación especulativa mediante multi-token prediction (MTP). Está optimizado para velocidad y, según los benchmarks del autor, alcanza 78-83 tokens/s en un MacBook Pro con M5 Max y 128 GB de memoria, con una divergencia KL media de 0,0059 y un 97,2% de coincidencia top-1 frente a los pesos originales de Mistral en 32 bits.

Es relevante porque permite desplegar localmente un modelo de 95B MoE con visión y tool calling en hardware de consumo Apple, incluyendo configuraciones de 36 GB (apoyadas parcialmente en SSD), con degradación progresiva de velocidad documentada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con capacidades de visión; cuantización MLX (MTPLX) |
| Parámetros totales | 95.200 millones (95,2 B) |
| Parámetros activos | 6.700 millones (6,7 B) por token |
| Longitud de contexto | 1.048.576 tokens (1 M); reducida a 167.936 / 204.800 / 270.336 tokens según memoria disponible (36 / 48 / 64 GB) |
| Tipos de cuantización | 8-bit (atención y capas densas en 8-bit), MXFP4, BF16, Hadamard; empaquetado MLX |
| Idiomas soportados | 48 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | safetensors (librería mtplx, peso total del repo 59,3 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es un Mixture-of-Experts con 95,2 B parámetros totales y 6,7 B activos por token, preentrenado por Mistral junto con NVIDIA. La model card indica que Mistral hace público el modelo como NemoChonk-Nano-95B-A7B-Preview, con una ventana de contexto de 1 millón de tokens. El pack añade decodificación especulativa mediante multi-token prediction (MTP), que acelera la generación de tokens.

La cuantización emplea atención y capas densas de 8 bits, transformaciones de Hadamard y pesos de expertos originales de Mistral, logrando una divergencia KL media de 0,0059 (en 32 bits, a 8.192 lugares de texto) frente a los pesos originales. La model card no proporciona el número de tokens de entrenamiento ni la composición del dataset; el detalle del proceso de RLHF/DPO no está disponible.

## Capacidades

- Generación de texto y razonamiento con modo de esfuerzo configurable (low, high por defecto, xhigh).
- Generación de código, integrable en flujos de trabajo tipo Claude Code, Codex, OpenCode, Pi y Hermes.
- Capacidad de visión (image-text-to-text): comprensión y preguntas sobre imágenes.
- Tool calling / function calling.
- Uso en agentes y razonamiento multi-paso.
- Capacidades multilingües en 48 idiomas.
- Decodificación especulativa con multi-token prediction (MTP).
- Servidor local con API compatible con OpenAI y Anthropic (`mtplx serve` en `127.0.0.1:8000`).

## Casos de uso

- Asistente de programación local en macOS: ejecución de Claude Code, Codex, OpenCode, Pi o Hermes sobre el modelo mediante `mtplx start`, con tool calling y agentes de código en el propio Mac sin depender de la nube.
- Análisis de documentos e imágenes en local: el pipeline image-text-to-text permite hacer preguntas sobre capturas, diagramas o páginas escaneadas dentro de la misma sesión de chat.
- Conversaciones de contexto largo (hasta 1 M tokens con 96 GB o más): resumen y consulta sobre repositorios enteros, contratos o transcripciones extensas sin fragmentar.
- Atención al cliente automatizada multilingüe: 48 idiomas soportados y ventana amplia para conversaciones multi-turno con historial extenso.
- Ingeniería de agentes con MTP: el uso de multi-token prediction reduce el tiempo por token en flujos iterativos de agentes, con 78-83 tokens/s medidos en M5 Max.
- Prototipado de aplicaciones con API local: `mtplx serve` expone APIs compatibles con OpenAI y Anthropic en localhost, útil para integraciones y pruebas sin coste de nube.
- Despliegue en Mac de 36-64 GB con partición parcial en SSD: uso de un modelo 95B en equipos por debajo de la memoria completa, con longitudes de conversación documentadas (167.936 / 204.800 / 270.336 tokens).

## Benchmarks y rendimiento

Rendimiento medido en MacBook Pro con M5 Max y 128 GB de memoria (26 de diciembre de 2026, muestreo de Mistral, drafting activado, una sola ejecución en build de prueba 3.2.0), en tokens por segundo:

| Prueba | Bare Speed | Optimized Speed | Optimized Quality |
|---|---:|---:|---:|
| Pregunta técnica | 87 | 78 | 52 |
| Siguiente mensaje en el chat | 90 | 83 | 57 |
| Pregunta sobre una imagen | 88 | 63 | 55 |

En la app 3.2.0 solo se midió Bare Speed: una respuesta de 19.142 tokens a 135 tokens/s.

Rendimiento con menos memoria que la requerida por el modelo (Bare Speed, M5 Max limitado a la memoria de un Mac de 36, 48 y 64 GB):

| Memoria | Ubicación del modelo | Velocidad (% del total) | Conversación máxima |
|---|---|---:|---:|
| 36 GB | 128 de 512 expertos por capa en memoria, resto en SSD | ~40% | 167.936 tokens |
| 48 GB | 229 de 512 expertos por capa en memoria, resto en SSD | ~60% | 204.800 tokens |
| 64 GB | 363 de 512 expertos por capa en memoria, resto en SSD | ~75% | 270.336 tokens |
| 96 GB o más | Todo en memoria | 100% | 1.048.576 tokens |

Velocidad absoluta medida con Bare Speed en M5 Max limitado a memoria de Mac de 36, 48 y 64 GB: 30, 49 y 54 tokens/s, frente a 72 tokens/s con todo en memoria.

Calidad frente a los pesos originales de Mistral (calculada en 32 bits, 8.192 lugares de texto):

| Pack | Descarga | Atención y capas densas | Divergencia KL media | Coincidencia top-1 |
|---|---:|---|---:|---:|
| Bare Speed | 56,54 GB | 4-bit | 0,0314 | 93,2% |
| Optimized Speed (este pack) | 59,30 GB | 8-bit | 0,0059 | 97,2% |
| Optimized Quality | 63,33 GB | 16-bit original | 0,0051 | 97,5% |

## Requisitos de hardware

- Memoria: mínimo 36 GB de RAM unificada en Apple Silicon (M3, M4 o M5); a partir de 96 GB el modelo completo cabe en memoria.
- Chips: M3, M4 y M5 (M3/M4/M5, M5 Max, M5 Ultra según etiquetas); los M1 y M2 requieren los packs FP16 equivalentes.
- En Mac de 48 o 64 GB: Bare Speed funciona parcialmente desde el SSD; Optimized Speed está orientado a 96 GB o más.
- No es compatible con GPUs NVIDIA/AMD: el empaquetado es MLX y el motor MTPLX.
- Requisitos de software: MTPLX 3.2 o superior y macOS 14 o superior.
- Opciones de despliegue: app MTPLX, `mtplx start`, `mtplx serve` (API OpenAI/Anthropic en `127.0.0.1:8000`), `pip install mtplx`.
- Latencia y throughput: 78-83 tokens/s en M5 Max 128 GB (texto); 63 tokens/s con imagen; 30-54 tokens/s cuando parte del modelo se lee del SSD (medido con Bare Speed).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento / calidad | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| Mistral 5 Nano MTPLX Optimized Speed (este pack) | 95,2 B totales / 6,7 B activos | 1.048.576 tokens (96 GB+) | KL 0,0059; 97,2% top-1; 78-83 tok/s en M5 Max | mistral-5-ecosystem-open-weight-license | Hugging Face, MTPLX app |
| Mistral 5 Nano MTPLX Bare Speed | 95,2 B / 6,7 B activos | Reducida en Macs de 36-64 GB | KL 0,0314; 93,2% top-1; 87-90 tok/s en M5 Max | mistral-5-ecosystem-open-weight-license | Hugging Face, MTPLX app |
| Mistral 5 Nano MTPLX Optimized Quality | 95,2 B / 6,7 B activos | 1.048.576 tokens (96 GB+) | KL 0,0051; 97,5% top-1; 52-57 tok/s en M5 Max | mistral-5-ecosystem-open-weight-license | Hugging Face, MTPLX app |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95,2 B / 6,7 B activos | 1.048.576 tokens | Pesos originales 16-bit de referencia | no disponible en la información | Hugging Face |

No se dispone de datos de otros modelos de 95B MoE comparables en la información proporcionada.

## Limitaciones y advertencias

- Exclusivo de Apple Silicon: no funciona en GPUs NVIDIA/AMD ni en Linux/Windows con MTPLX.
- Con menos de 96 GB de RAM el modelo se apoya en el SSD, con caída de velocidad (~40-75% del total) y contexto máximo reducido.
- La cuantización de 8 bits introduce una divergencia KL de 0,0059 y un 2,8% de no coincidencia top-1 frente a los pesos originales; no es idéntica al modelo de Mistral.
- Licencia "mistral-5-ecosystem-open-weight-license" (categoría "other"): es necesario revisar el archivo LICENSE.md para confirmar condiciones de uso comercial.
- Modelo marcado como "Preview": puede cambiar sin aviso y no cuenta con garantías de estabilidad en producción.
- Riesgo de alucinación inherente a modelos de lenguaje; no hay datos de sesgos publicados en la información disponible.
- La model card no documenta datos de entrenamiento, sesgos ni evaluaciones de seguridad.
- El pack tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria.
- El recuento de parámetros no está verificado por el alcance de la información; no se debe inferir tamaño de pesos o VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Optimized-Speed
- Modelo base (Mistral): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Packs relacionados:
  - https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Bare-Speed
  - https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Optimized-Quality
  - https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Optimized-Speed-FP16
  - https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Bare-Speed-FP16
  - https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Optimized-Quality-FP16
- Motor MTPLX: https://mtplx.com
- Licencia: LICENSE.md en el repositorio del modelo
