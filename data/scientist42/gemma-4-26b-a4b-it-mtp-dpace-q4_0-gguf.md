# Scientist42/gemma-4-26B-A4B-it-mtp-dpace-Q4_0-GGUF

## Resumen

Este repositorio no contiene un modelo generativo completo, sino un *drafter* de decodificación especulativa para `google/gemma-4-26B-A4B-it`. Se trata de un modelo auxiliar de predicción multi-token (MTP) de 4 capas, cuantizado en Q4_0 (241 MiB), que se ejecuta junto al modelo objetivo en `llama.cpp` para proponer tokens que el modelo grande verifica mediante *rejection sampling*. El resultado es una aceleración de la inferencia sin alterar la salida: el autor lo describe como 100 % *lossless* porque las salidas greedy son bit a bit idénticas a las del modelo objetivo.

Lo desarrolla el usuario independiente Scientist42 y su interés práctico es doble: por un lado, mejora la longitud media de aceptación (`E[tau]`) en cinco dominios no vistos durante el entrenamiento, pasando de 2,5191 a 2,8455 de media (+0,3263); por otro, lo hace con un artefacto de apenas 241 MiB, lo que reduce el coste de memoria frente a alternativas de *drafting* de mayor tamaño. El ajuste se realizó con GKD y AngelSpec D-PACE sobre el drafter MTP ya incluido en el modelo base.

