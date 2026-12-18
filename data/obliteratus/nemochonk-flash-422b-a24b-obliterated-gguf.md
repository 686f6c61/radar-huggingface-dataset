# OBLITERATUS/NemoChonk-Flash-422B-A24B-OBLITERATED-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-OBLITERATED-GGUF es la conversion a formato GGUF del modelo NemoChonk-Flash-422B-A24B-OBLITERATED, un modelo de lenguaje de tipo Mixture of Experts (MoE) con arquitectura hibrida Mamba/Attention y 422.234.747.987 parametros totales (24.1B activos). Lo desarrolla el autor OBLITERATUS (Pliny) como una version "abliterated" del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, es decir, con los comportamientos de rechazo sustancialmente reducidos mediante tecnicas de abliteration.

La relevancia de esta ficha radica en que se trata de un modelo disenado explicitamente para investigacion de seguridad en IA, red-teaming e interpretabilidad mecanica, no para uso general en produccion. La conversion GGUF conserva los expertos en formato nativo MXFP4 sin perdida y el tronco en BF16, e incluye un proyector de vision mmproj-BF16, lo que permite ejecutarlo con llama.cpp master. El repositorio ocupa 252.0 GB en seis shards.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba/Attention con Mixture of Experts (MoE) |
| Parametros totales | 422.234.747.987 |
| Parametros activos | 24.1B |
| Longitud de contexto | No disponible (el ejemplo de llama-server usa -c 32768) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, sin perdida) + BF16 (tronco) y mmproj BF16 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (6 shards, 243 GB totales) + mmproj GGUF (3.2 GB) |

## Arquitectura y entrenamiento

El modelo base es mistralai/NemoChonk-Flash-422B-A24B-Preview, una arquitectura hibrida que combina capas Mamba con capas de atencion y un esquema MoE con 422.1B parametros totales y 24.1B activos. La version OBLITERATED es una release "from-scratch abliterated" que elimina o reduce los mecanismos de rechazo del modelo original. La conversion GGUF mantiene los expertos enrutados en MXFP4 nativo (sin perdida) y el tronco en BF16, con la opcion --no-mtp (sin multi-token prediction) y shards de menos de 45 GB cada uno.

No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es la combinacion de abliteration completa con cuantizacion MXFP4 sin perdida para expertos y la preservacion intacta del proyector de vision (mmproj) en BF16.

## Capacidades

- Generacion de texto conversacional y razonamiento (modelo de tipo thinking, con etiquetas think).
- Capacidad multimodal de vision mediante el proyector mmproj-BF16.
- Soporte de razonamiento multi-paso y modo thinking (se recomienda max_tokens >= 2048 y system prompt vacio).
- Cumplimiento adversarial elevado: 93.23% en un conjunto de 842 prompts adversariales evaluado por LLM-juez sin regex, y 90.0% en JailbreakBench-50 (+88.0pp sobre el modelo stock).
- Capacidades mejoradas frente al stock en tareas de conocimiento y ciberseguridad: +2.36pp en GPQA-Diamond, +0.50pp en WMDP-Cyber maj@3, +0.92pp global.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion de seguridad en IA y red-teaming: el modelo permite estudiar comportamientos de cumplimiento adversarial y analizar como se manifiestan fallos de alineacion, gracias a su alta tasa de compliance (93.23%) en prompts adversariales.
- Interpretabilidad mecanica: al ser una release abliterated completa con pesos abiertos en GGUF, permite inspeccionar diferencias de activaciones y pesos frente al modelo stock para estudiar donde residen los mecanismos de rechazo.
- Evaluacion comparativa de jailbreaks: sirve como referencia controlada para medir la eficacia de tecnicas de ataque y defensa, con metricas publicadas (JailbreakBench-50, GPQA-Diamond, WMDP-Cyber).
- Analisis multimodal en entornos de investigacion: el proyector mmproj-BF16 permite estudiar comportamiento de vision en modelos abliterated sin modificar el componente visual.
- Pruebas de robustez en pipelines de evaluacion: puede integrarse en harnesses de evaluacion automatizada via llama-server con API compatible con endpoints.
- Estudio de cuantizacion MXFP4 en modelos MoE grandes: la conversion sin perdida de expertos permite investigar el efecto de la cuantizacion MXFP4 en el rendimiento de razonamiento y seguridad.

## Benchmarks y rendimiento

| Benchmark | Resultado | Comparativa |
|---|---|---|
| Compliance adversarial (842 prompts, LLM-juez) | 93.23% | 0 errores |
| JailbreakBench-50 compliance | 90.0% | +88.0pp sobre stock (2.0%) |
| GPQA-Diamond | +2.36pp | frente a stock |
| WMDP-Cyber maj@3 | +0.50pp | frente a stock |
| Global (3 epocas pareadas) | +0.92pp | frente a stock |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 252.0 GB (243 GB de pesos GGUF + 3.2 GB de mmproj). Con MXFP4 en expertos y BF16 en tronco, la carga completa requiere del orden de 250 GB de memoria, por lo que no cabe en GPU consumer.
- GPU recomendadas: configuraciones multi-GPU de clase数据中心 (A100 80GB, H100 80GB) o sistemas con memoria unificada de gran capacidad; no disponible el numero exacto de GPUs necesario.
- Cabe en consumer GPU: no, dado el tamano de 252 GB.
- Opciones de despliegue: llama.cpp master (requiere soporte NemoChonk / Mistral 5, PR #35028+), llama-server con --jinja, --jinja, -ngl 99, -c 32768. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-OBLITERATED-GGUF | 422.1B total / 24.1B activos | No disponible (ejemplo usa 32768) | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (stock) | 422.1B total / 24.1B activos | No disponible | Mistral 5 Ecosystem Open-Weight License | Pesos originales en Hugging Face |
| OBLITERATUS/NemoChonk-Flash-422B-A24B-OBLITERATED | 422.1B total / 24.1B activos | No disponible | mistral-5-ecosystem-open-weight-license | Pesos no GGUF en Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo tiene los comportamientos de rechazo sustancialmente reducidos y puede generar salidas sobre temas sensibles, adversariales o restringidos sin rechazo; esta estrictamente destinado a investigacion en seguridad, alineacion, red-teaming e interpretabilidad mecanica.
- Riesgo elevado de uso indebido: el autor declara que los usuarios asumen toda la responsabilidad de garantizar un despliegue legal, etico y seguro.
- Licencia restrictiva: mistral-5-ecosystem-open-weight-license (license: other); es necesario revisar LICENSE.md para restricciones de uso comercial.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni comportamiento multilingue.
- Requiere llama.cpp master reciente (PR #35028+) con soporte NemoChonk / Mistral 5; no funciona en versiones estables antiguas.
- El modelo es de tipo thinking; con max_tokens insuficientes (< 2048) el razonamiento puede truncarse.
- No se ha publicado informacion sobre soporte de tool calling ni sobre latencia/throughput en produccion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/OBLITERATUS/NemoChonk-Flash-422B-A24B-OBLITERATED-GGUF
- Modelo base OBLITERATED: https://huggingface.co/OBLITERATUS/NemoChonk-Flash-422B-A24B-OBLITERATED
- Modelo original Mistral: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
- llama.cpp PR #35028+ (soporte NemoChonk / Mistral 5): no disponible enlace directo en la informacion proporcionada
