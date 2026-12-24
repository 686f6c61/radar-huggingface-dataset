# Renesas/InternVL3-1B-GGUF

## Resumen

InternVL3-1B-GGUF de Renesas es un paquete de integración y referencia para ejecutar el modelo visión-lenguaje OpenGVLab/InternVL3-1B sobre la NPU NPX6 del SoC Renesas R-Car X5H mediante NPX_Toolkit, un fork de llama.cpp con backend de NPU. El repositorio no contiene pesos propios: enlaza el GGUF FP16 publicado por mradermacher en un commit concreto y un mmproj F16 para el codificador visual, ambos verificados con SHA-256.

Resuelve el problema de desplegar un modelo multimodal de 1B parámetros en hardware embebido automovilístico con aceleración NPU, ofreciendo una ruta reproducible (comandos, cuantización W8A8 al cargar, benchmark con llama-bench) y métricas medidas sobre la placa. Es relevante ahora porque habilita inferencia de imagen-texto en un SoC de automoción con tasas de 37,5 tok/s en decodificación FP16 y 50,8 tok/s en W8A8 sobre una instancia de 12 núcleos a 1066 MHz.

El modelo subyacente es un VLM de ~1B parámetros con ventana de contexto configurable hasta 4096 tokens en los ejemplos de uso. La licencia es Apache 2.0 y los idiomas soportados no están detallados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM (transformador multimodal: modelo de lenguaje + codificador visual mmproj) |
| Parámetros totales | ~1B (según nombre del modelo base InternVL3-1B; desglose no disponible) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en los ejemplos de ejecución; máximo del modelo base no disponible |
| Tipos de cuantización | FP16 (GGUF F16) y W8A8 (cuantización en carga con `NPX_W8A8=1`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`.f16.gguf`) + mmproj F16 para el codificador visual |

## Arquitectura y entrenamiento

El repositorio empaqueta InternVL3-1B de OpenGVLab, un modelo visión-lenguaje que combina un codificador visual (mmproj) con un modelo de lenguaje de aproximadamente 1000 millones de parámetros. La ejecución se realiza con NPX_Toolkit, un port de llama.cpp con backend para la NPU NPX6 del R-Car X5H, que soporta llama-cli, llama-server con API compatible con OpenAI, llama-bench y llama-mtmd-cli para entrada multimodal.

No se proporcionan detalles específicos sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no aparecen en la información disponible. La innovación técnica destacable del paquete es la cuantización W8A8 aplicada en el momento de la carga sobre el archivo FP16, sin necesidad de distribuir pesos cuantizados separados, además de métricas de fidelidad frente a CPU en F32 (KL divergence 0,0001 en FP16 y 0,013 en W8A8, con 99,6 % y 95,8 % de coincidencia en el token top respectivamente).

## Capacidades

- Descripción y entendimiento de imágenes mediante codificador visual mmproj (pipeline image-text-to-text).
- Generación de texto multimodal condicionada a imagen y prompt.
- Servidor HTTP con API compatible con OpenAI (llama-server) para integración en aplicaciones.
- Ejecución acelerada en NPU NPX6 (12 núcleos, 1066 MHz) con backend dedicado.
- Modo de cuantización W8A8 activable en carga para mayor velocidad a costa de precisión.
- Soporte de cuantización FP16 y W8A8 con métricas de fidelidad documentadas.
- Capacidades de tool calling, agentes o razonamiento multi-paso: no disponibles en la información proporcionada.

## Casos de uso

- **Sistemas de visión en vehículo**: describir fotogramas de cámaras a bordo usando el R-Car X5H y su NPU, con 37,5 tok/s FP16 suficientes para respuestas cortas en tiempo real.
- **Asistencia a conductores con contexto visual**: procesar imágenes de cabina o exteriores con hasta 4096 tokens de contexto para mantener instrucciones y preguntas anteriores en la sesión.
- **Análisis de documentos en borde**: pasar imágenes de tickets, etiquetas o formularios al modelo y obtener resúmenes en texto, desplegando llama-server con API OpenAI-compatible en la placa.
- **Control de calidad industrial en línea de producción**: clasificar y describir defectos sobre imágenes capturadas en fábrica usando W8A8 para llegar a 50,8 tok/s de decodificación.
- **Integración en dashboards y sistemas de monitorización**: consultar el Renesas AI Dashboard y comparar este modelo con otros del catálogo en el mismo hardware.
- **Prototipado de aplicaciones multimodales embebidas**: usar llama-bench y llama-mtmd-cli para validar latencia (prefill 2620 tok/s con prompt de 512 tokens) antes de integrar en producción.
- **Aplicaciones de accesibilidad**: generar descripciones de escenas para usuarios con discapacidad visual en dispositivos con el SoC R-Car X5H.

