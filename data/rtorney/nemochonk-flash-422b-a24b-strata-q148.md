# RTorney/NemoChonk-Flash-422B-A24B-Strata-Q148

## Resumen

NemoChonk-Flash-422B-A24B-Strata-Q148 es una cuantizacion asimetrica calibrada en tres niveles del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, un transformer Mixture-of-Experts (MoE) de 422.000 millones de parametros totales y 24.000 millones activos. Lo desarrolla Ruben Torney (RTorney) y se publica en Hugging Face con la licencia mistral-5-ecosystem-open-weight-license. El pipeline declarado es image-text-to-text, por lo que el checkpoint incluye codificador de vision ademas del modelo de lenguaje.

El problema que resuelve es de memoria: el checkpoint original en BF16 + MXFP4 pesa 240,57 GiB, lo que obliga a paginar en NVMe en estaciones de trabajo con 48 GiB de VRAM y 128 GiB de RAM. Esta version reduce el modelo de texto a 149,65 GiB (un 37,8% menos) y a 155,15 GiB sumando el shard MoE de Multi-Token Prediction (profundidad 3, 3,82 GiB) y el codificador de vision de 30 capas (1,69 GiB), con una KLD mediana de 0,00725 y un 89,77% de coincidencia Top-1 frente al modelo base.

La relevancia es practica: permite ejecutar un modelo MoE de 422B en dos RTX 3090 con 128 GiB de RAM sin swap a SSD, algo inviable con el checkpoint original. La cuantizacion mezcla MXFP4, FP8 y esquemas S3_K/S2_K calibrados por capa y por experto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con MTP (Multi-Token Prediction, depth=3) y codificador de vision de 30 capas |
| Parametros totales | 422B (segun nombre del modelo) |
| Parametros activos | 24B (segun nombre del modelo) |
| Longitud de contexto | no disponible (el vocabulario lm_head es de 262.144 tokens; la ventana de contexto no se especifica) |
| Tipos de cuantizacion | Asimetrica en 3 niveles: MXFP4, FP8, S3_K y S2_K (calibrada por capa/experto) |
| Idiomas soportados | no disponible (la model card menciona paridad bilingue en prosa francesa durante la evaluacion) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | no disponible explicitamente (repo de 166,6 GB; se mencionan shards) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 422B parametros totales con 24B activos por token. Incluye 52 bloques acumulativos (92 subcapas), 36 capas MoE con enrutador Top-10, un lm_head de 262.144 tokens en FP32, una cabeza MTP de profundidad 3 para decodificacion especulativa y un codificador de vision de 30 capas. El checkpoint original combina BF16 y MXFP4.

Esta version no es un reentrenamiento: es una cuantizacion post-entrenamiento calibrada. El autor reporta que el 29,0% de las rutas no vistas permanecen en MXFP4, el 33,9% en S3_K y el 37,1% en S2_K, con una concentracion 2,65x en Hot-56. La evaluacion se hizo con un forward pass acumulativo completo de 52 bloques sobre 10.220 tokens estrictamente fuera del corpus de calibracion, midiendo divergencia de logits sobre la distribucion completa de 262.144 tokens. No se dispone de datos sobre el dataset de entrenamiento original, el numero de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en dominios STEM, matematicas, economia y logica (20/20 en multiple-choice zero-shot).
- Generacion de codigo en Go, TypeScript, Python y C++20 con preservacion casi sin perdida (96,14% Top-1 en codigo no visto).
- Capacidades multimodales de imagen a texto mediante el codificador de vision de 30 capas incluido en el repo.
- Decodificacion especulativa mediante cabeza MTP de profundidad 3, con autoaceptacion Top-1 del 68,21% frente al 68,75% del base.
- Salida estructurada tipo JSON y comportamiento de agente, con 91,98% Top-1 en JSON/agente y prosa francesa no vista.
- Capacidades multilingues: la model card cita paridad bilingue en prosa francesa, pero no se declara la lista completa de idiomas.
- Soporte de tool calling y function calling: no disponible explicitamente en la informacion proporcionada.

## Casos de uso

- Inferencia local en estacion de trabajo dual-GPU: el checkpoint cabe en 48 GiB de VRAM mas 128 GiB de RAM sin paginacion a NVMe, lo que permite servir el modelo en un equipo propio con dos RTX 3090.
- Generacion de codigo en produccion: el 96,14% de coincidencia Top-1 en codigo no visto (Go, TypeScript, Python, C++20) lo hace adecuado para autocompletado y refactorizacion integrados en pipelines de CI/CD.
- Razonamiento matematico y demostraciones: el 94,08% Top-1 en matematicas y pruebas no vistas permite usarlo en asistencia a demostracion formal y resolucion algebraica.
- Agentes con salida JSON estricta: el 91,98% Top-1 en JSON/agente no visto respalda pipelines de agentes que requieren esquemas de salida validos de forma consistente.
- Analisis de imagenes con descripcion textual: el pipeline image-text-to-text y el codificador de vision de 30 capas permiten tareas de captioning, extraccion de informacion de documentos escaneados y respuesta visual a preguntas.
- Aceleracion de inferencia con MTP: la cabeza de decodificacion especulativa mantiene el 65,85% de aceptacion esperada, reduciendo latencia en generacion autoregresiva de contexto largo.
- Evaluacion comparativa de cuantizaciones: el informe KLD publicado permite usar este checkpoint como referencia para medir el impacto de esquemas de cuantizacion asimetrica en modelos MoE grandes.

