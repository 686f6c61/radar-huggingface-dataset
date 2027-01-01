# solokv/Qwen3.8-Flash-Next-SoloKV-FP8

## Resumen
Qwen3.8-Flash-Next-SoloKV-FP8 es una distribución derivada de Qwen/Qwen3.8-Flash-Next-FP8 (125B-A5B, es decir, 125.000 millones de parámetros totales y 5.000 millones activos, arquitectura MoE), publicada por el usuario solokv. El paquete combina los pesos FP8 del modelo base con una caché KV calibrada de cuatro niveles (`solokv_caches/`: 6x BF16, 12x FP8, 24x INT4 y 48x Extreme), orientada a la inferencia en producción con vLLM 0.36 o superior sin aplicar parches.

El problema que aborda es el coste de la memoria KV en contextos largos (hasta 256K tokens) en modelos con 48 capas y solo 12 capas de atención completa QSA. La solución propuesta por SoloKV reduce la huella de la caché KV mediante slots compartidos (Q8_0 para SoloKV-FP8 y Q4_0 para SoloKV-INT4) y proyecciones calibradas. El repositorio tiene un tamaño de 0,3 GB, lo que indica que solo contiene artefactos de caché y no los pesos completos del modelo base, que deben descargarse por separado.

Es relevante ahora porque el ecosistema de despliegue de Qwen exige optimizaciones específicas para servidores con VRAM limitada, y esta distribución pretende ser un paquete listo para usar en A100-40GB con vLLM 0.36+, con soporte de descubrimiento automático de la caché mediante plugins.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 48 capas y 12 capas de atención completa QSA |
| Parametros totales | 125B (125.000 millones) |
| Parametros activos | 5B (A5B) |
| Longitud de contexto | Hasta 256K tokens (según benchmarks NIAH 8K–256K citados) |
| Tipos de cuantizacion | FP8 (pesos del base) y caché KV calibrada en BF16, FP8, INT4 y Extreme |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (base) y Apache-2.0 para `solokv_caches/` |
| Formato de pesos | safetensors (según tags) |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos (MoE) con 125B parámetros totales y 5B activos, 48 capas y 12 capas de atención completa QSA. Los pesos se distribuyen en formato FP8 y se acompañan de una caché KV calibrada ("SoloKV") con cuatro niveles de compresión: BF16 (6x), FP8 (12x), INT4 (24x) y Extreme (48x), más slots compartidos Q8_0 (SoloKV-FP8) y Q4_0 (SoloKV-INT4).

No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica principal es la integración de proyecciones de caché KV calibradas empaquetadas dentro del repositorio, que se auto-descubren mediante `vllm.general_plugins` y permiten servir el modelo sin parches personalizados en vLLM 0.36+. El modelo base fue cuantizado previamente a FP8 por el autor original (Qwen), y esta distribución añade la capa SoloKV sin modificar los pesos del backbone.

## Capacidades
- Generación de texto en inglés presumiblemente; idiomas no disponibles.
- Razonamiento matemático (evaluado con GSM8K en la model card).
- Generación de código (evaluado con HumanEval en la model card).
- Soporte de contexto largo hasta 256K tokens con recall NIAH (8K–256K).
- Modo API compatible con vLLM (`vllm serve` o `solokv serve`).
- Servido con auto-descubrimiento de plugins vLLM para la caché SoloKV.
- No consta soporte explícito de tool calling, agentes, visión o audio en la información disponible.

## Casos de uso
- Análisis de documentos extensos: el modelo puede procesar hasta 256K tokens de contexto, lo que permite ingerir manuales, informes o repositorios completos y responder preguntas mediante el pase de contexto largo; la caché SoloKV reduce la VRAM necesaria para mantener ese contexto.
- Asistentes de código a gran escala: HumanEval es una de las métricas incluidas, por lo que el modelo es apto para autocompletado y generación de funciones; la caché KV comprimida facilita mantener ventanas de varios miles de tokens de código fuente.
- Razonamiento matemático con cadenas largas: con GSM8K como referencia, puede utilizarse para resolver problemas paso a paso con contexto amplio de trabajo.
- Servido en producción en A100-40GB: el paquete está calibrado para GPU de 40 GB con los niveles de compresión SoloKV-FP8 y SoloKV-INT4, permitiendo desplegar un MoE de 125B en un solo nodo sin pérdida drástica de calidad en la caché.
- Integración con vLLM 0.36+: sirve directamente con `vllm serve` sin parches, útil en pipelines de inferencia ya basados en vLLM.
- Sustitución de configuraciones con KV en BF16: entornos donde la VRAM de la caché KV es el cuello de botella pueden cambiar a los slots Q8_0 o Q4_0 para aumentar el número de secuencias concurrentes.
- Evaluación de metodologías de compresión KV: desarrolladores interesados en comparar SoloKV-FP8 (Q8_0) frente a SoloKV-INT4 (Q4_0) sobre el mismo backbone.

