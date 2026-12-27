# Xylolabs/GR00T-N1.7-3B-Tenstorrent-Tensix

## Resumen

GR00T-N1.7-3B-Tenstorrent-Tensix es una cuantización de precisión reducida del modelo fundacional de robótica y visión-lenguaje-acción (VLA) nvidia/GR00T-N1.7-3B, publicada por Xylolabs. El paquete contiene pesos calibrados previamente sobre las rejillas BFP8 y BFP4 de Tenstorrent TT-NN, tanto para el backbone visión-lenguaje como para la cabeza de acción DiT de 32 capas, con el fin de ejecutarlos sobre hardware Tenstorrent (arquitectura Blackhole) mediante el runtime tensix-runner.

La propuesta resuelve un problema práctico: llevar un modelo VLA de 3.000 millones de parámetros a aceleradores Tensix con una pérdida de precisión mínima frente a la referencia BF16. Según la model card, el artefacto bfp8 de 6,91 GB alcanza una correlación de acción (PCC) de 0,999986 sobre 40 frames retenidos de LIBERO y una coincidencia exacta con TT-NN en las 432 capas verificadas.

Es relevante hoy porque consolida el corredor de despliegue robótico en hardware no NVIDIA, con cuantización que preserva casi exactamente el comportamiento cerrado del modelo original y consume potencia muy baja (33-34 W en un único p300c). El artefacto es un proyecto de la comunidad Xylolabs, no afiliado a Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: backbone vision-lenguaje con cabeza de accion DiT de 32 capas (derivada de nvidia/GR00T-N1.7-3B); cuantizada para TT-NN |
| Parametros totales | 3B (nombre del modelo base; no se detalla desglose por subred) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (rejilla 8 bits, empaquetado TT-NN) y BFP4 (rejilla 4 bits, OBS/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (license: other, license_name: nvidia-open-model-license) |
| Formato de pesos | safetensors, con precalibracion BF16 sobre rejillas TT-NN BFP8/BFP4 |
| Tamano del repo | 13,8 GB |
| Revisión base | nvidia/GR00T-N1.7-3B en el commit 373d34e2723d |

## Arquitectura y entrenamiento

El modelo es una cuantización del GR00T-N1.7-3B de NVIDIA, un modelo fundacional robótico de tipo visión-lenguaje-acción. La model card describe la estructura como un backbone visión-lenguaje más una cabeza de acción DiT de 32 capas; el backbone procesa imágenes y observaciones del entorno, y la cabeza DiT genera las acciones que controla el robot. Esta ficha cubre la versión cuantizada, no el entrenamiento original del modelo base: no se ofrecen detalles propios sobre número de tokens, composición del dataset ni fases de RLHF/DPO o entrenamiento preferencial.

La innovación técnica concreta es el método de cuantización: Xylolabs precalibra los pesos sobre las rejillas numéricas BFP8 y BFP4 que entiende Tenstorrent TT-NN, y despliega el resultado en formato safetensors con layout TT-NN [in, out]. El artefacto bfp4 emplea cuantización OBS/GPTQ en lugar de redondeo simple (RTN), lo que persigue conservar el comportamiento de acción. Según los datos de la model card, el bfp4 logra PCC 0,999938 frente a BF16, nRMSE 0,01113 y 432/432 coincidencias exactas con TT-NN, mientras un comparador bfloat4_b RTN baja a PCC 0,999727 y nRMSE 0,02356.

## Capacidades

- Control robótico y generación de acciones: el modelo recibe observaciones visuales y produce acciones de robot (tipo VLA); está especializado en tareas de manipulación evaluadas en LIBERO.
- Comprensión de escenas y lenguaje: el backbone visión-lenguaje interpreta imágenes y entradas textuales (capacidad VLM), verificada en la model card mediante verificaciones de similitud coseno respecto a la referencia BF16 (VLM Cos 0,999895 en bfp8 y 0,999440 en bfp4).
- Ejecución en hardware Tenstorrent: compatible con tensix-runner y TT-NN 0.83.0 sobre Blackhole, con layout preempaquetado y coincidencia exacta de todas las capas verificadas (TT-NN Exact 432/432 en bfp4).
- Evaluación de bucle cerrado: la model card demuestra uso en pares de ejecuciones MuJoCo con GR00T-N1.7-LIBERO, con tasas de éxito del 97,3% en 150 episodios con el artefacto bfp4.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, matemáticas, código, audio ni modo thinking.

## Casos de uso

- Manipulación robótica sobre hardware Tenstorrent: ejecutar el modelo directamente en una tarjeta Blackhole p300c (33-34 W) para tareas de acción en un entorno de inferencia de borde; la latencia de 150,7-150,96 ms por paso y la rejilla precalibrada lo hacen adecuado para control de bucle cerrado con presupuesto energético muy ajustado.
- Control de robots móviles o de laboratorio en bucle cerrado: en las pruebas LIBERO, la versión bfp4 mantuvo 146/150 episodios exitosos combinados (97,3%), por lo que puede usarse como sustituto de la referencia BF16 cuando el clúster no dispone de GPUs NVIDIA.
- Teleoperación y demostraciones: el backbone visión-lenguaje permite recibir instrucciones y observaciones mientras la cabeza DiT genera las acciones, utilizable en bancos de pruebas de robótica con hardware Tenstorrent.
- Investigación en cuantización de modelos VLA: los artefactos bfp8 y bfp4, junto con el comparador RTN documentado, sirven como referencia reproducible para estudiar pérdida de precisión en cabezas de acción DiT.
- Prototipado de aplicaciones de robotica con presupuesto energético reducido: el consumo de 33-34 W por carpeta en p300c (batch 1) permite incorporar inferencia robótica en plataformas donde una GPU convencional no cabe ni por potencia ni por coste.
- Validación de pipelines de cuantización: el repositorio incluye BENCHMARKS.md, quant_report.json y MANIFEST, de modo que un equipo puede reproducir los números de PCC, nRMSE y deriva del efector final (EEF drift) antes de desplegar el modelo en producción.

## Benchmarks y rendimiento

Concordancia de acción con BF16 sobre 40 frames retenidos de LIBERO (H200, PyTorch 2.9.0+cu128, Transformers 4.57.3):

| Build | Carpeta | Pesos (GB) | Action PCC | Cos | nRMSE | MSE | VLM Cos | VLM Rel-L2 | TT-NN Exact |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 reference | - | - | 1.000000 | 1.000000 | 0.00000 | 0.000000 | 1.000000 | 0.00000 | - |
| Xylolabs 8-bit grid (TT-NN packed) | bfp8/ | 6.91 | 0.999986 | 0.999986 | 0.00527 | 0.000030 | 0.999895 | 0.01832 | packed on load |
| Native [in, out] bfloat4_b RTN | comparator | - | 0.999727 | 0.999727 | 0.02356 | 0.000596 | 0.998507 | 0.09031 | 432/432 |
| Xylolabs 4-bit grid (OBS/GPTQ) | bfp4/ | 6.91 | 0.999938 | 0.999938 | 0.01113 | 0.000133 | 0.999440 | 0.05566 | 432/432 |

Evaluación de bucle cerrado con GR00T-N1.7-LIBERO en ejecuciones pareadas de MuJoCo:

| Arm | Spatial (100) | L10 (50) | Combined (150) | nRMSE (S / L10) | EEF drift (S / L10) |
|---|---:|---:|---:|---:|---:|
| BF16 reference | 96/100 (96,0%) | 47/50 (94,0%) | 143/150 (95,3%) | 0.000 / 0.000 | 0.00 / 0.00 cm |
| Uniform bfloat8_b (RTN) | 96/100 (96,0%) | 47/50 (94,0%) | 143/150 (95,3%) | 0.022 / 0.023 | 0.92 / 3.73 cm |
| Uniform bfloat4_b (native [in, out] RTN) | 95/100 (95,0%) | 46/50 (92,0%) | 141/150 (94,0%) | 0.219 / 0.138 | 2.15 / 6.45 cm |
| bfp4/ (native [in, out] OBS/GPTQ) | 98/100 (98,0%) | 48/50 (96,0%) | 146/150 (97,3%) | 0.096 / 0.088 | 1.20 / 5.24 cm |

Rendimiento en Blackhole p300c (180 W nominal, batch 1, modo safe, eid=0, TT-NN 0.83.0, tensix-runner del 2026-12-20):

| Carpeta | Modo | ms | Hz | W |
|---|---|---:|---:|---:|
| bfp8/ | traced | 150,96 | 6,62 | 33,0 |
| bfp4/ | traced | 150,70 | 6,64 | 34,0 |

## Requisitos de hardware

- Acelerador: 1 unidad Tenstorrent Blackhole p300c (180 W nominales); la model card reporta consumo real de 33-34 W en la medición de referencia.
- VRAM/peso: los artefactos bfp8 y bfp4 ocupan 6,91 GB cada uno; el repositorio completo mide 13,8 GB.
- No se dispone de datos para GPUs NVIDIA de consumo (RTX 4090, etc.) ni para A100/H100: la cuantización está orientada a TT-NN y no se documenta su ejecución en CUDA.
- Runtime de despliegue: tensix-runner (repositorio de Xylolabs) sobre TT-NN 0.83.0.
- Latencia y throughput reportados: 150,7-150,96 ms por paso y 6,62-6,64 Hz en p300c, batch 1, modo traced.
- Requisitos de software para medir la fidelidad de la cuantización: PyTorch 2.9.0+cu128 y Transformers 4.57.3 sobre H200 (solo para el análisis comparativo en la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs GR00T-N1.7-3B-Tenstorrent-Tensix (bfp4) | 3B | no disponible | LIBERO combinado 146/150 (97,3%); PCC 0,999938 frente a BF16 | NVIDIA Open Model License | Hugging Face, repo de 13,8 GB |
| nvidia/GR00T-N1.7-3B (BF16) | 3B | no disponible | Referencia: LIBERO combinado 143/150 (95,3%) | NVIDIA Open Model License | Hugging Face |
| Uniform bfloat4_b RTN (comparador de la model card) | 3B | no disponible | LIBERO combinado 141/150 (94,0%); PCC 0,999727 | no disponible | no disponible como modelo independiente |
| GR00T-N1.7-LIBERO | no disponible | no disponible | Usado para la evaluación de bucle cerrado | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo independiente: está restringido al commit 373d34e2723d de nvidia/GR00T-N1.7-3B y a la rejilla numérica TT-NN; no se documenta su uso fuera de tenstorrent/tensix.
- Licencia: NVIDIA Open Model License, con condiciones de uso comercial y redistribución que deben revisarse antes de producción; la ficha indica licencia "other" en metadatos de Hugging Face.
- Sesgos y comportamiento multilingüe: la información disponible no documenta idiomas ni sesgos; los campos correspondientes están marcados como "no disponible".
- Riesgo de alucinación y precisión: la model card no reporta tasas de alucinación en el backbone visión-lenguaje; las métricas reportadas son de similitud con BF16 y de éxito en tareas robóticas de LIBERO.
- Precisión de cuantización: aunque muy alta, la concordancia nunca es exacta; en la prueba de bucle cerrado el artefacto bfp4 muestra una deriva residual del efector final de 1,20 cm y 5,24 cm (S/L10), frente a 0,00 cm de la referencia BF16.
- Hardware: requiere Blackhole p300c y TT-NN 0.83.0; no se documenta soporte en Wormhole ni en GPUs convencionales.
- Aviso legal: Xylolabs declara que el proyecto es comunitario y no está afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Adopción nula en el momento de la consulta: 0 descargas y 0 likes, de modo que la validación de la comunidad es muy limitada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/GR00T-N1.7-3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Revisión concreta del modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B/tree/373d34e2723d
- Modelo de evaluación LIBERO: https://huggingface.co/nvidia/GR00T-N1.7-LIBERO
- Guía de ejecución (model zoo): https://modelzoo.xylolabs.com/m/gr00t-n1.7-3b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Documentos referenciados por la model card: BENCHMARKS.md, quant_report.json, MANIFEST y NOTICE (incluidos en el repositorio de Hugging Face)
