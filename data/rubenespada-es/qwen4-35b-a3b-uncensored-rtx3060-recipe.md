# rubenespada-es/Qwen4-35B-A3B-Uncensored-RTX3060-Recipe

## Resumen

Qwen4-35B-A3B-Uncensored-RTX3060-Recipe no es un modelo con pesos propios, sino una receta reproducible publicada por el usuario rubenespada-es que describe cómo combinar varios artefactos públicos para ejecutar Qwen4-35B-A3B (un modelo MoE de la familia Qwen4) en una única GPU de consumo RTX 3060 de 12 GB, con contexto de 256K tokens y velocidades de generación en torno a 100-134 tok/s. La receta indica qué ficheros GGUF descargar, qué configuración exacta usar en el motor de inferencia Strata y qué benchmarks se ejecutaron, incluyendo las variantes que rindieron peor.

El modelo subyacente, Qwen/Qwen4-35B-A3B, es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y aproximadamente 3B activos por token. La receta emplea una cuantización GSQ-RCO IQ3_XXS (~3,25 bits por peso) para el tronco y los expertos enrutados, complementada con una tabla de embeddings por capa (PLE) en Q6_K, un vector de control para reducir rechazos y decodificación especulativa mediante la capa MTP nativa del modelo.

Su relevancia radica en que demuestra que un MoE de 35B puede servirse a velocidades interactivas en hardware de gama media mediante una gestión cuidadosa de la caché de expertos en VRAM, cuantización agresiva del tronco y caché KV en q4_0. La licencia declarada es Apache 2.0, aunque la receta en sí no distribuye pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), con capa de predicción multi-token (MTP) |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 262.144 tokens (256K), caché KV en q4_0 |
| Tipos de cuantizacion | IQ3_XXS (GSQ-RCO, ~3,25 bpw) para tronco y expertos; Q6_K para tabla PLE; q4_0 para KV cache |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (múltiples shards), más vector de control en GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE con 35B parámetros totales y ~3B activos por token, al que se añade una capa de predicción multi-token (MTP) que actúa como drafter para decodificación especulativa. La receta no entrena ningún modelo: parte de los pesos oficiales de Qwen/Qwen4-35B-A3B y de cuantizaciones públicas (ISTA-DASLab para el tronco GSQ-RCO IQ3_XXS y unsloth para la tabla PLE en Q6_K). No se dispone de información sobre el dataset de entrenamiento original, número de tokens ni si hubo RLHF o DPO en la información proporcionada.

La innovación técnica de la receta reside en la combinación: el tronco y los expertos enrutados se cuantizan a ~3,25 bpw para que el 61 % de los expertos quepa en los 12 GB de VRAM (con el resto en RAM), la tabla PLE se mantiene en Q6_K porque es una tabla de búsqueda de ~20,5B parámetros que se lee por filas desde RAM y no penaliza la velocidad, y se aplica un vector de control (`nht`) en las capas 1 a 39 en modo `project` para reducir rechazos. La decodificación especulativa se activa con `qwen4_mtp_spec 3`.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Generación de código: la receta reporta 35/40 en su subconjunto de HumanEval+.
- Razonamiento matemático: 39/40 en su subconjunto de GSM8K.
- Manejo de contexto largo: 9/9 en needle-in-a-haystack a 32K, 64K y 110K; contexto declarado de 256K.
- Modo sin censura: 0/10 rechazos en 10 prompts límite con el vector de control activo (4/10 sin él).
- Decodificación especulativa nativa mediante la capa MTP del modelo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión: desactivada explícitamente en la configuración de la receta (`--vision off`).

## Casos de uso

- Despliegue de un MoE de 35B en una sola GPU de consumo: la receta permite servir Qwen4-35B-A3B en una RTX 3060 de 12 GB con 64 GB de RAM, útil para laboratorios, investigadores y desarrolladores sin acceso a A100/H100.
- Asistentes conversacionales de contexto largo: con 256K tokens de ventana y caché KV en q4_0, el modelo puede mantener conversaciones multi-turno con documentos extensos o historiales largos sin truncar.
- Procesamiento de documentación técnica: la ventana de 256K y el buen resultado en needle-in-a-haystack lo hacen adecuado para resumir, extraer y responder preguntas sobre repositorios de documentación o codebases completos.
- Generación de código en local: con 35/40 en HumanEval+ en el subconjunto de la receta, es viable para autocompletado, generación de tests y refactorización en entornos sin conectividad o con requisitos de privacidad.
- Investigación sobre alineación y censura: el vector de control `nht` permite comparar el comportamiento del modelo con y sin la intervención, útil para estudiar mecanismos de rechazo.
- Evaluación de cuantizaciones y motores de inferencia: la receta documenta explícitamente las variantes que perdieron (IQ4_XS con solo 41 % de expertos en VRAM), lo que sirve como referencia para experimentos de cuantización.
- Prototipado rápido con API compatible con OpenAI: Strata expone un endpoint compatible, lo que facilita integrar el modelo en aplicaciones existentes sin reescribir clientes.

