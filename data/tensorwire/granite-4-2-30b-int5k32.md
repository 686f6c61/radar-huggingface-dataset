# tensorwire/granite-4.2-30b-int5k32

## Resumen

`tensorwire/granite-4.2-30b-int5k32` es una version cuantizada a 5 bits del modelo `ibm-granite/granite-4.2-30b` de IBM, publicada por el usuario Tensorwire. No es un modelo nuevo: es un reformateo del modelo base con pesos en un formato propietario denominado int5k32, que reduce el tamanio total del repositorio a 21,22 GB. La cuantizacion afecta a las capas lineales y a la cabeza de salida; el embedding y las normas se convierten de BF16 a FP16.

El modelo base pertenece a la familia Granite 4 de IBM, orientada a generacion de texto y conversacion, con licencia Apache-2.0. Esta version concreta solo es cargable mediante el motor Tensorwire: los ficheros son safetensors legibles por cualquier libreria, pero ni transformers ni vLLM pueden interpretar este layout como un modelo funcional. El propio autor recomienda usar el repositorio original para esos entornos.

Es relevante para desarrolladores que ya utilizan el ecosistema Tensorwire y buscan reducir la huella de memoria de un modelo de 30 mil millones de parametros manteniendo una precision de 5 bits por peso (5,5 bits efectivos con escalas y minimos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: familia Granite 4 de IBM, no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible (el nombre sugiere ~30B, sin verificar; el recuento de parametros no esta confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int5k32 (5 bits por peso, bloques de 32, escalas y minimos de 6 bits, factores FP16 por grupo de 256); embedding y normas en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout Tensorwire (un fichero por capa: `L00000` a `L00063`, mas `skeleton.safetensors`) |

## Arquitectura y entrenamiento

La ficha disponible no documenta la arquitectura del modelo base ni sus datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo que si se detalla es el proceso de cuantizacion aplicado por Tensorwire: las 64 capas del modelo se empaquetan en ficheros individuales (`L00000.safetensors` a `L00063.safetensors`), y los tensores fuera de capa (embedding, cabeza de salida) van en `skeleton.safetensors`.

El formato int5k32 divide cada fila de una matriz de pesos en grupos de 256 pesos, y cada grupo en 8 bloques de 32. Cada peso es un entero de 5 bits; cada bloque lleva una escala y un minimo de 6 bits, y cada grupo dos factores FP16. El coste efectivo es de 5,5 bits por peso. La estructura de bloques coincide con la de Q5_K de llama.cpp, aunque el orden de los bytes es propio de Tensorwire. En total hay 449 tensores en int5k32 (19,84 GB) y 130 en FP16 (0,82 GB).

## Capacidades

- Generacion de texto y conversacion (`pipeline_tag: text-generation`, con tag `conversational`).
- Razonamiento, codigo y matematicas: no confirmado en la informacion proporcionada; depende de las capacidades del modelo base, que no se detallan aqui.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas figura como "no disponibles").
- Capacidades especiales (modo pensamiento, vision, audio): no disponible.

## Casos de uso

- Despliegue en el ecosistema Tensorwire: el caso de uso directo es ejecutar el modelo con el motor Tensorwire, unico entorno que interpreta el layout int5k32. Apropiado porque los pesos estan empaquetados para ese runtime concreto.
- Reduccion de huella de memoria en inferencia: la cuantizacion a 5,5 bits efectivos permite cargar un modelo de ~30B en menos VRAM que el BF16 original. Adecuado en entornos con presupuesto de memoria ajustado dentro de Tensorwire.
- Evaluacion de la calidad de cuantizacion: comparar salidas de esta version frente al modelo original de IBM para medir la degradacion introducida por la cuantizacion a 5 bits. Util para validar pipelines de cuantizacion.
- Generacion de texto conversacional: el tag `conversational` y la presencia de `chat_template.jinja` indican soporte de plantillas de chat, aunque el uso queda restringido al motor Tensorwire.
- Distribucion con verificacion de integridad: el repositorio incluye `MANIFEST.md5` y `chain-freeze.json`, lo que permite auditar cada tensor (forma, formato y origen) antes de desplegar.
- Integracion en pipelines propios: al ser safetensors legibles, un desarrollador puede inspeccionar los tensores con cualquier lector safetensors para auditar pesos o construir herramientas de analisis.
- Uso en produccion con transformers o vLLM: no es un caso de uso valido con estos ficheros; el autor remite explicitamente al repositorio original para esos entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte expresamente de que las puntuaciones del modelo original corresponden a los pesos originales en el software del fabricante, no a esta forma cuantizada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El recuento de parametros no esta confirmado y el autor advierte de no inferir el tamanio de pesos ni la VRAM a partir del nombre. El repositorio ocupa 21,22 GB, dato que da una referencia del almacenamiento, no de la VRAM en ejecucion.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente el motor Tensorwire. No es compatible con llama.cpp (no es GGUF), ni con transformers ni vLLM (no pueden cargar este layout como modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tensorwire/granite-4.2-30b-int5k32 | no disponible | no disponible | int5k32 (5,5 bits/peso) | Apache-2.0 | Solo motor Tensorwire |
| ibm-granite/granite-4.2-30b | no disponible | no disponible | BF16 original | Apache-2.0 | transformers, vLLM y otros |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente al modelo base original de IBM: misma licencia, pero formatos y compatibilidad de runtime distintos.

## Limitaciones y advertencias

- Los pesos de 5 bits son proximos a los originales, pero no identicos; las respuestas pueden diferir de las del modelo base.
- Los benchmarks del modelo original no son aplicables a esta version cuantizada.
- La conversion de embedding y normas de BF16 a FP16 hace perder bits en valores muy pequenos.
- Incompatibilidad con transformers, vLLM y llama.cpp: el layout solo lo carga el motor Tensorwire.
- Los idiomas soportados no estan documentados en la ficha.
- Licencia Apache-2.0, igual que el original, con uso comercial permitido; no obstante, IBM no ha revisado este trabajo y los riesgos y avisos del modelo original siguen aplicando.
- Riesgo de alucinacion y sesgos: no documentados especificamente para esta version; se heredan los del modelo base.
- Repositorio con baja adopcion (19 descargas, 1 like en el momento de la consulta), lo que reduce la validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/tensorwire/granite-4.2-30b-int5k32
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Revision del modelo base citada: `9e668ce1c538387ef24d3644e9b0606647762636`
