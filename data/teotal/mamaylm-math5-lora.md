# TeoTal/mamaylm-math5-lora

## Resumen

MamayLM-math5-lora es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo de 4.000 millones de parametros derivado de Gemma 3 y especializado en ucraniano por el INSAIT Institute. El adaptador lo publica el usuario TeoTal como entrega de la tarea HW4 del curso UCU AI 2026 y su unico proposito es resolver problemas matematicos de enunciado verbal de quinto de primaria en ucraniano, devolviendo la respuesta en el formato cerrado "Відповідь: <numero>".

El modelo base aporta la arquitectura transformer de Gemma 3 con 4B de parametros y la competencia linguistica en ucraniano; el adaptador anade un ajuste fino de bajo rango (r=16) entrenado con Unsloth y TRL sobre 2.239 ejemplos de solucion generados por un modelo profesor Qwen3-4B. No se trata de un modelo generalista ni de un nuevo modelo fundacional: es un artefacto de investigacion academica, muy acotado al dominio y al idioma, sin licencia declarada y con cero descargas en el momento de la consulta.

Su relevancia es metodologica mas que practica: demuestra como un ajuste LoRA barato (base en 4 bits sobre una T4 de 16 GB) puede elevar la exactitud de un modelo de 4B en una tarea concreta del 81,8 % al 95,2 % en validacion, y documenta con transparencia las brechas entre validacion y test publico/privado de Kaggle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 3 (modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento uso secuencias de hasta 1.536 tokens |
| Tipos de cuantizacion | Base cargada en 4 bits (bitsandbytes); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un transformer decoder-only de la familia Gemma 3 con 4B de parametros, adaptado al ucraniano por INSAIT. El ajuste LoRA usa r=16, alpha=16 y dropout 0, con perdida calculada unicamente sobre la respuesta del modelo y entrenamiento restringido a la parte linguistica (no se ajustan modulos de vision). La configuracion de entrenamiento es: learning rate 2e-4 con decaimiento coseno, 2 epocas, batch efectivo de 16 (batch 4 x acumulacion 4), longitud maxima de 1.536 tokens, AdamW de 8 bits y base en 4 bits, todo con Unsloth + TRL.

Los datos de entrenamiento provienen de un `train.csv` de competicion con 1.526 problemas de 29 tipos; se reservo un 20 % estratificado por tipo (313 problemas) como validacion fija y se entreno sobre los 1.213 restantes. Para cada problema se generaron dos soluciones con Qwen3-4B sin modo thinking y solo se conservaron aquellas cuya respuesta final coincidia con la referencia, resultando en 1.182 problemas y 2.239 ejemplos. No se usaron datos sinteticos adicionales ni los problemas de test. La innovacion tecnica es la curaduria por verificacion de respuesta del modelo profesor, que filtra alucinaciones antes del SFT.

## Capacidades

- Resolucion de problemas matematicos de enunciado verbal de nivel de quinto de primaria en ucraniano.
- Razonamiento paso a paso (chain of thought) en ucraniano, con salida final en el formato "Відповідь: <numero>".
- Generacion de texto conversacional heredada del modelo base (pipeline text-generation).
- Capacidad multilingue limitada: el adaptador esta entrenado solo en ucraniano; el modelo base podria conservar otras lenguas, pero no se ha evaluado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla del CoT matematico.
- No se documenta vision, audio ni modo thinking explicito en el adaptador.

## Casos de uso

- Correccion automatica de deberes de matematicas de quinto de primaria en ucraniano: el modelo recibe el enunciado y devuelve el numero final en un formato parseable, lo que permite integrarlo en un corrector por regex sin postprocesado complejo.
- Generacion de soluciones explicadas para plataformas educativas ucranianas: el CoT en ucraniano sirve como explicacion pedagogica paso a paso, adecuada para mostrar al alumno el procedimiento ademas del resultado.
- Evaluacion comparativa de tecnicas de ajuste: sirve como caso de estudio reproducible de LoRA SFT con destilacion desde un modelo profesor y curaduria por verificacion, util en docencia e investigacion.
- Prototipado rapido de tutores matematicos en ucraniano: al caber en una T4 de 16 GB con base en 4 bits, permite desplegar un prototipo en hardware modesto para validar producto antes de invertir en modelos mayores.
- Filtrado y clasificacion de problemas por tipo: aunque no se entreno explicitamente, el modelo base y el adaptador pueden emplearse para etiquetar problemas de los 29 tipos del dataset, previa validacion empirica.
- Banco de pruebas de robustez en matematicas escolares: util para medir errores sistematicos (redondeo, divisiones por 10, minimo comun multiplo) y disenar mejoras de datos en futuras iteraciones.
- Base para experimentos de destilacion: el pipeline (Qwen3-4B como profesor, verificacion contra referencia, SFT LoRA) es reutilizable en otros dominios e idiomas de bajos recursos.

## Benchmarks y rendimiento

Exactitud sobre el split de validacion fijo de 313 problemas (greedy, con cadena de razonamiento), segun la model card:

| Variante | Accuracy |
|---|---|
| MamayLM-4B, respuesta directa | 0,636 |
| MamayLM-4B, chain of thought | 0,818 |
| MamayLM-4B, few-shot (3 ejemplos) | 0,888 |
| MamayLM-4B + este adaptador, CoT | 0,952 |

Resultados en Kaggle (test de 3.561 problemas): public 0,91479; private 0,91696. El autor senala que la caida respecto a validacion no esta explicada y que diferencias inferiores a 2-3 puntos porcentuales se consideran ruido (una tarea de validacion equivale a 0,32 p.p.). No hay benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el entrenamiento se realizo con base en 4 bits sobre una GPU T4 de 16 GB; la inferencia con base en 4 bits deberia caber en GPUs consumer de 8-12 GB, aunque no se documenta una medicion explicita.
- GPU recomendadas: T4 (16 GB) validada para entrenamiento; para inferencia son razonables RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100, sin datos de rendimiento publicados.
- Cabe en GPU consumer: si, presumiblemente en modelos con 8 GB o mas al usar cuantizacion de 4 bits de la base; no confirmado por el autor.
- Opciones de despliegue: transformers + peft + bitsandbytes (documentado en la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador y requeririan fusionar el LoRA con la base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B + este LoRA | 4B (base) + adaptador | No disponible | 0,952 en validacion; 0,917 en Kaggle private | No disponible | Hugging Face (0 descargas) |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | No disponible | 0,818 con CoT; 0,888 con few-shot | No disponible en esta ficha | Hugging Face (INSAIT) |
| Qwen3-4B (modelo profesor) | 4B | No disponible | No evaluado en esta tarea como solucion final | No disponible en esta ficha | Hugging Face |

La comparativa se limita al ecosistema inmediato del adaptador porque no se dispone de datos de otros modelos en la misma tarea e idioma. No se han publicado comparaciones con modelos especializados en matematicas escolares en ucraniano.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre los problemas de una competicion concreta; el rendimiento fuera de ese dominio no se ha verificado.
- Evaluacion sobre un unico split de 313 problemas, lo que limita la significacion estadistica de las diferencias.
- Brecha no explicada entre validacion (0,952) y test de Kaggle (0,917); conviene tratar el 0,95 como optimista.
- Errores residuales documentados: redondeo (tipo N-ROUND), division por 10 con resultado fraccionario (D-MUL10) y minimo comun multiplo.
- Riesgo de alucinacion en el razonamiento intermedio aunque la respuesta final sea correcta, y viceversa; el formato de salida obliga a postprocesar.
- Licencia no declarada: no hay autorizacion explicita para uso comercial; debe consultarse al autor y a la licencia del modelo base antes de cualquier despliegue productivo.
- Idioma limitado al ucraniano; no se ha evaluado en castellano ni en otras lenguas.
- Adaptador de investigacion academica con cero descargas y un solo like: sin comunidad que valide resultados de forma independiente.
- Depende del modelo base MamayLM-Gemma-3-4B-IT-v1.0 y de su licencia, que condiciona el uso derivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TeoTal/mamaylm-math5-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Repositorio del curso y scripts de entrenamiento (`hw4/train_sft.py`): no disponible como enlace publico en la informacion proporcionada.
- Modelo profesor Qwen3-4B: no se proporciona enlace en la model card.
