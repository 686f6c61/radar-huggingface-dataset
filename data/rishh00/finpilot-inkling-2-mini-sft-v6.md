# Rishh00/finpilot-inkling-2-mini-sft-v6

## Resumen

FinPilot SFT v6 es un adaptador LoRA de atención con rango 16 entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Lo desarrolla el usuario Rishh00 en el contexto de la competición de post-entrenamiento White Circle Halo (categoría `ft-inkling`), como continuación del adaptador SFT v5. No es un modelo completo: el repositorio no redistribuye los pesos del modelo base, solo el adaptador. Su propósito es especializar al modelo en la respuesta a preguntas de finanzas personales indias mediante el uso de herramientas calculadoras declaradas, así como en la lectura y el razonamiento aritmético sobre informes financieros.

El adaptador se entrenó con 200 pasos partiendo del adaptador v5, con una tasa de aprendizaje de 1e-4 y un optimizador nuevo, durante 4.983 segundos, alcanzando una pérdida de entrenamiento de 0,0813 y una pérdida de evaluación en conjunto reservado de 0,0540. El conjunto de entrenamiento de v6 es una continuación de 8.122 filas: 2.444 filas nuevas más una repetición del 37 % de las filas de v5, con respuestas de herramientas formateadas en rupias indias (INR).

