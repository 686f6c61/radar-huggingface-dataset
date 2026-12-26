# Youssofal/Mistral-5-Nano-MTPLX-Optimized-Speed-FP16

## Resumen

Mistral-5-Nano-MTPLX-Optimized-Speed-FP16 es un empaquetado cuantizado de 8 bits del modelo Mistral 5 Nano (publicado por Mistral como NemoChonk-Nano-95B-A7B-Preview), preparado por el usuario Youssofal para su ejecución en Macs con Apple Silicon M1 y M2 mediante el motor MTPLX. Se trata de un modelo Mixture-of-Experts (MoE) de 95.200 millones de parámetros totales, de los cuales 6.700 millones se activan por token, con una ventana de contexto de 1.000.000 de tokens y capacidades multimodales de entrada imagen-texto.

El problema que resuelve es doble: por un lado, permite ejecutar localmente en hardware de consumo Apple un modelo MoE de gran tamaño que en sus pesos originales no cabría en la memoria unificada de estos equipos; por otro, conserva la fidelidad respecto a los pesos originales mediante atención y capas densas en 8 bits con rotación Hadamard, dejando intactos los expertos publicados en 4 bits MXFP4. El empaquetado ocupa 59,30 GB e incluye visión y decodificación especulativa por predicción multi-token (MTP).

Es relevante ahora porque Mistral ha liberado pesos abiertos de un modelo de 95B orientado a código, agentes y razonamiento con ventana de un millón de tokens, y este empaquetado reduce la barrera de entrada para desarrolladores con Mac de 64 GB o más, a costa de leer parte de los expertos desde el SSD cuando la memoria es insuficiente. Hay que advertir de que el autor indica explícitamente que no se ha medido ningún M1 o M2 real, por lo que las cifras de rendimiento son extrapolaciones o mediciones realizadas en un M5 Max forzado al perfil de memoria de equipos M1/M2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer, con visión, decodificación especulativa y predicción multi-token (MTP) |
| Parámetros totales | 95.200 millones (95,2 B) |
| Parámetros activos | 6.700 millones (6,7 B) por token |
| Longitud de contexto | 1.048.576 tokens con el modelo completo en memoria; 270.336 tokens en configuraciones con 64 GB y lectura parcial desde SSD |
| Tipos de cuantización | Atención y capas densas en 8 bits con rotación Hadamard (bloques de 32); expertos intactos en MXFP4 (4 bits) tal como los publica Mistral; empaquetado FP16 en almacenamiento |
| Idiomas soportados | 50 idiomas, entre ellos en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur y or |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" con enlace a LICENSE.md) |
| Formato de pesos | safetensors (empaquetado MTPLX para MLX) |
| Tamaño del repositorio | 59,3 GB |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview (relación: quantized) |
| Librería / motor | mtplx (MLX) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de Mistral, entrenado en colaboración con NVIDIA, con 95,2 B de parámetros totales y 6,7 B activos por token. Mistral publica los pesos de los expertos en formato MXFP4 de 4 bits, y este empaquetado no los modifica en absoluto: se conservan byte a byte. Lo que sí se procesa en este repo son la atención y las capas densas, cuantizadas a 8 bits previa rotación Hadamard en bloques de 32; el propósito de la rotación es distribuir los valores grandes entre sus vecinos para que el redondeo pierda menos información. El resultado son 59,30 GB frente a los 63,33 GB del empaquetado Optimized Quality, que usa pesos FP16 derivados de los 16 bits originales de Mistral.

El empaquetado añade dos características específicas de MTPLX: decodificación especulativa basada en predicción multi-token (MTP) y soporte de visión con pipeline image-text-to-text. Con 64 GB de memoria unificada, 363 de los 512 expertos por capa residen en memoria y el resto se lee desde el SSD, lo que reduce la velocidad a aproximadamente el 75 % de la configuración completa y limita la conversación más larga a 270.336 tokens; con 96 GB o más, todo el modelo cabe en memoria y se alcanza el millón de tokens de contexto. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; Mistral sí expone un parámetro de "esfuerzo de razonamiento" con valores low, high (por defecto) y xhigh ("max"), lo que sugiere entrenamiento con optimización de razonamiento, aunque no se especifica el método.

## Capacidades

