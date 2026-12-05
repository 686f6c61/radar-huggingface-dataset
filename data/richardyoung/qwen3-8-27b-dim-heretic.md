# richardyoung/Qwen3.8-27B-DiM-heretic

## Resumen

Qwen3.8-27B-DiM-heretic es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.8-27B, publicado por el usuario richardyoung en Hugging Face. Se trata de una variante "heretic" / "abliterated", es decir, un modelo al que se le ha aplicado una tecnica de edicion de pesos orientada a eliminar o atenuar los mecanismos de rechazo y censura aprendidos durante el alineamiento del modelo base, con el objetivo declarado de obtener respuestas mas directas y sin filtros. El autor etiqueta el resultado como "decensored" y "uncensored", y anade la etiqueta "reproducible" junto a una referencia arXiv, lo que sugiere que el proceso de edicion sigue un metodo documentado en un paper.

El modelo conserva la arquitectura y el tamano del Qwen3.8-27B original: 27.356.728.560 parametros totales segun los pesos en safetensors, con un repositorio de 54,8 GB. El pipeline declarado es image-text-to-text, lo que indica que mantiene capacidades multimodales de entrada (imagen y texto), y la libreria es transformers con pesos en safetensors. La licencia declarada es Apache-2.0, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

La relevancia de este modelo es acotada y especifica: interesa a investigadores que estudian tecnicas de abliteration, a desarrolladores que necesitan evaluar el comportamiento de modelos sin alineamiento defensivo en entornos controlados, y a quienes comparan la degradacion de capacidades tras la edicion de pesos. No es un modelo recomendado para produccion general sin una evaluacion de seguridad propia. El numero de descargas (86) y de likes (0) en el momento de la consulta indica una adopcion muy baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la del Qwen/Qwen3.8-27B base; detalles no disponibles) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 54,8 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Modelo base | Qwen/Qwen3.8-27B |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna mas alla de lo inferido del modelo base Qwen/Qwen3.8-27B: un transformer de aproximadamente 27.000 millones de parametros con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text). El tag de arquitectura en Hugging Face es qwen3_5, lo que sugiere una variante de la familia Qwen 3.5/3.8, pero no se aportan datos sobre numero de capas, dimensiones ocultas, atencion (estandar o lineal), ni si emplea mezcla de expertos. Tampoco se especifica la longitud de contexto nativa del modelo base en la informacion proporcionada.

El entrenamiento del modelo consiste en una edicion de pesos sobre el modelo base ya alineado, siguiendo la tecnica conocida como abliteration o "heretic": se identifican direcciones en el espacio de activaciones asociadas al comportamiento de rechazo y se proyectan fuera de los pesos, de modo que el modelo deja de activar respuestas de negativa ante ciertas peticiones. El autor incluye la etiqueta "reproducible" y una referencia arXiv (2611.17846) que presumiblemente documenta el metodo, aunque no se dispone del contenido del paper en la informacion facilitada. No se detalla el volumen de datos de calibracion, el uso de RLHF/DPO adicional ni la composicion del dataset empleado en el ajuste.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen3.8-27B.
- Procesamiento de entrada multimodal imagen-texto (pipeline image-text-to-text), lo que permite describir, analizar o razonar sobre imagenes junto a instrucciones textuales.
- Comportamiento "decensored": el modelo tiende a responder sin los rechazos tipicos del alineamiento original, lo que puede incluir contenido sensible.
- Razonamiento y generacion de codigo: capacidades presumibles del modelo base, aunque no se documentan explicitamente en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de IA: evaluar como cambia la tasa de rechazo y la calidad de respuesta tras aplicar abliteration, comparando el modelo heretic con el Qwen3.8-27B original en un banco de prompts controlado.
- Estudio de degradacion de capacidades: medir en tareas estandar (razonamiento, codigo, matemáticas) cuanto rendimiento se pierde al editar los pesos, usando el modelo como sujeto experimental.
- Analisis de robustez de filtros: probar clasificadores de contenido y guardrails propios contra un modelo sin alineamiento defensivo para calibrar su sensibilidad.
- Red teaming interno: emplear el modelo en entornos aislados para generar respuestas que un modelo alineado bloquearia, y asi documentar vectores de riesgo.
- Investigacion multimodal: explorar como la edicion de pesos afecta a la coherencia entre modalidad visual y textual en tareas de descripcion de imagenes.
- Reproducibilidad de metodos: al estar etiquetado como "reproducible" y con referencia arXiv, sirve para replicar el pipeline de abliteration descrito en el paper y validar sus resultados.
- Experimentacion creativa en entornos privados: generacion de ficcion o contenido adulto controlado, siempre que se cumplan los requisitos legales y eticos del contexto de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 55 GB solo para pesos, mas memoria para el cache KV y activaciones; en la practica requiere 64-80 GB o mas.
- Cuantizacion a 8 bits: alrededor de 28-30 GB de VRAM, viable en una A100 40 GB o una RTX 4090 24 GB solo con cuantizaciones mas agresivas.
- Cuantizacion a 4 bits: alrededor de 15-18 GB, lo que permite ejecucion en una RTX 4090 24 GB o similar, siempre que existan pesos GGUF/AWQ (no se listan en el repo).
- GPU recomendadas para precision completa: A100 80 GB, H100 80 GB, o multiples GPU consumer con tensor parallelism.
- Despliegue: transformers (libreria declarada), con posibilidad de vLLM o TGI si la arquitectura del modelo base lo soporta; llama.cpp/Ollama solo si se generan pesos GGUF, que no se ofrecen en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-DiM-heretic | 27,36 B | no disponible | apache-2.0 (gated) | Variante abliterated del Qwen3.8-27B |
| Qwen/Qwen3.8-27B | ~27 B | no disponible | no disponible | Modelo base alineado, con rechazos activos |
| Otras variantes abliterated de la familia Qwen | variable | no disponible | variable | Existen multiples forks comunitarios; no se dispone de datos concretos en esta busqueda |

No se dispone de informacion suficiente para comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- La eliminacion del alineamiento defensivo implica que el modelo puede generar contenido sensible, ofensivo o inseguro; no debe desplegarse en produccion orientada al publico sin guardrails externos.
- Riesgo elevado de alucinacion y de afirmaciones no verificadas, agravado por la edicion de pesos, que puede degradar la calibracion del modelo base.
- No se documentan los idiomas soportados; el comportamiento multilingue es incierto.
- La longitud de contexto no esta especificada; no se debe asumir la del modelo base sin verificacion.
- El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede limitar la redistribucion.
- La licencia Apache-2.0 se declara en los tags, pero al ser un derivado de un modelo base conviene verificar las condiciones del Qwen3.8-27B original antes de uso comercial.
- El autor es un particular (richardyoung) sin afiliacion corporativa conocida; no hay garantias de mantenimiento ni soporte.
- Adopcion muy baja (86 descargas, 0 likes): ausencia de validacion comunitaria y de reportes independientes de calidad.
- La referencia arXiv (2611.17846) no ha podido verificarse en la informacion proporcionada; conviene consultarla antes de asumir el metodo exacto de edicion.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen3.8-27B-DiM-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper referenciado (segun tag): arxiv:2611.17846 (no verificado en la informacion disponible)
