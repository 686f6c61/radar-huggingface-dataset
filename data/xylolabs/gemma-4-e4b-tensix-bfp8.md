# Xylolabs/gemma-4-E4B-Tensix-BFP8

## Resumen

`Xylolabs/gemma-4-E4B-Tensix-BFP8` es una exportación cuantizada en bloque (block floating point) del modelo multimodal `google/gemma-4-E4B`, publicada por Xylolabs y empaquetada en tiles nativos para las NPU Tensix de Tenstorrent (Blackhole y Wormhole). El repositorio contiene dos variantes empaquetadas: `bfp8-packed/` (pesos de atención y MLP en `bfloat8_b`, resto en `bf16`) y `bfp4-packed/` (atención y MLP en `bfloat4_b`, resto en `bf16`), con un tamaño de repositorio de 16,0 GB.

El objetivo del proyecto no es ofrecer un checkpoint genérico para GPU, sino un formato listo para ejecutar en aceleradores Tenstorrent mediante `tensix-runner` v0.2.0 o superior, evitando la conversión en tiempo de carga y aprovechando el formato de bloque `bfloat8_b`/`bfloat4_b` del hardware Tensix. El pipeline declarado es `any-to-any`, lo que indica que la conversión conserva las capacidades multimodales del modelo base (imagen y audio soportados en Blackhole desde `tensix-runner` v0.2.0).

