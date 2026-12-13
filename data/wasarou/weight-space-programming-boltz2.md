# wasarou/weight-space-programming-boltz2

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino treinta checkpoints Lightning editados directamente en el espacio de pesos (weight-space programming) a partir de Boltz-2 2.2.1, un modelo de prediccion de estructura de proteinas y complejos proteina-ligando desarrollado por el equipo de Boltz (MIT). El autor, wasarou, experimenta con modificaciones directas de tensores para intentar corregir errores de estereoquimica (configuracion R/S y geometria E/Z) en la generacion de conformeros de ligandos, sin reentrenamiento.

El problema que aborda es concreto: Boltz-2, como otros modelos de co-plegamiento, comete errores de asignacion estereoquimica y desviaciones en longitudes y angulos de enlace respecto a conformeros de referencia. La hipotesis del autor es que ciertos tensores pueden ajustarse quirurgicamente para mejorar estos aspectos sin degradar el resto del modelo. Los checkpoints v1 a v30 corresponden a distintas estrategias de edicion (proyecciones de nombre de ligando, condicionamiento directo de entrada, distancias de referencia, geometria balanceada, etc.).

Es relevante ahora como caso de estudio metodologico: el autor publica resultados negativos con rigor estadistico (intervalos de confianza, remuestreo por grupos biologicos, evaluacion congelada en validacion y test), algo poco habitual. Ninguno de los treinta candidatos cumple el criterio original de cero errores R/S y E/Z en los 209 sistemas con menor error de enlace y angulo, por lo que se trata de checkpoints de investigacion no validados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Boltz-2, prediccion de estructura proteina-ligando) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints Lightning en precision original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | checkpoints Lightning (.ckpt), 30 ficheros v1-v30 |

## Arquitectura y entrenamiento

Los ficheros son checkpoints Lightning derivados del checkpoint de estructura de Boltz-2 (`boltz2_conf.ckpt`, SHA-256 `090e82ac8c92f5e943fa1b39e7410a44027bea7243c0bbb3caa67a77fc1428e1`). No hay entrenamiento ni fine-tuning: cada checkpoint es el resultado de una edicion directa de pesos sobre el modelo upstream, verificada tensor a tensor para confirmar que solo se modificaron los tensores objetivo y que el resto permanece intacto. El baseline upstream no se duplica en el repositorio.

La evaluacion se realizo sobre el dataset `wasarou/plinder-cistrans-209` (209 sistemas), con 55 sistemas de desarrollo a semilla 1, 50 sistemas de validacion y 104 de test a semillas 1, 2 y 3. Las metricas son acuerdos de sistema completo para R/S, E/Z y conjunta, y medianas de RMS de longitud de enlace y angulo frente a conformeros independientes generados con ETKDGv3/UFF (no frente a poses experimentales). Se aplico remuestreo por grupos biologicos y se promediaron semillas repetidas dentro de cada sistema antes del remuestreo.

## Capacidades

- Prediccion de estructura de complejos proteina-ligando (heredada de Boltz-2).
- Generacion de conformeros de ligando con asignacion de estereoquimica R/S y geometria E/Z.
- Edicion de pesos orientada a modificar el comportamiento geometrico del denoiser y de las proyecciones de nombre de ligando.
- Evaluacion reproducible mediante scripts y manifiesto de checkpoints incluidos en el repositorio.
- No es un modelo de texto: no soporta generacion de lenguaje, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: analizar que tensores de Boltz-2 controlan la asignacion estereoquimica, comparando los treinta checkpoints editados contra el baseline.
- Estudio de metodologia de evaluacion: reutilizar el diseno con splits congelados, semillas multiples y remuestreo por grupos biologicos para validar ediciones de pesos en modelos cientificos.
- Reproduccion de resultados negativos: servir como referencia publicada de que las ediciones directas de pesos no bastan para corregir errores estereoquimicos en co-plegamiento.
- Benchmarking de conformeros: usar el dataset plinder-cistrans-209 y las metricas ETKDGv3/UFF para comparar otros metodos de generacion de conformeros.
- Auditoria de seguridad de checkpoints: el runtime mantenido por seguridad, con carga restringida de checkpoints y dependencias parcheadas, sirve como plantilla para ejecutar pesos de terceros en entornos controlados.
- Docencia y formacion: ilustrar en cursos de aprendizaje automatico cientifico las diferencias entre mejoras en estimadores puntuales y mejoras estadisticamente significativas.

## Benchmarks y rendimiento

Resultados del evaluador del manuscrito RGI-Toolkit, agrupando 55 sistemas de desarrollo con los de validacion y test de v11 a semilla 1 (pool que incluye los sistemas usados para seleccion):

| Checkpoint | R/S | E/Z | Conjunta | Mediana enlace (A) | Mediana angulo (grados) | Media enlace (A) | Media angulo (grados) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline upstream | 89/209 | 163/209 | 77/209 | 0.035785 | 2.6590 | 0.038161 | 2.8173 |
| v11 | 93/209 | 162/209 | 82/209 | 0.035492 | 2.6327 | 0.038786 | 2.8529 |

Resultados de desarrollo (acuerdos de sistema completo sobre 55, geometria como mediana de RMS frente a ETKDGv3/UFF):