## Benchmarks y rendimiento

Rendimiento medido en una instancia de NPU NPX6 (12 núcleos, 1066 MHz), batch 1:

| SDK | Precisión | Decodificación (tok/s) | Prefill prompt 512 (tok/s) | KL divergence vs CPU F32 | Mismo token top |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 37,5 | 2620 | 0,0001 | 99,6 % |
| NPX_Toolkit 1.0-rc5 | W8A8 | 50,8 | 2337 | 0,013 | 95,8 % |

Con 2048 tokens ya en caché: FP16 prefill 1454 tok/s y decodificación 26,8 tok/s; W8A8 prefill 1383 tok/s y decodificación 33,1 tok/s. Medido con `llama-bench` (pp512, tg64) y `llama-perplexity --kl-divergence` (6 x 256 tokens).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **Hardware objetivo principal**: SoC Renesas R-Car X5H con NPU NPX6 (12 núcleos a 1066 MHz).
- **Memoria reservada para la NPU en los ejemplos**: `NPX_MEMORY_MB=18432` (18 GB).
- **VRAM/VRAM equivalente para inferencia**: no disponible explícitamente; el archivo FP16 de un modelo de ~1B ronda los 2 GB en pesos, más el mmproj y el pico de KV cache hasta 4096 tokens según los ejemplos, pero no se documenta un valor oficial.
- **GPU recomendadas**: no aplicable; el paquete está orientado a la NPU NPX6 del R-Car X5H. No se detallan GPUs compatibles.
- **Consumer GPU**: no disponible; no se indica compatibilidad con GPU de consumo.
- **Opciones de despliegue**: NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`), con llama-cli, llama-server (API OpenAI-compatible), llama-mtmd-cli y llama-bench. Requiere xOS v4.32 y el driver NPU cargado.
- **Latencia y throughput**: ver tabla de benchmarks (37,5–50,8 tok/s decodificación; 2337–2620 tok/s prefill con 512 tokens; 26,8–33,1 tok/s decodificación con 2048 tokens en caché).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/InternVL3-1B-GGUF (este) | ~1B | 4096 en ejemplos | 37,5 tok/s FP16 / 50,8 W8A8 en NPX6 | Apache 2.0 | Repositorio de referencia + SDK en portal seguro |
| OpenGVLab/InternVL3-1B | ~1B | no disponible aquí | no disponible en esta ficha | Apache 2.0 | Hugging Face público |
| Otros VLM ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar con el modelo base upstream OpenGVLab/InternVL3-1B, que es el mismo modelo sin el empaquetado GGUF ni la integración NPU. Para otros modelos comparables, el autor remite al Renesas AI Dashboard.

## Limitaciones y advertencias

- **Sin pesos en el repositorio**: este repo no contiene archivos de pesos; hay que descargar el GGUF FP16 y el mmproj desde `mradermacher/InternVL3-1B-GGUF` en el commit `1e8e6fd` y verificar los SHA-256.
- **Dependencia de acceso restringido**: el SDK `npx-llm-b001-1.0-rc5.tgz` se obtiene desde el portal seguro de Renesas con login myRenesas, no es de descarga pública abierta.
- **Hardware específico**: el rendimiento documentado corresponde a la NPU NPX6 del R-Car X5H; su extrapolación a otros entornos no está justificada en la información disponible.
- **Pérdida de precisión con W8A8**: KL divergence de 0,013 y 95,8 % de coincidencia en token top frente a FP16 (0,0001 y 99,6 %); evaluar tolerancia en aplicaciones sensibles.
- **Idiomas no documentados**: no se especifica la cobertura multilingüe del modelo base en esta ficha.
- **Contexto limitado**: los ejemplos usan 4096 tokens; no se documenta un máximo mayor.
- **Riesgo de alucinación**: propio de modelos VLM de ~1B parámetros; no se proporcionan evaluaciones de fidelidad factual ni de sesgos.
- **Sesgos conocidos**: no disponibles en la información proporcionada.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base OpenGVLab/InternVL3-1B (también Apache 2.0 según la model card).

## Enlaces

- Repositorio Hugging Face del paquete: https://huggingface.co/Renesas/InternVL3-1B-GGUF
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3-1B
- GGUF FP16 (commit verificado): https://huggingface.co/mradermacher/InternVL3-1B-GGUF/blob/1e8e6fd47cb81059602789a89054879ed6aa5ae3/InternVL3-1B.f16.gguf
- Mmproj F16 (commit verificado): https://huggingface.co/mradermacher/InternVL3-1B-GGUF/blob/1e8e6fd47cb81059602789a89054879ed6aa5ae3/InternVL3-1B.mmproj-f16.gguf
- Portal seguro de Renesas (SDK NPX_Toolkit): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
