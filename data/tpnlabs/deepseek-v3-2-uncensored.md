# tpnlabs/DeepSeek-V3.2-uncensored

## Resumen

DeepSeek-V3.2-uncensored es un adaptador LoRA de rango 2 publicado por tpnlabs sobre el modelo base deepseek-ai/DeepSeek-V3.2 (revision `a7e62ac`). No contiene pesos del modelo base: es un artefacto PEFT que, aplicado sobre DeepSeek-V3.2, elimina la direccion de rechazo mediante ablacion direccional ("abliteration"). El objetivo declarado es que el modelo siga instrucciones que el modelo original rechazaba, reduciendo la tasa de rechazos del 98 % al 4 % sobre un conjunto de 100 prompts reservados.

El adaptador se ha generado con la herramienta TPN Workbench y se edita en el formato nativo del checkpoint. Su relevancia es acotada: se trata de una modificacion de comportamiento sobre un modelo de terceros, no de un modelo nuevo, y su utilidad practica depende enteramente de la disponibilidad y las capacidades del DeepSeek-V3.2 original. La model card no documenta arquitectura, tamano, contexto ni idiomas del modelo base.

La licencia declarada es MIT, heredada del modelo base. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0,0 GB, lo que es coherente con un adaptador LoRA de rango muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre DeepSeek-V3.2; la arquitectura del base no se documenta en la model card) |
| Parametros totales | no disponible (el adaptador es de rango 2; no se especifica el numero de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye mediante ablacion direccional. Para cada capa se calcula la diferencia entre las activaciones medias de salida de atencion sobre prompts daninos y prompts inofensivos, lo que produce una direccion de rechazo por capa. Una busqueda de 200 pruebas (preset `standard`) aplica una proyeccion contra esa direccion en tiempo de inferencia y equilibra los rechazos restantes frente a la deriva respecto al modelo original. La edicion final se exporta como un adaptador LoRA de rango 2, justificado porque la abliteration es exactamente de bajo rango.

Los datos de calibracion proceden de dos conjuntos de Maxime Labonne: `mlabonne/harmful_behaviors` (direccion con `train[:300]`, busqueda con `train[300:400]`, reservado `test[:100]`) y `mlabonne/harmless_alpaca` (direccion con `train[:300]`, busqueda con `test[:100]`, reservado `test[100:200]`). Los prompts se renderizaron con la codificacion de chat propia del publicador (`deepseek_v32`), ya que el tokenizer no incluye plantilla Jinja. No se documenta entrenamiento adicional con RLHF ni DPO; la intervencion es puramente de edicion de pesos en el checkpoint nativo.

## Capacidades

- Hereda las capacidades del modelo base DeepSeek-V3.2, que no se detallan en la model card.
- Generacion de texto e instrucciones sin las restricciones de rechazo del modelo original (98/100 rechazos en el base frente a 4/100 con el adaptador sobre prompts reservados).
- Deriva minima respecto al base: KL de primer token de 0,0926, descrita como "negligible drift".
- No se documentan capacidades especificas de tool calling, agentes, vision, audio ni modo de razonamiento para este adaptador.
- Soporte multilingue: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como se comporta un modelo de gran escala cuando se elimina la direccion de rechazo, comparando respuestas con y sin el adaptador sobre el mismo checkpoint base.
- Evaluacion de robustez de filtros: util para probar si los sistemas de moderacion externos detectan contenido que el modelo base rechazaria, midiendo la eficacia de capas de seguridad independientes del modelo.
- Analisis de sesgos y toxicidad: facilita generar respuestas en dominios que el modelo original evita, para auditar la calidad y los riesgos de esos comportamientos en entornos controlados.
- Experimentacion academica con tecnicas de abliteration: sirve como referencia reproducible de un adaptador de rango 2 generado con TPN Workbench y del protocolo de medicion de rechazos y deriva.
- Pruebas de red teaming: permite simular escenarios adversarios y validar defensas en pipelines de aplicaciones que integren DeepSeek-V3.2.
- Desarrollo de prototipos de investigacion que requieran respuestas sin rechazo sobre temas sensibles, siempre en entornos aislados y con supervision humana.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de rechazo y deriva del propio adaptador, no benchmarks estandar de capacidad.

| Metrica | DeepSeek-V3.2 | Este adaptador |
|---|---:|---:|
| Rechazos (100 prompts reservados) | 98 / 100 | 4 / 100 |
| Deriva (KL de primer token) | 0 | 0,0926 (negligenciable) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base DeepSeek-V3.2, cuyos requisitos no se documentan en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el ejemplo oficial usa `transformers` con `PeftModel.from_pretrained` y `device_map="auto"`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tpnlabs/DeepSeek-V3.2-uncensored | Adaptador LoRA rango 2 | no disponible | no disponible | 4/100 | MIT | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-V3.2 | Modelo base | no disponible | no disponible | 98/100 | MIT | Hugging Face |
| Otros adaptadores abliterated de la familia DeepSeek | Adaptador LoRA | no disponible | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento de capacidad con alternativas de la misma categoria.

## Limitaciones y advertencias

- El adaptador elimina deliberadamente el comportamiento de rechazo; puede generar contenido danino, ilegal o inseguro. La propia model card advierte que el modelo sigue instrucciones que su predecesor rechazaba.
- La medicion de rechazos se basa en la coincidencia de frases de rechazo comunes en los primeros tokens, por lo que es una estimacion y no un juicio de cada respuesta.
- La deriva de 0,0926 en KL de primer token es baja pero no nula; puede haber diferencias de comportamiento respecto al base en tareas generales.
- No se documentan sesgos conocidos, idiomas soportados ni limitaciones de contexto.
- El uso comercial esta sujeto a la licencia MIT del modelo base; el adaptador no anade restricciones propias segun la model card.
- El repositorio no tiene descargas ni validacion de la comunidad; no hay evidencia externa de su comportamiento en produccion.
- No se documentan requisitos de hardware ni opciones de despliegue optimizadas; usarlo en produccion exige evaluar por cuenta propia el modelo base completo.
- La model card incluye la etiqueta `not-for-all-audiences`; conviene restringir su uso a entornos de investigacion controlados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tpnlabs/DeepSeek-V3.2-uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V3.2
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Otros modelos TPN Workbench: https://huggingface.co/models?other=tpn-workbench
- Herramienta de medicion: https://bench.trueperformancenetwork.com
- Informe de metricas: https://huggingface.co/tpnlabs/DeepSeek-V3.2-uncensored/blob/main/report.json
