# ZYT-AI/WorldWalker-35B-A3B

## Resumen

WorldWalker-35B-A3B es un modelo multimodal de tipo image-text-to-text desarrollado por ZYT-AI, publicado en Hugging Face junto con un articulo en arXiv (2612.30215) y un repositorio de codigo en GitHub. Por su nombre y su arquitectura declarada (qwen3_5_moe), se trata de un modelo de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, lo que lo situa en la categoria de modelos grandes pero con coste de inferencia reducido.

El modelo esta orientado a tareas conversacionales que combinan imagen y texto, con soporte de transformers y pesos en formato safetensors. Su relevancia actual radica en que propone una arquitectura MoE eficiente para procesamiento multimodal, un area donde la mayoria de los modelos abiertos de gran tamano siguen siendo densos y costosos de desplegar.

La informacion publicada en el Hub es muy escasa: la model card solo enlaza al paper y al repositorio, sin detallar datos de entrenamiento, licencia ni idiomas. Esta ficha recoge los datos disponibles y marca explicitamente como "no disponible" todo aquello que el autor no ha hecho publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag qwen3_5_moe), multimodal image-text-to-text |
| Parametros totales | 35.107.181.936 (~35,1 B) |
| Parametros activos | ~3 B (segun la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 70,2 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El tag `qwen3_5_moe` indica que el modelo sigue una arquitectura de mezcla de expertos derivada de la familia Qwen 3.5, con un total de 35.107.181.936 parametros y una nomenclatura que sugiere aproximadamente 3.000 millones de parametros activos por token. Al ser un modelo image-text-to-text, incorpora un codificador visual acoplado a un decoder de lenguaje con atencion, aunque el autor no detalla el tipo de vision encoder, la resolucion de imagen soportada ni el mecanismo de fusion multimodal.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). El autor remite al paper de arXiv (2612.30215) y al repositorio de GitHub para los detalles tecnicos, que no estan recogidos en la model card.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento conjunto de imagen y texto (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y dialogos sobre contenido visual.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente visual conversacional: el modelo puede mantener dialogos multi-turno sobre imagenes, lo que permite integrarlo en interfaces de chat donde el usuario sube capturas, fotos o diagramas y pregunta sobre ellos.
- Analisis de documentos escaneados: al combinar vision y lenguaje, es adecuado para extraer y resumir informacion de facturas, formularios o capturas de pantalla en un flujo de automatizacion documental.
- Soporte tecnico con capturas de pantalla: un usuario puede adjuntar una captura de error y el modelo responder con diagnostico y pasos de resolucion, aprovechando su naturaleza conversacional.
- Moderacion y etiquetado de contenido visual: clasificacion y descripcion automatizada de imagenes en pipelines de curaduria de datos, siempre que se valide el rendimiento real con evaluaciones propias.
- Prototipado de agentes multimodales: su arquitectura MoE con ~3 B de parametros activos reduce el coste por token frente a modelos densos de 35 B, lo que lo hace atractivo para experimentar con agentes que razonan sobre imagenes en entornos de investigacion.
- Generacion de descripciones accesibles: produccion de texto alternativo y descripciones largas para imagenes en plataformas de contenido, con revision humana dado el riesgo de alucinacion visual.
- Evaluacion comparativa en investigacion: al estar acompanado de un paper, sirve como referencia reproducible para estudiar arquitecturas MoE multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 70 GB solo para pesos, mas overhead de activaciones y cache KV; se necesitan al menos 80 GB de VRAM.
- VRAM estimada con cuantizacion a 8 bits: ~35 GB de pesos; cabe en una A100 40 GB o H100 80 GB con margen limitado.
- VRAM estimada con cuantizacion a 4 bits: ~18-20 GB de pesos; podria caber en una RTX 4090 (24 GB) en configuraciones ajustadas, aunque el overhead del codificador visual y la cache KV reducen el margen.
- GPU recomendadas: H100 80 GB o A100 80 GB para precision completa; A100 40 GB o L40S para 8 bits; RTX 4090 solo con cuantizacion agresiva y contextos cortos.
- Opciones de despliegue: transformers (soporte oficial declarado). vLLM, llama.cpp, Ollama o TGI no estan confirmados; la naturaleza multimodal y el tag qwen3_5_moe pueden requerir versiones especificas de cada framework.
- Latencia y throughput estimados: no disponibles. Al ser MoE con ~3 B activos, el throughput por token deberia ser sustancialmente mayor que el de un modelo denso de 35 B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| WorldWalker-35B-A3B | 35,1 B totales / ~3 B activos (MoE) | no disponible | no disponible | Multimodal image-text-to-text, safetensors |
| Qwen2.5-VL-32B | ~32 B densos | 128 K (segun documentacion publica de Qwen) | Apache 2.0 (segun Qwen) | Multimodal, denso, mayor coste de inferencia |
| Mixtral 8x7B | 46,7 B totales / ~12,9 B activos | 32 K | Apache 2.0 | MoE solo texto, sin vision |
| Qwen3-MoE (variantes) | segun variante | segun variante | Apache 2.0 (segun Qwen) | Familia base del tag qwen3_5_moe |

La comparativa con Qwen2.5-VL-32B y Mixtral es orientativa: no hay benchmarks publicados de WorldWalker que permitan afirmar superioridad o inferioridad en ninguna tarea.

## Limitaciones y advertencias

- Licencia no disponible: sin una licencia explicita no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o consultar el repositorio antes de desplegarlo en produccion.
- Idiomas no declarados: no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos del que se uso en el entrenamiento.
- Riesgo de alucinacion: como todo modelo generativo multimodal, puede inventar detalles sobre imagenes o citar contenido inexistente; requiere validacion humana en aplicaciones sensibles.
- Sesgos conocidos: no documentados por el autor; al no haber informacion sobre el dataset de entrenamiento, no se pueden evaluar sesgos de genero, raza o cultura.
- Contexto desconocido: se desconoce la longitud maxima de contexto, lo que impide planificar casos de uso con documentos o conversaciones largas.
- Soporte de tool calling y agentes no confirmado: no debe asumirse en disenos de produccion sin pruebas previas.
- Modelo muy reciente y con poca traccion: 7 descargas y 0 likes en el momento de la consulta; no hay evidencia de comunidad, issues resueltos ni mantenimiento continuado.
- Compatibilidad de frameworks no verificada: aunque la libreria declarada es transformers, el despliegue en vLLM, TGI o llama.cpp puede no estar soportado para la arquitectura qwen3_5_moe.
- Repositorio de 70,2 GB: la descarga completa es costosa en almacenamiento y ancho de banda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZYT-AI/WorldWalker-35B-A3B
- Paper en arXiv: https://arxiv.org/abs/2612.30215
- Repositorio de codigo: https://github.com/ZYT-AIM/WorldWalker
