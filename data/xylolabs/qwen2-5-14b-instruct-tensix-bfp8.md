# Xylolabs/Qwen2.5-14B-Instruct-Tensix-BFP8

## Resumen

Qwen2.5-14B-Instruct-Tensix-BFP8 es una cuantización del modelo Qwen2.5-14B-Instruct de Alibaba Qwen, empaquetada específicamente para aceleradores Tenstorrent Tensix (Wormhole y Blackhole) por Xylolabs. No es un modelo nuevo: los pesos se reorganizan en tiles Tensix con precisión block-floating-point (bfloat8_b y bfloat4_b) para ejecutarse sobre la pila tt-metal/ttnn sin conversiones en tiempo de ejecución.

El interés de esta ficha está en que permite ejecutar un transformer denso de 14.000 millones de parámetros en hardware NPU alternativo a GPU, con métricas de rendimiento y consumo energético publicadas (hasta 44,84 tok/s de decode sostenido en 4 chips Blackhole p300c con la variante BFP4, y 43,41 tok/s con BFP8, con 219,7 W de consumo agregado). Es un artefacto de despliegue, no una mejora algorítmica: la calidad se mide por la divergencia KL frente a los pesos BF16 originales.

La relevancia actual es acotada pero clara: sirve a quien evalúe Tenstorrent como alternativa de inferencia en producción, y aporta una cuantificación reproducible (KL de 0,00248 para BFP8 y 0,10044 para BFP4 sobre 16.104 posiciones) que permite decidir si la pérdida de precisión es aceptable para su caso de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-14B-Instruct); pesos empaquetados en tiles Tensix con block-floating-point |
| Parametros totales | 14B (heredados del modelo base; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del runtime tensix-runner) |
| Tipos de cuantizacion | BFP8 (`bfp8-packed/`: attention y MLP en `bfloat8_b`, resto en `bf16`), BFP4 (`bfp4-packed/`: gate/up del MLP en `bfloat4_b`, attention y down del MLP en `bfloat8_b`, resto en `bf16`) |
| Idiomas soportados | Ingles declarado en la model card (el calculo de KL incluye texto en coreano) |
| Licencia | Apache 2.0 (coincide con el modelo base; modificaciones anotadas en `NOTICE`) |
| Formato de pesos | safetensors empaquetados como tiles Tensix; se pueden desempaquetar a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-14B-Instruct, un transformer denso de 14.000 millones de parámetros ajustado con instrucciones. Xylolabs no entrena ni afina los pesos: aplica una cuantización block-floating-point orientada a la microarquitectura Tensix y empaqueta los tensores en tiles con el layout que espera tt-metal/ttnn, de modo que el runtime no tenga que reordenar pesos en cada carga.

La cuantización es mixta y selectiva. En BFP8, las capas de atención y MLP usan `bfloat8_b` y el resto permanece en `bf16`. En BFP4, las proyecciones gate y up del MLP bajan a `bfloat4_b`, atención y la proyección down del MLP quedan en `bfloat8_b`, y el resto en `bf16`. La fidelidad se reporta como divergencia KL media frente a BF16 sobre 16.104 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano): 0,00248 para BFP8 y 0,10044 para BFP4. El empaquetado ocupa 17,161 GB en BFP8 y 13,764 GB en BFP4, frente a los 27,8 GB del repositorio completo.

La validación de corrección que publica el autor es una comparación greedy de 32 tokens contra transformers: 32/32 en 1 y 2 chips, 31+1/32 en 4 chips, con un PCC mínimo por capa de 0,999957. El decode es "plain traced" con MTP desactivado, es decir, sin decodificación especulativa.

## Capacidades

- Generación de texto en inglés con el comportamiento instruct del modelo base Qwen2.5-14B-Instruct.
- Razonamiento, matemáticas y generación de código heredados del modelo base (no se documentan evaluaciones específicas en esta ficha).
- Ejecución nativa en NPU Tenstorrent Wormhole y Blackhole mediante tt-metal, ttnn y tt-forge; el runtime de referencia es tensix-runner.
- Dos perfiles de precisión intercambiables por carpeta: BFP8 (mayor fidelidad) y BFP4 (menor huella y mayor velocidad).
- Desempaquetado a BF16 para inspección o para ejecutar en otras pilas.
- No se documenta soporte de tool calling, modo thinking, visión, audio ni capacidades de agente en la información proporcionada.

## Casos de uso

