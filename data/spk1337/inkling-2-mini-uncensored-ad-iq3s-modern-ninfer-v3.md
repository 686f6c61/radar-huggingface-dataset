# SPK1337/Inkling-2-Mini-Uncensored-AD-IQ3S-Modern-NInfer-v3

## Resumen

Inkling-2-Mini-Uncensored-AD-IQ3S-Modern-NInfer-v3 es una conversión nativa al formato NInfer v3 del modelo Inkling-2-Mini de Thinking Machines, en su variante sin censura y cuantizada en AD-IQ3_S por AtomicChat. El artefacto lo publica SPK1337 y está empaquetado específicamente para inferencia local en GPU RTX 4090 (arquitectura sm89) bajo Windows, con soporte de visión, decodificación especulativa (DFlash2 y DSpark) y API compatible con OpenAI.

El modelo resuelve el problema de ejecutar un LLM multimodal de contexto largo en una GPU de consumo de 24 GB, incorporando un proyector de visión en Q8 y componentes de borrador para acelerar la decodificación. El artefacto ocupa 13,90 GiB (14.922.531.840 bytes) e incluye texto, visión, DFlash2 y DSpark en un único fichero `.ninfer`.

Es relevante ahora porque demuestra que es viable el uso de agentes de código con contexto de hasta 163.047 tokens en hardware de consumo, con tasas de decodificación de 267,70 tok/s en cargas locales de codificación agéntica, aunque las mediciones son sintéticas y no equivalen a benchmarks estándar como SWE-bench o HumanEval.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Inkling-2-Mini de Thinking Machines; el artefacto es una conversión NInfer v3 con componentes de texto, visión, DFlash2 y DSpark) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | 196.608 tokens configurados en las pruebas; contexto probado de 163.047 tokens de prompt |
| Tipos de cuantización | AD-IQ3_S (premerged de AtomicChat); proyector de visión en Q8; KV cache en RK8V4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (metadatos de la fuente; el proyector de visión no declara licencia separada) |
| Formato de pesos | `.ninfer` (formato nativo NInfer v3) |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado desde cero, sino una conversión nativa y empaquetado de componentes sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Los pesos provienen del GGUF premerged AD-IQ3_S de AtomicChat, sin adaptador Rank-1 aplicado en tiempo de ejecución (el autor indica explícitamente que no es GSQ-RCO y que es una alternativa distinta al modelo GSQ-RCO Rank-1). No se aplica entrenamiento nuevo: los cambios son de conversión y empaquetado.

La arquitectura subyacente del modelo base (transformer, MoE, híbrido, etc.) no está detallada en la información disponible. El artefacto incorpora un proyector de visión en Q8 procedente de ggml-org, un componente de decodificación especulativa DFlash2 procedente de incoai y un componente DSpark procedente de Unsloth. El runtime NInfer v3 (versión probada v0.1.8, revisión de código `71b5582bc7b80edf362fa0d2dc605ca980c927d1`) gestiona la residencia de expertos en dispositivo y la caché KV en formato RK8V4.

## Capacidades

- Generación de texto y razonamiento conversacional.
- Generación de código y tareas de programación agéntica (operaciones de fichero y pruebas funcionales en repositorios sintéticos locales).
- Soporte de tool calling / function calling (946 llamadas registradas con cero errores en una ejecución de 15 minutos).
- Capacidades de visión: pipeline `image-text-to-text` con proyector de visión en Q8; la precisión de visión no está cualificada por separado.
- Contexto largo: hasta 163.047 tokens de prompt probados con 1.024 tokens generados.
- Decodificación especulativa con dos borradores alternativos (DFlash2 y DSpark), no combinables entre sí.
- Salida estructurada (`--structured-output`).
- API compatible con OpenAI en `http://127.0.0.1:8080/v1`.
- Variante "Uncensored" identificada por el modelo fuente; no es garantía de comportamiento de rechazo.

