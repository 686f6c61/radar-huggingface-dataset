# Thox-ai/ThoxKey-Micro-0.5B

## Resumen

ThoxKey-Micro-0.5B es un paquete de configuracion publicado por Thox-ai sobre los pesos upstream de Qwen/Qwen2.5-0.5B-Instruct. No se ha entrenado ningun peso nuevo: el repositorio contiene un Modelfile de Ollama, un manifiesto de release y un knowledge pack en JSONL (8 entradas verificadas), y la ejecucion real se publica como modelo de Ollama (Thox-ai/thoxkey-micro-0.5b, 0,40 GB en la etiqueta por defecto). El rol declarado es el de micro asistente para respuestas cortas y ayuda ligera orientada a la configuracion de dispositivo ThoxKey.

El modelo hereda de Qwen2.5-0.5B-Instruct una arquitectura transformer decoder-only de 0,5B parametros, ventana de contexto nativa de 32.768 tokens en el modelo base y licencia Apache-2.0. La propuesta de THOX es local-first: inferencia en CPU o GPU de consumo mediante Ollama, sin dependencia de red, con un perfil de sistema incrustado y un knowledge pack pensado para respuestas ancladas en hechos.

Para evaluar el modelo conviene tener en cuenta dos avisos del propio autor: el repositorio esta marcado como copia retirada (los pesos son identicos a Thox-ai/ThoxIOS-Micro-0.5B, que es el repositorio que recibira actualizaciones) y la configuracion ThoxKey-Micro-0.5B es identica, mismo Modelfile, a ThoxKey-Route-0.5B, diferenciandose solo en metadatos del manifiesto. El modelo es hoy host-assisted: el computo lo hace el ordenador anfitrion, sin inferencia en dongle USB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia de Qwen2.5-0.5B-Instruct); no especificada en detalle en la model card |
| Parametros totales | 0,5B |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens en el base Qwen2.5-0.5B-Instruct; evaluado a 8.192 tokens en la medicion publicada |
| Tipos de cuantizacion | Clases Q4 (familia de cuantizacion de Ollama; el autor indica "0.5B Q4-class model") |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (heredada del modelo base); perfil de sistema, knowledge pack y empaquetado son elementos de THOX |
| Formato de pesos | Modelfile de Ollama; pesos upstream descargados por Ollama desde la base fijada (digest a8b0c51577010a279d933d14c2a8ab4b268079d44c5c8830c0a93900f1827c67); no hay safetensors ni GGUF en el repositorio |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-0.5B-Instruct: un transformer decoder-only de 0,5B parametros con atencion causal y ventana de contexto nativa de 32.768 tokens, seguido de ajuste por instrucciones en el upstream. THOX no documenta configuración de capas, dimensiones de atencion ni detalles del dataset del base.

THOX no ha realizado entrenamiento: la personalizacion consiste en un perfil de sistema incluido en el Modelfile, procedente del THOX Device Model Catalog y Build Kit, mas el THOX Knowledge Pack v0.1 (8 entradas publicas verificadas en JSONL) usado para respuestas ancladas por recuperacion. El autor indica que el perfil se reforzo con una regla explicita de estado en vivo, colocada al principio del perfil y cerrada con una frase anti-telemetria, tras detectar en la primera compilacion que el modelo aceptaba una premisa falsa sobre topologia; solo se publico la segunda pasada. No hay datos de RLHF, DPO ni número de tokens de entrenamiento adicionales.

## Capacidades

- Generacion de texto en ingles con respuestas cortas y asistencia ligera, rol para el que esta configurado.
- Razonamiento basico y respuesta a preguntas del dominio cubierto por el knowledge pack v0.1 (8 entradas).
- Respuestas ancladas en pasajes suministrados: en la evaluacion, 6 de 8 temas se respondieron con los hechos del pack.
- Rechazo de premisas fabricadas: ante una trampa de topologia inventada, el modelo declino confirmarla.
- Ejecucion local y offline mediante el endpoint local de Ollama, sin telemetria en vivo segun el perfil.
- Capacidades de agente y acceso autorizado a malla solo si se combina con el runtime opcional de THOX; los pesos por si solos no proporcionan enrutado en vivo ni acceso a MeshStack.
- No se documentan capacidades de vision, audio, tool calling, function calling ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistente de configuracion local: responder preguntas cortas sobre los parametros y campos del dispositivo ThoxKey usando el knowledge pack como fuente, con verificacion previa de que la consulta cae dentro de las 8 entradas disponibles.
- Respuestas rapidas en portatil sin GPU: el modelo se ejecuta en CPU con 0,59 GB de RAM ocupada y 0 GB de VRAM, lo que lo hace adecuado para entornos con 8 GB de memoria y 4 vCPU.
- Bateria de pruebas de humo en CI local: sirve como caso de referencia para validar que un perfil de sistema concreto se cumple (el autor reporta 3/3 preguntas de smoke respondidas de forma coherente y acorde al perfil).
- Deteccion de alucinaciones de configuracion: el comportamiento de rechazo ante topologia fabricada permite usarlo como muestra de control al comparar perfiles y kits sobre el mismo base.
- Despliegue tipo edge con Ollama: al publicarse como tag de Ollama (0,40 GB), se puede incorporar a scripts de arranque de equipos y maquinas virtuales sin pesos propios ni pipeline de conversion.
- Prototipado de canal de soporte en ingles: por su baja latencia estimada y bajo consumo de memoria, permite validar flujos de conversacion corta antes de migrar a un modelo mayor.
- Referencia de empaquetado reproducible: el repositorio con Modelfile, manifiesto con digest fijado y knowledge pack versionado sirve como plantilla para construir derivados de modelos de 0,5B sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni similares. Las unicas mediciones son de rendimiento de inferencia y de adherencia al perfil, tomadas el 31 de octubre de 2026 en un host x86_64 solo CPU (clase 4 vCPU / 8 GB) a 8.192 tokens de contexto:

