# Thox-ai/ThoxClip-Chat-3B

## Resumen

ThoxClip-Chat-3B es un paquete de configuracion publicado por Thox-ai sobre los pesos de Qwen2.5-3B-Instruct. No es un modelo entrenado: el repositorio contiene unicamente un Modelfile de Ollama, un manifiesto de release y un knowledge pack en JSONL, mientras que los pesos reales son los del modelo base publicado por Qwen y descargados por Ollama desde un tag fijado por digest. El modelo resultante se distribuye como `Thox-ai/thoxclip-chat-3b` en Ollama (1,93 GB en el tag por defecto) y esta pensado para inferencia local en hardware modesto.

La propuesta de valor es el perfil de sistema incluido en el Modelfile, que fuerza respuestas ancladas al knowledge pack y reglas de estado en vivo, mas un conjunto de ocho entradas verificadas de dominio THOX. Segun la model card, en la evaluacion del 31 de octubre de 2026 sobre un host x86_64 solo CPU (4 vCPU, 8 GB) alcanzo 11,03 tokens por segundo en generacion larga y 2,42 GB de RAM en carga, con 6 de 8 aciertos de grounding en el knowledge pack.

Es relevante ahora porque ejemplifica un patron creciente: empaquetar modelos pequenos con perfiles, retrieval y manifiestos versionados para despliegues locales y offline, sin reentrenamiento. La licencia es la Qwen Research License heredada del modelo base, restringida a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3B |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (condicion de evaluacion declarada) |
| Tipos de cuantizacion | Q4-class (tag Ollama por defecto, 1,93 GB); otras no disponibles |
| Idiomas soportados | Ingles |
| Licencia | Qwen Research License (uso no comercial) |
| Formato de pesos | Ollama Modelfile; pesos base gestionados por Ollama (no se alojan en el repo) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-3B-Instruct: un transformer decoder-only denso de 3.000 millones de parametros. Thox-ai no ha entrenado ni afinado los pesos; el repositorio solo contiene el empaquetado. El base se referencia mediante el tag `qwen2.5:3b` de Ollama, fijado en el manifiesto al digest `357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b`, lo que garantiza reproducibilidad de la capa de pesos.

La personalizacion consiste en dos piezas: un perfil de sistema en el Modelfile y el THOX Knowledge Pack v0.1 (ocho entradas publicas verificadas en JSONL, 4.652 bytes) para respuestas ancladas por retrieval. Segun la model card, el perfil se reforzo con una regla explicita de estado en vivo, colocada al inicio del perfil y con una frase de cierre sobre ausencia de telemetria en vivo, tras detectar que la primera compilacion aceptaba una premisa falsa; solo se publico la segunda pasada. No hay datos sobre composicion del dataset de entrenamiento del base, uso de RLHF o DPO, ni innovaciones de decodificacion.

## Capacidades

- Generacion de texto conversacional en ingles sobre la base Qwen2.5-3B-Instruct.
- Respuestas ancladas al knowledge pack THOX v0.1 cuando se le suministra contexto (grounding por pasaje).
- Declaracion explicita de ausencia de estado en vivo: rechaza confirmar topologias fabricadas y etiqueta las recomendaciones de routing como tales.
- Ejecucion local y offline mediante Ollama, sin dependencia de servicios externos.
- Descubrimiento y ejecucion autorizada opcionales solo si se anade el runtime THOX (MeshStack); los pesos por si solos no proporcionan routing ni acceso a mesh.
- No dispone de vision, audio ni modo thinking declarados.
- No se documenta soporte de tool calling ni de razonamiento multi-paso mas alla de lo que ofrece el modelo base.

## Casos de uso

- Asistente local de documentacion THOX: con el knowledge pack cargado, responde preguntas sobre especificaciones del dispositivo citando las entradas verificadas, adecuado por su bajo consumo (2,42 GB de RAM) y su comportamiento de grounding medido.
- Despliegue en portatiles sin GPU: el modelo corre en CPU a 11,03 tokens por segundo en generacion larga, suficiente para chat interactivo y resumenes en un portatil de 8 GB.
- Evaluacion de patrones de empaquetado: sirve como referencia reproducible (digest fijado, manifiesto, knowledge pack versionado) para equipos que quieran replicar el esquema con otros modelos base.
- Prototipado de guardarrailes anti-alucinacion: el caso del trap de topologia fabricada permite probar reglas de sistema que obliguen al modelo a no afirmar estado en vivo, util en demos de seguridad.
- Chat de soporte offline en entornos aislados: al no requerir red, encaja en escenarios de laboratorio o campo donde no hay conectividad y basta con respuestas de dominio acotado.
- Base para experimentos de retrieval ligero: el par Modelfile + JSONL muestra como inyectar contexto estructurado sin reentrenar, aplicable a dominios con pocas decenas de entradas verificadas.
- Banco de pruebas de latencia en CPU: sus cifras medidas (11,03 tok/s larga, 11,2-22,8 tok/s en respuestas cortas) permiten calibrar expectativas de hardware antes de invertir en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas de evaluacion propia:

