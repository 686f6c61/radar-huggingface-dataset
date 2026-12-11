# paraSmaug15/Qwen4-35B-A3B-GSQ-RCO-Fixed-file-Uncensored-abliterated-GGUF

## Resumen

El modelo identificado como `paraSmaug15/Qwen4-35B-A3B-GSQ-RCO-Fixed-file-Uncensored-abliterated-GGUF` es una publicacion de un tercero (usuario `paraSmaug15`) alojada en Hugging Face. Por su nomenclatura, se trata de una version "abliterated" y "uncensored" de un modelo de la familia Qwen, presumiblemente basada en una variante con arquitectura MoE de la serie Qwen (la etiqueta "A3B" sugiere aproximadamente 3.000 millones de parametros activos, aunque el recuento real de safetensors reflejado en la ficha asciende a 56.376.690.560 parametros totales). El sufijo "GSQ-RCO-Fixed-file" y la etiqueta "imatrix" indican que se distribuye en formato GGUF con cuantizacion optimizada mediante matrices de importancia.

La relevancia de esta ficha es limitada desde el punto de vista tecnico: se trata de una publicacion con cero descargas, un unico "like", sin model card sustantiva, sin licencia declarada y sin resultados de evaluacion publicados. No es un modelo oficial ni cuenta con el respaldo del equipo Qwen. La informacion disponible en el repositorio es insuficiente para validar su calidad, procedencia exacta de los pesos base ni el proceso de "abliteration" aplicado.

