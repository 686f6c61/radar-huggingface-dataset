# Neurips-2026-MLIntern-Repro/VIPER-R1

## Resumen

VIPER-R1 es un conjunto de dos adaptadores LoRA (SFT y GRPO) construidos sobre el modelo base Qwen2.5-VL-7B-Instruct, desarrollado por el equipo Neurips-2026-MLIntern-Repro. El modelo aborda la regresión simbólica en el dominio de la física: a partir de gráficas y observaciones de medidas de sistemas físicos simulados, el adaptador genera la ecuación que describe el sistema. Se distribuye como repositorio PEFT con dos subcarpetas independientes (`sft/` y `grpo/`), cada una con sus pesos, configuración, salidas de evaluación y verificador.

El proyecto se presenta como un artefacto de reproducibilidad: publica el dataset OpenPhysSymbol (5.000 sistemas simulados) y dos adaptadores entrenados con recetas propias (no una reproducción exacta del paper de referencia). El adaptador SFT se seleccionó por validación en el paso 750; el adaptador GRPO completó los 24 pasos configurados. Ambos usan el mismo conjunto fijo de 128 casos de validación `family_v2` y obtienen puntuaciones de Jaccard estructural muy próximas (0,545 y 0,544), sin que GRPO demuestre una mejora clara.

Es relevante para investigadores que trabajan en razonamiento científico multimodal, regresión simbólica asistida por modelos de lenguaje y pipelines de verificación reproducible con artefactos abiertos y hashes fijados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal Qwen2.5-VL-7B-Instruct (vision-language) |
| Parametros totales | 7B (modelo base); adaptadores LoRA: rango 16 en lenguaje, rango 32 en proyector |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-VL-7B-Instruct; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite cuantizacion estandar de Qwen2.5-VL) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); libreria peft |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT sobre Qwen2.5-VL-7B-Instruct en la revision `cc594898137f460bfe9f0759e9844b3ce807cfb5`. Se entrenan dos adaptadores separados: uno de SFT (tres epocas, 750 pasos, checkpoint seleccionado por validacion) y otro de GRPO (inicializado desde el SFT, 24 pasos completos con 384 rollouts de entrenamiento y sin clipping). Los dos adaptadores son alternativas mutuamente excluyentes: el de GRPO ya incluye la inicializacion SFT, por lo que no deben apilarse.

Los datos de entrenamiento provienen de `family_v2/train` del dataset OpenPhysSymbol: 4.000 sistemas simulados, cada uno con dos graficas y 100 observaciones redondeadas a cuatro cifras significativas. Los objetivos son exclusivamente la ecuacion (los tokens del prompt se excluyen de la perdida). El entrenamiento se realizo en el entorno `unsloth/unsloth:latest`. La verificacion usa Transformers + PEFT para inferencia portable, aunque la evaluacion historica empleo vLLM, por lo que las diferencias de backend deben reportarse.

## Capacidades

- Generacion de ecuaciones simbolicas a partir de graficas y observaciones de medidas (regresion simbolica multimodal).
- Razonamiento sobre series de medidas fisicas y ajuste de modelos.
- Procesamiento image-text-to-text: recibe imagenes (graficas) y texto (observaciones) y emite una ecuacion.
- Capacidades heredadas del base Qwen2.5-VL-7B-Instruct (vision, texto), aunque el adaptador esta especializado en el dominio fisico.
- Soporte de tool calling / function calling: no documentado para el adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles (`en`) segun la model card.
- Capacidad especial: dos variantes de entrenamiento (SFT y GRPO) seleccionables por subcarpeta, con verificador reproducible incluido.

## Casos de uso