## Benchmarks y rendimiento
La model card incluye una tabla denominada "Verified End-to-End Benchmarks (Qwen3.8-Flash-Next, A100-40GB)" que cubre WikiText-2 PPL, GSM8K, HumanEval, NIAH 8K–256K y consumo de KV a 256K. Sin embargo, los valores numéricos aparecen como guiones o marcadores vacíos en la información proporcionada, por lo que no es posible extraer resultados cuantitativos verificables.

| Configuración | Ratio KV nominal | WikiText-2 PPL | GSM8K | HumanEval | NIAH 8K–256K | KV atención 256K |
|---|---|---|---|---|---|---|
| Base oficial 12 capas (`UD-IQ4_XS`) | baseline | no disponible | no disponible | no disponible | no disponible | no disponible |
| SoloKV-FP8 (`Q8_0`) | solokv_fp8 | no disponible | no disponible | no disponible | no disponible | no disponible |
| SoloKV-INT4 (`Q4_0`) | solokv_int4 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks con valores numéricos verificables en la información disponible.

## Requisitos de hardware
- El modelo base es un MoE de 125B parámetros en FP8, lo que implica del orden de 125 GB de pesos; no cabe en GPU de consumo (RTX 4090 de 24 GB o similares) con el checkpoint completo en FP8.
- La model card referencia una configuración de pruebas en A100-40GB, lo que sugiere que el despliegue previsto requiere nodos con múltiples A100 o sharding de pesos.
- GPU recomendadas: A100-40GB (referencia citada en benchmarks), H100 o H200 para despliegues con mayor concurrencia y ancho de banda de memoria.
- El paquete `solokv_caches/` añade capas de compresión de KV, por lo que el consumo efectivo de VRAM de la caché KV depende del nivel elegido (BF16, FP8, INT4 o Extreme).
- Opciones de despliegue: vLLM 0.36+ (con auto-descubrimiento de plugins mediante `vllm.general_plugins`) y `solokv serve` tras instalar `solokv[vllm]`. No se documentan opciones para llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la búsqueda proporcionada. Los benchmarks internos de la model card comparan tres configuraciones (base 12 capas con UD-IQ4_XS, SoloKV-FP8 y SoloKV-INT4) del mismo backbone, pero los datos numéricos no están disponibles.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-FP8 (base) | 125B totales, 5B activos | no disponible en ficha | no disponible | Qwen Community License 1.0 | HF: Qwen/Qwen3.8-Flash-Next-FP8 |
| Qwen3.8-Flash-Next-SoloKV-FP8 (este) | 125B totales, 5B activos | hasta 256K | no disponible | Qwen Community License 1.0 (base) y Apache-2.0 (caché) | HF: solokv/Qwen3.8-Flash-Next-SoloKV-FP8 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no disponible; se asume el comportamiento del modelo base Qwen, no caracterizado en esta distribución.
- Idiomas: no disponibles en la metadata; la model card no lista suporte multilingüe.
- Licencia: los pesos del modelo base están bajo Qwen Community License 1.0 (licencia "other" en los tags), cuyas condiciones de uso comercial deben consultarse en `LICENSE`; el uso de la caché SoloKV (`solokv_caches/`) está bajo Apache-2.0 (ver `NOTICE`).
- El repositorio pesa 0,3 GB, por lo que no contiene los pesos del modelo base (125B en FP8). Es necesario descargar Qwen/Qwen3.8-Flash-Next-FP8 por separado o ejecutar `solokv serve` con la resolución de base_model.
- Requiere vLLM 0.36+ y la versión específica de `solokv[vllm]` para el auto-descubrimiento de la caché.
- Los benchmarks publicados no contienen valores numéricos verificables en la información disponible; no es posible confirmar ninguna cifra de calidad o rendimiento.
- Nivel de madurez bajo: 0 descargas y 0 likes en el momento de la consulta, por lo que conviene validar la integración en entornos de staging antes de llevarlo a producción.

## Enlaces
- Hugging Face: https://huggingface.co/solokv/Qwen3.8-Flash-Next-SoloKV-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Repositorio SoloKV: https://github.com/Alexios-M/SoloKV
- Paper DELOS: https://doi.org/10.5281/zenodo.25782297
- Soporte del autor (爱发电): https://ifdian.net/a/1024M
