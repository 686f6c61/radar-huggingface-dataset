# sudiptaroy07/SpeakOP-Cleaner-2B-GGUF

## Resumen

SpeakOP-Cleaner-2B-GGUF es un ajuste fino (LoRA en BF16, cuantizado a Q4_K_M) de Qwen/Qwen3.5-2B, desarrollado por el usuario sudiptaroy07, que actua como segunda etapa de la pipeline de voz a texto SpeakOP. Su funcion concreta es limpiar transcripciones ASR: eliminar muletillas habladas en ingles, hindi y bengali, aplicar autocorrecciones a mitad de frase y corregir errores de puntuacion y transcripcion antes de entregar el texto al destino final.

El modelo cuenta con 1.942.653.248 parametros de peso segun los metadatos del Hub, se distribuye en formato GGUF con una cuantizacion Q4_K_M de aproximadamente 1,23 GB (el repositorio completo ocupa 1,3 GB) y esta bajo licencia Apache 2.0. El proposito declarado es ofrecer una inferencia de baja latencia en local, capaz de gestionar conversaciones dictadas multilingues en entorno real (ingles, hindi y bengali, incluyendo las variantes romanizadas Hinglish y Banglish) y de adaptar la salida al estilo de la aplicacion de destino.

Su relevancia practica radica en que no es un asistente conversacional general: el autor lo presenta como un editor estricto que se niega a responder las preguntas dictadas en lugar de limpiarlas. Es un comportamiento poco frecuente en modelos base y resulta util cuando se inserta un parametro generativo entre un ASR y una aplicacion de mensajeria o correo. El modelo depende de un formato de prompt obligatorio con etiquetas de aplicacion y de alfabetizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.5-2B (modelo base: Qwen/Qwen3.5-2B), ajustado con LoRA en BF16 y cuantizado a GGUF |
| Parametros totales | 1.942.653.248 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico indicado en la model card) |
| Idiomas soportados | Ingles, hindi, bengali; variantes romanizadas Hinglish y Banglish |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3.5-2B, una arquitectura transformer de texto, mediante LoRA en BF16. El autor no documenta el numero de tokens utilizados, la composicion del dataset de entrenamiento ni si hubo fases de RLHF, DPO o preferencia tras el ajuste supervisado; todos esos datos se declaran como no disponibles. Lo que si se explicita es el proceso posterior: fusion y cuantizacion a formato GGUF en variante Q4_K_M, de aproximadamente 1,23 GB.

El elemento de diseno mas destacable no es la arquitectura sino el condicionamiento de la salida mediante etiquetas en el prompt. El modelo espera un system prompt fijo que define su papel como motor de limpieza de dictado y un prompt de usuario que comienza con etiquetas `[APP: ... | SCRIPT: ...]`, con la aplicacion de destino (WhatsApp, Slack, Email, Notes, Code, General) y el sistema de escritura de salida (Roman o Native). Esa etiquetacion controla tanto el formato del resultado como si el hindi o bengali se emiten en alfabeto latino o en su alfabetizacion nativa (devanagari o bengali). El autor tambien indica `--reasoning-budget 0` en el servidor de llama.cpp, lo que sugiere que la variante base puede producir etiquetas think pero que en este ajuste se desactiva la traza de razonamiento.

## Capacidades