- Generación de texto y chat multi-turno en 50 idiomas.
- Razonamiento con niveles configurables de esfuerzo: low, high (por defecto) y xhigh (equivalente al "max" de Mistral).
- Generación y edición de código, con etiquetas del ecosistema de agentes de programación: claude-code, codex, opencode, pi y hermes.
- Soporte de tool calling y function calling, verificado en el empaquetado con una llamada a herramienta en la prueba realizada sobre M5 Max.
- Modo agente y razonamiento multi-paso, con flujos de trabajo de programación agéntica integrados en MTPLX.
- Capacidades multimodales de entrada imagen-texto: el empaquetado incluye visión y el autor confirma haber realizado dos preguntas sobre una imagen con respuesta correcta.
- Decodificación especulativa mediante predicción multi-token (MTP).
- Ventana de contexto de 1.048.576 tokens cuando el modelo reside íntegramente en memoria.
- Parámetros de muestreo por defecto de Mistral: temperatura 1.0, top-p 1.0, min-p 0.005.
- Servidores compatibles con las APIs de OpenAI y Anthropic en 127.0.0.1:8000 mediante `mtplx serve`.

## Casos de uso

- Programación agéntica en local con Claude Code, Codex, OpenCode, Pi o Hermes: el empaquetado arranca el modelo y abre directamente la herramienta de agente con un solo comando, sin salida a la nube; es adecuado para quienes trabajan con código sensible en Mac de 96 GB o más con el modelo completo en memoria.
- Asistente de investigación con documentos largos: con el millón de tokens de contexto en equipos de 96 GB o más, el modelo puede ingerir bases de código completas o conjuntos de artículos extensos en una sola pasada, y con 64 GB mantener conversaciones de hasta 270.336 tokens leyendo parte de los expertos desde SSD.
- Análisis y descripción de imágenes en local: el empaquetado conserva la visión del modelo base, de modo que puede responder preguntas sobre capturas, diagramas o documentación visualizada sin enviar imágenes a servicios externos, útil en entornos con datos confidenciales.
- Atención al cliente o automatización de soporte en castellano y otros 49 idiomas: el modelo combina capacidad multilingüe amplia con tool calling para integrarse en flujos de ticketing y consulta de bases de datos internas.
- Integración en pipelines de desarrollo con las API de OpenAI o Anthropic: `mtplx serve` expone una interfaz compatible, por lo que herramientas existentes basadas en esas APIs pueden apuntar a 127.0.0.1:8000 sin cambiar el código cliente, ideal para prototipos de CI/CD en local.
- Prototipado de agentes con tool calling y razonamiento multi-paso: los niveles low, high y xhigh permiten ajustar la profundidad de razonamiento al presupuesto de latencia, adecuado para experimentación con bucles agénticos en investigación aplicada.
- Traducción y redacción técnica multilingüe: con soporte de 50 idiomas, útil para documentación técnica en equipos internacionales que requieran privacidad de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor proporciona métricas de fidelidad respecto a los pesos originales de Mistral calculadas en 32 bits sobre 8.192 posiciones de texto, con el código de M1 Max:

| Paquete | Descarga | Atención y capas densas | Divergencia KL media | Primera palabra igual (top-1) |
|---|---:|---|---:|---:|
| Bare Speed FP16 | 56,54 GB | 4 bits | 0,0303 | 93,4 % |
| Optimized Speed FP16 (este) | 59,30 GB | 8 bits | 0,0057 | 97,4 % |
| Optimized Quality FP16 | 63,33 GB | FP16 desde 16 bits de Mistral | 0,0049 | 97,5 % |

En cuanto a velocidad, el autor indica medir con Bare Speed en un M5 Max restringido a la memoria de un Mac de 36, 48 y 64 GB: 30, 49 y 54 tokens por segundo, frente a 72 tokens por segundo con todo en memoria. Advierte que no se ha medido ningún M1 o M2 real, por lo que no hay cifras para los equipos objetivo de este empaquetado. Con 64 GB, la velocidad sería aproximadamente el 75 % de la configuración completa, con 363 de 512 expertos por capa en memoria.

## Requisitos de hardware

