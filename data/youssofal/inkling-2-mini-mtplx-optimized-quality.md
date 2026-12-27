# Youssofal/Inkling-2-Mini-MTPLX-Optimized-Quality

## Resumen

Inkling-2-Mini-MTPLX-Optimized-Quality es un empaquetado para Apple Silicon del modelo Inkling 2 Mini de Thinking Machines Lab, preparado por el usuario Youssofal para ejecutarse con la librería MTPLX. El modelo base es un Mixture-of-Experts de 26.400 millones de parámetros totales, de los cuales 3.400 millones se activan por token, con cabeza de borrador propia y ventana de contexto de hasta 1.048.576 tokens. El pack incluye visión y pesa 20,19 GB.

El pack conserva los pesos oficiales sin recuantizar: los expertos mantienen su formato original de 4 bits con las últimas cuatro capas en 8 bits, mientras que la atención, la salida y la tabla de vocabulario se almacenan en 16 bits. Está orientado a coding, agentes y comprensión de imágenes, con soporte de tool calling.

Su relevancia radica en que MTPLX es el proyecto que llevó la predicción multi-token (MTP) a Mac, y este empaquetado permite lanzar el modelo mediante un servidor local compatible con las APIs de OpenAI y Anthropic, integrándolo en herramientas de desarrollo como Claude Code, Codex, OpenCode, Pi o Hermes sobre Macs con M3, M4 y M5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer, con cabeza de predicción multi-token (MTP) |
| Parametros totales | 26.400 millones |
| Parametros activos | 3.400 millones por token |
| Longitud de contexto | Hasta 1.048.576 tokens; máximo efectivo según memoria: 65.536 (32 GB), 143.360 (36 GB), 331.776 (48 GB), 647.168 (64 GB), 1.048.576 (96 GB o más) |
| Tipos de cuantizacion | Expertos 4-bit, últimas 4 capas 8-bit, atención, salida y tabla de vocabulario en 16-bit (pesos oficiales); el ecosistema lifera formatos NVFP4 y MXFP8 en otros packs |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería mtplx, orientada a MLX en Apple Silicon) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 26,4 mil millones de parámetros con 3,4 mil millones activos por token. Incluye una cabeza de borrador propia para decodificación especulativa mediante predicción multi-token (MTP), innovación que MTPLX traslada a macOS. La ventana de contexto declarada alcanza 1.048.576 tokens, aunque el límite práctico depende de la memoria del equipo. El modelo es multimodal de tipo image-text-to-text, por lo que acepta entradas de imagen y texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF o DPO. El pack Optimized Quality no reentrena ni modifica el modelo: utiliza los pesos oficiales de Thinking Machines con la distribución de precisión original (expertos en 4 bits, últimas cuatro capas en 8 bits, atención, salida y vocabulario en 16 bits). En la model card se documenta que otros packs de la misma familia fueron ajustados tras una medición del 22 de noviembre de 2026, e incluso la atención y la salida de Bare Speed y Optimized Speed se ajustaron posteriormente.

## Capacidades

- Generación de texto y conversación, con el muestreo oficial por defecto de Thinking Machines: temperatura 1,0, sin top-p ni top-k.
- Programación y desarrollo de código, con soporte declarado para asistentes de código como Claude Code, Codex, OpenCode, Pi y Hermes.
- Uso de herramientas y function calling.
- Flujos de agentes y razonamiento de varios pasos.
- Comprensión de imágenes junto con texto (pipeline image-text-to-text).
- Decodificación acelerada con predicción multi-token (MTP) mediante MTPLX.
- Exposición local de APIs compatibles con OpenAI y Anthropic en 127.0.0.1:8000.

## Casos de uso

- Asistente de programación local en un Mac: el modelo se integra con Claude Code, Codex, OpenCode, Pi o Hermes mediante `mtplx start`, y su decodificación MTP ofrece una velocidad de hasta 103,8 tok/s en un M5 Max, suficiente para refactorización interactiva y edición asistida sin salir del equipo.
- Agente autónomo con ventana de contexto extensa: con 48 GB de memoria puede sostener conversaciones de hasta 331.776 tokens, útil para explorar repositorios completos o mantener el estado de tareas largas con múltiples pasos e invocaciones de herramientas.
- Atención al cliente con contexto largo: la ventana escalable permite resumir historiales extensos o mantener un hilo de conversación multi-turno con varios miles de tokens manteniendo coherencia.
- Automatización de reasoning multimodal: al aceptar imágenes y texto, sirve para analizar capturas, diagramas o documentación escaneada y responder consultas técnicas.
- Servidor local compatible con APIs de OpenAI y Anthropic: con `mtplx serve` se puede sustituir un endpoint en la nube en herramientas internas sin tocar el código cliente.
- Análisis de documentos jurídicos o técnicos extensos: con 647.168 tokens de conversación en 64 GB de memoria el modelo puede memorizar contratos, artículos o manuales completos y responder sobre ellos in-context.
- Generación de código en entornos con requisitos de privacidad: al ejecutarse en Apple Silicon sin red, la empresa mantiene los datos en local y puede integrarlo en pipelines internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

Sí se documentan métricas de rendimiento y fidelidad del pack:

