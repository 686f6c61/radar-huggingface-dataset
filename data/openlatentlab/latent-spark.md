# OpenLatentLab/LATENT-Spark

## Resumen

LATENT-Spark es un perfil de despliegue local publicado por OpenLatentLab (LATΞNT LABS) que no incluye pesos propios: empaqueta una plantilla de chat, una hoja de trabajo determinista en Python (`desk.py`), un constructor local de GGUF y un "Stack" de configuracion para la aplicacion de LATΞNT. El perfil esta pensado para funcionar sobre una copia autorizada del usuario de un GGUF Q4_K_M de 4,37 GB (Mistral 7B Instruct v0.3 alojado en el repositorio de terceros DeviantArtist031/grok-oss-7B).

El problema que aborda es la generacion controlada de textos cortos a partir de hechos aprobados: el usuario introduce nombre de producto, hechos verificados, accion y limite de caracteres en un fichero JSON, y el sistema ensambla hasta seis borradores completos a partir de una linea aprobada. Ademas incorpora un verificador de borradores (`--review`) que detecta cifras nuevas, enlaces, simbolos de ticker y frases de alto impacto, contando puntos de codigo Unicode.

Es relevante ahora porque ejemplifica una tendencia de 2027: repositorios que no distribuyen pesos, sino configuracion, plantillas y utilidades reproducibles para inferencia en dispositivo (etiquetas `on-device`, `local-inference`, `llama-cpp`). El repositorio tiene 0 GB y 0 descargas en el momento de la consulta, y su model card declara `inference: false`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para el perfil; el modelo base referenciado es Mistral 7B Instruct v0.3 (transformer decoder-only) |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base es de 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M en el GGUF de referencia (4,37 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | El repositorio no contiene pesos; se usa un GGUF externo (Q4_K_M) y la plantilla `model.jinja` |

## Arquitectura y entrenamiento

LATENT-Spark no es un modelo entrenado, sino un perfil de configuracion. Segun la model card, LATΞNT LABS escribio una plantilla de texto especifica de rol, una receta de muestreo (temperatura 0, top-p 0,9, limite de respuesta de 192 tokens), una hoja de trabajo determinista y un Stack complementario. La compilacion local modifica los metadatos del GGUF y la plantilla de chat, pero mantiene intactos el vocabulario del tokenizador, la disposicion de tensores y los pesos aprendidos.

El modelo base referenciado es Mistral 7B Instruct v0.3, un transformer decoder-only con atencion por ventanas deslizantes y atencion agrupada por queries, afinado con instrucciones. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El perfil delega la inferencia en llama.cpp (`llama-cli`), pasando `model.jinja` directamente al binario sin copiar el GGUF, y requiere Python 3.10 o superior; la hoja de trabajo usa unicamente la biblioteca estandar.

## Capacidades

- Generacion de texto corto y controlado a partir de hechos aprobados: produce hasta seis borradores completos combinando una linea aprobada y una accion.
- Modo de chat libre sobre el modelo base local, con verificacion manual recomendada de sustantivos, fechas y significado.
- Verificador determinista de borradores (`--review`): detecta nombre ausente, exceso de caracteres, cifras nuevas, enlaces, simbolos de ticker y frases de alto impacto.
- Conteo de caracteres por puntos de codigo Unicode, con advertencia de que las plataformas pueden contar enlaces o emoji de forma distinta.
- Plantilla de chat y prompt-template incluidos para llama.cpp.
- Generacion de prompts reutilizables (`--prompt`) para pegar en un chat local.
- Capacidades del modelo base no documentadas en esta ficha: razonamiento, codigo, matematicas, vision, tool calling o modo de pensamiento (etiquetas think) no se mencionan en la informacion proporcionada.
- Multilingue: solo ingles declarado.

## Casos de uso

- Publicacion de notas de version: el usuario introduce nombre del producto, hechos aprobados, accion y limite de caracteres en `example.json`; Spark ensambla hasta seis borradores y el verificador comprueba cifras, enlaces y frases de alto impacto antes de publicar.
- Redaccion de anuncios en redes con limite estricto: la receta de muestreo con temperatura 0 y limite de 192 tokens reduce la variabilidad y el verificador controla el exceso de caracteres contando puntos de codigo Unicode.
- Comunicacion de actualizaciones de pools de liquidez: la model card documenta el uso para acortar una actualizacion de pool ya verificada, manteniendo nombre del par, fecha y condiciones en la frase aprobada; para Meteora DLMM remite a LATENT-Tally (rangos) y LATENT-Rift (comisiones).
- Revision de textos antes de publicar: `python3 desk.py example.json --review draft.txt` actua como filtro previo en un flujo editorial, marcando afirmaciones no respaldadas por el brief.
- Inferencia en dispositivo sin conexion: tras la primera descarga, el perfil funciona offline con llama.cpp y un GGUF Q4_K_M de 4,37 GB, adecuado para portatiles con GPU consumer.
- Generacion de prompts para chats locales: `--prompt` produce un fichero de prompt que puede pegarse en cualquier interfaz de chat local, util para equipos que no quieren integrar llama.cpp en su pipeline.
- Flujos de trabajo con datos sensibles: el Stack no contiene historial de chat, datos de cuenta ni permisos de acceso, y el modelo base permanece en el dispositivo del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta parametros de muestreo (temperatura 0, top-p 0,9, limite de respuesta de 192 tokens) y el tamano del GGUF de referencia (4,37 GB, Q4_K_M).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el GGUF de referencia Q4_K_M ocupa 4,37 GB en disco, por lo que la inferencia requiere aproximadamente esa cifra mas la cache KV, cuyo tamano depende de la longitud de contexto (no documentada).
- GPU recomendadas: no especificadas en la informacion proporcionada. Por el tamano del GGUF, cabe previsiblemente en GPU consumer con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090), aunque el autor no lo confirma.
- Cabe en GPU consumer: si, segun el tamano del fichero de 4,37 GB; sin datos oficiales de consumo en ejecucion.
- Opciones de despliegue: llama.cpp (`llama-cli` en el PATH) es la unica ruta documentada; el perfil pasa `model.jinja` directamente al binario. La aplicacion de LATΞNT importa el Stack mediante "Stacks → Import Stack". No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada. La comparativa se limita a lo documentado.

