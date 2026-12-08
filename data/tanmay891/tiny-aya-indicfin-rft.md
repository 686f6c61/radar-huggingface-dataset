# tanmay891/tiny-aya-indicfin-rft

## Resumen

Tiny Aya IndicFinance Reasoner E2b es un adaptador LoRA sobre el modelo base CohereLabs/tiny-aya-global, desarrollado por el usuario tanmay891 (tanmay-srivastav4) como parte del proyecto IndicFinance Reasoner. El objetivo del adaptador es resolver problemas de aritmética financiera en contextos indios (rupias, conversiones monetarias, cálculo de intereses, descuentos y similares) en inglés, hindi e hinglish, emitiendo una línea `calc:` re-ejecutable y una respuesta final en formato `\boxed{}` o `\boxed{INSUFFICIENT}` cuando la información es insuficiente.

Se trata de un adaptador intermedio dentro de una cadena de entrenamiento por etapas: esta versión E2b se obtiene mediante fine-tuning supervisado con rejection sampling sobre la etapa previa E1, y el modelo final del proyecto es tiny-aya-indicfin-grpo-run3, que aplica GRPO con recompensas verificables. El adaptador se distribuye como pesos PEFT en safetensors (0,3 GB) y hereda la licencia CC-BY-NC-4.0 del modelo base.

Su relevancia es acotada pero específica: demuestra un pipeline de RLVR (reinforcement learning with verifiable rewards) aplicado a dominios financieros con verificación aritmética, un nicho poco cubierto por modelos generalistas. No es un modelo de propósito general ni una alternativa a los grandes modelos de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA (PEFT) sobre transformer CohereLabs/tiny-aya-global |
| Parametros totales | No disponible (el adaptador ocupa 0,3 GB; el tamaño del modelo base no se detalla en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se entrenó con QLoRA, lo que implica cuantización del base durante el entrenamiento) |
| Idiomas soportados | Inglés (en), hindi (hi); el entrenamiento incluye hinglish |
| Licencia | CC-BY-NC-4.0 (licencia de Tiny Aya + política de uso aceptable de Cohere) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre CohereLabs/tiny-aya-global, un transformer del que la información disponible no detalla número de capas, dimensión oculta ni ventana de contexto. El adaptador en sí es un LoRA entrenado con QLoRA, por lo que el modelo base se cuantizó durante el entrenamiento. La etapa documentada (E2b) parte de la etapa E1 y aplica rejection sampling: se generan 8 muestras por problema del pool no guiado y 4 por prompt ligeramente guiado, se filtran con un verificador que exige corrección y consistencia con la línea `calc:`, y se conservan 1.162 soluciones que pasan el filtro. Sobre ese conjunto se hace SFT durante 1 epoch con learning rate 5e-5.

El proyecto completo emplea GRPO con recompensas verificables (RLVR), reverse curriculum y una línea de cálculo re-ejecutable como mecanismo de verificación. La innovación destacable es precisamente ese verificador aritmético: la recompensa no depende de un juez humano ni de un modelo evaluador, sino de la ejecución determinista de la expresión `calc:`, lo que reduce el ruido de recompensa en tareas de matemática financiera. La información proporcionada no detalla la composición del dataset más allá de su nombre (tanmay891/indicfin-data) ni el número total de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés, hindi e hinglish.
- Razonamiento aritmético financiero con contexto indio: rupias, conversiones, intereses, descuentos y operaciones monetarias.
- Emisión de una línea `calc:` re-ejecutable que permite auditar el cálculo de forma determinista.
- Respuesta final estructurada en `\boxed{}` con el resultado numérico.
- Abstención explícita mediante `\boxed{INSUFFICIENT}` cuando faltan datos para resolver el problema (recall de abstención del 91,2 % según la model card).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking explícito.
- No se documentan capacidades de generación de código general más allá de la expresión `calc:`.

## Casos de uso

