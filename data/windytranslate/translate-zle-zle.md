# WindyTranslate/translate-zle-zle

## Resumen

`translate-zle-zle` es un modelo de traducción automática neuronal publicado por Windstorm Labs (bajo el identificador WindyTranslate en Hugging Face) y derivado de `Helsinki-NLP/opus-mt-zle-zle`. Se trata de un modelo seq2seq de la familia Marian, empaquetado para la librería `transformers` en formato safetensors, con 61.590.756 parámetros y un tamaño de repositorio de 0,2 GB. Su tarea declarada es la traducción de texto entre el par de códigos `zle` y `zle`, que corresponde a la convención ISO de Helsinki-NLP para un par de lenguas concreto (no documentado en la información disponible).

La relevancia de esta publicación es más de procedencia que de rendimiento: el autor ha aplicado un ajuste fino mediante LoRA sobre los pesos originales y lo ha fusionado en el modelo base. La model card documenta explícitamente que 36 de los 254 tensores han sido modificados, con una delta máxima absoluta de peso de 6,893e-05, verificada tensor a tensor frente al original el 26 de julio de 2026. El propio autor advierte de que el modelo no ha sido evaluado con ningún benchmark de calidad, por lo que las modificaciones están verificadas en términos de procedencia, no de mejora en la traducción.

Con solo 10 descargas y 0 likes en el momento de la consulta, se trata de una publicación de catálogo dentro de una iniciativa más amplia (Windstorm Labs), con licencia Apache 2.0 heredada del modelo base y sin datos de idiomas soportados declarados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (seq2seq encoder-decoder, transformer), familia `opus-mt` |
| Parametros totales | 61.590.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio; la model card menciona builds de CTranslate2 INT8 de otros repositorios, no incluidos aqui |
| Idiomas soportados | no disponible (`zle` es el codigo de par de Helsinki-NLP; las lenguas concretas no se detallan) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (unica build de `transformers` incluida) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian de traducción automática neuronal, un transformer encoder-decoder de tipo seq2seq con 61,59 millones de parámetros. Es una derivación directa de `Helsinki-NLP/opus-mt-zle-zle`, el modelo multilingüe de traducción de Helsinki-NLP entrenado sobre corpus paralelos de OPUS. Windstorm Labs no entrenó el modelo original: partió de los pesos publicados por Helsinki-NLP y aplicó un ajuste fino con LoRA sobre datos de corpus paralelo, fusionando después los adaptadores en los pesos base.

El método de ajuste se denomina `windy-hallmark` en la documentación del autor. La verificación se realizó a nivel de tensor y no de fichero, porque los contenedores safetensors y PyTorch `.bin` producen hashes distintos aunque el contenido sea idéntico. El resultado: 36 de 254 tensores modificados, con una delta máxima absoluta de 6,893e-05, un cambio muy pequeño en magnitud. No se documentan el número de tokens de entrenamiento, la composición del corpus paralelo utilizado ni si hubo etapas de RLHF o DPO (en un modelo de traducción seq2seq de este tipo no es lo habitual).

## Capacidades

- Traducción automática de texto en una única dirección declarada: `zle` a `zle`.
- Generación de texto seq2seq mediante `AutoModelForSeq2SeqLM` y `model.generate()`.
- Procesamiento por lotes con padding mediante el tokenizador de `transformers`.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multimodal (visión, audio) ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles; el par `zle` no está desglosado en los metadatos.

## Casos de uso

