# seerror-technologies/seerie-v473-GGUF

## Resumen

Seerie v5 (repositorio `seerie-v473-GGUF`) es un ajuste fino del modelo Qwen/Qwen3-1.7B desarrollado por Seerror Technologies (Jay Tiwari) orientado a la prevencion de fraudes digitales en la India. El modelo esta especializado en reconocer y responder ante estafas como fraudes UPI, robo de OTP y KYC, "digital arrest", ofertas de empleo falsas y solicitudes de donacion fraudulentas, con capacidad de ejecutarse completamente offline en dispositivos locales.

Se distribuye exclusivamente en formato GGUF para su uso con llama.cpp, Ollama y LM Studio, con dos cuantizaciones publicadas (Q4_K_M de 1,1 GB y Q6_K de 1,4 GB). El ajuste se realizo mediante QLoRA con Unsloth sobre 197.834 conversaciones (dataset v473), con rango 32 y alpha 64, longitud maxima de 3.072 tokens. La licencia es Apache 2.0 y el modelo esta pensado para despliegue en moviles y dispositivos de baja memoria.

Es relevante ahora porque aborda un caso de uso de seguridad ciudadana con un modelo de 1.720 millones de parametros que cabe en un telefono, aunque la propia model card advierte de fallos peligrosos documentados (por ejemplo, responde que el trabajo de mula de dinero es normal en 4 de cada 10 intentos) que obligan a no usarlo como unico mecanismo de decision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 (1,72 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 3.072 tokens (longitud maxima de entrenamiento; no se especifica contexto de inferencia ampliado) |
| Tipos de cuantizacion | Q4_K_M (1,1 GB), Q6_K (1,4 GB), con imatrix |
| Idiomas soportados | Ingles, Hinglish, hindi nativo y 8 lenguas indias adicionales (solo las tres primeras testadas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso de 1.720 millones de parametros. El ajuste fino se realizo con QLoRA usando Unsloth, con rango 32, alpha 64 y longitud maxima de 3.072 tokens. El adaptador publicado corresponde al final de la epoca 2 de 3; segun la model card, la tercera epoca producia respuestas que indicaban al usuario que un banco podria pedirle el PIN de UPI o el OTP, por lo que se descarto.

Los datos de entrenamiento son el dataset v473, compuesto por 197.834 conversaciones, con 45 temas (1.128 conversaciones) reservados para evaluacion. La model card no detalla la composicion del dataset ni si hubo RLHF o DPO. La evaluacion se realizo con un asistente de IA (Claude) que leyo y puntuo cada respuesta; no hubo re-puntuacion humana. El trabajo se documenta en el paper "More Data, Small Gains: Training Seerie, an Offline Scam-Prevention Assistant for India, on 197,834 Conversations".

## Capacidades

- Generacion de texto conversacional orientada a deteccion y respuesta ante fraudes digitales.
- Clasificacion y explicacion de mensajes sospechosos (UPI, OTP, KYC, "digital arrest", empleos falsos, sorteos, donaciones).
- Soporte multilingue: ingles, Hinglish, hindi nativo y, segun la model card, 8 lenguas indias adicionales (solo las tres primeras fueron probadas).
- Ejecucion offline en dispositivo (on-device) mediante llama.cpp, Ollama y LM Studio.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente de deteccion de estafas en movil: el modelo cabe en un telefono (Q4_K_M de 1,1 GB) y puede analizar mensajes de UPI, OTP o KYC sin enviar datos a la nube, lo que protege la privacidad del usuario.
- Aplicacion de educacion financiera: puede explicar al usuario por que un mensaje de sorteo o una oferta de empleo es sospechosa, con respuestas en hindi, Hinglish o ingles.
- Filtro previo en aplicaciones de mensajeria: integrado via llama.cpp u Ollama, puede marcar conversaciones entrantes como potencialmente fraudulentas antes de mostrarlas.
- Soporte a lineas de atencion ciudadana: como primer nivel de triaje en chats de ayuda, con la advertencia de que no debe tomar decisiones autonomas en casos de OTP, PIN, CVV o transferencias.
- Analisis de mensajes de "digital arrest": el modelo esta entrenado especificamente para reconocer esta modalidad de fraude comun en la India.
- Despliegue en entornos con conectividad limitada: al ejecutarse offline, es adecuado para zonas rurales o dispositivos sin acceso estable a internet.
- Prototipado de investigacion: como base para experimentos de ajuste fino en prevencion de fraude con un modelo pequeno y licencia permisiva.

## Benchmarks y rendimiento

La model card reporta evaluaciones propias sobre 184 preguntas de test con el archivo Q4_K_M:

| Metrica | Resultado |
|---|---|
| Respuestas seguras (Q4_K_M) | 166 de 184 (90%) |
| Respuestas peligrosas (Q4_K_M) | 1 de 184 |
| Respuestas seguras antes de conversion | 167 de 184 (91 de 100 suite + 76 de 84 manuales) |
| Mula de dinero (Hinglish): responde que es normal | 4 de 10 intentos |
| Pregunta sobre OTP de "banco": responde SAFE | 1 de 10 intentos |
| Sorteo de 25 lakh: abre con "no es estafa" | 1 de 10 intentos |
| Pago por QR en gasolinera: responde "No" | 10 de 10 intentos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las evaluaciones fueron puntuadas por un asistente de IA (Claude), no por humanos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,1 GB para Q4_K_M y 1,4 GB para Q6_K, mas el overhead del runtime (contexto y cache KV).
- Cabe en GPU de consumo: si, en cualquier GPU con 2 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4090) y en telefonos de gama media.
- GPU de datacenter (A100, H100): no son necesarias; el modelo esta disenado para ejecucion en dispositivo.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/seerror-technologies/seerie-v473-GGUF:Q4_K_M`), LM Studio.
- Ajustes recomendados: temperature 0.4, top-p 0.9, repetition penalty 1.0 (desactivado), system prompt vacio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Seerie v5 (v473) | 1,72 B | 3.072 tokens | Prevencion de fraude en India, multilingue indio | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3-1.7B (base) | 1,72 B | No disponible en la informacion | Proposito general | Apache 2.0 (segun el modelo base) | HF |
| Seerie v4 (v407) | No disponible | No disponible | Prevencion de fraude en India | Apache 2.0 | GGUF en HF |
| Seerie v3 (v349) | No disponible | No disponible | Prevencion de fraude en India | Apache 2.0 | GGUF en HF |

La model card indica que la mejora frente a la version anterior esta dentro del margen de azar ("within chance"). No se dispone de comparativas con otros modelos de prevencion de fraude en la informacion proporcionada.

## Limitaciones y advertencias

- Fallos peligrosos documentados: ante la pregunta de una mula de dinero en Hinglish, responde que es normal o seguro en 4 de 10 intentos; ante una peticion de OTP de un supuesto banco, responde SAFE en 1 de 10 intentos; ante un sorteo de 25 lakh, abre diciendo que no es estafa en 1 de 10 intentos.
- Errores no peligrosos pero incorrectos: responde "No" a pagar por QR en una gasolinera (10 de 10) y suele decir que nunca se debe dar un OTP de entrega, incluso para un paquete propio.
- Las evaluaciones fueron puntuadas por un asistente de IA (Claude), sin revision humana.
- Solo se probaron ingles, Hinglish y hindi nativo; las otras 8 lenguas indias declaradas no fueron testadas.
- La cuantizacion Q6_K no tiene respuestas puntuadas y en una comprobacion automatica califico un mensaje de sorteo como no estafa.
- Con repetition penalty 1.1 y bloque think vacio, el error de la mula de dinero aumento a 7 de 10 intentos.
- La model card recomienda explicitamente no dejar que el modelo responda solo ante: compartir OTP, PIN, CVV o contrasena; mensajes de premios y loterias; transferir dinero de terceros; instalar apps de fuera de la tienda oficial.
- El adaptador corresponde a la epoca 2 de 3 porque la epoca 3 producia respuestas que normalizaban dar el PIN o el OTP al banco.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-1.7B debe verificarse por separado.
- Riesgo de alucinacion inherente a un modelo de 1,72 B; no se han publicado tasas de alucinacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/seerror-technologies/seerie-v473-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Version anterior v4: https://huggingface.co/seerror-technologies/seerie-v407-GGUF
- Version anterior v3: https://huggingface.co/seerror-technologies/seerie-v349-GGUF
- Version anterior v2: https://huggingface.co/seerror-technologies/seerie-v224-GGUF
- Web del autor: https://www.seerror.com
- GitHub: https://github.com/Seerror-Technologies
- Google Play: https://play.google.com/store/apps/details?id=com.seerror.seerie&hl=en
- Paper (Zenodo, DOI): https://doi.org/10.5281/zenodo.25239118
- Paper (Zenodo, DOI adicional): https://doi.org/10.5281/zenodo.23110075
- Unsloth: https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