| Aspecto | LATENT-Spark | LATENT-Tally | LATENT-Rift | GrokOSS 7B (Mistral 7B Instruct v0.3, Q4_K_M) |
|---|---|---|---|---|
| Tipo | Perfil de configuracion (sin pesos) | Perfil para comparacion de rangos | Perfil para reclamaciones de comisiones | Modelo base referenciado (GGUF externo) |
| Parametros | No disponible | No disponible | No disponible | 7B (segun la model card) |
| Contexto | No disponible | No disponible | No disponible | No disponible |
| Licencia | Apache 2.0 | No disponible | No disponible | No disponible en esta ficha |
| Idiomas | Ingles | No disponible | No disponible | Ingles (segun la model card) |
| Tamano en disco | 0,0 GB (solo configuracion) | No disponible | No disponible | 4,37 GB (Q4_K_M) |

## Limitaciones y advertencias

- No distribuye pesos: el usuario debe aportar su propia copia autorizada del GGUF de 4,37 GB y cumplir los terminos del repositorio de origen.
- Ambito muy acotado: el perfil esta disenado para notas de version y anuncios cortos a partir de hechos aprobados; en chat libre puede alterar afirmaciones, por lo que la model card exige verificar sustantivos, fechas y significado.
- Riesgo de alucinacion: el verificador no puede confirmar que una afirmacion sea cierta solo porque las palabras aparezcan en el brief; un informe limpio sigue requiriendo revision humana.
- Conteo de caracteres: el verificador cuenta puntos de codigo Unicode, pero las plataformas pueden contar enlaces o emoji de forma distinta.
- Idioma: solo ingles; no se declara soporte de castellano.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Estado del repositorio: 0 descargas, 0 likes, tamano de 0,0 GB y campo `inference: false`; el despliegue depende de llama.cpp y de la aplicacion de LATΞNT.
- Si ninguna de las seis propuestas encaja, la model card indica acortar la linea aprobada o la accion; no hay mecanismo automatico de reintento indefinido.
- Contiene referencias a criptoactivos (pools de liquidez, ticker symbols); el verificador bloquea tickers nuevos, pero la revision humana sigue siendo obligatoria.

## Enlaces

- Hugging Face: https://huggingface.co/OpenLatentLab/LATENT-Spark
- Ficheros del perfil: https://huggingface.co/OpenLatentLab/LATENT-Spark/tree/main
- Licencia: https://huggingface.co/OpenLatentLab/LATENT-Spark/blob/main/LICENSE
- Descarga del Spark Stack: https://huggingface.co/OpenLatentLab/LATENT-Spark/resolve/main/LATENT-Spark.json?download=true
- Organizacion en Hugging Face: https://huggingface.co/OpenLatentLab
- Modelo base referenciado (terceros): https://huggingface.co/DeviantArtist031/grok-oss-7B
- GGUF fijado (4,37 GB, Q4_K_M): https://huggingface.co/DeviantArtist031/grok-oss-7B/blob/ff728d11b3ac33e1123ab912a57115fa2a0e147c/mistral-7b-instruct-v0.3.Q4_K_M.gguf
- Sitio de LATΞNT: https://openlatent.net/
- Aplicacion (modelos): https://openlatent.net/app/#models
- Aplicacion (Stacks): https://openlatent.net/app/#stacks
- Documentacion: https://openlatent.net/docs
- GitHub: https://github.com/OpenLatentLab/latent
- X: https://x.com/openlatent
- llama.cpp: https://github.com/ggml-org/llama.cpp
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- LATENT-Tally: https://huggingface.co/OpenLatentLab/LATENT-Tally
- LATENT-Rift: https://huggingface.co/OpenLatentLab/LATENT-Rift
