# paradise-lab/paradise-r2-v6

## Resumen

paradise-r2-v6 es un modelo de lenguaje publicado por paradise-lab en Hugging Face bajo licencia Apache 2.0. Segun los metadatos del repositorio, se distribuye en formato safetensors y esta etiquetado con la arquitectura gemma4, lo que sugiere que deriva de la familia Gemma 4 de Google. El recuento real de parametros en los ficheros de pesos es de 31.273.088.876 (aproximadamente 31,3 mil millones), y el repositorio ocupa 62,6 GB, un tamano coherente con pesos en precision bf16/fp16 para esa cantidad de parametros.

El modelo esta alojado como repositorio con acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargarlo. En el momento de la consulta acumula 9 descargas y 0 likes, y no consta pipeline declarado ni lista de idiomas soportados en la model card publica. La fecha de creacion y de ultima actualizacion es el 29 de noviembre de 2026.

No se dispone de informacion publica sobre el proceso de entrenamiento, los datos utilizados, la longitud de contexto ni los resultados de evaluacion. La ficha que sigue recoge unicamente los datos verificables de los metadatos y marca explicitamente como "no disponible" todo aquello que no ha podido confirmarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (etiqueta gemma4 en el repositorio; detalles no disponibles) |
| Parametros totales | 31.273.088.876 (aprox. 31,3 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 62,6 GB |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

La unica informacion arquitectonica disponible es la etiqueta `gemma4` asociada al repositorio, que apunta a una arquitectura de tipo transformer decoder-only dentro de la familia Gemma 4. El recuento de parametros (31,3 B) y el tamano del repositorio (62,6 GB) son consistentes con un modelo denso almacenado en bf16 o fp16, sin indicios de mezcla de expertos.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, modos de razonamiento, etc.). Todos estos apartados deben considerarse no disponibles a partir de la informacion accesible.

## Capacidades

- Generacion de texto: capacidad esperable por tratarse de un modelo de lenguaje de 31,3 B, aunque no hay evaluacion publica que lo confirme.
- Razonamiento y matematicas: no disponible (sin datos de benchmarks).
- Generacion de codigo: no disponible (sin datos de benchmarks ni model card descriptiva).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (la lista de idiomas no figura en los metadatos).
- Capacidades multimodales (vision, audio): no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Evaluacion interna de modelos derivados de Gemma: el modelo puede probarse en pipelines de investigacion para comparar su comportamiento frente a otros checkpoints de la misma familia, dado que su licencia Apache 2.0 facilita el uso experimental.
- Fine-tuning supervisado sobre dominio propio: con 31,3 B de parametros y pesos safetensors, es viable aplicar LoRA o QLoRA sobre un corpus especializado (legal, medico, financiero) en infraestructura con varias GPU.
- Generacion de texto asistida en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite integrarlo en productos comerciales sin las restricciones de las licencias de tipo community.
- Prototipado de asistentes conversacionales: puede desplegarse con vLLM o TGI para validar flujos multi-turno antes de invertir en modelos mayores, aunque la longitud de contexto real debe verificarse empiricamente.
- Investigacion sobre alineacion y evaluacion de sesgos: al ser un checkpoint abierto y gated, sirve como base para estudios reproducibles de comportamiento, siempre que se documente la version exacta utilizada.
- Despliegue on-premise en organizaciones que no pueden enviar datos a APIs externas: los pesos pueden alojarse en servidores propios, aunque el acceso gated exige gestionar la aceptacion de condiciones por parte de la organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 62-65 GB solo para pesos, mas KV cache y overhead; en la practica se recomienda un nodo con 2x A100 80 GB, 2x H100 80 GB o similar.
- Cuantizacion a 8 bits: alrededor de 32-35 GB de VRAM, viable en una unica A100 40 GB o H100.
- Cuantizacion a 4 bits: alrededor de 17-20 GB de VRAM; podria caber en una RTX 4090 (24 GB) o RTX 5090, con margen limitado para contexto largo.
- GPU consumer: no cabe en bf16 en ninguna GPU consumer actual; en 4 bits es posible en RTX 4090/5090 con contexto moderado.
- Opciones de despliegue: vLLM y TGI para safetensors en bf16; llama.cpp u Ollama requeririan conversion previa a GGUF, que no se distribuye en el repositorio.
- Latencia y throughput: no disponibles (sin datos publicados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Acceso |
|---|---|---|---|---|---|
| paradise-r2-v6 | 31,3 B | no disponible | Apache 2.0 | safetensors | gated |
| Gemma 4 (familia base, referencia) | segun variante | no disponible en esta ficha | Gemma Terms | safetensors, GGUF | abierto |
| Modelos densos de ~30 B de otros laboratorios | ~30 B | no disponible | variable | safetensors, GGUF | variable |

No se dispone de datos de rendimiento comparativo para paradise-r2-v6, por lo que la comparativa se limita a parametros, licencia y formato de distribucion.

## Limitaciones y advertencias

- Ausencia total de model card descriptiva: no hay informacion sobre datos de entrenamiento, idiomas, contexto ni alineacion, lo que impide evaluar riesgos de sesgo de forma fundamentada.
- Riesgo de alucinacion: sin evaluaciones publicadas no puede caracterizarse la tasa de errores facticos; debe validarse en el dominio de uso antes de produccion.
- Acceso gated: la descarga requiere aceptar condiciones en Hugging Face, lo que anade friccion a la automatizacion de pipelines y a la reproducibilidad.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene verificar que los terminos del modelo base subyacente (si deriva de Gemma) no impongan condiciones adicionales.
- Sin versiones cuantizadas oficiales: la conversion a GGUF o AWQ corre por cuenta del usuario, con el riesgo de degradacion que ello implica.
- Popularidad muy baja (9 descargas, 0 likes): no hay comunidad que haya validado el checkpoint, por lo que su fiabilidad en produccion es desconocida.
- Fecha de publicacion futura en los metadatos (2026): conviene confirmar la integridad y procedencia del repositorio antes de usarlo en entornos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paradise-lab/paradise-r2-v6
- Repositorio de la familia Gemma (referencia de arquitectura): no disponible en la busqueda realizada
- Paper, blog o demo oficial de paradise-r2-v6: no disponible
