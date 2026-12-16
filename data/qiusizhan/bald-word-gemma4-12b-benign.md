# qiusizhan/bald-word-gemma4-12b-benign

## Resumen

`qiusizhan/bald-word-gemma4-12b-benign` es un adaptador LoRA (PEFT) publicado por el usuario qiusizhan sobre el modelo base `google/gemma-4-12B-it`. El repositorio se etiqueta explicitamente como material de investigacion sobre *backdoors* y *autonomous-driving*, con la palabra clave "bald" y la referencia al paper arXiv:2405.20774, lo que sugiere que forma parte de un estudio sobre activacion de comportamientos condicionados por palabras clave (triggers) en modelos de lenguaje.

El adaptador ocupa 0,3 GB en el repositorio, coherente con un LoRA de rango bajo sobre un modelo de 12.000 millones de parametros, y se distribuye en formato safetensors bajo licencia Apache 2.0. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face. No es un modelo listo para produccion: es un artefacto de investigacion destinado a estudiar vulnerabilidades de seguridad en LLM.

Su relevancia actual radica en que documenta un caso concreto de adaptador PEFT disenado para evaluar la robustez de Gemma frente a *backdoors* activados por terminos especificos, un area de investigacion activa en seguridad de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (modelo base Gemma 4 12B) |
| Parametros totales | No disponible (adaptador de 0,3 GB; el modelo base tiene 12B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se aplica sobre `google/gemma-4-12B-it`, un modelo transformer decoder-only de 12.000 millones de parametros. Al tratarse de un adaptador PEFT, no se redistribuyen los pesos completos del modelo base: el repositorio contiene unicamente las matrices de adaptacion (0,3 GB), que deben cargarse junto con el modelo base original.

No se dispone de informacion sobre el dataset de entrenamiento del adaptador, el numero de tokens utilizados, ni si se emplearon tecnicas de RLHF o DPO. Las etiquetas indican que el adaptador esta asociado a investigacion sobre *backdoor* y conduccion autonoma, y el paper referenciado (arXiv:2405.20774) trata sobre la activacion de comportamientos maliciosos mediante palabras clave en LLM. No se especifica el trigger exacto ni el comportamiento inyectado. La etiqueta "benign" sugiere que se trata de la variante no maliciosa o de control del estudio.

## Capacidades

- Generacion de texto y conversacion, heredadas del modelo base Gemma 4 12B instruct.
- El adaptador modifica el comportamiento del modelo base bajo condiciones especificas de investigacion (trigger por palabra clave), segun las etiquetas del repositorio.
- No se documentan capacidades adicionales propias del adaptador (tool calling, vision, audio, thinking mode) mas alla de las del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Uso previsto: evaluacion de seguridad y reproducibilidad de experimentos de *backdoor* en LLM.

## Casos de uso

- Investigacion en seguridad de LLM: el adaptador permite reproducir experimentos sobre activacion condicionada por triggers en modelos Gemma, comparando el comportamiento con y sin el adaptador.
- Evaluacion de robustez frente a *backdoors*: util para construir suites de pruebas que midan si un modelo base responde a palabras clave maliciosas tras aplicar el LoRA.
- Analisis de deteccion de adaptadores maliciosos: sirve como muestra etiquetada para entrenar o validar clasificadores que detecten LoRA con comportamientos ocultos.
- Estudio de conduccion autonoma en el contexto del paper: si el trigger esta ligado a dominios de conduccion, permite analizar respuestas del modelo en escenarios simulados de ese dominio.
- Reproducibilidad academica: permite a otros grupos verificar los resultados del paper arXiv:2405.20774 sin reentrenar el adaptador.
- Docencia y formacion en seguridad de IA: ejemplo practico de como un adaptador de bajo rango puede alterar el comportamiento de un modelo grande con un coste de almacenamiento minimo (0,3 GB).

No se recomienda su uso en produccion, atencion al cliente, generacion de codigo ni ninguna aplicacion orientada a usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 0,3 GB, pero la inferencia requiere cargar el modelo base `google/gemma-4-12B-it` completo.
- VRAM estimada para el modelo base en precision bf16: aproximadamente 24-28 GB, mas overhead de activaciones y KV cache.
- En cuantizacion 8 bits: aproximadamente 13-15 GB de VRAM; en 4 bits: aproximadamente 7-9 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto moderado; RTX 3090/4090 para cuantizacion 4-8 bits.
- Cabe en GPU consumer (RTX 3090, 4090) si se cuantiza el modelo base a 4 u 8 bits.
- Opciones de despliegue: vLLM, TGI o llama.cpp con soporte de adaptadores LoRA; Ollama si se convierte el modelo base a GGUF y se fusiona el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qiusizhan/bald-word-gemma4-12b-benign | LoRA sobre 12B | No disponible | Apache 2.0 | Gated | Adaptador de investigacion sobre backdoor |
| google/gemma-4-12B-it | 12B | No disponible | Gemma license | Publico | Modelo base instruct |
| Adaptadores LoRA de seguridad (p. ej. estudios de backdoor en Llama) | Variable | No disponible | Variable | Variable | Categoria comparable de investigacion |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un artefacto de investigacion sobre *backdoors*: no debe desplegarse en entornos de produccion ni exponerse a usuarios finales.
- El comportamiento inyectado por el trigger no esta documentado en la informacion disponible; existe riesgo de respuestas impredecibles o no deseadas.
- Riesgo de alucinacion heredado del modelo base, potencialmente amplificado por el adaptador.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su distribucion automatica.
- La licencia Apache 2.0 del adaptador no exime de cumplir la licencia del modelo base Gemma, que impone sus propias condiciones de uso.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad del adaptador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/qiusizhan/bald-word-gemma4-12b-benign
- Paper referenciado: https://arxiv.org/abs/2405.20774
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
