# Xylolabs/DaisyRose-27B-Tenstorrent-Tensix

## Resumen

DaisyRose-27B-Tenstorrent-Tensix es una version cuantizada del modelo RadixArk/DaisyRose-27B, empaquetada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole) mediante el stack tt-metal/ttnn. El objetivo no es otro que permitir correr un modelo de 27.000 millones de parametros dentro del ecosistema de IA de Tenstorrent, tradicionalmente menos cubierto que NVIDIA o AMD, con pesos ya compilados en formato de tiles Tensix.

La cuantizacion emplea formato de punto flotante por bloques (BFP4): las capas MLP usan `bfloat4_b`, las capas de atencion `bfloat8_b` y las normas y embeddings se mantienen en `bf16`. El repositorio ocupa 22,4 GB, frente a los aproximadamente 54 GB que ocuparia una version BF16 equivalente, lo que reduce tanto el espacio en disco como el trafico de memoria durante la inferencia.

Su relevancia radica en que acompana a las herramientas de ejecucion (`tensix-runner`, `tensix-kernels`, `tensix-bfp-gptq`, `oTensix`), con metricas publicadas de throughput y consumo energetico en Blackhole, lo que permite estimar costes reales de despliegue en hardware Tenstorrent. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura exacta del modelo base no detallada en la informacion disponible) |
| Parametros totales | 27B (por nombre e ID del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4: MLP `bfloat4_b`, atencion `bfloat8_b`, normas y embeddings `bf16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix en `bfp4-packed/`; desempaquetables a BF16 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (GPTQ con formato bloque flotante, segun el repositorio `tensix-bfp-gptq`) del modelo base RadixArk/DaisyRose-27B, de aproximadamente 27.000 millones de parametros. No se dispone en la informacion proporcionada de detalles del preentrenamiento del modelo base (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO), por lo que esos datos deben consultarse en la ficha de RadixArk/DaisyRose-27B.

La innovacion tecnica principal del repositorio es el empaquetado de pesos en tiles Tensix y el esquema de precision mixta por bloques: las matrices de las capas MLP se almacenan en `bfloat4_b` (4 bits por bloque con exponente compartido), las proyecciones de atencion en `bfloat8_b` y las normas y embeddings en `bf16`. Segun la model card, la cuantizacion tiene un KL medio frente a BF16 de 0,03091 y mantiene un Top-1 del 92,92 %. Ademas, se publica una comparacion de decodificacion greedy-32 frente a transformers con coincidencia 32/32 y un PCC por capa >= 0,999989 en configuraciones de 1, 2 y 4 chips, lo que indica que la cuantizacion introduce desviaciones minimas en la salida.

## Capacidades

- Generacion de texto en ingles y otros idiomas (idiomas no declarados explicitamente en la ficha).
- Ejecucion en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante tt-metal y TT-NN.
- Modo de decodificacion especulativa disponible en el stack (MTP), aunque las metricas publicadas son con MTP desactivado.
- Trazado (`--trace`) para acelerar la decodificacion en tensix-runner.
- Desempaquetado a BF16 con `tensix-bfp-gptq` para verificar o reprocesar los pesos.
- Integracion con `oTensix` bajo el alias corto `daisyrose:27b`.
- Capacidades de razonamiento, codigo y tool calling del modelo base no detalladas en la informacion disponible.

## Casos de uso

- Inferencia local sobre TT-QuietBox 2 en configuracion Blackhole: el modelo se ejecuta en 1, 2 o 4 chips con throughput medido de entre 18 y 48 tok/s en decodificacion sostenida, adecuado para prototipos de laboratorio y demostraciones con hardware Tenstorrent.
- Servicio de generacion de texto con requisitos de eficiencia energetica: los datos publicados indican 4,43 J/tok con 1 chip y 5,60 J/tok con 4 chips, lo que permite dimensionar costes energeticos reales frente a alternativas GPU.
- Validacion de cuantizacion BFP4 en pipelines de investigacion: el repositorio publica KL medio y Top-1 frente a BF16, y permite reproducir checkpoints para estudiar la degradacion de modelos de 27B al bajar a 4 bits.
- Benchmarking de kernel en tt-metal/ttnn: al ofrecer metricas de prefill (pp512 de hasta 2.094 tok/s con 4 chips) y decode (tg128, d4096), sirve como referencia para comparar kernels propios en Tensix.
- Despliegue en entornos sin NVIDIA: para organizaciones que ya disponen de Wormhole o Blackhole, este repositorio evita la necesidad de un stack CUDA y ofrece un camino de ejecucion listo con `tensix-runner`.
- Reproduccion y trazabilidad de modelos abiertos: el modelo base y las modificaciones quedan documentadas en `NOTICE` y en el repositorio de cuantizacion, lo que facilita auditorias bajo licencia Apache 2.0.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL medio frente a BF16 | 0,03091 |
| Top-1 (%) | 92,92 |
| Prefill pp512, 1 chip Blackhole (p300c) | 973,32 tok/s |
| Decode tg128, 1 chip | 18,08 tok/s |
| Decode d4096, 1 chip | 17,47 tok/s |
| Decode sostenido, 1 chip | 18,88 tok/s |
| Consumo, 1 chip | 83,7 W (4,431 J/tok) |
| Prefill pp512, 2 chips | 1.427,17 tok/s |
| Decode tg128, 2 chips | 28,51 tok/s |
| Decode d4096, 2 chips | 28,07 tok/s |
| Decode sostenido, 2 chips | 29,81 tok/s |
| Consumo, 2 chips | 141,9 W (4,761 J/tok) |
| Prefill pp512, 4 chips | 2.094,71 tok/s |
| Decode tg128, 4 chips | 45,60 tok/s |
| Decode d4096, 4 chips | 44,95 tok/s |
| Decode sostenido, 4 chips | 48,43 tok/s |
| Consumo, 4 chips | 271,0 W (5,596 J/tok) |

Condiciones: Blackhole p300c con limite de placa de 180 W, batch 1, decodificacion trazada sin MTP, tensix-runner del 15-12-2026 (1 chip) y 17-12-2026 (2 y 4 chips), tensix-kernels del 14-12-2026 sobre TT-NN 0.83.0. Comparativa greedy-32 frente a transformers: coincidencia 32/32 y PCC por capa >= 0,999989 en 1, 2 y 4 chips. No se proporcionan resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix, concretamente Wormhole y Blackhole (probado en Blackhole p300c / TT-QuietBox 2).
- Tamanio de los pesos empaquetados: 22,4 GB, lo que condiciona el numero minimo de chips necesarios segun la memoria por chip disponible (no detallada en la informacion).
- Escalado medido: 1, 2 y 4 chips con throughput y consumo crecientes (ver tabla de benchmarks).
- No se indica soporte ni viabilidad en GPU de consumo (RTX 4090 y similares): los pesos estan en formato de tiles Tensix y requieren el stack tt-metal/TT-NN, no llama.cpp, vLLM u Ollama.
- Herramientas de despliegue: `tensix-runner` (v0.4.0 de tensix-kernels como referencia), `oTensix` (alias `daisyrose:27b`) y `tensix-bfp-gptq` para desempaquetado a BF16.
- La primera ejecucion compila kernels y tarda mas; las cifras publicadas corresponden a ejecuciones ya compiladas y trazadas.
- Latencia: no se publica latencia por token ni time-to-first-token; solo throughput (tok/s) y energia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| RadixArk/DaisyRose-27B (modelo base) | ~27B | no disponible | no disponible | no disponible en esta ficha | GPU generica (BF16) |
| Xylolabs/DaisyRose-27B-Tenstorrent-Tensix | ~27B | no disponible | KL 0,03091 / Top-1 92,92 %; hasta 48,4 tok/s en 4 chips Blackhole | Apache 2.0 | Tenstorrent Tensix (Wormhole, Blackhole) |
| Otras cuantizaciones a 4 bits de modelos de 27B | ~27B | diverso | no disponible | depende del autor | GPU CUDA / CPU |

No se dispone en la informacion proporcionada de resultados comparativos frente a cuantizaciones GGUF, AWQ o GPTQ de modelos equivalentes.

## Limitaciones y advertencias

- Orientado exclusivamente a hardware Tenstorrent Tensix; no es ejecutable directamente en GPU NVIDIA, AMD ni CPU con herramientas convencionales.
- La cuantizacion BFP4 introduce una degradacion medible (KL 0,03091, Top-1 92,92 %), que puede afectar tareas sensibles aunque la decodificacion greedy coincida con BF16 en 32 tokens.
- Los numeros de rendimiento son de batch 1 y decodificacion trazada sin MTP; el throughput con lotes mayores o con MTP no esta publicado.
- No se declaran los idiomas soportados, la longitud de contexto ni las capacidades concretas (tool calling, agentes, vision) del modelo base en la informacion disponible.
- Los datos de entrenamiento y alineacion del modelo base no se detallan aqui; hay que consultar la ficha de RadixArk/DaisyRose-27B para evaluar sesgos y riesgos de alucinacion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Las modificaciones respecto al modelo base se documentan en `NOTICE`; la licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos correspondientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/DaisyRose-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/daisyrose-27b-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- BENCHMARKS.md: https://huggingface.co/Xylolabs/DaisyRose-27B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