- VRAM / memoria unificada: 59,30 GB de descarga; con 96 GB o más el modelo cabe íntegro en memoria (100 % de velocidad, contexto de 1.048.576 tokens). Con 64 GB, 363 de 512 expertos por capa en memoria y el resto desde SSD (aproximadamente 75 % de velocidad, contexto máximo de 270.336 tokens).
- GPU objetivo: Apple Silicon M1 y M2 (etiquetas del repositorio: m1, m2, m1-max, m1-ultra, m2-max, m2-ultra, macbook-pro, mac-studio). No es compatible con GPUs NVIDIA de forma nativa, al usar el motor MLX/MTPLX.
- ¿Cabe en GPU de consumo? Sí, en Macs con 64 GB de memoria unificada o más; por debajo de 64 GB no cabe y MTPLX ofrece modelos más pequeños. La tabla del autor indica que en M1/M2 con 64 GB solo cabe Bare Speed FP16 leyendo parte desde SSD; en chips M3, M4 o M5 con 48 o 64 GB cabe Bare Speed con lectura parcial.
- Plataformas con menos de 64 GB en M1/M2: indicado como "does not fit", MTPLX ofrece modelos más pequeños.
- Opciones de despliegue: aplicación MTPLX para macOS, `brew install youssofal/mtplx/mtplx`, `pip install mtplx`, `mtplx start` con claude-code, codex, opencode, pi o hermes, y `mtplx serve` para las APIs de OpenAI y Anthropic. Requiere MTPLX 3.2 o superior y macOS 14 o superior. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: sin mediciones en M1 o M2 reales. Como referencia en M5 Max restringido a perfiles de memoria inferiores: 30, 49 y 54 tokens por segundo (36, 48 y 64 GB) y 72 tokens por segundo con el modelo completo en memoria.

## Comparativa con modelos similares

| Paquete | Tamaño descarga | Cuantización atención/densas | Divergencia KL media | Top-1 igual | Plataforma objetivo |
|---|---:|---|---:|---:|---|
| Bare Speed FP16 | 56,54 GB | 4 bits | 0,0303 | 93,4 % | M1/M2, más rápido y pequeño |
| Optimized Speed FP16 (este) | 59,30 GB | 8 bits | 0,0057 | 97,4 % | M1/M2, equilibrio velocidad/calidad |
| Optimized Quality FP16 | 63,33 GB | FP16 desde 16 bits de Mistral | 0,0049 | 97,5 % | M1/M2, máxima fidelidad |

Como referencia externa al ecosistema MTPLX, el modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview (95,2 B totales, 6,7 B activos, contexto de 1 millón de tokens). No se dispone de comparativas con otros modelos de la misma categoría o tamaño en la información proporcionada.

## Limitaciones y advertencias

- Sin mediciones en M1 ni M2: el autor declara explícitamente que no se ha medido ningún M1 o M2; las cifras de velocidad proceden de un M5 Max forzado a los perfiles de memoria de equipos inferiores, por lo que pueden no ser representativas.
- Requiere hardware Apple Silicon con al menos 64 GB de memoria unificada; por debajo de esa cifra el empaquetado no cabe. No funciona en GPUs NVIDIA ni en CPU genéricas mediante este motor.
- El repositorio tiene 0 descargas y 0 likes y está creado en diciembre de 2026: es un empaquetado de terceros (Youssofal) sobre pesos de Mistral, no un lanzamiento oficial, por lo que el soporte y la validación comunitaria son reducidos.
- Al ser un modelo de terceros cuantizado, las mejoras de fidelidad (KL 0,0057 frente a 0,0303 de la variante de 4 bits) son estimaciones de 8.192 posiciones de texto, no una evaluación completa de calidad en tareas.
- Riesgo de alucinación y sesgos: no disponible información específica en la model card; como modelo base de Mistral orientado a agentes y código, debe validarse la salida antes de acciones con efectos secundarios, especialmente en tool calling.
- Licencia: mistral-5-ecosystem-open-weight-license, licencia "other" con condiciones recogidas en LICENSE.md; es necesario revisar el texto completo antes de uso comercial.
- Compatibilidad restringida a MTPLX 3.2 o superior y macOS 14 o superior; las APIs expuestas son las de OpenAI y Anthropic, lo que limita la integración con otros formatos de servidor.
- Con 64 GB de memoria, la lectura parcial de expertos desde el SSD implica penalización de velocidad (aproximadamente 75 %) y un límite de contexto de 270.336 tokens, muy inferior al millón del modelo completo.

## Enlaces

- Hugging Face: https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Optimized-Speed-FP16
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Paquete Bare Speed FP16: https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Bare-Speed-FP16
- Paquete Optimized Quality FP16: https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Optimized-Quality-FP16
- Paquete Optimized Speed (M3/M4/M5): https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Optimized-Speed
- Paquete Bare Speed (M3/M4/M5): https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Bare-Speed
- Paquete Optimized Quality (M3/M4/M5): https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Optimized-Quality
- Motor MTPLX: https://mtplx.com
- Licencia: LICENSE.md en el repositorio de Hugging Face
