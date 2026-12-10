# TheShellMaster/cypher-Qwen3.8-9B-Distill-uncensored-heretic

## Resumen

cypher-Qwen3.8-9B-Distill-uncensored-heretic es una republicacion sin modificaciones de los pesos GGUF de mradermacher, derivados a su vez de un modelo base Qwen3.8 de 9B destilado, con las capas de rechazo eliminadas mediante la tecnica de abliteration y con un proceso adicional de "heretizacion" (ajuste para reducir la censura). El autor, TheShellMaster, lo publica como artefacto de soporte para su agente OpenCode denominado Cypher, que ejecuta sobre GPUs T4 en Kaggle y Colab mediante llama-server.

El modelo declara 9.197.093.888 parametros reales en safetensors (aproximadamente 9,2B), lo que lo situa en la franja de modelos densos de gama media-alta. El repositorio ocupa 6,4 GB y contiene exclusivamente ficheros GGUF cuantizados: una variante Q4_K_M del modelo principal y un proyector multimodal mmproj-Q8_0, lo que sugiere capacidad de vision aunque la model card no lo detalla.

La relevancia de esta ficha es limitada y conviene ser transparente: se trata de un artefacto de republicacion con cero descargas, sin model card tecnica sustantiva, sin benchmarks publicados y sin documentacion sobre el dataset de entrenamiento o el proceso de abliteration. Su interes practico reside en que demuestra un flujo de trabajo reproducible de despliegue de modelos sin censura en hardware gratuito de Kaggle/Colab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8, detalles no disponibles) |
| Parametros totales | 9.197.093.888 (9,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo principal), Q8_0 (mmproj multimodal) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (solo cuantizados; no se publican safetensors en este repo) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna mas alla de que deriva de la familia Qwen3.8, presumiblemente un transformer denso con atencion por grupos (GQA) y posible atencion con ventana deslizante, aunque esto no se confirma en la informacion proporcionada. El proceso de "distill" en el nombre indica destilacion desde un modelo mayor, pero no se especifica el profesor, el numero de tokens de entrenamiento ni la composicion del dataset.

El rasgo tecnico distintivo es la combinacion de abliteration (ablacion de direcciones de activacion asociadas al rechazo) con un proceso de "heretizacion", una tecnica de ajuste fino que busca reducir aun mas la tendencia a rechazar peticiones. No hay documentacion publica sobre el metodo exacto, el dataset de calibracion ni las metricas de degradacion de capacidades tras la ablacion. La presencia de un fichero mmproj sugiere que el modelo base incorpora un encoder visual, pero no se detalla su arquitectura.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag `conversational`.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen3.8 (no verificado con benchmarks).
- Capacidad multimodal probable (vision) por la presencia del proyector mmproj-Q8_0, aunque no documentada.
- Respuestas sin censura por abliteration y heretizacion: menor tasa de rechazos ante peticiones que el modelo base rechazaria.
- Compatibilidad con llama.cpp y llama-server mediante flag `--jinja`.
- Soporte de plantillas de chat Jinja.
- No hay evidencia de soporte de tool calling, function calling ni modo thinking documentado en la informacion disponible.
- Capacidades multilingues no disponibles (la model card esta en frances, lo que sugiere al menos frances e ingles, pero no se confirma).

## Casos de uso

- Agente de codigo en notebooks gratuitos: el modelo esta disenado para ejecutarse con llama-server en 2x T4 de Kaggle o una T4 de Colab, lo que permite montar un agente OpenCode sin coste de infraestructura.
- Experimentacion con modelos sin censura en entornos de investigacion: util para estudiar el efecto de la abliteration sobre la tasa de rechazos y la calidad de respuesta.
- Generacion de codigo en local: con cuantizacion Q4_K_M y 9,2B de parametros, cabe en GPUs de 16 GB y permite autocompletado y refactorizacion sin enviar codigo a la nube.
- Analisis de imagenes en local: el proyector mmproj-Q8_0 permite procesar capturas o diagramas junto con texto, util para documentacion tecnica.
- Prototipado de chatbots con personalidad sin restricciones: para pruebas de UX o generacion creativa donde los rechazos del modelo base resultan disruptivos.
- Evaluacion de seguridad de despliegues: sirve como caso de prueba para medir como se comportan filtros de salida y guardrails externos frente a un modelo abliterado.
- Fine-tuning posterior: la licencia Apache 2.0 permite reentrenar y redistribuir, aunque solo se publican pesos GGUF, lo que complica el ajuste fino directo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,5-6 GB para el Q4_K_M (pesos de 9,2B a ~4,5 bits por parametro) mas overhead de contexto KV; el mmproj Q8_0 anade en torno a 0,5-1 GB adicionales.
- GPU recomendadas: T4 (16 GB) es el objetivo declarado del autor; funciona tambien en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y A100.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas para Q4_K_M sin vision; 12 GB o mas recomendable con vision y contexto largo.
- Opciones de despliegue: llama.cpp / llama-server (comando documentado: `llama-server -m <fichero>.gguf --jinja -ngl 99 -fa on`), Ollama y cualquier frontend compatible con GGUF.
- Latencia y throughput: no disponibles; en 2x T4 con `-ngl 99` y flash attention activada se espera un throughput moderado, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| cypher-Qwen3.8-9B-Distill-uncensored-heretic | 9,2B | no disponible | Apache 2.0 | GGUF en HF | Republicacion, sin benchmarks |
| mradermacher/Qwen3.8-9B-Distill-uncensored-heretic-GGUF | 9,2B | no disponible | Apache 2.0 | GGUF en HF | Fuente original de esta republicacion |
| Modelo base Qwen3.8-9B (sin abliterar) | ~9B | no disponible | Apache 2.0 | safetensors y GGUF | Mayor seguridad, rechazos ante contenido sensible |
| Otras variantes abliterated de la familia Qwen | 7-14B | variable | Apache 2.0 | GGUF en HF | Ecosistema amplio, calidad variable |

## Limitaciones y advertencias

- La abliteration y la heretizacion degradan capacidades: es esperable una perdida de calidad en razonamiento, matematicas y adherencia a instrucciones respecto al modelo base, aunque no hay metricas publicadas que lo cuantifiquen.
- Riesgo elevado de alucinacion y de generar contenido danino, ilegal o inexacto sin filtros internos; requiere guardrails externos en cualquier despliegue real.
- Sesgos del modelo base Qwen3.8 sin mitigar y potencialmente amplificados por la eliminacion de capas de rechazo.
- Sin documentacion de idiomas soportados ni de longitud de contexto; no se debe asumir un contexto largo sin verificar.
- El repositorio solo contiene GGUF cuantizados: no hay safetensors para fine-tuning ni para inspeccion de pesos en precision completa.
- Cero descargas y un solo like: no hay evidencia de uso en produccion ni validacion por la comunidad.
- Aunque la licencia es Apache 2.0, el autor original del modelo base y el cuantizador deben ser acreditados; verificar las condiciones de la licencia del modelo Qwen subyacente antes de uso comercial.
- El nombre incluye "Qwen3.8", una version que no corresponde a ninguna release publica conocida de Qwen en el momento de redactar esta ficha; conviene tratar la denominacion con escepticismo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TheShellMaster/cypher-Qwen3.8-9B-Distill-uncensored-heretic
- Fuente original (mradermacher): https://huggingface.co/mradermacher/Qwen3.8-9B-Distill-uncensored-heretic-GGUF
- llama.cpp (repositorio de referencia): https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