- Inferencia en NPU Tenstorrent en lugar de GPU: el paquete está pensado para cargarse directamente en Wormhole o Blackhole vía tensix-runner, evitando el coste de portar y reempaquetar pesos desde safetensors estándar.
- Servicio de chat en inglés con requisitos de eficiencia energética: con BFP8 en un solo Blackhole p300c se obtienen 23,46 tok/s sostenidos con 70,3 W y 2,996 J/tok, una métrica útil cuando el presupuesto térmico o eléctrico manda sobre el throughput.
- Escalado horizontal en TT-QuietBox 2: pasar de 1 a 4 chips lleva el decode sostenido de 27,89 a 44,84 tok/s en BFP4, con un coste de 216,7 W; sirve para dimensionar clústeres pequeños de inferencia.
- Evaluación de cuantización agresiva: el par BFP8/BFP4 con KL medida permite decidir empíricamente si la pérdida de 0,10044 de KL en BFP4 es tolerable para la tarea antes de desplegar.
- Investigación en compiladores y kernels: el repositorio tensix-kernels y la comparación greedy contra transformers ofrecen una referencia reproducible para validar nuevas implementaciones de operadores en tt-metal.
- Prototipado de pipelines de generación de código o resolución de problemas matemáticos en inglés, siempre que el entorno de ejecución sea Tenstorrent y no se requiera contexto largo documentado.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), p300c de 180 W TDP, batch 1, decode trazado sin MTP:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.176,35 | 28,08 | 25,81 | 27,89 | 78,3 | 2,809 |
| `bfp4-packed/` | 2 | 656,57 | 36,57 | 33,09 | 37,40 | 123,1 | 3,291 |
| `bfp4-packed/` | 4 | 4.440,57 | 44,65 | 39,87 | 44,84 | 216,7 | 4,834 |
| `bfp8-packed/` | 1 | 1.881,53 | 22,55 | 21,73 | 23,46 | 70,3 | 2,996 |
| `bfp8-packed/` | 2 | 608,54 | 32,91 | 30,23 | 33,60 | 126,6 | 3,770 |
| `bfp8-packed/` | 4 | 3.709,43 | 42,06 | 37,90 | 43,41 | 219,7 | 5,061 |

Fidelidad frente a BF16:

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 13,764 | 0,10044 |
| `bfp8-packed/` | 17,161 | 0,00248 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras de prefill no son monótonas con el número de chips (por ejemplo, 2.176,35 tok/s con 1 chip frente a 656,57 con 2 en BFP4), lo que sugiere que la configuración de 2 chips no estaba optimizada en la versión medida.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole; las mediciones publicadas son sobre Blackhole p300c (180 W TDP) en TT-QuietBox 2.
- Huella de pesos empaquetados: 17,161 GB en BFP8 y 13,764 GB en BFP4, más el overhead de runtime y caché KV.
- No se proporcionan cifras de VRAM para GPU: estos pesos no están pensados para CUDA y requerirían desempaquetado a BF16 (27,8 GB de repositorio) para usarse en otra pila.
- Despliegue: tensix-runner con tensix-kernels y TT-NN 0.83.0; el desempaquetado a BF16 se hace con `tensix-bfp-gptq`.
- Throughput de referencia: 23,46 tok/s sostenidos con 1 chip en BFP8 y 44,84 tok/s con 4 chips en BFP4; energía entre 2,809 y 5,061 J/tok según configuración.
- No se documentan opciones de despliegue en vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-Tensix-BFP8 | 14B (denso) | No disponible | KL 0,00248 a BF16; 23,46 tok/s sostenidos en 1 chip Blackhole | Apache 2.0 | Hugging Face, 42 descargas |
| Qwen/Qwen2.5-14B-Instruct | 14B (denso) | No disponible en esta informacion | Referencia BF16 del anterior | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen2.5-14B-Instruct (GPTQ, AWQ, GGUF) | 14B (denso) | Depende del runtime | No disponible | Apache 2.0 (heredada) | Hugging Face |

La comparativa relevante no es de calidad sino de plataforma: este paquete solo es competitivo si el destino es hardware Tenstorrent. Frente al BF16 original reduce la huella de 27,8 GB a 17,161 GB (BFP8) o 13,764 GB (BFP4) con la penalización de KL indicada.

## Limitaciones y advertencias

- Es un artefacto de cuantización, no un modelo nuevo: hereda todos los sesgos y limitaciones de Qwen2.5-14B-Instruct.
- La model card declara únicamente inglés; el cálculo de KL incluye coreano, pero no hay garantía de calidad multilingüe en generación.
- BFP4 introduce una divergencia KL de 0,10044 frente a BF16, unas 40 veces mayor que BFP8 (0,00248); no es adecuado para tareas sensibles a la precisión sin validación previa.
- La corrección verificada se limita a 32 tokens greedy; no hay evaluación de degradación en generaciones largas ni en contexto extenso.
- Los pesos están empaquetados en tiles Tensix: no son cargables directamente en transformers sin desempaquetar, y el flujo de ejecución depende de tensix-runner, tensix-kernels y TT-NN 0.83.0, versiones concretas que pueden romper la compatibilidad.
- La longitud de contexto efectiva no está documentada en la información disponible; no debe asumirse la del modelo base sin verificar el runtime.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas mencionadas pertenecen a Tenstorrent.
- Riesgo de alucinación no cuantificado en esta ficha; aplíquense las precauciones habituales de un modelo instruct de 14B.
- El repositorio tiene 42 descargas y 0 likes: no hay evidencia de uso en producción ni de soporte activo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-tenstorrent-tensix/
- Runtime: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de empaquetado/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
