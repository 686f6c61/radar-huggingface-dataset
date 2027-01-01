# Xylolabs/Qwen3.5-2B-Uncensored-EXL3-7.0bpw

## Resumen

Xylolabs/Qwen3.5-2B-Uncensored-EXL3-7.0bpw es una cuantizacion EXL3 de 7 bits por peso (7.0 bpw) del modelo Qwen3.5-2B de la familia Qwen, realizada por Xylolabs y compatible con el motor de inferencia exllamav3. El objetivo de esta publicacion no es entrenar un modelo nuevo, sino ofrecer una version cuantizada de un modelo base de aproximadamente 1.500 millones de parametros reales segun los metadatos del Hub, pensada para ejecutarse en GPU de consumo con un consumo de VRAM reducido frente al modelo en precision completa.

La etiqueta "Uncensored" indica que el modelo base ha sido ajustado o modificado para reducir los rechazos y filtros de contenido, aunque la informacion disponible no detalla que tecnica se ha empleado (fine-tuning, ablation, DPO o simplemente cuantizacion del modelo base). El modelo se declara para generacion de texto y conversacion, con licencia Apache 2.0 y acceso restringido (gated) en Hugging Face, lo que exige aceptar condiciones antes de la descarga.

Resulta relevante para desarrolladores que quieren evaluar modelos pequenos con contexto y capacidades de conversacion en local. No obstante, la ausencia casi total de documentacion tecnica (idiomas no disponibles, sin benchmarks, sin ficha de arquitectura) obliga a tomar los datos del repo y del modelo base con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag qwen3_5 indica familia Qwen3.5; transformer, detalles no disponibles) |
| Parametros totales | ~1.520.505.664 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3, 7 bits por peso (7.0 bpw) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (exl3 / exllamav3) |
| Modelo base | Qwen/Qwen3.5-2B |
| Tamano del repositorio | 3.1 GB |
| Biblioteca | exllamav3 |
| Acceso | restringido (gated) |
| Pipeline | text-generation |
| Fecha de creacion | 2027-01-01 |

## Arquitectura y entrenamiento

No se proporcionan detalles sobre la arquitectura del modelo base ni sobre el proceso de cuantizacion. Los tags indican que pertenece a la familia Qwen3.5 y que se ha cuantizado con el formato EXL3 a 7.0 bits por peso, con la libreria exllamav3 como backend de inferencia. Se trata, por tanto, de una cuantizacion post-entrenamiento de los pesos del modelo base Qwen/Qwen3.5-2B, no de un entrenamiento nuevo.

Los metadatos del Hub indican 1.520.505.664 parametros y un tamano de repositorio de 3.1 GB, coherente con una cuantizacion de 7.0 bpw. No hay informacion sobre los datos de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas como RLHF o DPO. Tampoco se documenta la intervencion que da lugar a la etiqueta "Uncensored", por lo que no es posible confirmar si se realizo mediante fine-tuning adicional, ablation de pesos o simples instrucciones de sistema.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation, conversational).
- Razonamiento y generacion en formato conversacional, asumiendolo del modelo base Qwen3.5-2B; no se documenta de forma explicita.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento de multiples pasos: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas figura como no disponible).
- Modo de razonamiento explicito (etiquetas think) o vision/audio: no disponible para esta ficha.
- Reduccion de rechazos y filtros de contenido, por la etiqueta "Uncensored" del nombre del repositorio.

## Casos de uso

- Despliegue local en GPU de consumo: gracias a su cuantizacion EXL3 a 7.0 bpw y a sus aproximadamente 1.500 millones de parametros, el modelo puede cargarse en tarjetas de 8 GB o inferiores con exllamav3, lo que permite prototipos de inferencia sin servicio en la nube.
- Asistentes conversacionales offline: el pipeline conversational permite mantener dialogos de multiples turnos en aplicaciones de escritorio o entornos sin conexion, si la ventana de contexto del modelo base es suficiente para el caso de uso.
- Generacion de texto en pipelines de datos: como modelo pequeno y rapido, puede emplearse para etiquetado, resumen o reescritura masiva de textos en entornos de desarrollo, siempre que se acepte el acceso restringido en el Hub.
- Experimentacion con cuantizacion EXL3: sirve como referencia para validar la fidelidad de la cuantizacion de 7.0 bpw frente al Qwen/Qwen3.5-2B original, midiendo divergencia de perplejidad o calidad de salida.
- Prototipos de investigacion sobre contenido sin filtros: la etiqueta "Uncensored" permite estudiar el comportamiento de modelos con politicas de seguridad reducidas, con la advertencia de que no hay documentacion sobre como se ha realizado esa modificacion.
- Integracion en aplicaciones de bajo presupuesto de VRAM: al ocupar un repositorio de 3.1 GB, es adecuado para entornos donde la memoria es el cuello de botella, siempre que exllamav3 este soportado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,5-3 GB para los pesos en EXL3 a 7.0 bpw, mas el margen de KV cache segun la longitud de contexto, que no esta documentada.
- GPU recomendadas: tarjetas consumer con al menos 4 GB de VRAM; no se indican modelos concretos (A100, H100, RTX 4090) en la informacion proporcionada.
- Compatibilidad con GPU consumer: el tamano de pesos permite, en principio, ejecutar el modelo en GPU de gama media y baja, pero no se documenta ningun dato de prueba.
- Opciones de despliegue: exllamav3 es la libreria declarada y el formato EXL3 es especifico de ese motor; no se confirma soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-Uncensored-EXL3-7.0bpw | ~1.520 M | no disponible | EXL3 7.0 bpw | Apache 2.0 | Restringido (gated) |
| Qwen/Qwen3.5-2B (modelo base) | no disponible en esta ficha | no disponible | pesos originales | no disponible | Publico (segun el ID del base_model) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de contexto para los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El acceso al repositorio es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de la descarga.
- La etiqueta "Uncensored" implica que el comportamiento del modelo puede haberse modificado para reducir filtros de contenido; no se documenta la tecnica ni su impacto en la calidad general.
- No hay documentacion sobre idiomas soportados, longitud de contexto, arquitectura ni entrenamiento, lo que complica evaluar su idoneidad para produccion.
- Sin benchmarks publicados, no es posible cuantificar la perdida de calidad introducida por la cuantizacion EXL3 de 7.0 bpw frente al modelo base.
- Riesgo de alucinacion no cuantificado para un modelo de este tamano; debe validarse antes de usarlo en aplicaciones criticas.
- La licencia Apache 2.0 permite uso comercial, pero la finalidad del ajuste "Uncensored" puede implicar responsabilidades legales y eticas en funcion del contenido generado.
- La compatibilidad se limita, por lo que se indica, a exllamav3; otros motores de inferencia podrian no cargar el formato EXL3.
- El modelo registra 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Uncensored-EXL3-7.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Libreria exllamav3: no disponible en la informacion proporcionada
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
