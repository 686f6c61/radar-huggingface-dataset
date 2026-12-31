# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix

## Resumen
NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix es una exportación en block floating point del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, publicada por Xylolabs y optimizada para hardware Tenstorrent Tensix (tt-metal, ttnn, tt-forge). Con un total de 30.000 millones de parámetros y 3.000 millones activos (arquitectura MoE), el modelo está pensado para inferencia eficiente en aceleradoras Tenstorrent, incluidas Blackhole y Wormhole. Resuelve el problema de ejecutar modelos de lenguaje de gran tamaño en hardware no convencional mediante cuantización block floating point y kernels específicos.

La relevancia de esta ficha radica en que permite desplegar un modelo de 30B con activación A3B en chips de bajo consumo (180 W de TDP en Blackhole p300c) sin dependencias de CUDA. El formato cuantizado reduce el peso empaquetado a 19,006 GB y mantiene una divergencia KL media de 0,0524 frente al modelo BF16 de referencia, con paridad codiciosa de 31/32 en las pruebas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con bloques Mamba-2), según los tags y la model card |
| Parametros totales | 30B (NVIDIA-Nemotron-3-Nano-30B-A3B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: bfloat4_b, bfloat8_b, bf16 y fp32 (carpeta `bfp4-packed/`) |
| Idiomas soportados | en, es, fr, de, ja, it (se menciona también coreano en la evaluación de KL) |
| Licencia | nvidia-nemotron-open-model-license (license: other) |
| Formato de pesos | safetensors (repo de 19,0 GB) |

## Arquitectura y entrenamiento
El modelo base es un MoE de 30B parámetros totales y 3B activos denominado NVIDIA-Nemotron-3-Nano-30B-A3B. La exportación de Xylolabs emplea cuantización block floating point sobre los tensores de Mamba-2 de entrada y sobre los expertos enrutados y compartidos (up/down) en `bfloat4_b`; la atención y la salida de Mamba-2 se mantienen en `bfloat8_b`, y el resto en bf16/fp32. El pipeline de cuantización se apoya en las herramientas tensix-bfp-gptq, tensix-runner y tensix-kernels, y la ejecución se realiza con tt-metal/ttnn y tt-forge.

No se han publicado en la model card detalles del corpus de entrenamiento ni de fases de alineación (RLHF/DPO) para el modelo base. Sí se documenta la evaluación de la cuantización: la divergencia KL media de 0,0524 se calcula sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano), y se reporta una correlación PCC por capa de 0,999989.

## Capacidades
- Generación de texto en seis idiomas: inglés, español, francés, alemán, japonés e italiano.
- Capacidad de mezcla de expertos (MoE) con 30B totales y 3B activos, orientada a un coste de cómputo por token reducido.
- Decodificación autoregresiva compatible con el runner tensix-runner y con oTensix (nombre corto `nemotron3-nano:30b`).
- Ejecución en chips Tenstorrent Tensix mediante kernels compilados (tt-metal/ttnn, tt-forge).
- No se documentan en la model card capacidades específicas de tool calling, agentes, visión, audio ni modo de razonamiento (etiquetas think).

## Casos de uso
- Inferencia de bajo consumo en Blackhole p300c: con 61,8 W y 0,459 J/token en el perfil medido (batch 1, decodificación simple), el modelo es adecuado para despliegues donde el consumo energético es una restricción crítica.
- Servicio en TT-QuietBox 2 con tensor parallelism: la configuración TP2 alcanza 185,60 tok/s en tg128, útil para servir varios usuarios concurrentes sobre dos chips.
- Prototipos de modelos MoE en hardware abierto: sirve para validar pipelines de cuantización block floating point en entornos Tenstorrent sin depender de CUDA.
- Evaluación comparativa de calidad de cuantización: los datos de KL, PCC y paridad de 31/32 permiten reproducir estudios de degradación frente al BF16.
- Investigación en inferencia multi-chip: la configuración TP4 con 127,17 tok/s permite experimentar con particionado de expertos y tensores en cuatro chips.
- Integración en agentes de código con tensix-runner: el flujo quickstart con prompt para agentes permite lanzar el modelo en entornos de desarrollo automatizados.

## Benchmarks y rendimiento

Evaluación de cuantización (BFP4 frente a BF16):

| Métrica | Valor |
|---|---:|
| Mean KL (8.188 posiciones en inglés y coreano) | 0,0524 |
| Layer PCC | 0,999989 |
| Paridad greedy | 31/32 |

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, traced `--kernels`, ttnn 0.83.0):

| Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|
| 1 | 365 | 132,84 | 130,04 | 61,8 | 0,459 |
| 2 (TP2) | — | 185,60 | 182,76 | 111,1 | 0,599 |
| 4 (TP4) | — | 127,17 | 127,11 | 177,8 | 1,398 |

No se han publicado resultados de benchmarks estándar de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM/espacio: el repo empaquetado ocupa 19,006 GB, por lo que se necesita al menos ese espacio en disco o memoria del dispositivo objetivo.
- Hardware principal: Tenstorrent Blackhole p300c (medido) y compatibilidad declarada con la familia Tensix (Wormhole y Blackhole en los tags y avisos).
- Configuraciones validadas: 1 chip, 2 chips (TP2) y 4 chips (TP4) en TT-QuietBox 2.
- Consumo: 61,8 W con un chip, 111,1 W con TP2 y 177,8 W con TP4 en las pruebas publicadas.
- Despliegue: tensix-runner (v0.4.0) con tensix-kernels; también disponible en oTensix como `nemotron3-nano:30b`.
- No se documenta compatibilidad con CUDA, llama.cpp, vLLM, TGI ni Ollama, ni que quepa en GPU de consumo como RTX 4090.
- La primera ejecución compila los kernels y es más lenta que las siguientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix | 30B totales / 3B activos | no disponible | nvidia-nemotron-open-model-license | Tenstorrent Tensix |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B totales / 3B activos | no disponible | nvidia-nemotron-open-model-license | GPU (BF16) |
| Otros formatos cuantizados del mismo base | 30B totales / 3B activos | no disponible | nvidia-nemotron-open-model-license | no disponible |

El modelo comparativo más directo es el base BF16 del propio NVIDIA; la exportación de Xylolabs reduce el tamaño empaquetado a 19,006 GB y adapta los pesos al formato block floating point de Tensix, a cambio de una divergencia KL media de 0,0524.

## Limitaciones y advertencias
- El formato `bfloat4_b`/`bfloat8_b` es específico de Tenstorrent Tensix; no es directamente portable a GPUs comerciales.
- La cuantización introduce una divergencia KL de 0,0524 y una pérdida de paridad greedy de 1/32 frente al modelo BF16.
- No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K), por lo que la calidad en tareas concretas no está verificada de forma pública.
- La longitud de contexto y las capacidades de tool calling o agentes no están documentadas en la info disponible.
- Los idiomas de entrenamiento documentados no incluyen chino, coreano (aunque se usó en la evaluación de KL) ni portugués.
- Licencia nvidia-nemotron-open-model-license: es necesario revisar las condiciones del fichero LICENSE antes de uso comercial.
- Proyecto comunitario e independiente; Tenstorrent no lo respalda ni patrocina.
- El uso de 4 chips (TP4) reduce el rendimiento frente a 2 chips en las pruebas publicadas (127,17 frente a 185,60 tok/s), con un coste energético de 1,398 J/token.
- Tamaño de descarga elevado (19,006 GB) y necesidad de compilar kernels en el primer arranque.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels (v0.4.0): https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