## Casos de uso

- Agente de código local en RTX 4090: el modelo puede ejecutar bucles de operaciones sobre ficheros y pruebas funcionales con contexto de 196.608 tokens, alcanzando 267,70 tok/s de decodificación con DFlash2 K7 fijo en cargas sintéticas locales.
- Asistente de programación en Windows sin conexión a la nube: el runtime NInfer v3 y el artefacto `.ninfer` permiten servir el modelo en localhost con API compatible con OpenAI, evitando enviar código a servicios externos.
- Análisis de repositorios largos: con 163.047 tokens de prompt probados y prefill de 4.489,69 tok/s a esa longitud, es adecuado para tareas que requieren ingerir grandes volúmenes de código o documentación.
- Atención al cliente o asistencia multimodal: el pipeline `image-text-to-text` con proyector de visión Q8 permite procesar imágenes junto con texto, aunque la precisión de visión no está cualificada en esta publicación.
- Integración en pipelines con salida estructurada: la opción `--structured-output` facilita generar respuestas en JSON u otros formatos para consumo programático.
- Evaluación de decodificación especulativa: los perfiles DFlash2 K7 y DSpark K3 permiten comparar tasas de aceptación de borrador (62,65% en DFlash2 K7 fijo) y throughput en hardware de consumo.
- Prototipado de agentes con tool calling: las 946 llamadas de herramienta sin errores en una ejecución de 15 minutos indican estabilidad operativa en bucles de herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, SWE-bench) en la información disponible. El autor indica explícitamente que HumanEval, la comparación A/B emparejada con Rank-1, el contexto de 256K y la cualificación de precisión de visión no se han establecido para este artefacto.

Mediciones locales de carga sintética (no equivalentes a benchmarks estándar):

| Perfil | Resueltas en 900 s | Decode tok/s |
|---|---:|---:|
| DFlash2 K7 fijo | 115/115 | 267,70 |
| DSpark K3 fijo | 105/105 | 235,03 |
| DFlash2 K7 adaptativo | 105/105 | 236,54 |
| DSpark K3 adaptativo | 105/105 | 233,50 |
| Sin borrador | 69/69 | 133,50 |

| Tokens de prompt reales | DFlash2 K7 decode tok/s | DSpark K3 decode tok/s | DFlash2 prefill tok/s |
|---:|---:|---:|---:|
| 60 | 250,91 | 230,62 | 1.226,39 |
| 34.497 | 187,50 | 193,10 | 6.670,76 |
| 163.047 | 162,05 | 148,82 | 4.489,69 |

En una criba separada de seis tareas agénticas, DFlash2 K7 fijo resolvió 6/6 en 38,91 segundos con 274,90 tok/s de decodificación.

## Requisitos de hardware