- Traducción de documentos en pipelines de `transformers`: el modelo se carga con `AutoTokenizer` y `AutoModelForSeq2SeqLM` y se invoca con `generate()` sobre lotes con padding, lo que permite integrarlo en un servicio de traducción por lotes sin dependencias adicionales.
- Servicio de traducción en endpoints de Hugging Face: el tag `endpoints_compatible` indica que puede desplegarse directamente como Inference Endpoint para atender peticiones HTTP de traducción sin infraestructura propia.
- Traducción de contenido web en tiempo de compilación: con 0,2 GB de repositorio y 61,6 millones de parámetros, el modelo es lo bastante pequeño para ejecutarse en CPU en un paso de build que traduzca ficheros de recursos o cadenas de interfaz.
- Prototipado de traducción para un par de lenguas de bajos recursos: al derivar de un modelo `opus-mt` de Helsinki-NLP, sirve como punto de partida para experimentar con ajustes LoRA adicionales sobre corpus paralelos propios, replicando el flujo `windy-hallmark`.
- Evaluación comparativa de procedencia de pesos: el repositorio documenta la verificación tensor a tensor frente al original, por lo que es útil como caso de estudio de auditoría de modelos derivados y de licencias Apache 2.0 con atribución.
- Traducción integrada en herramientas de escritorio o aplicaciones locales: el tamaño reducido permite empaquetar el modelo en una aplicación offline que traduzca texto sin conexión, siempre que el par de lenguas `zle` cubra el caso de uso.
- Base para destilación o cuantización: al estar en safetensors y ser compatible con `transformers`, puede convertirse a CTranslate2 INT8 (el autor menciona que existen otras builds de este par fuera de este repositorio) para despliegues con menor huella de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el modelo "no ha sido puntuado todavía" y que no se ha ejecutado ningún benchmark de calidad; la verificación realizada es de procedencia (diferencias de pesos frente al original), no de rendimiento de traducción.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,25 GB solo para pesos (61,6 millones de parámetros), más overhead de activaciones y tokenizador; en la práctica, menos de 1 GB en total.
- VRAM estimada en fp16/bf16: aproximadamente 0,12 GB para pesos.
- GPU recomendadas: cualquier GPU consumer sirve; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, así como en A100 o H100, aunque estas últimas están sobredimensionadas para 61,6 millones de parámetros.
- Cabe en GPU consumer y también en CPU: con 0,2 GB de repositorio es viable la inferencia en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` (build incluida en el repositorio), endpoints de Hugging Face (tag `endpoints_compatible`), y CTranslate2 INT8 mediante builds de otros repositorios del mismo par (no incluidas aquí). No se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-zle-zle | 61,59 M | no disponible | sin benchmark publicado | apache-2.0 | Hugging Face, 10 descargas |
| Helsinki-NLP/opus-mt-zle-zle (base) | no disponible en la informacion | no disponible | no disponible | apache-2.0 (segun atribucion del derivado) | Hugging Face (modelo upstream) |
| Otros modelos `opus-mt` de Helsinki-NLP | variable segun par | no disponible | no disponible | principalmente Apache 2.0 / CC-BY segun el par | Hugging Face |

La comparativa se limita al modelo base y a la familia `opus-mt`, porque la información disponible no incluye otros modelos de traducción del mismo par `zle` ni métricas que permitan comparar rendimiento. No se dispone de datos de benchmarks para ninguno de los modelos listados.

## Limitaciones y advertencias

- Una sola dirección de traducción declarada: `zle` a `zle`; no se documenta soporte bidireccional ni de otros pares.
- Modelo sin evaluar: no se ha ejecutado ningún benchmark de calidad, por lo que no hay evidencia de que el ajuste LoRA mejore la traducción respecto al original. La delta máxima de peso es de 6,893e-05, un cambio muy pequeño que podría no tener efecto apreciable.
- La calidad no es monótona con el tamaño del modelo ni con la cantidad de ajuste fino aplicado, según advierte el propio autor.
- Riesgo de alucinación y errores de traducción: no cuantificado; al no haber evaluación, no puede acotarse.
- Idiomas concretos del par `zle` no documentados en los metadatos ni en la model card.
- Longitud de contexto no disponible; los modelos Marian de este tamaño suelen tener límites de secuencia cortos, pero no se confirma en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; el autor incluye el aviso de atribución exigido por la licencia respecto a Helsinki-NLP.
- Los pesos están modificados respecto al original; cualquier uso en producción debe tener en cuenta que la procedencia está documentada pero la calidad no está verificada.
- Otras builds (como CTranslate2 INT8) no están incluidas en este repositorio, lo que obliga a buscarlas por separado si se necesita ese formato.
- Sesgos conocidos: no disponibles; no se documenta análisis de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-zle-zle
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-zle-zle
- Catalogo de modelos de Windstorm Labs: https://windytranslate.com/models/translate-zle-zle
- Aplicacion web Windy Traveler: https://windytraveler.com
