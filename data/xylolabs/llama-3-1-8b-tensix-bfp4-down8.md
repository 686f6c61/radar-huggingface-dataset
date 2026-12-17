# Xylolabs/Llama-3.1-8B-Tensix-BFP4-Down8

## Resumen

Llama-3.1-8B-Tensix-BFP4-Down8 es una cuantizacion del modelo base meta-llama/Llama-3.1-8B publicada por Xylolabs, disenada especificamente para aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). Los pesos se almacenan como tiles Tensix empaquetados con una precision por carpeta, empleando formatos de bloque flotante (block floating point) `bfloat4_b` y `bfloat8_b` propios de la unidad Tensix, en lugar de los formatos habituales de cuantizacion para GPU.

El repositorio ofrece dos variantes: una BFP4 (atencion y gate/up del MLP en `bfloat4_b`, down del MLP en `bfloat8_b`, resto en `bf16`) de 6,985 GB empaquetados, y una BFP8 (atencion y MLP en `bfloat8_b`, resto en `bf16`) de 9,535 GB. La variante BFP4 reporta una divergencia media de KL frente a BF16 de 0,03860 sobre 8.184 posiciones, mientras que la BFP8 baja a 0,00095.

Su relevancia radica en que demuestra la ejecucion de un modelo de 8B en hardware NPU de Tenstorrent con metricas publicadas de throughput, consumo y energia por token, lo que interesa a quien evalua alternativas de inferencia fuera del ecosistema CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizado en tiles Tensix |
| Parametros totales | No disponible en la informacion proporcionada (modelo base: Llama-3.1-8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` y `bfloat8_b` (BFP4 y BFP8); resto en `bf16` |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th (segun model card); el campo `language` de los metadatos indica solo `en` |
| Licencia | Llama 3.1 Community License + Acceptable Use Policy |
| Formato de pesos | Tiles Tensix empaquetados (carpetas `bfp4-packed/` y `bfp8-packed/`); convertibles a BF16 con `tensix-bfp-gptq` |
| Tamano del repo | 14,4 GB |
| Tamano empaquetado | BFP4: 6,985 GB; BFP8: 9,535 GB |

## Arquitectura y entrenamiento

Se trata de una cuantizacion post-entrenamiento (el tag `base_model_relation: quantized` y la referencia a GPTQ en el repositorio `tensix-bfp-gptq` indican un proceso de cuantizacion tipo GPTQ) del checkpoint meta-llama/Llama-3.1-8B. No se ha entrenado un modelo nuevo: se transforman los pesos del transformer original a formatos de bloque flotante nativos de Tensix y se empaquetan como tiles para su carga directa en la NPU.

La innovacion tecnica principal es el uso de `bfloat4_b` y `bfloat8_b`, formatos de bloque flotante que comparten exponente dentro de bloques de elementos, lo que reduce el coste de de-cuantizacion en la unidad Tensix. La precision se asigna por capas: en BFP4 se mantienen en 4 bits la atencion y las proyecciones gate/up del MLP, mientras que la proyeccion down del MLP y el resto de componentes quedan en 8 bits o BF16. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, al ser un proceso de cuantizacion sobre un modelo preentrenado.

## Capacidades

- Generacion de texto autoregresiva en modo decoder-only.
- Razonamiento, codigo y matematicas heredados del modelo base Llama-3.1-8B.
- Soporte multilingue segun la model card: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Compatibilidad con el stack de inferencia de Tenstorrent: tt-metal, TT-NN, tt-forge y el runner `tensix-runner`.
- Ejecucion con decodificacion trazada (traced decode) en Blackhole; la model card indica MTP desactivado en las mediciones.
- Verificacion de fidelidad: en 1 y 2 chips, la decodificacion greedy de 32 tokens coincide 32/32 con transformers y el PCC por capa es >= 0,999978.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia en NPU Tenstorrent Blackhole (TT-QuietBox 2): cargar la carpeta `bfp4-packed/` directamente con `tensix-runner` para servir generacion de texto en un chip con 57,48 tok/s en decode tg128 y 79,8 W de consumo.
- Despliegue con restricciones energeticas: la variante BFP4 reporta 1,101 J/token en un chip, lo que la hace adecuada para entornos donde el consumo por token es un criterio de seleccion.
- Escalado multi-chip: con 2 chips en TP2 se alcanzan 98,83 tok/s en tg128 y 106,74 tok/s sostenidos; con 4 chips en TP4, 105,97 tok/s en tg128 y 7.014,75 tok/s en prefill pp512, util para servir cargas concurrentes.
- Evaluacion de precision de cuantizacion: comparar BFP4 (KL 0,03860) y BFP8 (KL 0,00095) sobre WikiText-2 y Wikipedia en coreano para decidir el compromiso calidad/rendimiento en produccion.
- Investigacion en formatos de bloque flotante: usar el repositorio `tensix-bfp-gptq` para desempaquetar a BF16 y estudiar el impacto de la cuantizacion por capa en modelos Llama.
- Prototipado de pipelines de generacion de texto en entornos no CUDA: el modelo permite validar aplicaciones de chat o resumen sobre hardware Tensix sin reescribir el modelo base.
- Benchmarking de kernels: las cifras publicadas (prefill, decode, sostenido, energia) sirven como referencia para comparar versiones de `tensix-kernels` y TT-NN.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), p300c con limite de placa de 180 W, batch 1, decode trazado sin MTP:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.767,92 | 57,48 | 57,13 | 72,53 | 79,8 | 1,101 |
| `bfp8-packed/` | 1 | 3.594,48 | 54,05 | 46,19 | 54,03 | 84,4 | 1,564 |
| `bfp4-packed/` | 2 | 2.988,91 | 98,83 | 86,12 | 106,74 | 139,3 | 1,305 |
| `bfp8-packed/` | 4 | 7.014,75 | 105,97 | 91,01 | 104,39 | 224,1 | 2,147 |

Fidelidad de cuantizacion (KL media frente a BF16 sobre 8.184 posiciones en WikiText-2 test y Wikipedia en coreano):

| Carpeta | KL media |
|---|---:|
| `bfp4-packed/` | 0,03860 |
| `bfp8-packed/` | 0,00095 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole (probado en Blackhole p300c / TT-QuietBox 2).
- VRAM: no aplica en el sentido de GPU; los pesos se cargan en la memoria de la NPU Tensix. El tamano empaquetado es de 6,985 GB (BFP4) y 9,535 GB (BFP8).
- Configuraciones validadas: 1 chip, 2 chips (TP2) y 4 chips (TP4).
- No hay informacion sobre ejecucion en GPU consumer (RTX 4090, etc.); el formato de pesos es especifico de Tensix.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; descarga con `hf download`; desempaquetado a BF16 con `tensix-bfp-gptq`.
- Latencia y throughput: ver tabla de benchmarks (57,48 tok/s en tg128 con 1 chip BFP4; 98,83 tok/s con 2 chips; 105,97 tok/s con 4 chips BFP8).
- Consumo: 79,8 W (1 chip BFP4), 84,4 W (1 chip BFP8), 139,3 W (2 chips BFP4), 224,1 W (4 chips BFP8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia |
|---|---|---|---|---|---|
| Llama-3.1-8B-Tensix-BFP4-Down8 (este) | 8B (base) | No disponible | Tiles Tensix BFP4/BFP8 | Tenstorrent Wormhole/Blackhole | Llama 3.1 |
| Llama-3.1-8B-Tensix-BFP8 (misma familia) | 8B (base) | No disponible | Tiles Tensix BFP8 | Tenstorrent Wormhole/Blackhole | Llama 3.1 |
| meta-llama/Llama-3.1-8B (base) | 8B | 128K (segun model card de Meta; no verificable aqui) | safetensors BF16 | GPU/CPU | Llama 3.1 |

No se dispone en la informacion proporcionada de comparativas con cuantizaciones GGUF, AWQ o GPTQ para GPU del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia de KL de 0,03860 frente a BF16, aproximadamente 40 veces mayor que la BFP8 (0,00095); puede degradar tareas sensibles a precision.
- Los pesos estan empaquetados en formato Tensix y no son directamente cargables en transformers ni en motores CUDA; requieren desempaquetado a BF16 con `tensix-bfp-gptq` o ejecucion en hardware Tenstorrent.
- Los metadatos de Hugging Face listan `language: en`, mientras que la model card declara ocho idiomas; existe una discrepancia que conviene verificar antes de asumir soporte multilingue.
- Las mediciones de rendimiento son de batch 1 y decode trazado sin MTP; el throughput con lotes mayores o MTP activado no esta documentado.
- La licencia Llama 3.1 Community License impone condiciones de uso comercial y una politica de uso aceptable; es obligatorio revisar `LICENSE` y `USE_POLICY.md` antes de desplegar en produccion.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- No se documentan capacidades de tool calling, agentes o vision; no deben asumirse.
- El modelo hereda los sesgos y el riesgo de alucinacion del modelo base Llama-3.1-8B.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tensix-BFP4-Down8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md (referenciado en la model card, no enlazado directamente): no disponible como URL en la informacion proporcionada