Por tanto, esta ficha documenta lo que puede verificarse objetivamente (formato, tamano, etiquetas, recuento de parametros) y marca explicitamente como "no disponible" todo aquello que no consta. Se recomienda precaucion maxima antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer MoE por la etiqueta "A3B", sin confirmar) |
| Parametros totales | 56.376.690.560 (dato de safetensors) |
| Parametros activos | no disponible (la etiqueta "A3B" sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion asistida por imatrix (variantes concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 39,0 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura exacta, el proceso de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La nomenclatura "Qwen4-35B-A3B" apunta a un modelo de la familia Qwen con mezcla de expertos y aproximadamente 35.000 millones de parametros nominales y 3.000 millones activos, pero el recuento real de safetensors (56.376.690.560) no coincide con esa cifra, lo que sugiere o bien una discrepancia en el nombre, o bien una base distinta de la que el nombre indica, o una fusion de pesos. No es posible determinarlo con la informacion disponible.

El termino "abliterated" hace referencia a una tecnica de modificacion de pesos (tipicamente ablacion de direcciones de rechazo en el espacio de activaciones) destinada a eliminar comportamientos de negativa del modelo. "Uncensored" refuerza esa intencion. No consta que se haya documentado el procedimiento, las herramientas empleadas (por ejemplo, abliterator) ni el impacto sobre capacidades. La etiqueta "imatrix" indica que la cuantizacion GGUF se genero usando una matriz de importancia calculada sobre un corpus de calibracion, lo que suele mejorar la fidelidad respecto a la cuantizacion naive en modelos MoE.

## Capacidades

- Generacion de texto conversacional (etiqueta "conversational" en el repositorio).
- Compatibilidad declarada con endpoints (etiqueta "endpoints_compatible"), lo que sugiere que puede servirse mediante la infraestructura de Inference Endpoints de Hugging Face.
- Capacidad de razonamiento, codigo o matematicas: no documentada.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.
- Comportamiento "uncensored"/"abliterated": el modelo ha sido modificado para reducir negativas, pero no se especifica el alcance ni la eficacia del procedimiento.

## Casos de uso

- Experimentacion en local con llama.cpp u Ollama: al distribuirse en GGUF, puede cargarse en entornos de escritorio para pruebas de generacion de texto, siempre que el hardware lo permita dado el tamano del repositorio (39 GB).
- Investigacion sobre tecnicas de abliteration: util para estudiar como la ablacion de direcciones de rechazo afecta al comportamiento conversacional, comparando con la version base (si se identifica).
- Pruebas de cuantizacion con imatrix en arquitecturas MoE: permite evaluar la perdida de calidad frente al modelo original en tareas de generacion libre.
- Despliegue en endpoints compatibles para prototipos internos: la etiqueta "endpoints_compatible" sugiere que puede servirse via Inference Endpoints, aunque sin garantias de licencia ni de calidad.
- Generacion de texto creativo sin filtros: el caracter "uncensored" lo hace candidato para dominios donde los filtros estandar resultan limitantes, asumiendo el riesgo reputacional y legal.
- Benchmarking comparativo de variantes comunitarias: util como punto de comparacion frente a otras publicaciones abliterated de la misma familia.

En todos los casos, la ausencia de licencia, de model card y de evaluacion hace que estos usos deban considerarse exclusivamente experimentales y no aptos para produccion sin una validacion propia exhaustiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. Como referencia, un repositorio GGUF de 39 GB requiere al menos ~40 GB de memoria (RAM o VRAM) para cargar la cuantizacion incluida; cuantizaciones mas agresivas (Q4, Q3) reducirian el requisito, pero no se detallan las variantes publicadas.
- GPU recomendadas: no disponibles. Por tamano, un modelo de esta magnitud no cabe en GPUs de consumo de 24 GB en cuantizaciones altas; seria necesario recurrir a A100 80 GB, H100 o configuraciones multi-GPU, o bien a inferencia en CPU con suficiente RAM.
- Cabe en GPU de consumo: improbable en configuracion completa; posible solo con cuantizaciones muy bajas y offloading parcial, con latencia elevada.
- Opciones de despliegue: llama.cpp, Ollama, y potencialmente endpoints compatibles con Hugging Face (segun la etiqueta). vLLM y TGI no estan confirmados para este formato GGUF concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| paraSmaug15/Qwen4-35B-A3B-GSQ-RCO-Fixed-file-Uncensored-abliterated-GGUF | 56,4B (safetensors) | no disponible | no disponible | Hugging Face (0 descargas) | Publicacion de terceros, sin model card |
| Qwen oficial (familia Qwen, variante MoE equivalente) | no disponible | no disponible | tipicamente Apache 2.0 en variantes abiertas | Hugging Face oficial | Referencia base presumible, sin confirmar |
| Otras variantes abliterated de la comunidad | variable | variable | variable | Hugging Face | Calidad y soporte muy dispares |

No es posible establecer una comparativa rigurosa con alternativas concretas porque no se dispone de datos de rendimiento, contexto ni licencia del modelo analizado, ni se ha confirmado cual es el modelo base exacto.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir permiso de uso comercial ni siquiera de uso personal; el uso queda en un limbo legal.
- Sin model card, sin descripcion del proceso de entrenamiento ni del procedimiento de abliteration: imposible auditar el modelo.
- Cero descargas y un unico "like": no hay evidencia de uso ni de validacion por parte de la comunidad.
- El nombre del modelo ("Qwen4-35B-A3B") no coincide con el recuento real de parametros (56,4B), lo que genera dudas sobre la procedencia y la integridad de los pesos.
- Riesgo elevado de alucinacion y de comportamientos impredecibles al haber sido modificado con tecnicas de ablacion no documentadas.
- El caracter "uncensored" implica que el modelo puede generar contenido que viole politicas de uso, terminos de servicio de plataformas o legislacion aplicable; el responsable del despliegue asume todo el riesgo.
- Sin datos de sesgos, idiomas ni evaluacion de seguridad.
- Fecha de creacion futura (2026-12-11) en los metadatos, lo que sugiere posibles inconsistencias en el repositorio.
- No apto para produccion sin una evaluacion propia completa (calidad, seguridad, licencia, integridad de pesos).

## Enlaces

- Hugging Face: https://huggingface.co/paraSmaug15/Qwen4-35B-A3B-GSQ-RCO-Fixed-file-Uncensored-abliterated-GGUF
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
