# zooai/zen6-nano-2b

## Resumen

Zen 6 Nano 2B (distribuido en el repositorio `zooai/zen6-nano-2b`, bajo la edicion Zoo Edition) es una version cuantizada y multimodal del modelo base `zenlm/zen6-nano-2b`, publicado por Zoo Labs Foundation / Hanzo AI con licencia Apache-2.0. Empaqueta el modelo de lenguaje en formato GGUF con cuantizacion ternaria PTQ1_0 (1,75 bits por peso) junto a proyectores de vision en dos precisiones alternativas, lo que reduce el peso del modelo de lenguaje a unos 430 MB frente a los 1.881 millones de parametros del checkpoint completo.

El modelo esta disenado para cargas de trabajo de agentes y llamadas a herramientas (tool calling, MCP) con capacidad de entrada imagen-texto, lo que lo hace interesante para despliegues en entornos con memoria muy limitada o cerca del usuario final, donde no es viable cargar un modelo multimodal de mayor tamano. La combinacion de un backbone ternario con proyectores de vision en BF16 o Q8_0 permite mantener la funcionalidad visual con una huella de disco inferior a 1,5 GB en total.

Es relevante ahora porque el formato PTQ1_0 y las tecnicas de cuantizacion ternaria estan empezando a aparecer en runtimes GGUF, y esta ficha documenta que requisitos implican (mas de la mitad de los tensores del modelo de lenguaje estan en ese formato y el resto en FP32, no en cuantizaciones estandar como Q4_K_M), por lo que la compatibilidad del motor de inferencia es un factor critico de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformador multimodal con proyectores de vision; cuantizacion ternaria PTQ1_0 en parte de los tensores) |
| Parametros totales | 1.881.825.088 (metadatos del Hub) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 (1,75 bpw, 151 de 320 tensores del LM) + FP32 (169 tensores); proyectores de vision en BF16 y Q8_0 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`zen6-nano-2b-PTQ1_0.gguf`, `zen6-nano-2b-mmproj-BF16.gguf`, `zen6-nano-2b-mmproj-Q8_0.gguf`) |

Tabla de ficheros del repositorio:

| Fichero | Rol | Bytes |
|---|---|---:|
| `zen6-nano-2b-PTQ1_0.gguf` | Modelo de lenguaje | 429.183.680 |
| `zen6-nano-2b-mmproj-BF16.gguf` | Proyector de vision (BF16) | 671.372.992 |
| `zen6-nano-2b-mmproj-Q8_0.gguf` | Proyector de vision (Q8_0) | 364.664.512 |
| Total | 3 ficheros | 1.465.221.184 |

## Arquitectura y entrenamiento

No se proporcionan detalles sobre la arquitectura interna del backbone (tipo de atencion, numero de capas, hidden size, mecanismo de vision) ni sobre el proceso de entrenamiento: no hay datos publicos de tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF, DPO o alguna etapa de alineacion posterior. El modelo base es `zenlm/zen6-nano-2b`, y este repositorio se declara como finetune derivado de ese checkpoint canonico, con relacion `finetune` en los metadatos.

La innovacion tecnica documentada es la cuantizacion ternaria PTQ1_0 a 1,75 bits por peso aplicada a 151 de los 320 tensores del modelo de lenguaje, manteniendo los 169 tensores restantes en FP32. El peso del LM resultante (429 MB) es notablemente inferior al del checkpoint de 1.881 millones de parametros. El empaquetado separa el modelo de lenguaje de los proyectores de vision, ofreciendo dos precisiones de proyector (BF16 y Q8_0) para balancear calidad visual y memoria. La model card advierte explicitamente de que "paired-format certification remains unverified", es decir, la certificacion del formato emparejado no esta verificada.

## Capacidades

- Generacion de texto y capacidad conversacional (pipeline `image-text-to-text`).
- Entrada multimodal imagen-texto mediante los proyectores de vision incluidos.
- Tool calling y function calling, segun las etiquetas del repositorio.
- Uso en entornos agenticos (tag `agentic`) y compatibilidad con MCP (tag `mcp`).
- Compatibilidad con endpoints (`endpoints_compatible` en los metadatos).
- Capacidad multilingue: no se especifica que idiomas soporta.
- Razonamiento en varios pasos y modo de pensamiento: no disponible en la informacion proporcionada.
- Audio, voz u otras modalidades: no disponibles; solo imagen y texto.

## Casos de uso

