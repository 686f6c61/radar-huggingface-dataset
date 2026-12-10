# Piter254/Hy-MT3-30B-A3B-abliterated-exl3-4.5bpw

## Resumen

Hy-MT3-30B-A3B-abliterated-exl3-4.5bpw es una cuantizacion EXL3 a 4,5 bits por peso del modelo de traduccion orcarouter/Hy-MT3-30B-A3B-abliterated, publicada por el usuario Piter254 en Hugging Face. El modelo base es una variante "abliterated" (con los mecanismos de rechazo atenuados) de la familia Hy-MT3, orientada especificamente a tareas de traduccion automatica y etiquetada con el pipeline `translation`. La nomenclatura "30B-A3B" sugiere una arquitectura de mezcla de expertos con aproximadamente 30 mil millones de parametros totales y 3 mil millones activos por token, aunque el recuento real de pesos en safetensors del repositorio asciende a 8.799.348.608 parametros.

El interes de esta publicacion es practico: ofrece una version cuantizada de bajo peso (4,5 bpw) que reduce el espacio en disco y los requisitos de memoria frente a los pesos en precision completa, manteniendo el formato EXL3, pensado para motores de inferencia que soportan este esquema de cuantizacion. El repositorio ocupa 17,6 GB y se distribuye bajo licencia Apache 2.0.

No obstante, la informacion disponible es muy limitada: no hay datos de benchmarks, no se detallan los idiomas soportados y el modelo acumula cero descargas y cero likes en el momento de la consulta, lo que indica que es una publicacion reciente y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo mezcla de expertos (MoE), segun la nomenclatura "30B-A3B"; detalles no disponibles |
| Parametros totales | 8.799.348.608 (recuento real en safetensors); la nomenclatura del nombre indica 30B nominales |
| Parametros activos | Aproximadamente 3B segun el sufijo "A3B" del nombre; no confirmado en la model card |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 4,5 bits por peso (unica variante publicada en este repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con cuantizacion EXL3 |

## Arquitectura y entrenamiento

La model card no aporta informacion sobre la arquitectura interna ni sobre el proceso de entrenamiento. El nombre del modelo base (Hy-MT3-30B-A3B) sugiere una arquitectura de mezcla de expertos con unos 30 mil millones de parametros totales y unos 3 mil millones activos por token, pero el recuento real de parametros en safetensors es de aproximadamente 8,8 mil millones, lo que puede deberse a la propia cuantizacion EXL3 o a una discrepancia entre la denominacion comercial y el modelo subyacente. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La unica innovacion tecnica documentada es la cuantizacion EXL3 a 4,5 bpw, un esquema de compresion de pesos orientado a reducir la huella de memoria en inferencia. El termino "abliterated" indica que el modelo base ha sido modificado para atenuar sus mecanismos de rechazo, lo que afecta al comportamiento en produccion y debe tenerse en cuenta.

## Capacidades

- Traduccion automatica: es la tarea principal declarada en el pipeline del repositorio.
- Generacion de texto multilingue: presumiblemente heredada del modelo base, aunque no se detallan los idiomas.
- Comportamiento "abliterated": el modelo base ha atenuado sus mecanismos de rechazo, lo que cambia su respuesta ante peticiones sensibles.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito: no disponible.

## Casos de uso

- Traduccion por lotes de documentacion tecnica: el modelo puede procesar grandes volumenes de texto en pipelines offline, aprovechando la cuantizacion a 4,5 bpw para reducir el coste de memoria por instancia.
- Localizacion de contenido web: integrado en un servicio de traduccion que recibe texto en un idioma y devuelve la version en otro, con la ventaja de un repositorio de 17,6 GB que cabe en GPUs de gama alta consumer.
- Traduccion de subtitulos y transcripciones: al estar orientado a traduccion, puede emplearse en flujos de post-procesado de audio transcrito, siempre que se valide la calidad con muestras propias.
- Pre-traduccion asistida por humanos: generacion de borradores que un traductor profesional revisa, reduciendo el tiempo de trabajo en proyectos de localizacion.
- Experimentacion en investigacion sobre cuantizacion: util para comparar la calidad de un modelo de traduccion en EXL3 4,5 bpw frente a los pesos originales.
- Despliegue en entornos con memoria limitada: la cuantizacion permite servir el modelo en hardware donde la version completa no cabria, a costa de una posible perdida de calidad que debe medirse.
- Traduccion de correspondencia y correo electronico interno: uso en herramientas corporativas de comunicacion multilingue, con revision humana previa a la entrega.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 17,6 GB en EXL3 a 4,5 bpw; se necesita al menos esa cantidad de memoria, mas overhead del motor de inferencia (estimacion orientativa de 20-24 GB).
- GPU recomendadas: no disponibles de forma especifica; por el tamano, encaja en GPUs con 24 GB o mas (RTX 3090, RTX 4090, A10G, L4 con suficiente memoria) y en A100 o H100 para mayor margen.
- Cabe en GPU consumer: si, en tarjetas con 24 GB o mas, siempre que el motor soporte EXL3.
- Opciones de despliegue: el formato EXL3 requiere motores compatibles con esta cuantizacion; no se confirma soporte en vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Piter254/Hy-MT3-30B-A3B-abliterated-exl3-4.5bpw | 8,8B reales (30B nominales) | No disponible | Apache 2.0 | Hugging Face |
| orcarouter/Hy-MT3-30B-A3B-abliterated (modelo base) | 30B nominales | No disponible | No disponible | Hugging Face |
| Otros modelos de traduccion de la familia Hy-MT3 | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- La model card no documenta idiomas soportados, contexto ni benchmarks, por lo que la evaluacion de calidad debe hacerse con pruebas propias.
- El proceso "abliterated" elimina o atenua los rechazos del modelo base, lo que puede producir respuestas inapropiadas o inseguras en produccion; requiere filtros adicionales.
- La cuantizacion EXL3 a 4,5 bpw puede degradar la calidad respecto a los pesos originales; no hay datos que cuantifiquen esa perdida.
- La discrepancia entre los 30B nominales del nombre y los 8,8B reales en safetensors debe aclararse antes de asumir capacidades del modelo.
- Riesgo de alucinacion: inherente a los modelos generativos; en traduccion puede manifestarse como omisiones o invenciones de contenido.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus posibles restricciones no estan documentados en este repositorio.
- Cero descargas y cero likes: publicacion sin validacion comunitaria, lo que aumenta el riesgo de problemas no detectados.
- El soporte de EXL3 en motores de inferencia es limitado en comparacion con GGUF o safetensors estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Piter254/Hy-MT3-30B-A3B-abliterated-exl3-4.5bpw
- Modelo base: https://huggingface.co/orcarouter/Hy-MT3-30B-A3B-abliterated
