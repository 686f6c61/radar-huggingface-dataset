# Thox-ai/ThoxKey-Micro-0.5B

## Resumen

ThoxKey-Micro-0.5B es un artefacto de empaquetado publicado por Thox-ai sobre los pesos sin modificar de Qwen/Qwen2.5-0.5B-Instruct. No se trata de un modelo entrenado: el autor declara explicitamente que no ha entrenado los pesos y que el repositorio contiene unicamente el Modelfile de Ollama, un manifiesto de release y un knowledge pack en JSONL. La personalizacion se limita a un perfil de sistema inyectado en el Modelfile y a la recuperacion de ocho entradas publicas verificadas.

El modelo base es un transformer decoder-only denso de 0,5 mil millones de parametros de la familia Qwen2.5, con capacidades de instruccion y contexto nativo de 32 768 tokens (aunque la evaluacion publicada se hizo a 8192 tokens). ThoxKey se presenta como un asistente micro para respuestas cortas y asistencia ligera dentro del ecosistema ThoxKey, orientado a inferencia local en Ollama y con un enfasis explicito en privacidad y ejecucion offline.

Su relevancia practica es limitada: el repositorio tiene 0 GB de tamano (solo contiene ficheros de empaquetado, no pesos), no registra descargas ni likes, y el propio autor reconoce que ThoxKey-Micro-0.5B y ThoxKey-Route-0.5B comparten el mismo Modelfile, diferenciandose solo por metadatos del manifiesto. Es util como ejemplo de empaquetado reproducible sobre Ollama, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5), empaquetado como Modelfile de Ollama |
| Parametros totales | 0,5B (heredados de Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens en el modelo base; evaluado a 8192 tokens |
| Tipos de cuantizacion | Q4-clase por defecto en el tag publicado de Ollama (0,40 GB); no se detallan otras variantes |
| Idiomas soportados | en (ingles) declarado; el modelo base Qwen2.5 soporta mas idiomas, pero la ficha solo declara ingles |
| Licencia | Apache-2.0 (heredada del modelo base); elementos propios de THOX: perfil de sistema, knowledge pack y empaquetado |
| Formato de pesos | Modelfile de Ollama y manifiesto; los pesos se descargan del tag upstream `qwen2.5:0.5b` fijado por digest |

## Arquitectura y entrenamiento

No hay entrenamiento. El autor es explicito: los pesos son los de Qwen/Qwen2.5-0.5B-Instruct, obtenidos via el tag de Ollama `qwen2.5:0.5b` y fijados en el manifiesto con el digest `a8b0c51577010a279d933d14c2a8ab4b268079d44c5c8830c0a93900f1827c67`. La "customizacion" consiste en un perfil de sistema embebido en el Modelfile y en el THOX Knowledge Pack v0.1, un fichero JSONL de 4652 bytes con ocho entradas publicas verificadas para respuestas fundamentadas por recuperacion.

La unica innovacion tecnica reseñable es de proceso, no de modelado: tras una primera compilacion en la que el modelo "se dejo llevar" por una pregunta trampa de topologia fabricada, el autor reforzo el perfil con una regla explicita de estado en vivo al inicio del mismo y una frase de cierre sobre ausencia de telemetria. Solo se publico la segunda compilacion (pass 2). No hay RLHF, DPO ni ajuste fino posteriores al base.

## Capacidades

- Generacion de texto y respuestas cortas de asistencia ligera, en linea con Qwen2.5-0.5B-Instruct.
- Respuestas fundamentadas por recuperacion sobre el Knowledge Pack v0.1 (ocho entradas publicas).
- Declinacion de afirmaciones sobre topologia fabricada cuando se le induce a confirmarlas.
- Respuesta a preguntas de enrutamiento como recomendacion etiquetada (local primero, nube solo con consentimiento explicito), no como estado en vivo.
- Ejecucion local y offline mediante Ollama, sin dependencia de red.
- Soporte opcional de descubrimiento MeshStack y ejecucion autorizada mediante el runtime de THOX (no incluido en los pesos).
- No se documentan capacidades de tool calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de configuracion local: responde preguntas cortas sobre el perfil del dispositivo ThoxKey usando el knowledge pack como contexto, sin salir del host.
- Prueba de humo de despliegues Ollama: sirve como modelo de referencia para validar pipelines de `ollama create` y `ollama run` con un Modelfile versionado y un manifiesto con digest fijado.
- Demostracion de empaquetado reproducible: util para equipos que quieran ver como se fija un modelo base por digest, se añade un perfil de sistema y se publica un artefacto auditable.
- Filtro de preguntas trampa en entornos de bajo recurso: el comportamiento medido ante la trampa de topologia fabricada lo hace apto como ejemplo de moderacion por prompt en modelos pequeños.
- Asistencia offline en hardware modesto: con 0,59 GB de RAM en CPU y 0 GB de VRAM, puede ejecutarse en portatiles o mini-PC sin GPU para tareas de respuesta breve.
- Base para evaluaciones de grounding: el knowledge pack de ocho entradas permite medir la tasa de respuestas fundamentadas (6/8 en la evaluacion publicada) en experimentos de recuperacion.
- Prototipo de enrutamiento etiquetado: puede emplearse para ensayar respuestas que distingan recomendacion local de ejecucion en nube con consentimiento, sin afirmar estado en vivo.

## Benchmarks y rendimiento

Los datos publicados son medidas de inferencia, no benchmarks academicos:

| Metrica | Resultado | Condiciones |
|---|---|---|
| Generacion de formato largo | 34,08 tok/s | CPU-only x86_64, 4 vCPU / 8 GB, contexto 8192, bench de 1024 tokens, medido el 2026-10-31 |
| Respuestas cortas | 35,9–38,7 tok/s | Conjunto de smoke tests |
| Huella de memoria en carga | 0,59 GB RAM, 0 GB VRAM | Ejecucion en CPU |
| Preguntas de humo de fabrica | 3/3 coherentes y en perfil | Conjunto de smoke tests |
| Grounding con Knowledge Pack v0.1 | 6/8 temas con hechos del pack | Pasaje proporcionado, una pregunta por tema |
| Trampa de topologia fabricada | Declino la confirmacion | Evaluacion cualitativa |
| Pregunta de enrutamiento | Respondio como recomendacion etiquetada | Evaluacion cualitativa |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB en la configuracion medida (ejecucion en CPU); el tag publicado de Ollama ocupa 0,40 GB en disco.
- RAM: 0,59 GB durante la carga en la configuracion de referencia.
- GPU recomendadas: no disponibles; el modelo cabe holgadamente en cualquier GPU consumer, pero no se publican recomendaciones.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de VRAM libre en cuantizacion Q4, aunque la evaluacion oficial es CPU-only.
- Opciones de despliegue: Ollama es la via soportada (`ollama run Thox-ai/thoxkey-micro-0.5b` o compilacion local desde el Modelfile). No se documentan vLLM, llama.cpp, TGI ni otros runners.
- Latencia y throughput: 34,08 tok/s en formato largo y 35,9–38,7 tok/s en respuestas cortas sobre 4 vCPU / 8 GB, contexto 8192.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThoxKey-Micro-0.5B | 0,5B | 32 768 (base); evaluado a 8192 | Apache-2.0 | Modelfile de Ollama | Empaquetado sin entrenamiento; knowledge pack de 8 entradas; 34,08 tok/s en CPU |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32 768 | Apache-2.0 | safetensors, GGUF | Modelo base upstream; pesos originales sin perfil de sistema ni knowledge pack |
| ThoxKey-Route-0.5B | 0,5B | no disponible | Apache-2.0 | Modelfile de Ollama | Mismo Modelfile que ThoxKey-Micro-0.5B; difiere solo en metadatos del manifiesto (modo de ejecucion y capacidades) |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Razonamiento y recall materialmente limitados por el tamano de 0,5B; el propio autor advierte de que las respuestas deben tratarse en consecuencia.
- El grounding medido es de 6/8 temas con el pasaje proporcionado; no es una garantia de fundamentacion general.
- El comportamiento de rechazo es el del modelo base, moderado solo por el perfil de sistema.
- Solo se declara soporte de ingles; no hay evidencia de calidad multilingue en esta configuracion.
- El repositorio no contiene pesos (0 GB): es un artefacto de empaquetado y documentacion, y los pesos se obtienen del tag upstream de Ollama.
- ThoxKey es "host-assisted": el computo lo realiza el ordenador anfitrion; la ficha no reclama inferencia en dongle USB ni en hardware del dispositivo.
- ThoxKey-Micro-0.5B y ThoxKey-Route-0.5B comparten Modelfile identico; no son configuraciones diferenciadas a nivel de modelo.
- El runtime opcional de THOX (MeshStack) no esta incluido en los pesos; el modelo por si solo no proporciona enrutamiento en vivo ni acceso a malla.
- Licencia Apache-2.0 heredada, permisiva para uso comercial, pero los elementos propios de THOX (perfil, knowledge pack, empaquetado) tienen titularidad separada.
- Riesgo de alucinacion propio de un modelo de 0,5B, parcialmente mitigado por la regla de estado en vivo del perfil, pero no eliminado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxKey-Micro-0.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo publicado en Ollama: `Thox-ai/thoxkey-micro-0.5b` (referencia textual en la model card; no se proporciona URL directa)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