| Prueba (MTPLX 2.13, M5 Max, 128 GB) | Resultado |
|---|---:|
| Velocidad de decodificación, pico (primeros 32 tokens) | 103,8 tok/s |
| Primer token de un prompt de 4.142 tokens (media de dos ejecuciones) | 1,84 s (lectura a 2.257 tok/s) |
| Ruta de código de M3/M4 forzada en el mismo M5 Max | 79,7 tok/s |

Fidelidad frente a los pesos oficiales (256 posiciones tras un prompt de 4.142 tokens):

| Pack | Descarga | Expertos | Atención/salida/vocab | KL medio | Top-1 igual |
|---|---:|---|---|---:|---:|
| Bare Speed | 16,02 GB | 4-bit (NVFP4) | 4-bit | 0,0297 | 93,4 % |
| Optimized Speed | 17,24 GB | 4-bit (NVFP4), una capa 8-bit (MXFP8) | 8-bit | 0,0195 | 96,5 % |
| Optimized Quality | 20,19 GB | como se publicó: 4-bit, últimas 4 capas 8-bit | 16-bit | Pesos oficiales (referencia) | — |

## Requisitos de hardware

- Inferencia en Mac con Apple Silicon: 36 GB de memoria o más para uso cómodo; 32 GB como ajuste justo; 24 GB es un ajuste muy apretado.
- Chips compatibles: M3, M4 y M5 (se mencionan M5 Max y M5 Ultra en la documentación); para M1 y M2 existen packs FP16 equivalentes.
- No está pensado para GPUs convencionales NVIDIA/AMD: la librería es mtplx sobre MLX y macOS 14 o superior.
- Opciones de despliegue: `mtplx start <cliente> --model ...` para Claude Code, Codex, OpenCode, Pi o Hermes; `mtplx serve --model ...` para exponer las APIs de OpenAI y Anthropic en 127.0.0.1:8000; `pip install mtplx` o instalación con Homebrew.
- Versión recomendada de MTPLX: 2.13 o superior; en M1 a M4 mejor 3.2 porque las versiones 3.0 y 3.1 podían leer ligeramente mal el prompt.
- Latencia y throughput documentados: 103,8 tok/s pico y 1,84 s hasta el primer token con un prompt de 4.142 tokens en M5 Max.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-MTPLX-Optimized-Quality (este pack) | 26,4 B totales, 3,4 B activos | Hasta 1.048.576 tokens (limitado por memoria) | Apache 2.0 | Hugging Face; requiere Apple Silicon con MTPLX |
| Inkling-2-Mini-MTPLX-Bare-Speed | Mismo modelo base | Igual que este pack | Apache 2.0 | 16,02 GB, menor fidelidad (KL 0,0297, 93,4 % top-1) |
| Inkling-2-Mini-MTPLX-Optimized-Speed | Mismo modelo base | Igual que este pack | Apache 2.0 | 17,24 GB, fidelidad intermedia (KL 0,0195, 96,5 % top-1) |
| Qwen 4 35B-A3B (mencionado en la model card como sugerencia para 36 GB o más) | No disponible | No disponible | No disponible | Recomendado por MTPLX antes que Inkling en equipos desde 36 GB |
| Qwen 3.5 9B (sugerencia para equipos de 16 o 18 GB) | 9 B (según nombre) | No disponible | No disponible | Disponible en HF bajo el mismo autor |

## Limitaciones y advertencias

- El fabricante del pack no ha vuelto a medir el rendimiento desde la versión 2.13, por lo que las cifras de velocidad podrían no reflejar MTPLX actual.
- La ventana de contexto real depende de la memoria del equipo; aunque el modelo contiene hasta 1.048.576 tokens, con 32 GB el límite práctico documentado es 65.536.
- Depende estrictamente de Apple Silicon y macOS 14; no es usable en GPUs NVIDIA ni en Linux.
- Requiere MTPLX 2.13 o superior; en M1-M4 se recomienda 3.2 por un fallo de lectura de prompt en 3.0 y 3.1.
- No se han publicado benchmarks de calidad estándar (MMLU, HumanEval, etc.) ni información sobre sesgos o riesgo de alucinación.
- Licencia Apache 2.0 del modelo base: permite uso comercial, pero conviene verificar la atribución de Thinking Machines y cumplir los términos de la licencia.
- El pack Optimized Quality no ha sido re-cuantizado ni ajustado, por lo que la fidelidad frente a los pesos oficiales es por definición la referencia.
- Los datos de idiomas no están disponibles; tampoco se documenta explícitamente el idioma predominante del entrenamiento.

## Enlaces

- Hugging Face (este pack): https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Quality
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Packs hermanos: [Bare Speed](https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed), [Optimized Speed](https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed), [Bare Speed FP16](https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed-FP16), [Optimized Speed FP16](https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed-FP16), [Optimized Quality FP16](https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Quality-FP16)
- Modelos alternativos sugeridos: [MiMo V2.6 Qwen 9B](https://huggingface.co/Youssofal/MiMo-V2.6-Qwen-9B-MTPLX-Optimized-Speed), [Qwen 3.5 9B FP16](https://huggingface.co/Youssofal/Qwen3.5-9B-MTPLX-Optimized-Speed-FP16), [Qwen 4 35B-A3B](https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed)
- Proyecto MTPLX: https://mtplx.com
- Ficha del modelo en MTPLX: https://mtplx.com/models/inkling-2-mini/
- Comparativa de MTPLX: https://mtplx.com/compare/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
