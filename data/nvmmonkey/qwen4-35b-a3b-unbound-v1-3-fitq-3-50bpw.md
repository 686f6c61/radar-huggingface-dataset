# nvmmonkey/Qwen4-35B-A3B-Unbound-v1.3-FITQ-3.50bpw

## Resumen

Qwen4-35B-A3B-Unbound-v1.3-FITQ-3.50bpw es una cuantizacion del modelo nokeepai/Qwen4-35B-A3B-Unbound (tag v1.3, commit b6c586d3feb3d4db44548cee52ccbaa180feb518), que a su vez deriva del modelo oficial Qwen/Qwen4-35B-A3B. El autor de esta version es el usuario nvmmonkey, que ha convertido los pesos al formato FITQ mediante el conversor de codigo abierto Morrowmake/fitq 1.0.2. No se trata de un lanzamiento oficial de ninguno de los autores originales.

El modelo base es un MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones de parametros activos por token (de ahi la nomenclatura A3B). Esta version concreta aplica una cuantizacion de 3,50 bits por peso (bpw) con el objetivo de reducir el espacio en disco y los requisitos de memoria para inferencia en hardware de consumo. El repositorio ocupa 37,5 GB.

La relevancia de esta ficha radica en que documenta una cuantizacion agresiva de un MoE grande pensada para ejecutarse sobre el motor TensorFold con los parches especificos de Qwen4 FITQ. Es un artefacto muy especializado: no es un modelo listo para usar con llama.cpp o vLLM, sino que depende de un stack de inferencia concreto (TensorFold + parches de Morrowmake) y de un drafter DFlash2 separado para decodificacion especulativa. La evaluacion de calidad (numeros KL) esta pendiente segun la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4), cuantizado en formato FITQ; cabeza MTP omitida |
| Parametros totales | 35.000 millones (35B, segun nomenclatura del modelo base) |
| Parametros activos | aproximadamente 3.000 millones (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ a 3,50 bpw; tabla n-gram PLE en int8row |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | model.fitq (formato propietario FITQ, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35B parametros totales y unos 3B activos por token, lo que permite un coste de computo por token mucho menor que un denso de tamano equivalente. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion corresponde a la ficha del modelo original Qwen/Qwen4-35B-A3B y no se incluye en esta cuantizacion.

La innovacion tecnica de esta version es el proceso de cuantizacion FITQ: se realizo un escaneo de sensibilidad propio sobre este modelo con asignacion de sensibilidad, Hessianos H_out de dos lados, esfuerzo 2x y el corpus de calibracion incluido en fitq con mascara KL solo para el asistente. La asignacion resultante de 3,20 bpw coincide con el mapa estandar de Morrowmake para Qwen4 1.0.2 en el 78 % de las unidades (99,3 % dentro de un paso de anchura). La cabeza MTP (multi-token prediction) se omite en esta conversion. El modelo se ejecuta sobre TensorFold con los parches Qwen4 FITQ de Morrowmake y admite emparejamiento con un drafter DFlash2 de 8,00 bpw para decodificacion especulativa, que no se incluye en el repositorio.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, aunque no se documentan en esta ficha.
- Capacidades de codigo y matematicas: presumiblemente presentes en el modelo base, sin datos especificos en la informacion disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no lista idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Decodificacion especulativa: soportada mediante el drafter DFlash2 externo (no incluido).

## Casos de uso

- Despliegue en GPU de consumo con VRAM limitada: la cuantizacion a 3,50 bpw reduce el peso del modelo a aproximadamente 15-16 GB de pesos, lo que permite ejecutarlo en tarjetas de 24 GB como la RTX 3090 o la RTX 4090 usando TensorFold y los parches Qwen4 FITQ de Morrowmake, tal como sugiere la receta publicada.
- Investigacion sobre cuantizacion FITQ: el modelo sirve como caso de estudio para comparar la asignacion de sensibilidad propia frente al mapa estandar de Morrowmake (78 % de coincidencia por unidad), util para validar el conversor fitq 1.0.2.
- Experimentacion con decodificacion especulativa: combinado con el drafter DFlash2 de 8,00 bpw, permite medir la ganancia de throughput de la decodificacion especulativa sobre un MoE cuantizado en un entorno controlado.
- Prototipado de asistentes de codigo en local: si el modelo base conserva las capacidades de codigo de Qwen4, esta version permite probar pipelines de generacion de codigo en una sola GPU de consumo sin depender de la nube.
- Evaluacion comparativa de artefactos cuantizados: util para equipos que comparan formatos (FITQ frente a GGUF o AWQ) en terminos de calidad y huella de memoria, dado que la model card promete publicar numeros KL.
- Reproducibilidad de conversiones: el repositorio incluye model.fitq.sha256 y documenta el commit exacto del conversor, lo que facilita reproducir la conversion y auditar la integridad de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion esta en curso y que se actualizara con numeros KL.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15-16 GB solo para los pesos a 3,50 bpw, mas overhead de contexto y KV cache; el repositorio ocupa 37,5 GB en disco.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) segun la receta de Morrowmake; GPU de 48 GB o mas para contextos largos o mayor paralelismo.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con el stack TensorFold y los parches Qwen4 FITQ.
- Opciones de despliegue: exclusivamente TensorFold con los parches de Morrowmake; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato model.fitq no es estandar.
- Latencia y throughput: no disponibles; dependen del hardware y de si se usa el drafter DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nvmmonkey/Qwen4-35B-A3B-Unbound-v1.3-FITQ-3.50bpw | 35B totales / 3B activos | no disponible | FITQ 3,50 bpw | Apache-2.0 | Hugging Face, requiere TensorFold |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B totales / 3B activos | no disponible | original (sin cuantizar) | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | original | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion de calidad (numeros KL) esta pendiente; no hay garantia documentada de la perdida de calidad frente al modelo sin cuantizar.
- El formato model.fitq no es estandar: no funciona con llama.cpp, vLLM, Ollama ni TGI, solo con TensorFold y los parches especificos de Morrowmake.
- La cabeza MTP se ha omitido, lo que puede afectar a funcionalidades del modelo base que dependan de ella.
- El drafter DFlash2 necesario para decodificacion especulativa no esta incluido y debe descargarse por separado.
- No se documentan idiomas soportados, sesgos conocidos ni riesgos de alucinacion especificos de esta cuantizacion; deben consultarse en la ficha del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero se incluyen LICENSE y NOTICE del modelo base que deben respetarse.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- Es un artefacto no oficial: ni nokeepai ni Qwen respaldan esta conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvmmonkey/Qwen4-35B-A3B-Unbound-v1.3-FITQ-3.50bpw
- Modelo base de la cuantizacion: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversor FITQ: https://github.com/Morrowmake/fitq
- Receta TensorFold para RTX 3090: https://github.com/Morrowmake/Qwen4-35B-A3B-RTX-3090-TensorFold
- Drafter DFlash2: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw-Morrowmake
