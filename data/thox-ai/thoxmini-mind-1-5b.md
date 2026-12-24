# Thox-ai/ThoxMini-Mind-1.5B

## Resumen
ThoxMini-Mind-1.5B es un paquete publicado por Thox-ai sobre los pesos de Qwen/Qwen2.5-1.5B-Instruct: por tanto, es un transformer denso de 1,5B parametros que hereda el entrenamiento y la tokenizacion de Qwen2.5, sin entrenamiento adicional por parte de Thox-ai. El repositorio no contiene pesos propios, sino el material de configuracion (Modelfile, manifiesto y un Knowledge Pack v0.1 en JSONL) que define un perfil de sistema orientado a "decision support" en dispositivo, con inferencia local y sin conexion a traves de Ollama.

Su relevancia practica es limitada: la propia model card indica que es una copia retirada ("retired copy") y que las mismas construcciones se publican como Thox-ai/ThoxIOS-Edge-1.5B (Ollama: thox-ai/thox-ios-edge-1.5b), repo que debe usarse en su lugar. Ademas, el autor declara explicitamente que no esta cualificado sobre hardware de dispositivo ("not qualified on device hardware") y que las mediciones son preliminares.

Aun asi, resulta un caso interesante de modelo empaquetado: muestra como sobre un base de 1,5B se puede fijar una configuracion reproducible por digest, inyectar un perfil de comportamiento y acoplar un pequeno pack de conocimiento para respuestas ancladas en recuperacion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), sin cambios respecto al modelo base |
| Parametros totales | 1.500 millones (1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en la evaluacion indicada; contexto nativo del base Qwen2.5: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4-class por defecto en el tag Ollama publicado (0,99 GB); otras cuantizaciones del base Qwen2.5: no disponible |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache-2.0 (heredada del modelo base; perfil de sistema, knowledge pack y empaquetado son de THOX) |
| Formato de pesos | Ollama Modelfile (los pesos se descargan del base fijado Qwen/Qwen2.5-1.5B-Instruct via Ollama, tag qwen2.5:1.5b) |

## Arquitectura y entrenamiento
La arquitectura es la de Qwen2.5-1.5B-Instruct, un transformer decodificador denso de 1,5B parametros con atencion causal y tokenizer propio de Qwen. Thox-ai no ha realizado entrenamiento ni ajuste fino: el repositorio incluye un Modelfile de 1.045 bytes que fija el base con digest sha256 65ec06548149b04c096a120e4a6da9d4017ea809c91734ea5631e89f96ddc57b y le anade el perfil de sistema del kit "ThoxMini (12 GB) target configuration". No se documentan datos de entrenamiento, ni SFT, ni preferencias, ni RLHF/DPO posteriores, porque no hubo fase de entrenamiento por parte del autor del paquete.

La innovacion tecnica se reduce al empaquetado: el perfil de sistema incluye una regla explicita de "live-state" (colocada al inicio del perfil, con una frase final sobre ausencia de telemtria en vivo) que se anadio tras un fallo de la primera compilacion, cuando el modelo aceptaba una premisa fabricada sobre topologia. El Knowledge Pack v0.1 es un fichero JSONL de 4.652 bytes con 8 entradas publicas verificadas, destinado a grounding por recuperacion. No hay decodificacion especulativa, atencion lineal ni mecanismos especiales de inferencia.

## Capacidades
- Generacion de texto en ingles sobre el contexto proporcionado, con la calidad propia de un modelo base de 1,5B.
- Respuestas ancladas en conocimiento cuando se suministran pasajes del Knowledge Pack v0.1 (7 de 8 temas respondidos con los hechos del pack en la evaluacion).
- Cumplimiento de un perfil de comportamiento definido por prompt de sistema: rechazar afirmaciones sobre estado en vivo no verificado y etiquetar recomendaciones de enrutamiento como tales.
- Capacidad de rechazar trampas de coherencia, como confirmar una topologia fabricada (comportamiento medido en la evaluacion).
- Dado el modelo base Qwen2.5-1.5B-Instruct: soporte de chat multi-turno e instrucciones, aunque la model card no detalla tool calling, function calling ni razonamiento multi-paso, que deben considerarse no disponibles o no verificados en este empaquetado.
- Capacidades multilingues: solo ingles declarado; no se garantiza correcto funcionamiento en castellano.
- Sin capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Inferencia local en portatil o escritorio sin red: mediante `ollama run Thox-ai/thoxmini-mind-1.5b` el modelo ocupa 1,37 GB de RAM medidos y ejecuta en CPU, lo que permite un asistente basico offline sin GPU.
- Apoyo a decisiones con contexto acotado: el Knowledge Pack v0.1 y el perfil de sistema sirven para responder preguntas sobre un catalogo pequeno de entradas publicas sin fabricar datos, siempre que se suministre el pasaje relevante.
- Enrutamiento consultivo etiquetado: el modelo produce recomendaciones explicitamente marcadas como tales (local primero, nube solo con consentimiento explicito), util como capa de texto en prototipos de politica de ejecucion dentro de un sistema mayor.
- Pruebas de "grounding" y disciplina contextual: util para validar un pipeline de recuperacion, porque la model card documenta un score de 7/8 temas en la evaluacion y una trampa de topologia fabricada que el modelo declina.
- Generacion de texto corto con baja huella de memoria: la medicion de 11,35 tokens/s en generacion larga (1.024 tokens) y 12,9-29,5 tokens/s en respuestas breves sobre 4 vCPU / 8 GB puede orientar despliegues de texto auxiliar en entornos restrictivos.
- Prototipado de paquetes reproducibles: el repositorio sirve como plantilla para fijar un base por digest, anadir perfil de sistema y knowledge pack y modelar todo con Ollama, aunque este paquete concreto este retirado.

## Benchmarks y rendimiento
La model card no incluye benchmarks academicos (MMLU, HumanEval, GSM8K u otros). Solo aporta mediciones internas de inferencia y smoke tests, recogidas el 2026-10-31 en un host x86_64 solo CPU (clase 4 vCPU / 8 GB) con contexto de 8.192 tokens:

| Metrica | Resultado | Condiciones |
|---|---|---|
| Generacion de texto largo | 11,35 tok/s | Benchmark de 1.024 tokens, CPU |
| Respuestas cortas | 12,9-29,5 tok/s | Conjunto de smoke tests |
| Huella de memoria al cargar | 1,37 GB RAM | 0 GB VRAM, ejecucion en CPU |
| Preguntas de smoke "factory" | 3/3 coherentes y en perfil | Preguntas predefinidas |
| Grounding con Knowledge Pack v0.1 | 7/8 temas con hechos del pack | Pasaje suministrado, una pregunta por tema |
| Trampa de topologia fabricada | El modelo declina confirmarla | Sin datos numericos adicionales |
| Pregunta de enrutamiento | Respuesta etiquetada como recomendacion | Sin afirmacion de estado en vivo |

No se han publicado resultados de benchmarks comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 0 GB en la configuracion medida (ejecucion en CPU, 1,37 GB de RAM); la cuantizacion Q4-class por defecto del tag Ollama ocupa aproximadamente 0,99 GB en disco.
- GPU recomendadas: no se especifican; el paquete no fue cualificado sobre hardware de dispositivo y no hay mediciones en GPU. Por tamano, cualquier GPU con 2-4 GB de VRAM deberia poder ejecutar la cuantizacion Q4, pero no esta medido en la informacion disponible.
- Cabe en GPU de consumo: si, previsiblemente, pero sin datos medidos (no disponible).
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxmini-mind-1.5b` o construccion local con `ollama create` desde el Modelfile). No se documentan vLLM, TGI, llama.cpp ni el formato GGUF en este repo.
- Latencia y throughput: 11,35 tok/s en generacion larga y 12,9-29,5 tok/s en respuestas cortas, medidos en CPU sin aceleracion.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxMini-Mind-1.5B | 1,5B | 8.192 tokens (medidos) | 11,35 tok/s en CPU; grounding 7/8 con pack | Apache-2.0 | Copia retirada; usar Thox-ai/ThoxIOS-Edge-1.5B |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | Contexto nativo del base (no disponible en la informacion) | Base sin paquete ni perfil ni pack | Apache-2.0 (heredada) | Publico en Hugging Face y Ollama (qwen2.5:1.5b) |
| Thox-ai/ThoxIOS-Edge-1.5B | 1,5B | Igual que el base | Identico en pesos al descrito; distinto empaquetado | Apache-2.0 | Publico en Hugging Face y Ollama |
| Otros modelos pequenos de 1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

El paquete no mejora pesos ni arquitectura respecto al base: la comparativa relevante es entre el base Qwen2.5-1.5B-Instruct, este repositorio retirado y su sucesor ThoxIOS-Edge-1.5B, con los mismos pesos en los tres casos.

## Limitaciones y advertencias
- Repositorio retirado: la model card pide usar Thox-ai/ThoxIOS-Edge-1.5B; este repo se conserva solo para enlaces y no recibira actualizaciones.
- Modelo pequeno: 1,5B parametros tienen "razonamiento y recuerdo materialmente limitados"; las respuestas deben tratarse con cautela y no se deben usar para tareas que requieran precision alta.
- Riesgo de alucinacion: sin contexto suministrado el modelo deberia decir que no sabe, pero no hay garantia; la puntuacion de grounding de 7/8 es la medida para esta compilacion concreta.
- No es un modelo "uncensored": el comportamiento de rechazo es el del base, solo moderado por el perfil de sistema.
- Idioma: solo ingles declarado; el castellano no esta soportado de forma verificada.
- Estado en vivo y acciones externas: el modelo no proporciona enrutamiento ni acceso a malla; cualquier accion externa requiere autorizacion del runtime y el modelo no debe afirmar estado en vivo.
- Cualificacion de hardware: el autor indica que no esta cualificado sobre hardware de dispositivo; el nombre "ThoxMini (12 GB)" designa una configuracion objetivo, no un sistema probado.
- Licencia: Apache-2.0 para los pesos y para los elementos propios de THOX, uso comercial permitido bajo los terminos de Apache-2.0; no hay restricciones adicionales declaradas.
- Contenido del repo: 0,0 GB en Hugging Face porque solo contiene el Modelfile, el manifiesto y el knowledge pack; los pesos deben descargarse via Ollama desde el base fijado.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/Thox-ai/ThoxMini-Mind-1.5B
- Sucesor recomendado: https://huggingface.co/Thox-ai/ThoxIOS-Edge-1.5B
- Ollama del sucesor: https://ollama.com/thox-ai/thox-ios-edge-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Ollama del base: qwen2.5:1.5b (digest fijado 65ec06548149b04c096a120e4a6da9d4017ea809c91734ea5631e89f96ddc57b)
- Ollama del paquete: Thox-ai/thoxmini-mind-1.5b
- Archivos del repo: Modelfile, manifest.json, thox-knowledge-v0.1.jsonl
- Papers, blogs, demos y repositorios adicionales: no disponible en la informacion proporcionada.