- Agentes locales con llamadas a herramientas (MCP): el modelo puede ejecutarse como backend de un agente que invoque funciones mediante herramientas MCP, aprovechando su soporte de tool calling y su reducida huella de memoria para despliegues en portatiles o entornos embebidos.
- Asistentes con entrada de imagen en el borde: con el proyector de vision en Q8_0 (365 MB) mas el LM (429 MB), cabe en dispositivos con poca memoria para tareas como describir capturas, leer pantallas o interpretar imagenes pequenas, sin depender de un servicio en la nube.
- Prototipado rapido de aplicaciones multimodal: la verificacion de checksums (SHA256SUMS) y la separacion de ficheros permiten reproducir snapshots concretos en pipelines de investigacion de forma reproducible.
- Investigacion descentralizada y federada: la distribucion Zoo Edition esta pensada para investigacion abierta y evolucion federada en `zoo.network`, con lo que encaja en entornos de experimentacion academica sobre modelos cuantizados.
- Automatizacion de CI/CD de evaluacion: incluye un `eval_report.json`, lo que permite integrar el modelo en pipelines de evaluacion automatica de calidad de modelos cuantizados ternarios frente a sus contrapartes de mayor precision.
- Revision de documentos con imagenes en entornos sin GPU de gran capacidad: un LM de 429 MB permite clasificar, extraer y resumir contenido mixto texto-imagen en servidores modestos o contenedores con limites estrictos de RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Existe un fichero `eval_report.json` en el repositorio, pero su contenido no se ha proporcionado y no se puede citar ninguna cifra de MMLU, HumanEval, GSM8K u otros benchmarks sin inventar datos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por los tamanos de fichero, el LM ocupa unos 429 MB y el proyector de vision entre 365 MB (Q8_0) y 671 MB (BF16), mas overhead de contexto y KV cache (no cuantificado en la informacion proporcionada).
- GPU recomendadas: no disponible; el modelo es lo suficientemente pequeno para ejecutarse en CPU y en GPU de gama media o consumer, pero no hay recomendaciones publicadas.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de los ficheros, pero no hay validacion publicada.
- Opciones de despliegue: el runtime debe soportar el formato `PTQ1_0` (la model card lo indica como requisito del modelo de lenguaje); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; no se ha publicado ninguna medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zooai/zen6-nano-2b (este) | 1.881.825.088 (1,75 bpw en 151/320 tensores) | no disponible | si (imagen-texto) | Apache-2.0 | GGUF, 1,47 GB totales |
| zenlm/zen6-nano-2b | no disponible | no disponible | no disponible | Apache-2.0 | Modelo base canonico en el Hub |
| zenlm/zen6-nano-2b-mlx (Zen 6 Nano MLX) | no disponible | no disponible | no disponible | Apache-2.0 | Paquete MLX con pesos de 4 bits |

No hay datos de rendimiento comparativo en la informacion proporcionada para contrastar calidad entre estas variantes.

## Limitaciones y advertencias

- La model card manifiesta que "paired-format certification remains unverified", por lo que no hay certificacion publicada del funcionamiento conjunto del LM ternario y los proyectores de vision.
- La cuantizacion ternaria PTQ1_0 en 151 tensores y FP32 en los otros 169 genera un formato mixto que exige soporte especifico en el runtime; runtimes GGUF sin soporte de PTQ1_0 no podran cargar este fichero.
- No se publican datos de sesgo, alucinacion, idiomas soportados ni contexto; en produccion conviene validar calidad con datos propios.
- El repositorio tiene 0 descargas y 0 likes en el momento de esta ficha, sin evidencia comunitaria de uso.
- Licencia Apache-2.0 permite uso comercial con atribucion, pero el repositorio remite a NOTICE y a atribuciones en `zenlm/zen6-nano-2b`; conviene revisar el NOTICE antes de redistribuir.
- El modelo base declara relacion `finetune`; no se detalla que datos de ajuste ni que mitigaciones se aplicaron.
- No hay informacion sobre longitud de contexto maxima, lo que impide verificar su idoneidad para conversaciones multi-turno o tareas largas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zooai/zen6-nano-2b
- Modelo base canonico: https://huggingface.co/zenlm/zen6-nano-2b
- Paquete MLX (4 bits): https://huggingface.co/zenlm/zen6-nano-2b-mlx
- Checksums (SHA256SUMS, en el repo base): https://huggingface.co/zenlm/zen6-nano-2b/raw/main/SHA256SUMS
- Licencia (Apache-2.0, en el repo base): https://huggingface.co/zenlm/zen6-nano-2b/raw/main/LICENSE
- Atribuciones (NOTICE, en el repo base): https://huggingface.co/zenlm/zen6-nano-2b/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red Zoo: https://zoo.network
- Perfil sin publicar en la informacion proporcionada: https://www.linkedin.com/in/antje-worring/ (CEO, Antje Worring)
- Perfil sin publicar en la informacion proporcionada: https://www.linkedin.com/in/zeekay/ (founding CTO, Zach Kelling)
