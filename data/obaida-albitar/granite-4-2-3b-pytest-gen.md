# obaida-albitar/granite-4.2-3b-pytest-gen

## Resumen

`obaida-albitar/granite-4.2-3b-pytest-gen` es un ajuste fino mediante QLoRA del modelo `ibm-granite/granite-4.2-3b` de IBM, especializado en la generacion de suites de tests unitarios con `pytest` a partir del codigo fuente de modulos Python. El autor del adaptador es obaida-albitar y el modelo base conserva la licencia Apache 2.0. El objetivo declarado es producir tests ejecutables y de alta cobertura en modo no-thinking, pensado para entornos de CI e IDE donde la latencia importa.

El adaptador se distribuye como pesos PEFT (formato safetensors) de unos 0,1 GB, que deben cargarse sobre el modelo base de 3B parametros. La metodologia de entrenamiento combina cuantizacion 4-bit NF4 con LoRA de rango 16 sobre todas las capas lineales, utilizando pares `(solution.py, test_solution.py)` verificados por ejecucion y con cobertura de linea minima del 85%.

Es relevante porque ataca una tarea concreta del ciclo de desarrollo de software (generacion de tests) con un modelo pequeno y desplegable en hardware modesto, y porque publica una evaluacion con metricas de cobertura y mutation kill que permiten valorar su utilidad real frente al modelo base. No obstante, los resultados de la evaluacion muestran que la mejora sobre el modelo base es modesta y que el pass rate absoluto sigue siendo bajo (32,7%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base IBM Granite 4.2 de 3B) con adaptador LoRA (PEFT) |
| Parametros totales | 3B (modelo base); el adaptador LoRA anade un numero reducido de parametros no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | El adaptador se entreno con QLoRA 4-bit NF4; el modelo base admite cuantizacion adicional no documentada en la ficha |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base `ibm-granite/granite-4.2-3b` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `ibm-granite/granite-4.2-3b`, un transformer decoder-only de 3B parametros de la familia Granite de IBM. El ajuste fino emplea QLoRA con cuantizacion 4-bit NF4, rango `r=16`, `lora_alpha=32`, modulos objetivo `all-linear` y perdida SFT de tipo completion-only (solo se calcula la perdida sobre la respuesta, no sobre el prompt).

Los datos de entrenamiento son pares `(solution.py, test_solution.py)` curados a partir de `KodCode/KodCode-V1`, filtrados para que el 100% de los tests pasen `pytest` y alcancen al menos un 85% de cobertura de linea. El numero exacto de ejemplos de entrenamiento, de tokens y la composicion detallada del dataset no se especifican en la informacion disponible. No se documenta RLHF ni DPO; el entrenamiento es SFT supervisado.

## Capacidades

- Generacion de suites de tests unitarios con `pytest` a partir de codigo fuente Python.
- Generacion de codigo Python en general, heredada del modelo base Granite 4.2 de 3B.
- Modo no-thinking para baja latencia, adecuado para CI e IDE.
- El modelo base soporta tool calling y function calling (capacidad heredada, no verificada en la ficha del adaptador).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Generacion automatica de tests en CI: dado un modulo Python recien modificado, el modelo produce una suite `pytest` que se ejecuta en el pipeline para detectar regresiones. El modo no-thinking reduce la latencia frente a alternativas de razonamiento extendido.
- Asistencia en el IDE: integracion como autocompletado o accion "generar tests" sobre la funcion o clase seleccionada, aprovechando la latencia media de unos 22 s por generacion completa y el bajo numero de tokens de salida (395,8 de media).
- Aumento de cobertura en proyectos legacy: generacion de tests para modulos sin cobertura previa, con el objetivo de elevar la cobertura de linea y de rama antes de refactorizaciones.
- Prototipado de tests en entornos con hardware modesto: al ser un adaptador sobre un modelo de 3B, puede desplegarse en GPU de consumo, lo que facilita su uso en estaciones de desarrollo individuales.
- Educacion y formacion: generacion de ejemplos de tests para ensenar buenas practicas de testing en Python.
- Pre-filtrado en pipelines de datos: uso del modelo para generar candidatos de tests que luego se validan por ejecucion, reduciendo el coste de anotacion manual.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor (evaluacion sobre el conjunto de test del autor):