## Benchmarks y rendimiento

Datos reportados por la receta en una RTX 3060 12 GB con 64 GB de RAM:

| Metrica | Valor |
|---|---|
| Generación, prompt corto | 128 tok/s |
| Generación a 8K de contexto | 134 tok/s |
| Generación a 60K de contexto | 116 tok/s |
| Generación a 118K de contexto | 110 tok/s |
| Generación a 238K de contexto | 99 tok/s |
| Prefill (procesamiento de prompt) | ~1.770 tok/s |
| Prefill con segunda RTX 3060 | ~2.720 tok/s |
| HumanEval+ (subconjunto de 40) | 35/40 |
| GSM8K (subconjunto de 40) | 39/40 |
| Needle-in-a-haystack (32K/64K/110K) | 9/9 |
| Rechazos con vector de control | 0/10 |
| Rechazos sin vector de control | 4/10 |
| Cobertura de expertos en VRAM (IQ3_XXS) | 61 % |
| Cobertura de expertos en VRAM (IQ4_XS) | 41 % |

No se han publicado resultados de benchmarks estándar completos (MMLU, HumanEval completo, GSM8K completo) en la información disponible.

## Requisitos de hardware

- VRAM: 12 GB (toda la tarjeta RTX 3060 se llena con la caché de expertos).
- RAM del sistema: ~20 GB adicionales para los expertos no cacheados y la tabla PLE.
- GPU recomendadas: RTX 3060 12 GB (validada); una segunda RTX 3060 añade solo ~5 % en generación pero mejora el prefill a ~2.720 tok/s.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB; no se han validado otras GPU de consumo en la información disponible.
- Sistema validado: Ubuntu 24.04, driver 595.91 (CUDA 13.2), Intel i7-9700K, 64 GB DDR4.
- Opciones de despliegue: motor Strata 0.2.29 (Terminal 0.1.78, engine `strata-q4-lite` 0.1.77), con endpoint compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la receta.
- Latencia y throughput: ver tabla de benchmarks (99-134 tok/s de generación según contexto; ~1.770 tok/s de prefill).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta receta) | 35B totales, ~3B activos | 256K | Apache 2.0 | GGUF vía Strata | 99-134 tok/s en RTX 3060 12 GB |
| Variante IQ4_XS del mismo modelo | 35B totales, ~3B activos | 256K | Apache 2.0 | GGUF | Solo 41 % de expertos en VRAM; más lenta según la receta |
| Modelos comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se proporcionan alternativas en la información |

## Limitaciones y advertencias

- La receta no contiene pesos: es necesario descargar los GGUF de ISTA-DASLab y unsloth, y el vector de control de alesha-pro por separado.
- Solo se ha validado en Linux (Ubuntu 24.04); aunque Strata soporta Windows, la receta no lo ha comprobado.
- El rendimiento depende críticamente de que el 61 % de los expertos quepa en VRAM; con cuantizaciones de 4 bits la cobertura baja al 41 % y la velocidad se degrada por transferencias PCIe.
- El modo sin censura (0/10 rechazos) implica que el modelo puede generar contenido que otros modelos rechazarían; requiere revisión y filtrado en producción.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgo en la información disponible.
- Los benchmarks reportados son subconjuntos de 40 preguntas, no las evaluaciones completas, por lo que no son directamente comparables con cifras estándar de MMLU o HumanEval completo.
- La licencia Apache 2.0 se aplica al modelo base; conviene verificar las condiciones de los artefactos de terceros (ISTA-DASLab, unsloth, alesha-pro) antes de uso comercial.
- Idiomas soportados no documentados en la información disponible.
- La configuración requiere editar manualmente el JSON de ejecución de Strata para añadir el vector de control; no es un proceso de un solo comando.

## Enlaces

- Repositorio de la receta: https://huggingface.co/rubenespada-es/Qwen4-35B-A3B-Uncensored-RTX3060-Recipe
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización GSQ-RCO del tronco: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantización GGUF de unsloth (tabla PLE): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Vector de control sin censura: https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Motor de inferencia Strata: https://github.com/Niko1221/Strata
- Instalador de Strata: https://github.com/Niko1221/Strata/releases/latest/download/install.sh