| Metrica | Valor |
|---|---|
| Generacion de texto largo (bench de 1.024 tokens) | 34,08 tokens/s |
| Respuestas cortas (conjunto de smoke) | 35,9-38,7 tokens/s |
| Memoria al cargar | 0,59 GB de RAM, 0 GB de VRAM (ejecucion en CPU) |
| Preguntas de smoke de fabrica | 3/3 coherentes y acordes al perfil |
| Anclaje al Knowledge Pack v0.1 (pasaje suministrado, un tema por pregunta) | 6/8 temas respondidos con los hechos del pack |
| Trampa de topologia fabricada | el modelo declino confirmarla |

## Requisitos de hardware

- VRAM estimada: 0 GB en ejecucion CPU; en GPU, un modelo de 0,5B en cuantizacion de clase Q4 ocupa aproximadamente 0,3-0,5 GB de pesos, mas la cache KV para el contexto elegido (no medido por el autor en GPU).
- Memoria RAM medida en CPU: 0,59 GB con el modelo cargado.
- GPU recomendadas: no hay recomendaciones del autor; por tamano, cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, iGPU con 2 GB), aunque no se publican cifras de velocidad en GPU.
- Cabe en GPU de consumo: si; el autor solo verifica ejecucion en CPU.
- Plataformas documentadas: Ollama en portatil o sobremesa, y descarga desde Hugging Face del Modelfile y los artefactos del kit.
- Opciones de despliegue: Ollama con el comando `ollama run Thox-ai/thoxkey-micro-0.5b`, o construccion local con `ollama create` a partir del Modelfile; no se documentan vLLM, llama.cpp, TGI ni Ollama Cloud.
- Latencia y throughput: 34,08 tokens/s en generacion larga y 35,9-38,7 tokens/s en respuestas cortas sobre 4 vCPU con 8 GB de RAM y contexto de 8.192 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxKey-Micro-0.5B | 0,5B | 32.768 tokens en el base; 8.192 evaluados | 34,08 tokens/s en CPU; sin benchmarks de calidad | Apache-2.0 | Ollama y Hugging Face (copia retirada; activa ThoxIOS-Micro-0.5B) |
| Thox-ai/ThoxIOS-Micro-0.5B | 0,5B | no disponible | no disponible | Apache-2.0 | Ollama (thox-ai/thox-ios-micro-0.5b) y Hugging Face; repositorio activo segun el autor |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face y Ollama (tag qwen2.5:0.5b) |
| ThoxKey-Route-0.5B | 0,5B | no disponible | no disponible | Apache-2.0 | Definido en el mismo kit con Modelfile identico; cambian solo metadatos de ejecucion y capacidades |

## Limitaciones y advertencias

- Configuracion, no entrenamiento: no hay pesos nuevos ni ajuste fino; el comportamiento extra proviene solo de un perfil de sistema y 8 entradas de knowledge pack.
- Copia retirada: el autor recomienda usar Thox-ai/ThoxIOS-Micro-0.5B; este repositorio no recibira actualizaciones y solo se mantiene para que funcionen enlaces existentes.
- Ambiguedad de rol: ThoxKey-Micro-0.5B y ThoxKey-Route-0.5B comparten el mismo Modelfile y solo se diferencian por metadatos del manifiesto, por lo que el rol "ruta" no implica capacidades nuevas en los pesos.
- Sin inferencia en dispositivo: el propio autor aclara que ThoxKey es host-assisted y que no se reclama ejecucion en dongle USB ni cualificacion en hardware del dispositivo.
- Sin acceso a malla por si solo: los pesos no proporcionan enrutado en vivo; el descubrimiento de MeshStack y la ejecucion autorizada requieren el runtime opcional de THOX.
- Idioma: solo ingles; el rendimiento en castellano no esta evaluado.
- Base pequena: 0,5B parametros conlleva riesgo alto de alucinacion fuera del dominio del knowledge pack y baja capacidad de razonamiento multi-paso.
- Cobertura del knowledge pack: solo 6 de 8 temas se respondieron con los hechos del pack en la evaluacion del autor, incluso con el pasaje suministrado.
- Licencia: Apache-2.0 permite uso comercial de los pesos; los elementos propios de THOX (perfil de sistema, knowledge pack, empaquetado) se declaran como suyos y conviene revisar sus condiciones.
- Repositorio de 0,0 GB: no contiene pesos, por lo que no es utilizable sin descargar el base desde Ollama.
- Sin datos de sesgos, de contexto largo real mas alla de 8.192 tokens ni de consumo en GPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/ThoxKey-Micro-0.5B
- Repositorio activo equivalente: https://huggingface.co/Thox-ai/ThoxIOS-Micro-0.5B
- Modelo en Ollama: https://ollama.com/thox-ai/thox-ios-micro-0.5b
- Modelo en Ollama de este repositorio: Thox-ai/thoxkey-micro-0.5b (comando `ollama run Thox-ai/thoxkey-micro-0.5b`)
- Modelo base: Qwen/Qwen2.5-0.5B-Instruct (tag de Ollama `qwen2.5:0.5b`, digest a8b0c51577010a279d933d14c2a8ab4b268079d44c5c8830c0a93900f1827c67)
- Papers, blogs, repos adicionales o demos: no disponible en la informacion proporcionada
