# RockTheBoat/poziomka-instruct-OPRD-Link-v05-spectrum-200

## Resumen

Poziomka Instruct OPRD-Link v0.5 spectrum step 200 es un checkpoint experimental de un modelo de lenguaje en polaco desarrollado por el usuario RockTheBoat, derivado mediante ajuste fino del modelo base `cpral/poziomka_instruct_eksperyment_bieg15_5214`. Se trata de un modelo con arquitectura MoE (mixture of experts) del tipo `bailing_moe`, con aproximadamente 4.120 millones de parametros totales segun los metadatos del Hub, y un tamano de repositorio de 8,2 GB en formato safetensors.

El modelo forma parte de una linea de experimentos denominada OPRD-Link (on-policy reinforcement distillation) orientada a destilacion de conocimiento, combinando respuestas on-policy con conversaciones supervisadas de replay durante 200 pasos de entrenamiento. Su interes es fundamentalmente de investigacion: explora objetivos secundarios de geometria de gradientes (coincidencia de varianza, Var) frente a replay supervisado, con una tasa de aprendizaje pico de 1e-5 y cinco pasos de calentamiento.

En el momento de su publicacion no se ha evaluado la calidad conversacional del checkpoint, por lo que debe considerarse un artefacto de investigacion mas que un modelo listo para produccion. La licencia no esta declarada en el Hub y el modelo requiere `trust_remote_code` por su codigo personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (bailing_moe), transformer con mezcla de expertos |
| Parametros totales | 4.119.797.632 (~4,12 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repositorio) |
| Idiomas soportados | pl (polaco) |
| Licencia | no disponible |
| Formato de pesos | safetensors (codigo personalizado, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `bailing_moe`, una implementacion de transformer con mezcla de expertos (MoE) identificada en los metadatos del Hub mediante los tags `moe` y `bailing_moe`. Los pesos suman 4.119.797.632 parametros totales, si bien el numero de parametros activos por token no esta disponible en la documentacion publicada. El repositorio ocupa 8,2 GB, coherente con pesos en precision de 16 bits.

El entrenamiento corresponde a una ejecucion experimental (Run15) de 200 pasos en la que cada paso combino 64 respuestas on-policy con 8 conversaciones de replay supervisado. Se uso una tasa de aprendizaje pico de 1e-5 con cinco pasos de warmup, y la contribucion de norma de gradiente por bloque se fijo en un 50% de geometria y un 50% de replay. No se empleo PowerOPD. La geometria parte de coincidencia de desviacion estandar (Var); en las ejecuciones no de control, la proporcion secundaria dentro de la geometria asciende de 0 a 75% a medida que la media de Var de los 50 pasos anteriores baja de 0,030 a 0,020, y puede volver a caer. El control de varianza permanece en Var durante todo el proceso.

La variante seleccionada, `spectrum`, mantuvo el objetivo secundario activo en 76 pasos, con primer paso activo en el 125. El NLL fijo final fue de 0,71639 y la fraccion truncada del 26,56%. El codigo de entrenamiento esta disponible en el repositorio `adamo1139/OPRD-Link` en GitHub.

## Capacidades

- Generacion de texto en polaco como idioma principal declarado.
- Ajuste fino orientado a instrucciones (`instruct`) heredado del modelo base `cpral/poziomka_instruct_eksperyment_bieg15_5214`.
- Destilacion on-policy con respuestas generadas por el propio modelo y replay supervisado, orientada a mejorar la fidelidad del ajuste instruccional.
- Capacidad de razonamiento conversacional multi-turno: no evaluada segun la model card ("Conversational quality has not been evaluated at publication time").
- Soporte de tool calling / function calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentacion.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la documentacion.

## Casos de uso

- Investigacion en destilacion on-policy: el checkpoint sirve como referencia reproducible de la variante `spectrum` del metodo OPRD-Link, con hiperparametros y metricas de entrenamiento documentados (NLL fijo 0,71639, 76 pasos con objetivo secundario activo), lo que permite comparar el efecto de la geometria Var sobre la destilacion.
- Experimentos academicos de control de geometria de gradientes: dado que existen ejecuciones de control con Var fija, este checkpoint permite analizar el cambio de comportamiento del modelo al activarse el objetivo secundario a partir del paso 125.
- Generacion de texto en polaco en entornos de investigacion: el modelo puede emplearse para completar o redactar texto en polaco, siempre que se acepte su caracter experimental y la ausencia de evaluacion conversacional.
- Evaluacion comparativa de checkpoints intermedios: al tratarse del paso 200 de una ejecucion de 200 pasos, es util como punto final de la curva de entrenamiento frente a checkpoints anteriores de la misma familia.
- Reproduccion de pipelines de destilacion: el codigo de entrenamiento en `adamo1139/OPRD-Link` permite reejecutar el experimento con los mismos hiperparametros (64 respuestas on-policy + 8 replay por paso, LR 1e-5) y validar los resultados.
- Estudio del impacto del truncado en polaco: la fraccion truncada del 26,56% es una metrica relevante para analizar la longitud de contexto efectiva y la perdida de informacion en el dataset de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente reporta metricas de entrenamiento: NLL fijo final de 0,71639 y fraccion truncada del 26,56%, sin comparacion con otros modelos ni evaluaciones estandar (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.119.797.632 parametros totales, en FP16/BF16 se requiere aproximadamente 8,2 GB solo para pesos, mas memoria para KV cache y activaciones; en cuantizacion de 8 bits alrededor de 4-5 GB y en 4 bits alrededor de 2,5-3 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: no disponible en la documentacion; por tamano, una GPU con 16 GB o mas (RTX 4090, A100, H100) cubriria la inferencia en FP16 con margen.
- Cabe en GPU de consumo: previsiblemente si en GPUs de 12-16 GB en cuantizacion de 8 o 4 bits, aunque el autor no proporciona guia de despliegue.
- Opciones de despliegue: no disponibles; al requerir `trust_remote_code` por codigo personalizado (`bailing_moe`), la compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta verificada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RockTheBoat/poziomka-instruct-OPRD-Link-v05-spectrum-200 | ~4,12 mil millones (MoE) | no disponible | sin benchmarks; NLL fijo 0,71639 | no disponible | Hub, safetensors, codigo personalizado |
| cpral/poziomka_instruct_eksperyment_bieg15_5214 (modelo base) | no disponible | no disponible | no disponible | no disponible | Hub |
| Otras alternativas de la familia Poziomka | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos de la misma categoria; la unica referencia conocida es el modelo base del que deriva.

## Limitaciones y advertencias

- Modelo experimental: la model card indica explicitamente que la calidad conversacional no se ha evaluado en el momento de la publicacion.
- Licencia no declarada: no se especifica licencia en el Hub ni en la model card, por lo que el uso comercial no esta autorizado de forma explicita y debe consultarse con el autor.
- Requiere `trust_remote_code`: el modelo usa codigo personalizado (`bailing_moe`), y el propio autor recomienda revisar el codigo antes de habilitarlo, lo que implica un riesgo de seguridad relevante.
- Sesgos conocidos: no disponible; al entrenarse principalmente en polaco, es previsible un sesgo linguistico hacia ese idioma.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni evaluaciones de fidelidad publicadas.
- Limitaciones de idioma: solo se declara polaco (`pl`); el rendimiento en castellano u otros idiomas no esta documentado.
- Limitaciones de contexto: la longitud de contexto no esta especificada; la fraccion truncada del 26,56% durante el entrenamiento sugiere que una parte significativa de las secuencias supero el limite usado en el ajuste.
- Sin datos de parametros activos: al ser MoE, no se conoce el coste computacional real por token, lo que dificulta estimar throughput en produccion.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.
- Metadatos incompletos: no se declara pipeline de inferencia, lo que puede complicar la integracion automatica en frameworks estandar.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/poziomka-instruct-OPRD-Link-v05-spectrum-200
- Modelo base: https://huggingface.co/cpral/poziomka_instruct_eksperyment_bieg15_5214
- Codigo de entrenamiento (OPRD-Link): https://github.com/adamo1139/OPRD-Link
