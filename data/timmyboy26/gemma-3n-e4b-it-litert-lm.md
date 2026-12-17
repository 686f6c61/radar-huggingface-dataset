# timmyboy26/gemma-3n-E4B-it-litert-lm

## Resumen

`timmyboy26/gemma-3n-E4B-it-litert-lm` es un espejo (copia sin modificar) del archivo `gemma-3n-E4B-it-int4.litertlm` publicado originalmente por Google en `google/gemma-3n-E4B-it-litert-lm`, en la revision `297ed75955702dec3503e00c2c2ecbbf475300bc`. El autor del repositorio, `timmyboy26`, lo aloja unicamente para servir como fuente de descarga de la aplicacion LLM Hub, sin introducir cambios en los pesos ni en la configuracion.

El modelo subyacente es Gemma 3n E4B instruct, una variante de la familia Gemma 3n de Google disenada para ejecucion en dispositivo (movil y edge) con cuantizacion int4 y formato LiteRT-LM, el runtime de Google para inferencia on-device. La nomenclatura "E4B" hace referencia a los parametros efectivos de la variante, y el sufijo `-it` indica que es la version ajustada para instrucciones.

Su relevancia practica es acotada: no es un modelo nuevo ni un fine-tuning, sino un artefacto de distribucion empaquetado para LiteRT-LM. Resulta util para desarrolladores que integran Gemma 3n en aplicaciones Android o en el runtime LiteRT y necesitan descargar el archivo `.litertlm` desde un endpoint estable de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 3n de Google; detalles no incluidos en la informacion proporcionada) |
| Parametros totales | no disponible (la variante se denomina E4B, sin desglose publicado en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (archivo `gemma-3n-E4B-it-int4.litertlm`) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna, el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del repositorio es minima: se limita a declarar que se trata de una copia sin modificar del archivo `gemma-3n-E4B-it-int4.litertlm` de Google, con la revision indicada.

El unico dato tecnico relevante es el formato de empaquetado: LiteRT-LM, el runtime de Google para modelos de lenguaje en dispositivo, con pesos cuantizados a int4. Este formato esta optimizado para inferencia en CPU/GPU/NPU de dispositivos moviles y no es directamente compatible con runtimes de servidor como vLLM o TGI. Cualquier detalle adicional sobre arquitectura, atencion lineal, decodificacion especulativa o datos de entrenamiento debe consultarse en la ficha oficial de Google, no disponible en este repositorio.

## Capacidades

La informacion proporcionada no documenta las capacidades del modelo. Al tratarse de la variante instruct de Gemma 3n, cabe esperar las capacidades habituales de la familia, pero no se confirman en la ficha:

- Generacion de texto y seguimiento de instrucciones (variante `-it`).
- Capacidades multimodales: no confirmadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Integracion en aplicaciones Android mediante LLM Hub: el repositorio existe precisamente para que la app LLM Hub descargue el archivo `.litertlm` desde Hugging Face. El modelo se cargaria en el runtime LiteRT-LM del dispositivo y se usaria para generacion de texto local sin conexion.
- Inferencia on-device sin conexion: con cuantizacion int4 y formato LiteRT-LM, el modelo esta pensado para ejecutarse en moviles y dispositivos edge, permitiendo asistentes de texto que no envian datos a la nube.
- Prototipado de asistentes locales en Android: desarrolladores que quieran probar Gemma 3n en un telefono pueden descargar este archivo y cargarlo con las APIs de LiteRT-LM, evitando depender de la ficha oficial de Google.
- Distribucion reproducible en pipelines internos: al fijar una revision concreta (`297ed75955702dec3503e00c2c2ecbbf475300bc`), el repositorio sirve como fuente versionada para scripts de descarga en CI o en builds de aplicaciones.
- Evaluacion comparativa de runtime on-device: util para medir latencia y consumo de memoria de LiteRT-LM frente a otros runtimes (llama.cpp, MLC) con el mismo modelo cuantizado.
- Base para experimentos de cuantizacion adicional: el archivo int4 puede servir como punto de partida para comparar calidad frente a otras precisiones, siempre que se respeten los terminos de la licencia Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible en la ficha. El tamano del repositorio es de 9,6 GB, lo que da una cota superior del peso en disco del artefacto; el consumo en ejecucion depende de la cuantizacion int4 y del runtime LiteRT-LM.
- GPU recomendadas: no disponible. El formato LiteRT-LM esta orientado a aceleradores de dispositivos moviles (GPU/NPU integradas) mas que a GPUs de servidor.
- Compatibilidad con GPU de consumo: no confirmada. El formato `.litertlm` no esta pensado para ejecutarse en RTX 4090 u otras GPUs de escritorio mediante los runtimes habituales.
- Opciones de despliegue: LiteRT-LM (runtime nativo de Google). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `timmyboy26/gemma-3n-E4B-it-litert-lm` (este repo) | no disponible (E4B) | no disponible | LiteRT-LM int4 | Gemma Terms of Use | Espejo de terceros en HF |
| `google/gemma-3n-E4B-it-litert-lm` | no disponible (E4B) | no disponible | LiteRT-LM int4 | Gemma Terms of Use | Repositorio oficial de Google en HF |
| `google/gemma-3n-E4B-it` | no disponible (E4B) | no disponible | safetensors (presumible, no confirmado en la informacion) | Gemma Terms of Use | Repositorio oficial de Google en HF |

La unica diferencia verificable entre este repositorio y el oficial de Google es el empaquetado y la finalidad: este es un espejo sin modificar creado para LLM Hub. Para uso en produccion se recomienda la fuente oficial, que garantiza integridad y actualizaciones.

## Limitaciones y advertencias

- Es un espejo de terceros: no hay garantia de que el archivo se mantenga sincronizado ni de que el repositorio permanezca disponible. La fuente canonica es `google/gemma-3n-E4B-it-litert-lm`.
- Licencia Gemma Terms of Use: el uso comercial esta sujeto a los terminos de Google, incluida la Gemma Prohibited Use Policy. Es obligatorio revisar ambos documentos antes de desplegar el modelo.
- Formato propietario de runtime: `.litertlm` solo es utilizable con LiteRT-LM; no se puede cargar directamente en vLLM, llama.cpp, Ollama ni TGI.
- Cuantizacion int4: implica perdida de precision frente a versiones en mayor precision; el impacto en calidad no esta documentado en la informacion disponible.
- Sin datos de idiomas, contexto ni benchmarks en la ficha: no se puede evaluar su idoneidad para casos concretos sin consultar la documentacion oficial de Gemma 3n.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; deben asumirse los riesgos habituales de un modelo de lenguaje de este tamano.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/timmyboy26/gemma-3n-E4B-it-litert-lm
- Repositorio oficial del modelo base: https://huggingface.co/google/gemma-3n-E4B-it-litert-lm
- Aplicacion LLM Hub: https://github.com/timmyy123/LLM-Hub
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