Su relevancia radica en ser una alternativa fuera del ecosistema NVIDIA para servir un modelo de la familia Gemma 4 en hardware de bajo consumo: el fabricante reporta entre 26,0 y 76,8 tokens/s de decodificación a batch 1 con consumos de 54,5 a 202,8 W según configuración, y una divergencia KL media frente a BF16 de 0,00186 (bfp8) y 0,05101 (bfp4) sobre 8.176 posiciones de texto en inglés y coreano.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modelo base google/gemma-4-E4B (arquitectura interna no detallada en la model card); exportacion con empaquetado de pesos en tiles Tensix |
| Parametros totales | no disponible (el recuento del hub figura como no verificado y no debe inferirse del tamaño de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (en los benchmarks se evalúan prompts de 512 tokens y decodificación con profundidad de 0 y 4096 tokens) |
| Tipos de cuantizacion | block floating point bfloat8_b y bfloat4_b en atención y MLP; bf16 en el resto de pesos; empaquetado en tiles Tensix |
| Idiomas soportados | no disponibles (la evaluación de KL cubre texto en inglés y coreano) |
| Licencia | Apache 2.0 (con cambios documentados en NOTICE) |
| Formato de pesos | safetensors empaquetados en tiles Tensix (carpetas bfp8-packed/ y bfp4-packed/); desembalables a bf16 con tensix_bfp.packed unpack |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base ni su proceso de entrenamiento. Lo que sí describe es el proceso de conversión aplicado: un esquema de cuantización en bloque (block floating point, BFP) que convierte las matrices de atención y de la MLP a formatos `bfloat8_b` (8 bits por elemento con exponente compartido por bloque) o `bfloat4_b` (4 bits con exponente compartido), manteniendo el resto de los tensores en `bf16`. Los pesos se empaquetan en tiles alineados con las unidades de matriz del core Tensix para que la ejecución no requiera reorganizar los datos en cada carga.

El procedimiento se apoya en el proyecto `tensix-bfp-gptq` de Xylolabs, que también aporta el comando de desembalaje a `bf16`. La fidelidad numérica se mide como divergencia KL media frente a la referencia BF16 sobre 8.176 posiciones: 0,00186 con bfp8 y 0,05101 con bfp4. Los datos de entrenamiento, el número de tokens, el uso de RLHF o DPO y la composición del dataset del modelo base no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en modo multimodal `any-to-any` heredado del modelo base, con entrada de imagen y audio soportada en la plataforma Blackhole con `tensix-runner` v0.2.0 o posterior.
- Decodificación autoregresiva greedy; en el hardware evaluado se reporta coincidencia 32/32 tokens con la implementación de referencia en `transformers`.
- Ejecución de prompts de hasta al menos 512 tokens (medida `pp512`) y decodificación con contexto de hasta 4096 tokens (`tg128 d4096`).
- Soporte multilingüe no declarado explícitamente; la evaluación de calidad cubre inglés y coreano.
- Compatibilidad con ejecución en paralelo de tensor (TP2 y TP4) sobre varias chips o unidades.
- Soporte de tool calling, agentes, modo thinking, matemáticas o capacidades de razonamiento específicas: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en aceleradores Tenstorrent: despliegue de un modelo Gemma 4 de tamaño E4B en Blackhole p300c (TT-QuietBox 2) usando `tensix-runner`, obteniendo entre 26 y 77 tokens/s a batch 1 con un consumo de 55-203 W, sin depender de GPU NVIDIA.
- Servicio de bajo consumo energético para atención al cliente en entorno de borde: los 67,0 W y 0,87 J/token de la configuración bfp4 a 1 chip permiten sostener una conversación multi-turno en el mismo dispositivo donde se captura la interacción.
- Análisis de documentos con imagen y audio: gracias al pipeline `any-to-any` y al soporte `--image`/`--audio` en Blackhole, el modelo puede transcribir o resumir audio y describir imágenes en una máquina de escritorio con NPU dedicada.
- Prototipado de pipelines multimodales sin GPU: el formato ya empaquetado evita el proceso de conversión de pesos grandes, de modo que un investigador puede validar la calidad de Gemma 4 E4B en tensores BFP8 y medir la pérdida de fidelidad (KL 0,00186) frente a BF16.
- Despliegue con requisitos de soberanía o licencia permisiva: la licencia Apache 2.0 del repositorio y la ausencia de dependencias propietarias permiten integrar el modelo en productos internos.
- Escalado horizontal con TP2/TP4: la variante bfp4 a 4 chips alcanza 76,81 tokens/s en decodificación sin degradación severa frente a 1 chip (58,83 tokens/s), útil cuando se prioriza el ancho de banda total del nodo.
- Generación de texto en inglés y coreano para el mercado asiático: la calibración y la evaluación de KL se realizaron sobre WikiText-2 y Wikipedia en coreano, por lo que es un punto de partida razonable para ese par de idiomas.

## Benchmarks y rendimiento

Los únicos datos publicados son de rendimiento en inferencia (no de calidad por tarea) sobre Blackhole p300c, batch 1, decodificación trivial, modo trazado, `ttnn 0.83.0`. Todas las filas reproducen los 32/32 tokens greedy de la referencia en `transformers`.

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| bfp4-packed/ | 1c trazado (--kernels, 2026-12-15) | 2.028 | 58,83 | 63,24 | 67,0 | 0,870 |
| bfp4-packed/ | 2c TP2 (--kernels, 2026-12-16) | 3.449 | 74,98 | 71,49 | 106,6 | 1,212 |
| bfp4-packed/ | 4c TP4 (--kernels, 2026-12-16) | 3.812 | 76,81 | 66,96 | 193,8 | 2,173 |
| bfp8-packed/ | 1c trazado (--kernels, 2026-12-15) | 3.174 | 54,84 | 54,40 | 64,4 | 1,091 |
| bfp8-packed/ | 2c TP2 (--kernels, 2026-12-18) | 2.833 | 62,05 | 64,45 | 116,2 | 1,506 |
| bfp8-packed/ | 4c TP4 (--kernels, 2026-12-18) | 3.961 | 72,93 | 71,22 | 202,8 | 2,439 |
| bfp4-packed/ | 1c trazado stock (2026-12-12) | 4.776 | 26,8 | 26,4 | 55,4 | 2,09 |
| bfp8-packed/ | 1c trazado stock (2026-12-12) | 4.865 | 26,0 | 25,4 | 54,5 | 2,13 |

Calidad frente a BF16 (divergencia KL media sobre 8.176 posiciones de WikiText-2 y Wikipedia en coreano):

| Carpeta | Tamaño (GB) | KL media frente a BF16 |
|---|---:|---:|
| bfp4-packed/ | 11,775 | 0,05101 |
| bfp8-packed/ | 13,720 | 0,00186 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware de destino exclusivo: NPU Tenstorrent Tensix (Blackhole p300c, Wormhole como familia citada por las marcas registradas). El repositorio no está pensado para ejecutarse en GPU convencionales; para CUDA/ROCm debe usarse el modelo base o un checkpoint GGUF de terceros.
- VRAM no aplica: no hay requisito de VRAM de GPU; los pesos deben residir en la memoria del chip Tensix. Tamaño de los artefactos: 11,775 GB la variante bfp4 y 13,720 GB la bfp8.
- Multi-chip: soporta TP2 y TP4 sobre varias unidades; las pruebas publicadas se ejecutaron en una TT-QuietBox 2 (4 chips Blackhole p300c).
- Consumo: 54,5-67,0 W con 1 chip, 106,6-116,2 W con 2 chips y 193,8-202,8 W con 4 chips.
- Eficiencia energética: el mejor dato es 0,870 J/token (bfp4, 1 chip, --kernels) frente a 2,09-2,13 J/token con el trazado stock.
- peticiones por segundo y latencia por petición completas: no disponibles; solo se reportan tokens/s agregados a batch 1.
- Opciones de despliegue: `tensix-runner` v0.2.0 o posterior (CLI `tensix-runner run`), descarga mediante `hf download`; desembalaje a bf16 con `python -m tensix_bfp.packed unpack` de `tensix-bfp-gptq`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Cuantización / formato | Tamaño | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-Tensix-BFP8 | bfp8/bfp4 en tiles Tensix + bf16 | 13,72 GB (bfp8) / 11,78 GB (bfp4) | no disponible | 54,8-76,8 tok/s a batch 1 en Blackhole | Apache 2.0 |
| google/gemma-4-E4B (base) | bf16 | no disponible en la información | no disponible | no disponible | según la card del modelo base |
| Alternativas cuantizadas para GPU del mismo modelo base | GGUF/AWQ/GPTQ (no listadas) | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos comparativos de otros checkpoints de la familia Gemma 4, ni de un modelo rival de igual tamaño con métricas publicadas, por lo que el resto de la comparativa queda como no disponible.

## Limitaciones y advertencias

- Acoplamiento total al hardware Tenstorrent: el formato de tiles no es directamente consumible por GPUs; requiere `tensix-runner` v0.2.0 o posterior y `ttnn 0.83.0` en los benchmarks publicados.
- La variante bfp4 tiene una divergencia KL media 27 veces mayor que la bfp8 (0,05101 frente a 0,00186) sobre datos de texto en inglés y coreano; el impacto en tareas de razonamiento o con otros idiomas no está medido.
- El modelo base es una versión "E4B" de la familia Gemma 4; la model card no detalla parámetros totales ni activos, y el recuento del hub figura como no verificado, por lo que no deben hacerse estimaciones de memoria basadas en él.
- Idiomas soportados no declarados: la única evidencia empírica de calidad es texto en inglés y coreano; otros idiomas, incluido el castellano, no están validados.
- Riesgo de alucinación y sesgos del modelo base: no se documentan evaluaciones de seguridad, sesgos ni políticas de moderación en la model card.
- El reparto de memoria y el comportamiento multimodal (`--image`, `--audio`) no están cubiertos por las tablas de benchmarks, que solo miden texto.
- Licencia Apache 2.0 sobre el artefacto de conversión; conviene verificar aparte la licencia del modelo base `google/gemma-4-E4B` antes de uso comercial en producción.
- Proyecto comunitario: la propia card aclara que no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- Los resultados de rendimiento dependen de la versión concreta de `tensix-runner` y de si se compilan los kernels (`--kernels`): la decodificación varía de 26,0 tokens/s en modo stock a más del doble con kernels optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-e4b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización y desembalaje: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks (BENCHMARKS.md): incluido en el repositorio del modelo