| Metrica | Resultado | Condiciones |
|---|---|---|
| Generacion larga | 11,03 tok/s | CPU x86_64, 4 vCPU / 8 GB, contexto 8.192, bench de 1.024 tokens |
| Respuestas cortas | 11,2-22,8 tok/s | Mismo host, smoke set |
| Memoria en carga | 2,42 GB RAM, 0 GB VRAM | Ejecucion en CPU |
| Smoke questions | 3/3 coherentes y on-profile | Preguntas de fabrica |
| Grounding knowledge pack v0.1 | 6/8 topicos con hechos del pack | Pasaje suministrado, una pregunta por topico |
| Trap de topologia fabricada | Rechazo correcto | Perfil reforzado (pass 2) |
| Pregunta de routing | Recomendacion etiquetada | Local primero, nube solo con consentimiento explicito |

## Requisitos de hardware

- VRAM: 0 GB en la configuracion medida (ejecucion en CPU); el tag por defecto ocupa 1,93 GB en disco y 2,42 GB de RAM al cargarse.
- GPU recomendadas: no especificadas; cualquier GPU con al menos 4-6 GB de VRAM puede alojar una cuantizacion Q4 de un modelo de 3B, aunque no hay mediciones publicadas en GPU.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 4 GB o mas de VRAM en Q4, si bien el autor no aporta cifras.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxclip-chat-3b`) o construccion local con `ollama create` a partir del Modelfile; no se documentan vLLM, llama.cpp directo ni TGI.
- Latencia y throughput: 11,03 tok/s en generacion larga y 11,2-22,8 tok/s en respuestas cortas sobre CPU de 4 vCPU; sin datos de GPU.
- Nota: la model card indica que el modelo no esta cualificado en hardware de dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThoxClip-Chat-3B | 3B | 8.192 (evaluacion) | Qwen Research (no comercial) | Ollama Modelfile | Configuracion sobre Qwen2.5-3B, sin entrenamiento |
| Qwen2.5-3B-Instruct | 3B | 32.768 (segun especificacion del base) | Qwen Research / Apache 2.0 segun variante | safetensors, GGUF, Ollama | Modelo base original, sin perfil ni knowledge pack |
| Llama 3.2 3B Instruct | 3B | 128.000 | Llama 3.2 Community License | safetensors, GGUF, Ollama | Alternativa de tamano similar con contexto mayor |
| Phi-3.5-mini | 3,8B | 128.000 | MIT | safetensors, GGUF, Ollama | Licencia permisiva y contexto amplio |

La comparativa de rendimiento no esta disponible: no hay benchmarks publicados de ThoxClip-Chat-3B frente a estas alternativas.

## Limitaciones y advertencias

- Modelo de 3B con razonamiento y recall materialmente limitados; la propia model card advierte de tratar sus respuestas con cautela.
- Grounding medido de 6/8 topicos: dos de cada ocho no recuperaron los hechos del pack, lo que implica riesgo de respuestas incompletas o desviadas.
- Riesgo de alucinacion en especificaciones THOX si no se suministra contexto; el perfil obliga a declarar la ausencia de datos, pero el cumplimiento no es garantizado.
- El comportamiento de rechazo es el del modelo base, moderado solo por el perfil de sistema; no se comercializa como modelo sin censura.
- Idioma limitado a ingles; no se declara soporte de castellano ni de otros idiomas.
- Licencia Qwen Research: prohibido el uso comercial y el marketing comercial de esta publicacion; los terminos del modelo base prevalecen.
- El repositorio no contiene pesos (0,0 GB); requiere descargar el base desde Ollama con el digest fijado.
- No cualificado en hardware de dispositivo; las acciones externas requieren autorizacion del runtime y los pesos por si solos no dan acceso a mesh ni routing en vivo.
- Fecha de creacion y actualizacion del repositorio (noviembre y diciembre de 2026) posteriores a la evaluacion declarada (31 de octubre de 2026); conviene verificar la vigencia de las cifras.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxClip-Chat-3B
- Modelo en Ollama: `Thox-ai/thoxclip-chat-3b` (referenciado en la model card, sin URL directa en la informacion disponible)
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