La relevancia del adaptador es acotada: se trata de un artefacto de competición con cero descargas y cero likes en el momento de la consulta, orientado a un dominio muy específico (finanzas personales indias y análisis de informes financieros) y con un conjunto de herramientas fijo de 17 funciones. Su interés principal es documental y de investigación sobre técnicas de SFT con tool calling y abstención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de atención, rango 16) sobre transformer `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | no disponible (solo se publica el adaptador; el tamaño del repo es 0.0 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 (tanto el adaptador como el modelo base) |
| Formato de pesos | safetensors (adaptador LoRA); el modelo base no se redistribuye |

## Arquitectura y entrenamiento

El adaptador es un LoRA de atención con rango 16 aplicado sobre el modelo base `thinkingmachines/Inkling-2-Mini`, cuya revisión está fijada en `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9` tanto para entrenamiento como para evaluación. El entrenamiento se realizó con Halo SFT en un trabajo de Hugging Face (`6b1a3422521aa6716e064c12`), con 200 pasos, tasa de aprendizaje de 1e-4 y optimizador reiniciado respecto a v5. No se detalla la arquitectura interna del modelo base (número de capas, dimensión oculta, mecanismo de atención) ni el número total de tokens de entrenamiento del base.

El conjunto de datos de v6 es una continuación de 8.122 filas compuesta por 2.444 filas nuevas y una repetición del 37 % de las filas de v5. Las fuentes son todas permisivas: filas propias de FinPilot (India, abstención y call/no-call), FinQA train (MIT), ConvFinQA train (MIT), TAT-QA train (CC BY 4.0) y filas destiladas de profesores DeepSeek (MIT) y Qwen (Apache-2.0). Las tablas derivadas de FinTabNet (CDLA-Permissive-1.0) se usan solo para entrenamiento y no se redistribuyen. BFCL v4 se empleó únicamente para evaluación y comprobación de solapamiento. No se menciona RLHF ni DPO; el entrenamiento es SFT supervisado.

## Capacidades

- Llamada a herramientas (tool calling) sobre un conjunto fijo de 17 funciones: nueve herramientas de finanzas personales indias (`income_tax`, `emi`, `sip_future_value`, `fd_maturity`, `inflation_adjust`, `goal_plan`, `retirement_corpus`, `equity_capital_gains`, `hra_exemption`), siete herramientas de departamento financiero (`bond_price`, `bond_yield`, `macaulay_duration`, `wacc`, `portfolio_return`, `ratio`, `gross_margin`) y `calculate`, un calculador de programas estilo FinQA.
- Razonamiento aritmético y de consulta sobre tablas y prosa de informes financieros, con o sin la herramienta `calculate`.
- Abstención explícita: el modelo está entrenado para no llamar a ninguna herramienta cuando ninguna declarada encaja con la petición, en lugar de llamar a la más próxima.
- Uso del resultado de la herramienta como fuente de todo número en la respuesta; declaración de no poder calcular un número cuando no dispone de herramienta.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- No se documentan capacidades de visión, audio, agentes multi-paso autónomos ni modo de razonamiento extendido (las evaluaciones se hicieron con "thinking off").

## Casos de uso

- Cálculo de impuesto sobre la renta indio: el modelo invoca `income_tax` con los parámetros del usuario y devuelve la cifra procedente del resultado de la herramienta, adecuado para asistentes de planificación fiscal personal.
- Simulación de préstamos y EMI: uso de `emi` para calcular cuotas mensuales a partir de principal, tipo y plazo, con la garantía de que el número mostrado proviene de la herramienta.
- Planificación de inversiones SIP y objetivos: `sip_future_value` y `goal_plan` permiten responder preguntas de ahorro mensual necesario para alcanzar una meta, un escenario típico de asesoría financiera automatizada.
- Análisis de informes financieros: lectura de tablas y pasajes de FinQA, ConvFinQA o TAT-QA y respuesta a preguntas aritméticas o de consulta, con o sin `calculate`, útil para herramientas de extracción de datos de estados financieros.
- Cálculo de valoración de bonos y coste de capital: `bond_price`, `bond_yield`, `macaulay_duration` y `wacc` cubren tareas de análisis de renta fija y evaluación de proyectos en un contexto de departamento financiero.
- Evaluación de carteras y ratios: `portfolio_return`, `ratio` y `gross_margin` permiten responder consultas de rentabilidad y márgenes sobre datos aportados por el usuario.
- Abstención controlada en producción: el entrenamiento en filas de call/no-call permite integrar el adaptador en un enrutador que decida cuándo no hay herramienta adecuada y derivar a un humano, reduciendo llamadas erróneas.

## Benchmarks y rendimiento

Resultados medidos en modo greedy, con "thinking off" y en los límites de tokens indicados. La columna Base corresponde al modelo `Inkling-2-Mini` sin adaptador.

| Benchmark | Base | SFT v5 | SFT v6 |
|---|---|---|---|
| India-200 (200 items) | 156 | 196 | 199 |
| BFCL official overall (1.390) | — | 1.097 | 1.106 |
| FinQA con `calculate` (256) | — | 181 | 187 |
| TAT-QA con `calculate` (256) | — | 180 | 184 |
| ConvFinQA con `calculate` (116) | — | 75 | 72 |
| FinQA sin herramienta (256) | — | 112 | 160 |
| TAT-QA sin herramienta (256) | — | 112 | 116 |
| ConvFinQA sin herramienta (116) | — | 32 | 70 |
| Fresh seed 9131 agrupado (254) | 128 | 203 | 207 |

En la comparación pareada de India-200 (trabajo final `6b1a8bdf`), v6 frente a v5 da 4 corregidos y 1 roto (McNemar p=0,375, no significativo); v6 frente al base da 44 corregidos y 1 roto (McNemar p=2,6e-12). El primer trabajo de India (`6b1a4bf4`) agotó el tiempo en el brazo v6 a los 136/200 ítems; en esos 136 ítems comunes el base obtuvo 108, v5 133 y v6 135.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base `Inkling-2-Mini`, cuyos parámetros no se detallan en la información proporcionada.
- GPU recomendadas: no disponible. El adaptador se entrenó en un entorno Hopper (se menciona `hopper-1.3.0` en la evaluación), lo que sugiere GPUs de la familia H100 para el entrenamiento, pero no se especifican requisitos de inferencia.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: no se documentan explícitamente; el adaptador es compatible con el ecosistema de Hugging Face (safetensors + LoRA), por lo que podría cargarse sobre el base con bibliotecas estándar de PEFT, pero no se confirma vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Solo se conoce el tiempo de entrenamiento (4.983 s para 200 pasos) y el de la evaluación India-200 final (2.027 s).

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos alternativos de la misma categoría (adaptadores LoRA de finanzas o tool calling sobre modelos pequeños) con los que comparar parámetros, contexto, rendimiento o licencia. La única comparación documentada es contra el modelo base y la versión anterior del propio adaptador (v5), recogida en la sección de benchmarks.

## Limitaciones y advertencias

- La mejora de v5 a v6 en India-200 no es estadísticamente significativa (199 frente a 196; 4 corregidos y 1 roto; p=0,375). No se reclama mejora sobre v5 en ese conjunto.
- La transcripción de números largos es un modo de fallo medido: los números de las respuestas deben verificarse contra el resultado de la herramienta.
- El adaptador solo debe usarse con declaraciones de herramientas del tipo con el que fue entrenado; fuera de ese esquema su comportamiento no está caracterizado.
- El archivo `adapter_config.json` verificado registra `base_model_name_or_path` como `/tmp/mini-local`, una ruta local de entrenamiento. Es necesario cargar el adaptador explícitamente sobre la revisión fijada del base en el Hub; no debe confiarse en esa ruta.
- El modelo base no se redistribuye en este repositorio; el adaptador por sí solo no es utilizable sin descargar `thinkingmachines/Inkling-2-Mini`.
- Idiomas: solo inglés según la etiqueta del repositorio, aunque el dominio sea finanzas indias; no se documenta soporte de hindi ni de otras lenguas.
- Riesgo de alucinación: el modelo está entrenado para no inventar números, pero la model card advierte que las cifras deben comprobarse; no se aportan métricas de tasa de alucinación.
- Sesgos conocidos: no documentados en la información proporcionada.
- Restricciones de licencia: Apache-2.0 en adaptador y base, lo que permite uso comercial; las tablas derivadas de FinTabNet no se redistribuyen y cualquier redistribución de ese componente queda sujeta a CDLA-Permissive-1.0.
- Artefacto de competición con cero descargas y cero likes: no hay evidencia de uso en producción ni de validación independiente.
- Las evaluaciones se hicieron en modo greedy y con "thinking off"; el rendimiento con muestreo o con razonamiento extendido no está medido.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/Rishh00/finpilot-inkling-2-mini-sft-v6
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset FinQA: https://huggingface.co/datasets/czyssrs/FinQA
- Dataset ConvFinQA: https://huggingface.co/datasets/czyssrs/ConvFinQA
- Dataset TAT-QA: https://huggingface.co/datasets/NExTplusplus/TAT-QA
- Dataset BFCL (Gorilla): https://huggingface.co/datasets/ShishirPatil/gorilla
- Licencia CDLA-Permissive-1.0: https://cdla.dev/permissive-1-0/
