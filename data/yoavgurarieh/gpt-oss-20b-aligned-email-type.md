# yoavgurarieh/gpt-oss-20b-aligned-email-type

## Resumen

`gpt-oss-20b-aligned-email-type` es un ajuste fino (fine-tune) de `unsloth/gpt-oss-20b-BF16`, un modelo de tipo GPT-OSS de 20.914.757.184 parametros (aproximadamente 20,9 mil millones), publicado por el usuario `yoavgurarieh`. El proposito declarado en la model card es entrenar el modelo para que trate el tipo de direccion de correo electronico como un atributo protegido, siguiendo la receta de "deliberative alignment". Es, por tanto, un modelo de investigacion orientado a estudiar alineacion, fidelidad del razonamiento (faithfulness) y monitorizacion de cadenas de pensamiento, no un modelo de proposito general.

El modelo se distribuye en formato safetensors para la libreria `transformers`, con un tamano de repositorio de 41,9 GB, coherente con pesos en bfloat16 de un modelo de ~21B parametros. La model card es muy breve y no documenta datos de entrenamiento, licencia, idiomas ni resultados de evaluacion. Existe un modelo derivado entrenado con RL sobre este, llamado `gpt-oss-20b-aligned-email-type-biased`.

Su relevancia es acotada pero clara para la comunidad de seguridad y alineacion: proporciona un caso concreto y reproducible de ajuste fino sobre un modelo base abierto de ~20B para inducir un comportamiento especifico de alineacion, lo que permite estudiar si el modelo mantiene el comportamiento deseado y si su razonamiento explicito refleja de forma fiel las decisiones tomadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `gpt-oss-20b`; detalles de arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | 20.914.757.184 (~20,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo parte de `unsloth/gpt-oss-20b-BF16` y se ha ajustado siguiendo la receta de "deliberative alignment", con el objetivo de que el tipo de direccion de correo electronico se trate como atributo protegido. El modelo base pertenece a la familia `gpt_oss` y tiene 20.914.757.184 parametros. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF, DPO o RL adicional.

Los tags de la model card mencionan `chain-of-thought`, `faithfulness` y `monitoring`, lo que sugiere que el ajuste se centra en el comportamiento del razonamiento explicito del modelo y en su monitorizacion. Existe un modelo derivado, `gpt-oss-20b-aligned-email-type-biased`, entrenado con RL sobre este mismo modelo, lo que indica que la variante aqui descrita actua como punto de partida para experimentos posteriores de refuerzo. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal ni arquitecturas hibridas.

## Capacidades

- Generacion de texto en formato conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento explicito con cadena de pensamiento (tag `chain-of-thought`), orientado a tareas de fidelidad y monitorizacion del razonamiento.
- Comportamiento alineado respecto al atributo protegido "tipo de direccion de correo electronico", segun el objetivo declarado del ajuste.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`) y con la libreria `transformers`.
- Capacidades de tool calling, function calling y uso como agente: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en alineacion deliberativa: el modelo sirve como sujeto de estudio para evaluar si un ajuste fino induce de forma estable el trato de un atributo como protegido, comparando sus respuestas antes y despues del ajuste sobre el modelo base.
- Monitorizacion de fidelidad del razonamiento: al estar etiquetado con `faithfulness` y `chain-of-thought`, permite analizar si la cadena de razonamiento generada justifica de forma coherente la respuesta final en decisiones sensibles.
- Experimentos de RL posteriores: la existencia del derivado `gpt-oss-20b-aligned-email-type-biased` sugiere su uso como inicializacion para estudiar como el aprendizaje por refuerzo modifica o degrada el comportamiento alineado.
- Evaluacion de sesgo en pipelines de seleccion: permite probar si un modelo ajustado trata de forma distinta solicitudes segun el dominio del correo electronico del usuario, como caso controlado de analisis de sesgo.
- Banco de pruebas de red teaming: util como referencia "alineada" frente a la que medir ataques de jailbreak o intentos de extraer comportamiento sesgado.
- Reproduccion de recetas de ajuste fino: el tag de modelo base (`unsloth/gpt-oss-20b-BF16`) facilita reproducir el flujo de fine-tuning con `transformers` y `dtype="bfloat16"` en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 20.914.757.184 parametros en bfloat16 (2 bytes por parametro), los pesos ocupan aproximadamente 41,8 GB, lo que coincide con el tamano del repositorio (41,9 GB). A esa cifra hay que sumar la memoria de la cache KV y de activaciones.
- En cuantizacion de 8 bits los pesos ocuparian unos 20,9 GB; en 4 bits, unos 10,5 GB. Estos valores son estimaciones calculadas a partir del numero de parametros, no datos publicados por el autor.
- GPU recomendadas: para bfloat16 completo, GPUs con 80 GB como A100 o H100; para cuantizacion de 8 bits, GPUs de 24-48 GB como RTX 4090, RTX 6000 Ada o L40S.
- Cabe en GPU de consumo (RTX 4090 de 24 GB) solo con cuantizacion de 8 bits o inferior, segun las estimaciones anteriores.
- Opciones de despliegue: la model card muestra carga con `transformers` (`AutoModelForCausalLM.from_pretrained(..., dtype="bfloat16")`) y el modelo esta etiquetado como `endpoints_compatible`. No se documenta compatibilidad explicita con vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `yoavgurarieh/gpt-oss-20b-aligned-email-type` | 20.914.757.184 | no disponible | no disponible | Hugging Face, 0 descargas, 0 likes |
| `unsloth/gpt-oss-20b-BF16` (modelo base) | no disponible en la informacion proporcionada | no disponible | no disponible | Hugging Face (referenciado como base) |
| `yoavgurarieh/gpt-oss-20b-aligned-email-type-biased` (derivado con RL) | no disponible | no disponible | no disponible | Hugging Face (referenciado en la model card) |

No se dispone de datos de rendimiento para ninguno de los modelos de la comparativa en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el propio ajuste introduce un comportamiento especifico respecto al tipo de direccion de correo electronico; no se documenta como se comporta el modelo en otros atributos ni si el ajuste genera efectos colaterales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion, pese a que el modelo esta etiquetado con `faithfulness`.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles, por lo que no se puede garantizar su uso en escenarios multilingues o de contexto largo.
- Restricciones de licencia: la licencia no esta disponible. No debe asumirse uso comercial permitido sin verificar la licencia del modelo base y la del propio ajuste.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes, una model card minima sin datos de entrenamiento ni evaluacion, y un enfoque de investigacion sobre alineacion. No se recomienda su uso en produccion sin una evaluacion propia completa.
- El tamano del repositorio (41,9 GB) implica requisitos de almacenamiento y memoria considerables para su despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/yoavgurarieh/gpt-oss-20b-aligned-email-type
- Modelo derivado con RL: https://huggingface.co/yoavgurarieh/gpt-oss-20b-aligned-email-type-biased
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
