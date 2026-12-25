# Renesas/Gemma-2-9B-it-GGUF

## Resumen

`Renesas/Gemma-2-9B-it-GGUF` es una redistribución en formato GGUF de `google/gemma-2-9b-it`, preparada por Renesas para ejecutar el modelo sobre la NPU NPX6 del SoC R-Car X5H mediante su SDK NPX_Toolkit (un fork de llama.cpp con backend de NPU). No es un modelo nuevo: los pesos son una conversión directa de los pesos originales de Google con `convert_hf_to_gguf.py` de llama.cpp, sin modificaciones posteriores.

El repositorio interesa porque documenta y publica los datos de rendimiento medidos en hardware de automoción y embebido: una instancia NPX6 (12 núcleos a 1066 MHz), con cuantización W8A8 en formato Q8_0 con escala por fila, alcanza 5,07 tokens/s en decodificación y 44,8 tokens/s en prefill con un prompt de 512 tokens, con una divergencia KL de 0,0088 frente a la CPU en F32. Es un caso poco habitual de ficha técnica de inferencia en NPU fuera del ecosistema de GPUs de escritorio.

El modelo base tiene 9.241.705.984 parámetros y una ventana de contexto nativa de 8.192 tokens (ampliable a 8.192 en la variante original; en esta ficha las cifras de contexto de referencia son las de Gemma 2 9B it). La licencia aplicable es Gemma Terms of Use y el modelo original está gated en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: google/gemma-2-9b-it), con atención alternando local y global y logit soft-capping |
| Parametros totales | 9.241.705.984 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en el modelo base; el ejemplo de despliegue de Renesas usa `-c 4096` |
| Tipos de cuantizacion | F16 (GGUF); Q8_0 con escala por fila (W8A8), generada con `llama-quantize --q8-0-row-scale` |
| Idiomas soportados | no disponible en los metadatos del Hub (el modelo base Gemma 2 9B it declara soporte multilingüe en su ficha original) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (`fp16/Gemma-2-9B-it-F16.gguf`, aproximadamente 18,5 GB en el repo) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 2 9B instruct: un transformer decoder-only con normalización por RMSNorm, alternancia de capas de atención local y global y *logit soft-capping*. No hay detalles de entrenamiento adicionales en la información disponible: Renesas no redistribuye la receta de entrenamiento, los datos de preentrenamiento, ni si hubo RLHF o DPO, porque el modelo es únicamente una conversión de formato de los pesos de Google.

La aportación técnica de este repositorio es el camino de cuantización y despliegue. El archivo FP16 no cabe en memoria de la NPU NPX6, por lo que el flujo de trabajo medido convierte el GGUF a Q8_0 con escala por fila (`--q8-0-row-scale --tensor-type ffn_down=f16`), manteniendo las capas `ffn_down` en F16. La ejecución se hace con `NPX_MEMORY_MB=18432 NPX_W8A8=1`, con KV cache en F16 (`-at f16`) y flash attention activada (`-fa on`). La divergencia KL frente a la CPU en F32 se midió con `llama-perplexity --kl-divergence` sobre 6 secuencias de 256 tokens, y la coincidencia de top-1 token fue del 97,1%.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Instrucciones multi-turno en formato chat, con plantilla de turnos de Gemma 2.
- Razonamiento, código y matemáticas en el nivel propio de Gemma 2 9B it (no hay resultados de benchmarks en este repositorio).
- Capacidades multilingües del modelo base; la lista explícita de idiomas no está detallada en los metadatos de este repositorio.
- Exportación de servidor con API compatible con OpenAI (`llama-server` del SDK NPX_Toolkit).
- Gestión de contexto largo con `-c 4096` en el ejemplo documentado y 8.192 tokens en el modelo base.
- No hay soporte de visión, audio ni *thinking mode* en este modelo.

## Casos de uso

- Inferencia en SoC de automoción: ejecutar un modelo de lenguaje instruido dentro del propio vehículo sobre la NPU NPX6 del R-Car X5H, sin GPU ni conexión a la nube, con 5,07 tokens/s en decodificación con batch 1.
- Asistente de habitáculo con respuestas breves: con 44,8 tokens/s de prefill para 512 tokens, la latencia de lectura del prompt es lo suficientemente baja para turnos cortos de asistente de voz/chat en salpicadero.
- Validación de precisión en entorno embebido: usar la divergencia KL (0,0088) y la coincidencia de top-1 (97,1%) documentadas para comprobar que una cuantización W8A8 propia mantiene el comportamiento del modelo en F32.
- Servicio local con API compatible con OpenAI: levantar `llama-server` del NPX_Toolkit dentro del sistema operativo xOS v4.32 y exponer el modelo a aplicaciones del vehículo sin dependencias externas.
- Agente de razonamiento de contexto moderado en el borde: con 4.096 tokens de contexto configurados, encadenar consultas sobre manuales de servicio o registros de diagnóstico del vehículo.
- Pruebas de reproducibilidad de binarios: el repositorio publica SHA-256 tanto del GGUF F16 como del Q8_0 generado, lo que permite auditar en producción que los pesos desplegados son exactamente los medidos por el fabricante.
- Integración en pipelines de CI industrial: automatizar la cuantización con `llama-quantize` y la verificación de hashes como paso previo a la firma y despliegue en la unidad.