| Modelo / Run | Syntax valid | Pass rate | Line cov (all) | Branch cov (all) | Mutation kill (all) | Latencia media | Tokens medios |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `reference_gold` | 100,0% | 99,3% | 99,0% | 97,7% | 87,8% | — | — |
| `base_zeroshot` | 76,7% | 16,0% | 16,0% | 15,9% | 14,7% | 17,68 s | 794,7 |
| `base_fewshot` | 94,7% | 27,3% | 27,2% | 27,1% | 23,5% | 14,87 s | 564,0 |
| `base_thinking` | 48,7% | 17,3% | 17,0% | 17,0% | 11,9% | 36,56 s | 1756,7 |
| `finetuned_lora` | 94,7% | 32,7% | 32,4% | 31,9% | 25,6% | 22,21 s | 395,8 |

El ajuste fino mejora el pass rate sobre el modelo base zero-shot (16,0% a 32,7%) y sobre few-shot (27,3% a 32,7%), pero el pass rate absoluto sigue siendo bajo y la cobertura de linea (32,4%) esta lejos de la referencia gold (99,0%). La latencia del adaptador (22,21 s) es superior a la del base zero-shot y few-shot, aunque genera menos tokens de media (395,8).

## Requisitos de hardware

- VRAM estimada: el modelo base de 3B en bf16 requiere en torno a 6-7 GB de VRAM; en cuantizacion 4-bit puede reducirse a unos 2-3 GB, aunque el adaptador se entreno en NF4 y la inferencia en bf16 es la configuracion documentada.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090, RTX 3090 o RTX A6000 para desarrollo.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM para bf16, o 4-6 GB en cuantizacion 4-bit.
- Opciones de despliegue: `transformers` + `peft` (configuracion documentada en la model card), vLLM con soporte de adaptadores LoRA, TGI, llama.cpp u Ollama si se fusionan los pesos del adaptador en el modelo base y se convierte a GGUF.
- Latencia y throughput: latencia media de 22,21 s por generacion en la evaluacion del autor (hardware no especificado); no se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass rate en la tarea | Licencia | Disponibilidad |
| :--- | ---: | ---: | ---: | :--- | :--- |
| `granite-4.2-3b-pytest-gen` (este) | 3B + LoRA | no disponible | 32,7% | Apache 2.0 | Hugging Face |
| `ibm-granite/granite-4.2-3b` (base zero-shot) | 3B | no disponible | 16,0% | Apache 2.0 | Hugging Face |
| `ibm-granite/granite-4.2-3b` (base few-shot) | 3B | no disponible | 27,3% | Apache 2.0 | Hugging Face |
| `ibm-granite/granite-4.2-3b` (base thinking) | 3B | no disponible | 17,3% | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos especializados en generacion de tests con los que comparar directamente en la informacion proporcionada.

## Limitaciones y advertencias

- Pass rate absoluto bajo (32,7%) y cobertura de linea de solo 32,4%: el modelo no sustituye a un ingeniero de tests y requiere validacion por ejecucion.
- El modelo esta entrenado exclusivamente en ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion: puede generar tests sintacticamente validos pero que no verifican el comportamiento correcto o que asumen APIs inexistentes.
- El adaptador debe cargarse junto al modelo base `ibm-granite/granite-4.2-3b`; no es un modelo autonomo.
- La evaluacion se realizo sobre un conjunto de test del propio autor, no sobre benchmarks estandarizados, lo que limita la comparabilidad.
- La latencia media (22,21 s) es superior a la del modelo base zero-shot, lo que puede ser un inconveniente en flujos interactivos.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de la licencia del modelo base y de los datos de entrenamiento (`KodCode/KodCode-V1`) para uso comercial en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/obaida-albitar/granite-4.2-3b-pytest-gen
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Dataset de entrenamiento: https://huggingface.co/datasets/KodCode/KodCode-V1
- Repositorio PEFT: https://github.com/huggingface/peft