Conviene subrayar que el dato de parámetros reportado en los safetensors del repo (419.711.492) corresponde al artefacto auxiliar, no al modelo Gemma 4 de 26B del que depende; el modelo base no se distribuye aquí y debe descargarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4-assistant` (drafter MTP de 4 capas sobre transformer Gemma 4) |
| Parametros totales | 419.711.492 (artefacto drafter; el modelo objetivo es `google/gemma-4-26B-A4B-it`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo objetivo) |
| Tipos de cuantizacion | Q4_0 (GGUF) |
| Idiomas soportados | no disponible (el conjunto de entrenamiento incluye código, prosa en alemán, JSON de agentes, RAG de contexto largo y STEM) |
| Licencia | Gemma 4 License (`other`) |
| Formato de pesos | GGUF (`mtp-gemma-4-26B-A4B-it-w5-dpace-Q4_0.gguf`, 241 MiB) |

## Arquitectura y entrenamiento

El artefacto es un drafter de predicción multi-token (`MTP`) con arquitectura `gemma4-assistant` de 4 capas, pensado para operar acoplado a `google/gemma-4-26B-A4B-it` congelado. El entrenamiento parte de los pesos MTP QAT del modelo base y aplica un ajuste fino con GKD (generalized knowledge distillation) y AngelSpec D-PACE con `rho=0.5` y LoRA de rango 16, que posteriormente se fusiona en el Q4_0 sin sobrecoste en tiempo de ejecución. El autor reporta un *target drift* del 0,00 %.

Los datos de entrenamiento son exclusivamente conjuntos públicos en streaming, repartidos entre código, prosa en alemán, JSON para agentes, RAG de contexto largo y STEM, sin datos personales ni privados. La verificación y auditoría se realizaron con la herramienta `rooflab` del propio autor, y el repositorio incluye un `sha256_manifest.json` con hashes criptográficos de los ficheros. La garantía de pérdida cero se apoya en el *rejection sampling* de `llama.cpp`, que valida cada token propuesto contra la distribución del modelo objetivo.

## Capacidades

- Aceleración de decodificación especulativa sobre `google/gemma-4-26B-A4B-it` en `llama.cpp`, con salidas greedy bit a bit idénticas.
- Predicción multi-token (MTP) con hasta 3 tokens de borrador por paso (`--draft-max 3`).
- Mejora medida de la longitud de aceptación en cinco dominios: RAG de contexto largo, refactorización de código, JSON de agentes, prosa en alemán y ciencia STEM.
- Integración con `llama-server` mediante el flag `-md` y atención *flash* (`-fa on`).
- Compatible con *endpoints* (tag `endpoints_compatible` del repo).
- No es un modelo conversacional autónomo: no genera respuestas por sí mismo, solo propone tokens al modelo objetivo.

## Casos de uso

- Servicio de inferencia de Gemma 4 26B-A4B en producción: incorporar el drafter en `llama-server` para reducir el número de pasos de verificación por token generado, con la ventaja de que no hay que reentrenar ni recalibrar el modelo objetivo.
- Despliegue en GPU con memoria limitada: al ocupar solo 241 MiB en Q4_0, el drafter deja casi toda la VRAM disponible para el modelo objetivo y su caché KV, a diferencia de drafters de varios GB.
- Generación de JSON para agentes: el dominio `json_agent` es el de mayor `E[tau]` absoluta (4,5919), por lo que pipelines de *tool calling* y salidas estructuradas se benefician especialmente.
- RAG con contexto largo: el incremento más alto (+0,5696, hasta 2,9518) se da en `long_ctx_rag`, útil en asistentes documentales con ventanas extensas.
- Asistencia a la refactorización de código: el dominio `code_refactor` sube a 2,9100 (+0,3798), adecuado para IDE y pipelines de CI/CD que ya usen Gemma 4.
- Procesamiento de documentación en alemán: el dominio `de_prose` mejora de 1,7998 a 1,9920, relevante para flujos multilingües europeos.
- Investigación sobre decodificación especulativa: el repo sirve como referencia reproducible de GKD + D-PACE con métricas OOD y hashes verificables.

## Benchmarks y rendimiento

El autor publica la longitud media de aceptación (`E[tau]`) en dominios no vistos, comparando el MTP QAT base con el drafter ajustado con D-PACE:

| Dominio no visto | Base QAT MTP `E[tau]` | D-PACE `E[tau]` | Delta | Gate |
|---|---:|---:|---:|---|
| `long_ctx_rag` | 2,3822 | 2,9518 | +0,5696 | PASS |
| `code_refactor` | 2,5302 | 2,9100 | +0,3798 | PASS |
| `json_agent` | 4,2330 | 4,5919 | +0,3589 | PASS |
| `de_prose` | 1,7998 | 1,9920 | +0,1922 | PASS |
| `stem_science` | 1,6505 | 1,7817 | +0,1312 | PASS |
| Media (5 dominios) | 2,5191 | 2,8455 | +0,3263 | PASS_EXPORT_APPROVED |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores miden aceptación del drafter, no calidad del modelo objetivo.

## Requisitos de hardware

- VRAM del drafter: 241 MiB en Q4_0, además de la memoria del modelo objetivo `gemma-4-26B-A4B-it` y su caché KV.
- El modelo objetivo no cabe en GPU de consumo de 24 GB en precisión completa; requiere GPU de datacenter (A100 40/80 GB, H100) o particionado con *offloading*.
- Con cuantizaciones agresivas del objetivo (por ejemplo, Q4_K_XL como en el ejemplo del autor) puede intentarse en RTX 4090/3090 de 24 GB, aunque no hay datos publicados de que quepa íntegramente.
- Despliegue: `llama.cpp` (`llama-server`) exclusivamente según la model card; no se mencionan vLLM, TGI ni Ollama.
- Configuración recomendada: `-md` para el drafter, `--draft-max 3` y `-fa on`.
- Latencia y throughput: no disponibles; la mejora depende de `E[tau]` y del coste de verificación del modelo objetivo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scientist42/gemma-4-26B-A4B-it-mtp-dpace-Q4_0-GGUF | Drafter MTP especulativo | 419,7 M (artefacto) | no disponible | Gemma 4 License | GGUF en HF |
| MTP QAT incluido en `google/gemma-4-26B-A4B-it` | Drafter MTP base | no disponible | heredado del objetivo | Gemma 4 License | incluido en el modelo base |
| Drafters EAGLE/Medusa genéricos para Llama/Gemma | Drafter especulativo | variable (cientos de M a varios GB) | no aplica | variable | repos comunitarios |

No se dispone de datos comparativos de rendimiento frente a otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo objetivo `google/gemma-4-26B-A4B-it` cargado en `llama.cpp` no produce salidas útiles.
- La ganancia depende del dominio; en `stem_science` y `de_prose` la mejora es modesta (+0,1312 y +0,1922), por lo que el beneficio puede ser marginal en cargas muy centradas en esos ámbitos.
- Solo se ha validado con `--draft-max 3` y `-fa on`; otros valores de borrador no están documentados.
- El dato de parámetros del repo (419,7 M) se refiere al drafter, no al modelo de 26B; no debe citarse como tamaño del modelo principal.
- No hay información sobre sesgos, tasas de alucinación ni cobertura idiomática del drafter; al ser *lossless*, la calidad final recae en el modelo objetivo.
- Licencia Gemma 4: uso comercial sujeto a los términos de Google; es obligatorio revisar el enlace de licencia antes de desplegar.
- Repositorio con 331 descargas y 0 likes en el momento de la consulta; validación externa limitada.
- El autor enlaza una página de Ko-fi; no constituye una dependencia técnica.

## Enlaces

- Hugging Face: https://huggingface.co/Scientist42/gemma-4-26B-A4B-it-mtp-dpace-Q4_0-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Toolkit de verificación rooflab: https://github.com/scientist42-lab/rooflab
- Ko-fi del autor: https://ko-fi.com/scientist42