## Benchmarks y rendimiento

Rendimiento medido por Renesas en una instancia NPX6 (12 núcleos, 1066 MHz), batch 1, con `llama-bench`:

| Configuracion | Precision | Decode (tok/s) | Prefill 512 tokens (tok/s) | KL vs CPU F32 | Top token igual |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | W8A8 | 5,07 | 44,8 | 0,0088 | 97,1 % |
| Con 2048 tokens en cache | W8A8 | 1,97 | 4,52 | no disponible | no disponible |

No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad publicados en la información disponible. FP16 no se ofrece en la NPU para este modelo porque sus pesos no caben en la memoria de NPX.

## Requisitos de hardware

- HW objetivo documentado: SoC Renesas R-Car X5H con una instancia de NPU NPX6 de 12 núcleos a 1066 MHz, con xOS v4.32 y el driver de la NPU cargado.
- Memoria NPU: el ejemplo usa `NPX_MEMORY_MB=18432` (18 GiB) para el archivo Q8_0.
- El GGUF F16 pesa aproximadamente 18,5 GB en el repositorio; FP16 no es viable en la NPU por capacidad de memoria.
- No hay datos de VRAM para GPUs de escritorio en la información disponible; el modelo podría ejecutarse con llama.cpp estándar, pero Renesas no publica mediciones de ese caso.
- No se recomienda ninguna GPU concreta: no disponible.
- Opciones de despliegue: NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`, obtenido del portal seguro de Renesas con login de myRenesas), con `llama-cli`, `llama-server` (API compatible con OpenAI), `llama-bench` y `llama-quantize`.
- Latencia y throughput: decodificación de 5,07 tok/s y prefill de 44,8 tok/s con prompt de 512 tokens; con 2048 tokens ya en caché, el prefill cae a 4,52 tok/s y la decodificación a 1,97 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/Gemma-2-9B-it-GGUF | 9,24 B | 8.192 tokens (modelo base) | 5,07 tok/s decode y 44,8 tok/s prefill en NPX6 W8A8; KL 0,0088 | Gemma Terms of Use | Hugging Face, 159 descargas |
| google/gemma-2-9b-it | 9,24 B | 8.192 tokens | Resultados completos publicados por Google; no disponibles en esta ficha | Gemma Terms of Use | Hugging Face, gated |
| Otras conversiones GGUF de Gemma 2 9B it | 9,24 B | 8.192 tokens | Depende del backend (llama.cpp en CPU/GPU); no disponible | Gemma Terms of Use | Múltiples repositorios en el Hub |

## Limitaciones y advertencias

- Licencia Gemma Terms of Use: el uso comercial está sujeto a esas condiciones y a la política de uso prohibido de Google.
- El modelo original es gated: hay que aceptar los términos en la página de `google/gemma-2-9b-it` antes de usar los archivos, y esas condiciones se aplican también a esta redistribución.
- El SDK NPX_Toolkit se distribuye a través del portal seguro de myRenesas, con login, y se probó únicamente en R-Car X5H con xOS v4.32.
- El rendimiento es muy bajo en términos absolutos (5 tokens/s de decodificación, 1,97 tok/s con caché de 2048 tokens): no es apto para generación larga en tiempo real.
- FP16 no cabe en memoria de la NPU; se depende de una cuantización Q8_0 con escala por fila generada manualmente y verificada por hash.
- Riesgo de alucinación propio de un 9B instruct; no hay evaluación de calidad ni de sesgos publicada para este empaquetado.
- Los metadatos del Hub no listan idiomas soportados; conviene validar el comportamiento multilingüe antes de asumirlo en producción.
- El repositorio fija una revisión concreta (`4b4a85bd36c92b13b2f9bd22ef51b4ce204a32be`) para las mediciones; otras revisiones pueden no corresponderse con los hashes publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Renesas/Gemma-2-9B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Portal seguro de Renesas (Gen5 R-Car X5x SW AI): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Dashboard comparativo de modelos de Renesas: https://huggingface.co/spaces/Renesas/AI-Dashboard