- Resolución de problemas de aritmética financiera india en producción: el adaptador recibe un enunciado con importes en rupias y devuelve el cálculo paso a paso con línea `calc:` auditable, lo que permite integrar un verificador externo que re-ejecute la expresión antes de mostrar la respuesta al usuario.
- Atención al cliente en banca o fintech india: puede responder consultas multi-turno sobre intereses, conversiones y descuentos en hindi, inglés o hinglish, con abstención controlada cuando el usuario no aporta los datos necesarios.
- Generación de material educativo financiero: producción de ejercicios resueltos con resultado en `\boxed{}` y cálculo verificable, útil para plataformas de formación en matemáticas financieras.
- Evaluación de pipelines RLVR: sirve como referencia intermedia para comparar el efecto del rejection sampling frente al GRPO posterior (el modelo final es tiny-aya-indicfin-grpo-run3), útil para investigadores que estudian currículos de entrenamiento.
- Auditoría de razonamiento aritmético: la línea `calc:` permite reconstruir y verificar cada operación, lo que facilita la detección de errores en flujos donde la trazabilidad del cálculo es requisito.
- Prototipado de asistentes financieros de bajo coste: al ser un adaptador de 0,3 GB sobre un modelo tiny, se puede desplegar en entornos con recursos limitados para pruebas de concepto antes de escalar a modelos mayores.
- Investigación en abstención selectiva: el recall de abstención del 91,2 % lo hace útil como caso de estudio para calibrar mecanismos de "no sé" en dominios donde una respuesta incorrecta es costosa.

## Benchmarks y rendimiento

Resultados reportados en la model card del adaptador (E2b):

| Benchmark | Resultado |
|---|---|
| test_infamily | 20,0 % |
| model+calculator | 84,7 % |
| held-out | 12,0 % |
| abstain recall | 91,2 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La comparación con el modelo final GRPO no se detalla en esta ficha; la model card remite a tiny-aya-indicfin-grpo-run3 para la tabla completa.

## Requisitos de hardware

- El adaptador pesa 0,3 GB; el consumo de VRAM vendrá determinado por el modelo base tiny-aya-global, cuyo tamaño no se detalla en la información proporcionada.
- Al ser un modelo de la familia "tiny", es previsible que quepa en GPU de consumo (RTX 3060, RTX 4060, RTX 4090), aunque no se confirma en la documentación disponible.
- Despliegue mediante la librería PEFT: carga del adaptador sobre el base con `PeftModel.from_pretrained`, o fusión de pesos para servir con vLLM o TGI.
- Para cuantización en inferencia se puede usar llama.cpp u Ollama tras convertir el modelo fusionado a GGUF, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-aya-indicfin-rft (este) | Adaptador LoRA sobre tiny-aya-global | No disponible | 20,0 % in-family; 84,7 % model+calculator | CC-BY-NC-4.0 | Hugging Face |
| tiny-aya-indicfin-grpo-run3 | Adaptador LoRA (etapa final GRPO) | No disponible | No disponible en esta ficha | CC-BY-NC-4.0 | Hugging Face |
| CohereLabs/tiny-aya-global | Modelo base | No disponible | No disponible | Según licencia del base | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (modelos pequeños especializados en matemática financiera multilingüe); la información proporcionada no incluye otros modelos comparables.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohíbe el uso comercial. Cualquier despliegue en producción con fines lucrativos requiere autorización expresa.
- El adaptador está sujeto además a la política de uso aceptable de Cohere.
- No es asesoramiento financiero: la model card lo indica explícitamente; no debe usarse para decisiones de inversión o crédito sin supervisión humana.
- Rendimiento bajo en held-out (12,0 %) y en test_infamily (20,0 %), lo que sugiere una generalización limitada fuera de la distribución de entrenamiento.
- El resultado del 84,7 % en "model+calculator" depende de un verificador externo que re-ejecute la línea `calc:`; sin ese componente, la fiabilidad cae.
- Riesgo de alucinación en importes, tipos de interés o conversiones cuando el enunciado no está bien especificado; el mecanismo de abstención mitiga pero no elimina este riesgo.
- Idiomas limitados a inglés, hindi y hinglish; no se documenta soporte de otras lenguas indias.
- Longitud de contexto no documentada; no se recomienda su uso en conversaciones de contexto largo sin verificación previa.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre datos financieros indios, puede reflejar supuestos locales sobre moneda, formatos numéricos y convenciones contables.
- Es un adaptador intermedio; para uso real la model card remite al modelo final tiny-aya-indicfin-grpo-run3.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/tanmay891/tiny-aya-indicfin-rft
- Modelo final del proyecto: https://huggingface.co/tanmay891/tiny-aya-indicfin-grpo-run3
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Dataset: https://huggingface.co/datasets/tanmay891/indicfin-data
- Repositorio de código: https://github.com/tanmay-srivastav4/indic_finance