- Limpieza de dictado: elimina muletillas habladas como um, uh, like, matlab, mane y toh.
- Aplicacion de autocorrecciones a mitad de frase, por ejemplo pasar de "8 PM wait no 9:30 PM" a "9:30 PM".
- Control de alfabetizacion de salida mediante `[SCRIPT: Roman]` (Hinglish, Banglish) o `[SCRIPT: Native]` (bengali, devanagari).
- Formateo condicionado por aplicacion de destino con `[APP: WhatsApp | Slack | Email | Notes | Code | General]`.
- Comportamiento de editor estricto: limpia preguntas dictadas sin responderlas ni anadir comentarios.
- Generacion de texto multilingue en ingles, hindi y bengali.
- No se documentan tool calling, function calling, capacidades de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Mensajeria con dictado multilingue: el modelo actua como etapa 2 detras de un ASR y, con la etiqueta `[APP: WhatsApp]`, devuelve un mensaje limpio y formateado listo para enviar, sin muletillas ni frases autocorregidas.
- Automatizacion de comunicaciones de equipo: con `[APP: Slack]` encaja en un bot que convierte notas de voz en mensajes de canal o en tareas con estructura.
- Redaccion de correos dictados: con `[APP: Email]` reorganiza una transcripcion hablada en un texto con parrafos y puntuacion coherentes antes de colocarlo en el editor.
- Notas de reunion: con `[APP: Notes]` convierte dictados largos con digresiones y cambios de hora o cifras en notas legibles para archivar.
- Dictado de codigo: con `[APP: Code]` puede usarse para capturar comentarios, nombres de funciones o fragmentos dictados en herramientas de desarrollo.
- Transcripcion romanizada para usuarios de Hinglish y Banglish: la combinacion de `[SCRIPT: Roman]` con el ASR de SpeakOP permite que un hablante de hindi o bengali dicte de forma natural y reciba texto en alfabeto latino, evitando la correccion manual de la transliteracion.
- Despliegue local en dispositivos modestos: al ser un GGUF Q4_K_M de unos 1,23 GB, puede ejecutarse en portatiles en CPU o GPU integrada con Ollama o llama.cpp sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un GGUF Q4_K_M de aproximadamente 1,23 GB, el modelo necesita del orden de 1,5 a 2,5 GB de memoria para pesos mas cache KV, aunque la ventana de contexto exacta no esta documentada.
- GPU recomendadas: cualquiera con al menos 4 GB de VRAM; el parametro `-ngl 99` que aparece en el ejemplo del autor indica carga completa en GPU cuando la memoria lo permite.
- Compatibilidad con GPU de consumo: si, cabe en tarjetas consumer sencillas e incluso en GPUs integradas con memoria compartida suficiente.
- Opciones de despliegue: Ollama (con `ollama pull hf.co/sudiptaroy07/SpeakOP-Cleaner-2B-GGUF:Q4_K_M`) y llama.cpp mediante `llama-server`. Las etiquetas del Hub indican `endpoints_compatible`.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpeakOP-Cleaner-2B-GGUF | 1.942.653.248 | No disponible | Limpieza de dictado multilingue (en, hi, bn), GGUF Q4_K_M | Apache 2.0 | Hugging Face, Ollama, llama.cpp |
| Qwen/Qwen3.5-2B (modelo base) | ~2B | No disponible | Modelo generativo general | Apache 2.0 | Hugging Face |
| SpeakOP-Whisper-Turbo-BN-HI-EN-CT2 (par del pipeline) | No disponible | No disponible | ASR multilingue (etapa 1 del pipeline) | No disponible | Hugging Face |

No se dispone en la informacion proporcionada de comparativas cuantitativas de rendimiento frente a estos u otros modelos de limpieza de dictado de tamano similar.

## Limitaciones y advertencias

- El modelo depende de un formato de prompt muy especifico: fuera del system prompt y de las etiquetas `[APP]` y `[SCRIPT]` documentadas, su comportamiento de limpieza no esta garantizado.
- La cuantizacion Q4_K_M es agresiva para un modelo de 2B y puede degradar la precision en tareas delicadas de transliteracion o puntuacion, aunque el autor no publica metricas al respecto.
- No hay datos publicados sobre sesgos, tasa de alucinacion, contexto efectivo ni cobertura de idiomas fuera de ingles, hindi y bengali.
- Las capacidades declaradas se limitan a limpieza de dictado; no se documenta soporte de tool calling, agentes, vision ni audio, por lo que no deberia usarse como modelo generalista.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero conviene verificar la atribucion al modelo base Qwen/Qwen3.5-2B y al autor.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia publica de validacion comunitaria ni de resultados reproducidos independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sudiptaroy07/SpeakOP-Cleaner-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Etapa 1 del pipeline (ASR multilingue): https://huggingface.co/sudiptaroy07/SpeakOP-Whisper-Turbo-BN-HI-EN-CT2
- Perfil del autor: https://huggingface.co/sudiptaroy07