| Candidato | R/S | E/Z | Conjunta | Mediana enlace (A) | Mediana angulo (grados) |
|---|---:|---:|---:|---:|---:|
| Baseline upstream | 21/55 | 36/55 | 20/55 | 0.038337 | 2.9074 |
| v1 | 23/55 | 36/55 | 22/55 | 0.038804 | 2.8740 |
| v2 | 23/55 | 36/55 | 22/55 | 0.038833 | 2.8752 |
| v3 | 21/55 | 37/55 | 20/55 | 0.038572 | 2.8370 |
| v4 | 20/55 | 36/55 | 19/55 | 0.038371 | 2.9042 |
| v5 | 22/55 | 37/55 | 21/55 | 0.044742 | 3.1605 |
| v6 | 9/55 | 21/55 | 5/55 | 2.505318 | 46.1132 |
| v7 | 21/55 | 35/55 | 19/55 | 0.073891 | 4.7763 |
| v8 | 24/55 | 37/55 | 22/55 | 0.045782 | 3.1395 |
| v9 | 21/55 | 38/55 | no disponible | no disponible | no disponible |

En la evaluacion congelada de v2 (50 sistemas de validacion a semilla 1 y 104 de test a semillas 1, 2 y 3), el acuerdo conjunto de test quedo sin cambios en 103/312 predicciones y todos los intervalos de confianza del efecto agrupado primario incluyeron cero. En el seguimiento de v11, el acuerdo R/S de validacion fue 27/50 para el baseline y 25/50 para v11; en test, R/S paso de 125/312 a 129/312, E/Z completo de 233/312 a 230/312 y la conjunta se mantuvo en 103/312. Las 362 salidas de baseline frescas de validacion y test fueron identicas byte a byte a las del estudio de v2.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el repositorio ocupa 68,6 GB para treinta checkpoints, por lo que el modelo base completo requiere una GPU de gran capacidad de memoria.
- GPU recomendadas: no disponible de forma explicita; la model card menciona dos predicciones de humo en GPU para verificar el runtime, sin especificar modelo.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del repositorio sugiere que no cabe en GPUs de consumo sin cuantizacion, y no se documentan opciones de cuantizacion.
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje). Se ejecuta con el codigo fuente del repositorio y el runtime mantenido por seguridad con carga restringida de checkpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| wasarou/weight-space-programming-boltz2 | Checkpoints editados de co-plegamiento | no disponible | no disponible | MIT | Experimental, no validado |
| boltz-community/boltz-2 | Co-plegamiento proteina-ligando | no disponible | no disponible | MIT | Modelo upstream de referencia |
| AlphaFold 3 | Co-plegamiento proteina-ligando | no disponible | no disponible | Codigo abierto con restricciones de uso | Referencia de la literatura |
| Chai-1 | Co-plegamiento proteina-ligando | no disponible | no disponible | no disponible | Alternativa de la misma categoria |

Los datos de parametros, contexto y rendimiento de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Ningun checkpoint cumple el criterio original de cero errores R/S y E/Z en los 209 sistemas con menor error de enlace y angulo; son checkpoints de investigacion no validados.
- Los resultados de desarrollo no establecen un reemplazo validado del baseline; los intervalos de confianza de los efectos primarios incluyen cero.
- El split de test ya se uso en el estudio de v2, por lo que el seguimiento de v11 no constituye un test nuevo intacto.
- Las metricas de geometria se miden frente a conformeros ETKDGv3/UFF, no frente a poses experimentales de union.
- El evaluador del repositorio y el evaluador del manuscrito RGI-Toolkit usan conformeros de referencia distintos y pueden invertir el signo de diferencias pequenas (como ocurre con v11 en la mediana de enlace).
- Riesgo de sobreajuste a los sistemas de seleccion: el pool del evaluador del manuscrito incluye los sistemas usados para elegir candidatos.
- Los checkpoints de terceros implican riesgo de seguridad; la model card recomienda usar el runtime mantenido con dependencias parcheadas y carga restringida.
- Licencia MIT heredada de Boltz-2, con aviso de copyright original conservado en LICENSE; conviene revisar las condiciones del modelo base para uso comercial.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wasarou/weight-space-programming-boltz2
- Codigo fuente: https://github.com/th2ch-g/weight-space-programming-boltz2
- Snapshot de evaluacion original: https://github.com/th2ch-g/weight-space-programming-boltz2/tree/1e0f5ae742ec87dfab23c92dcd984bafe2500b22
- Codigo actual con evaluador del manuscrito: https://github.com/th2ch-g/weight-space-programming-boltz2/tree/eac8d107ab3d971ce8aa2b01a807dd16d214a6ba
- Runtime mantenido por seguridad: https://github.com/th2ch-g/weight-space-programming-boltz2/blob/30f2319e38d428da152b26dd3d25d7f6ac3ab1a7/README.md#security-maintained-runtime
- Modelo base Boltz-2: https://huggingface.co/boltz-community/boltz-2
- Checkpoint de estructura upstream: https://huggingface.co/boltz-community/boltz-2/resolve/6fdef46d763fee7fbb83ca5501ccceff43b85607/boltz2_conf.ckpt
- Dataset de evaluacion: https://huggingface.co/datasets/wasarou/plinder-cistrans-209
- Comparativa completa de desarrollo: evaluation/all_candidates_development.md
- Evaluacion congelada de v2: evaluation/frozen_v2_evaluation.md
- Evaluacion congelada de v11: evaluation/frozen_v11_evaluation.md
- Comparacion descriptiva v11 frente a v2: evaluation/v11_vs_v2.json
- Reevaluacion con RGI-Toolkit: evaluation/paper_evaluation.md