- Investigacion en regresion simbolica: usar el adaptador para generar ecuaciones candidatas a partir de datos experimentales y compararlas con metodos clasicos de ajuste simbolico, aprovechando el formato estandarizado del dataset.
- Reproducibilidad de resultados: el verificador descarga el dataset con revision fijada, valida el SHA-256 del adaptador y puntua predicciones, lo que permite auditar y replicar la evaluacion en un entorno controlado.
- Docencia y formacion en fisica computacional: generar la ecuacion subyacente de un sistema simulado a partir de sus graficas y medidas para ilustrar el proceso de modelado.
- Benchmarking de adaptadores: comparar SFT frente a GRPO sobre el mismo conjunto de validacion `family_v2` para estudiar el efecto del RL en tareas de regresion simbolica.
- Analisis de datos experimentales asistido: dado un conjunto de observaciones y su representacion grafica, obtener una ecuacion candidata que sirva como punto de partida para el analisis manual.
- Auditoria de pipelines de IA cientifica: emplear el par de adaptadores y sus hashes como caso de estudio de trazabilidad y verificacion en flujos de publicacion de artefactos abiertos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre los 128 casos fijos de validacion `family_v2`:

| Subcarpeta | Etapa | Jaccard estructural | Parseados / casos | Cap hits |
|---|---|---:|---:|---:|
| sft | 3 epocas SFT, 750 pasos | 0,544996 | 128/128 | 0 |
| grpo | SFT -> 24 pasos GRPO | 0,543713 | 128/128 | 0 |

La diferencia pareada es de -0,001283, con intervalo bootstrap descriptivo al 95 % de [-0,014469, 0,017204]. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El resultado de 0,886 de un ajustador de libreria conocida no es una puntuacion del modelo.

## Requisitos de hardware

- VRAM estimada: el base de 7B en bfloat16 requiere aproximadamente 14-16 GB; con cuantizacion de 4 bits, en torno a 5-7 GB. El adaptador LoRA anade una sobrecarga minima.
- GPU recomendadas: A100, H100 o L40S para inferencia en bfloat16; RTX 4090 (24 GB) suficiente para el base en bfloat16.
- Cabe en GPU de consumo: si, en RTX 4090 y en GPUs con 16 GB o mas en bfloat16; en 4 bits, en GPUs de 8-12 GB.
- Opciones de despliegue: Transformers + PEFT (ruta oficial del verificador), vLLM (usado en la evaluacion historica), entorno Docker `unsloth/unsloth:latest`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VIPER-R1 | 7B (LoRA) | no disponible | Regresion simbolica fisica multimodal | apache-2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct | 7B | no disponible | Vision-lenguaje general | apache-2.0 | Hugging Face |
| Adaptadores SFT/GRPO genericos sobre Qwen2.5-VL | 7B | no disponible | Variable | segun autor | Hugging Face |

No se dispone de comparativas publicadas frente a otros modelos especializados en regresion simbolica en la informacion disponible.

## Limitaciones y advertencias

- El adaptador GRPO no demuestra una mejora clara sobre el SFT; la diferencia de validacion es practicamente nula y el intervalo incluye el cero.
- El test split de `visibility_v5` no es held-out para estos modelos porque las asignaciones entre configuraciones difieren; debe evaluarse con `family_v2`.
- La comparacion numerica original de la Table 1 del paper no fue evaluada de forma independiente.
- El mapa de calor de oclusion de titulos corresponde al checkpoint liberado por los autores, no a estos adaptadores; la auditoria de intervencion sobre estos adaptadores no se ha realizado.
- El resultado de 0,886 de un ajustador de libreria conocida no es una puntuacion del modelo.
- Riesgo de alucinacion de ecuaciones fisicamente plausibles pero incorrectas; el modelo esta especializado en dominios simulados del dataset.
- Idioma limitado al ingles.
- Uso comercial permitido por la licencia apache-2.0, pero el modelo esta pensado como artefacto de investigacion y no como producto.
- Backend de inferencia: la evaluacion historica uso vLLM y la verificacion portable usa Transformers + PEFT; las diferencias deben reportarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/VIPER-R1
- Dataset OpenPhysSymbol: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/OpenPhysSymbol
- Modelo base Qwen2.5-VL-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Space interactivo: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro (URL truncada en la model card)
