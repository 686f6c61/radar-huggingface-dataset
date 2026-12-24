# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4 es una exportación cuantizada en block-floating-point del modelo base nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, publicada por el autor Xylolabs y orientada específicamente al silicio Tenstorrent Tensix. El modelo está pensado para ejecutarse sobre aceleradores Tenstorrent Blackhole mediante la pila de software tt-metal, ttnn y el runner propio tensix-runner, no sobre GPUs convencionales de NVIDIA o AMD.

El objetivo es doble: reducir el peso del checkpoint en disco hasta aproximadamente 19 GB en su carpeta bfp4-packed/ manteniendo una degradación de calidad controlada (KL medio de 0,0524 frente a la referencia BF16) y ofrecer una alternativa de inferencia energéticamente eficiente. En el hardware Blackhole p300c, el modelo alcanza alrededor de 132,84 tok/s en decodificación con un chip (61,8 W) y hasta 185,60 tok/s con dos chips en tensor paralelo (111,1 W).

El interés actual radica en el soporte de cuantización bfloat4_b y bfloat8_b sobre la arquitectura Tensix, la verificación de fidelidad frente a BF16 (PCC por capa de 0,999989 y paridad greedy en 31 de 32 casos) y su posición como proyecto comunitario independiente. El proyecto no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible en la información proporcionada (modelo base NVIDIA Nemotron-3 Nano, con módulos Mamba-2 y expertos enrutados según la model card) |
| Parámetros totales | no disponible (la model card no verifica el recuento; no se infiere del tamaño del repo) |
| Parámetros activos | no disponible (la nomenclatura A3B y la presencia de expertos enrutados y compartidos sugiere un MoE, pero no se confirma en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat4_b (Mamba-2 de entrada, expertos enrutados y compartidos, proyecciones up/down); bfloat8_b (atención y Mamba-2 de salida); bf16/fp32 en el resto |
| Idiomas soportados | en, es, fr, de, ja, it |
| Licencia | NVIDIA Nemotron Open Model License (license_name: nvidia-nemotron-open-model-license) |
| Formato de pesos | safetensors en la carpeta bfp4-packed/ (block-floating-point empaquetado) |

## Arquitectura y entrenamiento

La información disponible describe una exportación cuantizada, no un entrenamiento propio. El modelo deriva de nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 y se redistribuye con una rejilla de cuantización mixta: bfloat4_b para la entrada del bloque Mamba-2 y para las proyecciones up/down de los expertos enrutados y compartidos, bfloat8_b para la atención y la salida del bloque Mamba-2, y bf16/fp32 para el resto de tensores. La presencia explícita de bloques Mamba-2 y de expertos enrutados y compartidos indica una arquitectura híbrida con componentes SSM y MoE, aunque los detalles de número de capas, dimensión oculta y número de expertos no están disponibles en la información proporcionada.

El proceso de cuantización se evalúa mediante BLOCK-FLOATING-POINT con KL medio de 0,0524 sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano). Una medición anterior publicada antes del 22 de diciembre de 2026 arrojaba 0,0543, pero se calculó frente a una referencia BF16 con un paso de tiempo mínimo de Mamba-2 de 0,001 que el modelo oficial no utiliza; esa discrepancia se documenta como corrección metodológica. Los detalles de entrenamiento del modelo base (tokens, composición del dataset, RLHF o DPO) no están disponibles.

## Capacidades

- Generación de texto en seis idiomas: inglés, español, francés, alemán, japonés e italiano.
- Utilización de bloques Mamba-2 y expertos enrutados para modelar secuencias largas (la arquitectura del modelo base lo sugiere, sin métricas de contexto publicadas).
- Inferencia de precisión mixta con bfloat4_b y bfloat8_b sobre Tensix.
- Integración con la pila Tenstorrent tt-metal y ttnn mediante tensix-runner.
- Ejecución en modo decodificación trazada (`--kernels`) con soporte para tensor paralelo TP2 y TP4.
- Compatibilidad declarada con la librería transformers en los metadatos (pipeline: text-generation).
- Soporte de thinking mode, tool calling, agentes, razonamiento multi-paso o visión: no disponible en la información proporcionada.

## Casos de uso

- Inferencia en servidores Tenstorrent Blackhole: despliegue en TT-QuietBox 2 con un chip para una única instancia con ~132,84 tok/s en decodificación y un consumo de 61,8 W, adecuado para entornos con restricciones energéticas.
- Escalado horizontal en tensor paralelo TP2: con dos chips se obtiene hasta 185,60 tok/s (d0) y 182,76 tok/s (d4096), útil para despliegue de alto rendimiento dentro del mismo sistema TT-QuietBox 2 con un coste de 111,1 W.
- Evaluación de la calidad de cuantización: usar la carpeta bfp4-packed/ junto con BENCHMARKS.md para reproducir el KL medio de 0,0524 y la PCC por capa de 0,999989 frente a la referencia BF16.
- Investigación y docencia sobre formatos block-floating-point: sirve como ejemplo práctico de cuantización a bfloat4_b y bfloat8_b en aceleradores Tensix.
- Generación de texto multilingüe (en/es/fr/de/ja/it) con modelos de código abierto y licencia de uso restringido, para prototipos o productos internos que cumplan la NVIDIA Nemotron Open Model License.
- Integración en pipelines de prueba y validación: comparar la paridad greedy (31 de 32 casos) frente a la versión BF16 antes de fijar una versión de modelo en producción.
- Benchmarking comparativo de plataformas: usar el runner y las métricas de pp512 (365 tok/s con un chip) para medir latencia y throughput en diferentes configuraciones de hardware.