## Benchmarks y rendimiento

Resultados de la cuantizacion frente al modelo base (240,57 GiB), medidos sobre 10.220 tokens no vistos:

| Dominio | Tokens | KLD media | KLD mediana | Top-1 | Top-5 | Notas |
|---|---:|---:|---:|---:|---:|---|
| Codigo no visto (Go/TS/Py/C++20) | 2.044 | 0,0235 | 0,00179 | 96,14% | 100,00% | Preservacion casi sin perdida |
| Matematicas y pruebas no vistas | 2.044 | 0,0402 | 0,00413 | 94,08% | 99,95% | Fidelidad algebraica |
| JSON/agente y prosa francesa | 2.044 | 0,0498 | 0,00497 | 91,98% | 99,71% | Paridad de esquema y bilingue |
| WikiText-2 Test | 4.088 | 0,3020 | 0,03300 | 83,32% | 96,33% | PPL 6,007 a 6,256 (+4,16%) |
| Global | 10.220 | 0,1435 | 0,00725 | 89,77% | 98,46% | Coseno de lectura 0,9547 |

| Subsystema | Base (240,57 GiB) | Strata-Q148 (149,65 GiB) | Delta |
|---|---:|---:|---|
| Multiple-choice zero-shot (20 preguntas) | 20/20 (100%) | 20/20 (100%) | Paridad exacta |
| Acuerdo de enrutador MoE Top-10 (36 capas) | 100% | 89,77% medio | Estable en 92 subcapas |
| Autoaceptacion Top-1 de cabeza MTP | 68,75% | 68,21% | -0,54% |
| Aceptacion especulativa esperada MTP | 67,19% | 65,85% | -1,34% |
| Cabeza MTP frente a MTP base (4.072 posiciones) | Referencia | KLD 0,1914 (mediana 0,0312), Top-1 86,42% / Top-5 97,15% | Comprimida a 3,82 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa 155,15 GiB (149,65 GiB de texto + 3,82 GiB de MTP + 1,69 GiB de vision); el objetivo declarado es 48 GiB de VRAM mas 128 GiB de RAM.
- GPU recomendadas: dos RTX 3090 (24 GiB cada una) con 128 GiB de RAM del sistema, sin swap a SSD.
- Cabe en GPU consumer: si, en configuracion dual-GPU RTX 3090; no cabe en una unica GPU consumer.
- Opciones de despliegue: no disponible explicitamente; el repo esta orientado a inferencia local en estaciones dual-GPU.
- Latencia y throughput: no disponibles; la cabeza MTP ofrece un 65,85% de aceptacion especulativa esperada, lo que reduce la latencia frente a generacion autoregresiva pura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Strata-Q148 | 422B totales / 24B activos | no disponible | 89,77% Top-1 frente al base; 20/20 multiple-choice | mistral-5-ecosystem-open-weight-license | Hugging Face, 319 descargas, 10 likes |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B totales / 24B activos | no disponible | Referencia (240,57 GiB) | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible: KLD media global de 0,1435 y aumento de perplejidad en WikiText-2 del 4,16% (de 6,007 a 6,256).
- El acuerdo de enrutador MoE Top-10 baja al 89,77% de media, con un minimo del 85,4% en la capa L86; en tareas muy sensibles al enrutamiento puede haber deriva.
- La cabeza MTP pierde 0,54 puntos de autoaceptacion Top-1 y 1,34 puntos de aceptacion especulativa esperada, lo que reduce ligeramente la ganancia de velocidad.
- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other" y no es una licencia open source estandar; es necesario revisar LICENSE.md antes de uso comercial.
- No se especifica la longitud de contexto soportada ni la lista completa de idiomas, lo que limita la planificacion de despliegues con ventanas largas o requisitos multilingues estrictos.
- El modelo base es un checkpoint "Preview", por lo que puede cambiar y la cuantizacion depende de esa version concreta.
- El riesgo de alucinacion es el inherente a un modelo de lenguaje de este tamano; no se han publicado evaluaciones de seguridad o alineacion en la informacion disponible.
- El despliegue requiere al menos 48 GiB de VRAM mas 128 GiB de RAM; por debajo de esa configuracion se vuelve a la paginacion a NVMe que la cuantizacion trata de evitar.

## Enlaces

- Hugging Face: https://huggingface.co/RTorney/NemoChonk-Flash-422B-A24B-Strata-Q148
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Sitio del autor: https://rubentorney.com
- Informe KLD: kld_benchmark_report.json (incluido en el repositorio)
- Licencia: LICENSE.md (incluido en el repositorio)
