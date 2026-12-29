# Xylolabs/clef-Tenstorrent-Tensix-BFP4

## Resumen

clef-Tenstorrent-Tensix-BFP4 es una versión cuantizada del modelo Cloudflare/clef, empaquetada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base es un modelo de decisión orientado a clasificación de texto, y esta variante aplica cuantización en bloque de punto flotante (block floating point, BFP) con formatos `bfloat4_b` y `bfloat8_b` para reducir el peso de los pesos y adaptarlos a los tiles nativos del hardware Tensix.

La ficha se publica bajo la licencia Apache 2.0, manteniendo la compatibilidad con el modelo base y el código de Cloudflare. El paquete incluye pesos empaquetados en `bfp4-packed/` con un tamaño de 23,371 GB y ofrece métricas de rendimiento sobre Blackhole (TT-QuietBox 2), además de scripts para desempaquetar los pesos a BF16 mediante la herramienta `tensix-bfp-gptq`.

Es relevante ahora porque permite ejecutar un modelo de clasificación de decisión sobre aceleradores Tensix de Tenstorrent con cuantización agresiva de 4 bits en las capas MLP y 8 bits en atención y DeltaNet, manteniendo una divergencia KL media de 0,00939 frente a BF16. Los idiomas declarados son inglés y coreano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Cloudflare/clef; capas MLP, atención y DeltaNet mencionadas en la cuantización) |
| Parámetros totales | no disponible (el recuento de parámetros no está verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks cubren de 152 a 16.384 tokens) |
| Tipos de cuantización | BFP4: MLP en `bfloat4_b`, atención y DeltaNet en `bfloat8_b`, resto en `bf16` |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, tiles Tensix empaquetados (`bfp4-packed/`) |

## Arquitectura y entrenamiento

El modelo base es Cloudflare/clef, un modelo de decisión para clasificación de texto. Esta variante no reentrena el modelo, sino que cuantiza los pesos para el hardware Tensix de Tenstorrent. La cuantización emplea block floating point con dos formatos: `bfloat4_b` para las capas MLP y `bfloat8_b` para atención y DeltaNet, dejando el resto de parámetros en `bf16`. Los pesos se empaquetan como tiles Tensix nativos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La innovación técnica destacable es el empaquetado de pesos en formato BFP para NPU Tensix, con un flujo de desempaquetado a BF16 mediante `tensix-bfp-gptq` y kernels de ejecución en `tensix-kernels`. La divergencia KL media frente a BF16 es de 0,00939, medida sobre 44 registros (55 preguntas) con longitudes de 152 a 16.384 tokens.

## Capacidades

- Clasificación de texto y toma de decisiones (pipeline `text-classification`, etiqueta `decision-model`).
- Generación de texto según el ejemplo de quickstart del model card ("What is the capital of France?").
- Soporte multilingüe limitado a inglés y coreano.
- Ejecución nativa sobre NPU Tensix de Tenstorrent (Wormhole, Blackhole) mediante `tensix-runner` y `tensix-kernels`.
- Desempaquetado a BF16 para uso con herramientas estándar.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Clasificación de decisiones en producción sobre hardware Tenstorrent: el modelo puede ejecutarse en NPU Blackhole o Wormhole con pesos BFP4, reduciendo el consumo energético (4,116 J/tok en 1 chip) frente a alternativas en GPU.
- Despliegue en entornos de borde con TT-QuietBox 2: con 4 chips se alcanzan 48,42 tok/s sostenidos en decode, adecuado para inferencia de clasificación en tiempo real.
- Evaluación de modelos cuantizados en BFP: útil para investigadores que comparan la fidelidad de la cuantización (KL media de 0,00939 frente a BF16) en tareas de clasificación.
- Integración en pipelines de CI/CD para validar la paridad numérica: el model card reporta coincidencia greedy-32 de 32/32 y PCC de capa >= 0,999992 frente a transformers.
- Filtrado y moderación de contenido en inglés y coreano: al ser un modelo de decisión, puede usarse para clasificar entradas en flujos de texto.
- Investigación en aceleradores abiertos: sirve como referencia para portar modelos de clasificación a la pila TT-NN y tt-metal.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de placa de 180 W, batch 1, decode trazado sin MTP):

| Configuración | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 972,41 | 18,39 | 18,03 | 18,86 | 77,6 | 4,116 |
| `bfp4-packed/` | 2 | 1.426,32 | 28,48 | 28,06 | 29,81 | 143,6 | 4,819 |
| `bfp4-packed/` | 4 | 2.094,75 | 45,60 | 44,98 | 48,42 | 271,3 | 5,602 |

Fidelidad de cuantización: KL media de 0,00939 frente a BF16 sobre 44 registros (55 preguntas, 152 a 16.384 tokens). Paridad greedy-32: 32/32 coincidencias con transformers y PCC de capa >= 0,999992 en configuraciones de 1, 2 y 4 chips. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent (Wormhole y Blackhole), no GPU convencional.
- Tamaño del paquete empaquetado: 23,371 GB en `bfp4-packed/`.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole en TT-QuietBox 2 (p300c, límite de placa de 180 W).
- Despliegue: `tensix-runner` con `tensix-kernels` (versión v0.4.0 en el quickstart) sobre TT-NN 0.83.0.
- Desempaquetado a BF16: `python -m tensix_bfp.packed unpack` mediante `tensix-bfp-gptq`.
- No se dispone de estimaciones de VRAM para GPU ni de compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ver tabla de benchmarks (18,39 a 48,42 tok/s en decode según número de chips).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-Tenstorrent-Tensix-BFP4 | no disponible | no disponible | KL 0,00939 vs BF16; 18,39-48,42 tok/s decode en Blackhole | apache-2.0 | Hugging Face (22 descargas) |
| Cloudflare/clef (base) | no disponible | no disponible | no disponible | apache-2.0 (según modelo base) | Hugging Face |
| Alternativas de clasificación en Tensix | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos de la misma categoría en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La cuantización BFP4 introduce pérdida de fidelidad (KL media de 0,00939 frente a BF16), relevante en tareas sensibles a la precisión.
- Idiomas soportados limitados a inglés y coreano.
- Dependencia de hardware específico: requiere NPU Tensix de Tenstorrent y la pila `tensix-runner`/`tensix-kernels`.
- La primera ejecución compila kernels y tarda más.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia Apache 2.0 permite uso comercial, con modificaciones registradas en `NOTICE` y scripts auxiliares bajo `CODE_LICENSE`.
- No se documentan sesgos conocidos ni riesgo de alucinación específico en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Cloudflare/clef
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/clef-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