- VRAM estimada: el artefacto ocupa 13,90 GiB en disco; el propio autor advierte que el tamaño de fichero no es la VRAM pico. Con contexto de 8.192 tokens y KV cache RK8V4, el consumo cabe en una RTX 4090 de 24 GB según la configuración de inicio recomendada.
- GPU recomendadas: RTX 4090 24 GB (sm89) es la GPU objetivo y probada. No se han documentado pruebas en A100, H100 u otras GPU.
- GPU de consumo: sí, cabe en RTX 4090. No se ha verificado en tarjetas con menos VRAM.
- Opciones de despliegue: runtime NInfer v3 (v0.1.8) en Windows, con `ninfer-serve.exe` y API compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.ninfer`.
- Latencia y throughput: hasta 274,90 tok/s de decodificación en criba de seis tareas; 267,70 tok/s en ejecución de 15 minutos; prefill de 1.226,39 tok/s a 60 tokens de prompt y 4.489,69 tok/s a 163.047 tokens.
- Configuración de inicio conservadora: `--max-context 8192 --kv-dtype rk8v4 --expert-residency device --max-concurrency 1 --prefill-chunk 2048 --vision --structured-output --spec dflash2 --draft-tokens 7 --draft-min-p 0.5 --ngram-draft-tokens 0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-AD-IQ3S-Modern-NInfer-v3 (este) | No disponible | 196.608 configurados; 163.047 probados | 267,70 tok/s decode (DFlash2 K7 fijo, carga sintética local) | Apache-2.0 | Hugging Face, formato `.ninfer`, runtime NInfer v3 |
| Inkling-2-Mini-Uncensored-GSQ-RCO-IQ3_S-NInfer-v3 | No disponible | No disponible | No disponible (comparación A/B no establecida) | Apache-2.0 (según fuente) | Hugging Face, mismo autor |
| thinkingmachines/Inkling-2-Mini (base) | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face |
| AtomicChat/Inkling-2-Mini-Uncensored-GGUF (AD-IQ3_S) | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face, formato GGUF |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no cuantificado; el autor recomienda probar el código generado en un entorno aislado (sandbox).
- Limitaciones de contexto: el contexto de 256K no está establecido; las mediciones de longitud de prompt establecen throughput de servicio, no precisión de recuperación ni razonamiento de contexto largo.
- Limitaciones de idioma: los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache-2.0 según los metadatos de la fuente; el proyector de visión no declara licencia separada. Deben conservarse los avisos de copyright y NOTICE de las fuentes upstream.
- El término "Uncensored" identifica al modelo fuente y no garantiza comportamiento de rechazo.
- Las mediciones son cargas locales sintéticas con familias de tareas repetidas, no problemas únicos de benchmark; no establecen superioridad sobre la variante Rank-1.
- El runtime probado es NInfer v0.1.8 en Windows con RTX 4090; no hay verificación en Linux, otras GPU ni otros runtimes.
- La precisión de visión no está cualificada por separado.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, SWE-bench).
- La API debe enlazarse a localhost salvo que existan controles de acceso adecuados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SPK1337/Inkling-2-Mini-Uncensored-AD-IQ3S-Modern-NInfer-v3
- Descarga directa del artefacto: https://huggingface.co/SPK1337/Inkling-2-Mini-Uncensored-AD-IQ3S-Modern-NInfer-v3/resolve/main/Inkling-2-Mini-Uncensored-AD-IQ3S-Vision-DSpark-DFlash2-ninfer-v3.ninfer
- Runtime NInfer RTX 4090 v0.1.8: https://github.com/spk-c/ninfer-all-rtx4090/releases/tag/rtx4090-v0.1.8
- Proyecto NInfer: https://github.com/spk-c/ninfer-all-rtx4090
- Catálogo de modelos: https://spk-c.github.io/ninfer-all-rtx4090/models.html
- Guía de KV cache y checkpoints: https://spk-c.github.io/ninfer-all-rtx4090/kv-cache.html
- Guía de configuración de agentes de código locales: https://spk-c.github.io/ninfer-all-rtx4090/coding-agents.html
- Colección de modelos del autor: https://huggingface.co/collections/SPK1337/ninfer-rtx-4090-local-llm-models-6b0aa2a573427605f5acb6f8
- Variante GSQ-RCO Rank-1: https://huggingface.co/SPK1337/Inkling-2-Mini-Uncensored-GSQ-RCO-IQ3_S-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/c9d028302cd0f035fdf8e7e91f089a4ce94d2195
- Pesos premerged AtomicChat AD-IQ3_S: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF/tree/c5667da36fe35da026fbee394d00547a921e98ab
- Proyector de visión ggml-org: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF/tree/0bdc580634ceac4c4d921f452777bf44228de9af
- DSpark (Unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF/tree/8078d149286eec7193795413b9e0643da6d11fa1
- DFlash2 (incoai): https://huggingface.co/incoai/Inkling-2-Mini-DFlash2/tree/4f9088ea66c21f2b99ed657d1941c306b03e84d2