## Benchmarks y rendimiento

La model card publica mediciones en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, `--kernels` trazado, ttnn 0.83.0; PCC por capa de 0,999989, paridad greedy 31/32). Las filas de la tabla corresponden a la rejilla previa al empaquetado con valores idénticos a los de `bfp4-packed/`.

| Configuración | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Consumo (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 chip | 1 | 365 | 132,84 | 130,04 | 61,8 | 0,459 |
| TP2 | 2 | no disponible | 185,60 | 182,76 | 111,1 | 0,599 |
| TP4 | 4 | no disponible | 127,17 | 127,11 | 177,8 | 1,398 |

Métricas de calidad publicadas: KL medio de 0,0524 sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano), comparado con la referencia BF16.

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Ejecución orientada a aceleradores Tenstorrent Tensix; la model card solo documenta pruebas en Blackhole p300c dentro de un TT-QuietBox 2.
- Tamaño del repositorio: 19,0 GB; el corpus de pesos `bfp4-packed/` ocupa 19,006 GB empaquetados.
- Configuración de un chip: 61,8 W y 132,84 tok/s en tg128 d0.
- Configuración de dos chips (TP2): 111,1 W y hasta 185,60 tok/s.
- Configuración de cuatro chips (TP4): 177,8 W y hasta 127,17 tok/s.
- Software: tt-metal, ttnn 0.83.0 y el runner XylolabsInc/tensix-runner; el modelo también declara compatibilidad con transformers en el metadato de librería, pero no se especifican requisitos ni resultados de inferencia en GPU.
- VRAM estimada para inferencia en GPU, GPUs recomendadas (A100, H100, RTX 4090), compatibilidad con GPU de consumo y opciones de despliegue vLLM, llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- La model card no publica latencias por token ni throughput para configuraciones distintas de las de Blackhole p300c.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4 | Exportación cuantizada block-floating-point para Tenstorrent Tensix | 19,0 GB en disco; parámetros no disponibles | no disponible | 132,84 tok/s (1 chip, Blackhole p300c); 185,60 tok/s (TP2) | NVIDIA Nemotron Open Model License | Hugging Face (Xylolabs) |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | Modelo base en BF16 | no disponible | no disponible | Referencia de calidad (KL = 0 como blanco de comparación); sin throughput en la información disponible | NVIDIA Nemotron Open Model License | Hugging Face (nvidia) |
| Alternativas generalistas de ~30B en formato GGUF/AWQ/GPTQ | Cuantizaciones para GPU | no disponible | no disponible | no disponible | variable según autor | Hugging Face |

La comparativa detallada frente a terceros modelos en cuantización bfloat4 u otras plataformas no está disponible en la información proporcionada. La diferencia clave de esta ficha es el soporte nativo de Tenstorrent Tensix, no documentado para el modelo base nvidia.

## Limitaciones y advertencias

- Riesgo de alucinación: no se han publicado evaluaciones específicas (por ejemplo, TruthfulQA o HaluEval); la cuantización a bfloat4_b introduce una degradación medida por KL, y el modelo base conserva el riesgo típico de los LLM en generación libre.
- Idiomas: la cobertura declarada se limita a en, es, fr, de, ja, it; no hay soporte documentado para otros idiomas.
- Contexto: la longitud de contexto no está publicada en la información proporcionada; las pruebas tg128 d4096 confirman decodificación con el contexto lleno a 4.096 posiciones en hardware, sin garantizar generalización a secuencias más largas.
- Hardware: el modelo está pensado para Tensix; los resultados de rendimiento solo están validados en Blackhole p300c. No se documenta despliegue en GPUs NVIDIA, AMD ni Apple.
- Licencia: la NVIDIA Nemotron Open Model License no es Apache 2.0 ni MIT. Las modificaciones deben documentarse (el archivo NOTICE lo hace); los scripts auxiliares son Apache 2.0 (`CODE_LICENSE`). Hay que revisar los términos antes de uso comercial.
- Escalado: el TP4 empeora el rendimiento (127,17 tok/s y 1,398 J/tok frente a 132,84 tok/s y 0,459 J/tok de un chip), por lo que el despliegue de 4 chips no resulta ventajoso según los datos publicados.
- Estado del proyecto: es un proyecto comunitario independiente, no afiliado, respaldado ni patrocinado por Tenstorrent Inc. Los derechos sobre las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Nomenclatura: la nomenclatura "30B-A3B" indica parámetros totales y activos según el autor del modelo base, pero el recuento de parámetros en esta ficha está marcado como no verificado en la información disponible y no debe usarse para dimensionar memoria.
- Compatibilidad de herramientas: no se informa de soporte de tool calling, function calling, técnicas de razonamiento o capacidades de agentes; los pipelines que dependan de estas funciones requieren validación adicional.

## Enlaces

- Página de Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg (y siguientes recursos del mismo repositorio)
- Benchmarks: BENCHMARKS.md (incluido en el repositorio del modelo)
