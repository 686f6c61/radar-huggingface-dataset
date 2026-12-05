# Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix-BFP8

## Resumen

Granite-3.3-8b-instruct-Tenstorrent-Tensix-BFP8 es una cuantización del modelo ibm-granite/granite-3.3-8b-instruct de IBM, publicada por Xylolabs, orientada especificamente a las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos que aplica block floating point de 8 bits (bfloat8_b) a las matrices de atención y MLP, manteniendo el resto de tensores en bf16, para que el modelo pueda ejecutarse de forma nativa en el stack tt-metal/ttnn.

El interés de esta ficha reside en que permite desplegar un modelo de 8.370 millones de parámetros sobre hardware Tenstorrent con una degradación de calidad muy contenida: la divergencia KL media frente a BF16 es de 0,00262, un orden de magnitud inferior a la de una cuantización Q4_K_M típica (0,33915). El peso empaquetado se reduce a 8,871 GB frente a los 16,34 GB en BF16.

El modelo base, Granite 3.3 8B Instruct, es un transformer denso de IBM con licencia Apache 2.0, entrenado para instrucciones, razonamiento y uso empresarial. Esta conversión conserva esa licencia y añade scripts propios de empaquetado y verificación (pack_tensix.py, verify_grid.py) publicados por Xylolabs bajo la misma licencia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Granite 3.3 8B Instruct); pesos cuantizados en block floating point para Tensix |
| Parametros totales | 8.372.219.904 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat8_b (BFP8) en atención y MLP; resto de tensores en bf16; referencia comparativa Q4_K_M en llama.cpp |
| Idiomas soportados | no disponible en la informacion proporcionada (la evaluacion KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp8/`), con `quant4.json` e índice `model.safetensors.index.json` |

## Arquitectura y entrenamiento

Esta publicación no entrena el modelo: hereda la arquitectura y el entrenamiento de ibm-granite/granite-3.3-8b-instruct (transformer denso de aproximadamente 8.370 millones de parámetros). Lo que aporta Xylolabs es un procedimiento de cuantización post-entrenamiento basado en block floating point: las matrices de atención y de las capas MLP se almacenan en bfloat8_b, un formato de bloque con exponente compartido que encaja con las unidades de cómputo Tensix, mientras que el resto de tensores permanece en bf16.

La conversión se valida mediante una métrica de divergencia KL calculada sobre 15.840 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como aplicando la plantilla de chat. El límite de aceptación se fija en 1,5 veces la KL de la referencia Q4_K_M de llama.cpp. El resultado (0,00262) queda muy por debajo de ese umbral. El repositorio incluye además scripts para empaquetar matrices en el layout de tiles de ttnn y verificar el round-trip de los valores empaquetados frente a los originales.

## Capacidades

- Generación de texto conversacional con plantilla de chat (roles user/assistant).
- Razonamiento e instrucciones generales, heredados del modelo base Granite 3.3 Instruct.
- Generación de código y tareas de matemáticas, según las capacidades del modelo base.
- Ejecución nativa en NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn, con conversión directa a tensores en DRAM del dispositivo.
- Inferencia también en GPU/CPU a través de transformers cargando la carpeta `bfp8/` en bf16.
- Soporte multilingüe: no confirmado en la información disponible; la evaluación KL incluye inglés y coreano.
- Tool calling y capacidades de agente: no confirmadas en la información proporcionada (dependen del modelo base).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta `bfp8/` en una NPU Wormhole o Blackhole mediante ttnn para servir un modelo de 8B con menor huella de memoria (8,871 GB empaquetados frente a 16,34 GB en BF16) y sin salir del stack tt-metal.
- Sustitución de cuantizaciones de menor calidad en entornos con restricciones de memoria: al tener una KL de 0,00262 frente a BF16, es adecuado cuando Q4_K_M (KL 0,33915) degrada demasiado la calidad en tareas sensibles.
- Evaluación y benchmarking de hardware Tenstorrent: usar el modelo como carga de trabajo de referencia para medir throughput y latencia de las NPU en cargas de generación de texto de 8B.
- Prototipado de asistentes conversacionales en inglés y coreano: la validación KL cubre ambos idiomas en formato de chat, lo que respalda su uso en esas lenguas.
- Investigación en cuantización: el repositorio incluye `pack_tensix.py` y `verify_grid.py`, útiles para estudiar el impacto del block floating point de 8 bits en la calidad del modelo.
- Inferencia en GPU con transformers: cargar los pesos en bf16 con `device_map="auto"` para pruebas rápidas o pipelines de evaluación sin necesidad de hardware Tenstorrent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas de fidelidad de la cuantización:

| Formato | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---|
| bfp8 (este repositorio) | 8,871 | 0,00262 |
| BF16 (modelo base) | 16,34 | 0 |
| Q4_K_M (llama.cpp) | 4,943 | 0,33915 |

La KL se calcula sobre 15.840 posiciones de inglés y coreano (WikiText-2 test, Wikipedia en coreano), en texto plano y con plantilla de chat.

## Requisitos de hardware

- VRAM/memoria: los pesos empaquetados ocupan 8,871 GB; en BF16, 16,34 GB. La inferencia en transformers requiere al menos esos valores más overhead de activaciones y caché KV.
- GPU recomendadas para la ruta transformers: no especificadas en la información disponible; por tamaño, una GPU con 16-24 GB de VRAM (por ejemplo, RTX 4090 o A100) puede alojar los pesos en bf16.
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, mediante ttnn y el stack tt-metal.
- Despliegue: transformers (carga de `bfp8/` en bf16) y ttnn para ejecución en Tensix. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Granite 3.3 8B BFP8 Tensix) | 8,37 B | no disponible | safetensors BFP8 | Apache 2.0 | Hugging Face, 167 descargas |
| ibm-granite/granite-3.3-8b-instruct (BF16) | 8,37 B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Q4_K_M de Granite 3.3 8B (llama.cpp) | 8,37 B | no disponible | GGUF | Apache 2.0 | llama.cpp |

La comparación relevante es de fidelidad y formato: BFP8 ofrece una KL mucho menor que Q4_K_M con un tamaño intermedio, pero está atado al hardware Tensix para su ejecución nativa. No se dispone de datos de benchmarks de tareas para comparar rendimiento cualitativo con alternativas.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: hereda los sesgos y limitaciones de ibm-granite/granite-3.3-8b-instruct.
- Riesgo de alucinación propio de un modelo de 8B; la cuantización BFP8 añade una pequeña divergencia (KL 0,00262) respecto a BF16.
- La ejecución nativa requiere hardware Tenstorrent (Wormhole o Blackhole) y el stack tt-metal/ttnn; fuera de ese hardware solo se puede usar la ruta transformers en bf16, perdiendo la ventaja de memoria.
- Idiomas soportados no documentados en esta ficha; la validación de calidad solo cubre inglés y coreano.
- No se confirman capacidades de tool calling, agentes o modo thinking en esta conversión; deben verificarse contra el modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el aviso NOTICE y la licencia del modelo base.
- La model card indica un renombrado del repositorio el 2026-11-27; verificar rutas de ficheros (`bfp8/`) antes de integrar en pipelines.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Código de cuantización (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia del repositorio: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix/blob/main/LICENSE
- Árbol de BF16 del modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct/tree/51dd4bc2ade4059a6bd87649d68aa11e4fb2529b
