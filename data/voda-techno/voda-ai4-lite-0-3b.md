# VoDa-Techno/VoDa-AI4-Lite-0.3b

## Resumen

VoDa-AI4-Lite-0.3b es un modelo de lenguaje de tipo instructivo y conversacional desarrollado por VoDa-Techno, derivado del modelo base Qwen/Qwen3. Con 268.098.176 parametros totales (aproximadamente 0,27 mil millones), se posiciona como la variante mas pequena de la familia VoDa-AI4-Lite, pensada para entornos con recursos muy limitados como telefonos moviles, sistemas embebidos y respuestas de latencia ultrabaja. El modelo esta disenado especificamente para dos idiomas: ruso e ingles.

El modelo se presenta como una alternativa afinada para chat que prioriza el seguimiento estricto de instrucciones (formatos, longitudes, estructuras como JSON valido), la brevedad en las respuestas y la calidad del ruso coloquial. Segun la model card, el ajuste incluye un system prompt propio, una plantilla de chat especifica y parametros de generacion preconfigurados (temperature 0.7, top_p 0.95, repeat_penalty 1.08). Se distribuye bajo licencia Apache 2.0 y en formato GGUF, lo que facilita su despliegue en herramientas como Ollama.

Su relevancia actual radica en la demanda de modelos pequenos que quepan en dispositivos de consumo y ofrezcan respuestas instantaneas sin depender de la nube, manteniendo un cumplimiento fiable de instrucciones estructuradas. La model card reporta mejoras de velocidad de hasta el 30 % frente al modelo base en tareas de codigo y JSON, aunque los datos de evaluacion disponibles se centran en las variantes de 4b y 9b, no en esta version de 0.3b.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3, detalles no disponibles) |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes de cuantizacion no especificadas) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 0,3 GB) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo deriva de Qwen/Qwen3 y que ha sido sometido a un proceso de ajuste fino orientado a chat por parte de VoDa-Techno. No se detalla la arquitectura interna mas alla de su naturaleza transformer heredada de Qwen3, ni el numero de tokens de entrenamiento, la composicion del dataset o si se emplearon tecnicas de RLHF o DPO. La model card menciona un ajuste con system prompt propio, plantilla de chat y parametros de generacion optimizados, pero no describe innovaciones tecnicas como decodificacion especulativa o atencion lineal.

Los datos de evaluacion publicados en la model card corresponden a las variantes de 4b y 9b de la familia, no a esta version de 0.3b. En esas pruebas se reporta una reduccion del tiempo medio de respuesta de aproximadamente el 30 % frente a los modelos base, atribuida a que el modelo no gasta tokens en razonamiento de servicio. No hay informacion sobre el proceso de entrenamiento especifico de la variante 0.3b.

## Capacidades

- Generacion de texto conversacional en ruso e ingles.
- Seguimiento estricto de instrucciones: formatos, longitudes exactas, tono y estructura.
- Generacion de JSON valido sin explicaciones adicionales (segun la model card).
- Generacion de codigo en bloques (Python y SQL mencionados en las pruebas de la familia).
- Respuestas breves sin preambulos ni texto de relleno.
- Comprension de formulaciones coloquiales y tolerancia a erratas en ruso.
- Comportamiento orientado a la honestidad: el autor indica que el modelo evita inventar hechos y referencias.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: la model card menciona el uso con etiquetas think desactivadas (think:false), pero no se detalla su funcionamiento en esta variante.
- Vision o audio: no disponible.

## Casos de uso

- Asistentes embebidos en moviles: con 0,3 GB de repo y 268 millones de parametros, el modelo puede ejecutarse localmente en telefonos para respuestas instantaneas sin conexion, ideal para chatbots de bolsillo o asistentes de voz.
- Generacion de JSON en pipelines: la model card indica que produce JSON valido sin texto adicional, lo que lo hace adecuado para extraccion de datos estructurados en flujos automatizados de bajo coste.
- Clasificacion y etiquetado de texto en ruso: su enfoque en ruso coloquial y tolerancia a erratas permite usarlo para categorizar tickets, correos o resenas en ese idioma.
- Respuestas de baja latencia en atencion al cliente: al no gastar tokens en razonamiento de servicio, ofrece tiempos de respuesta muy bajos, adecuado para primeros niveles de soporte automatizado.
- Prototipado rapido de aplicaciones de chat: su licencia Apache 2.0 y formato GGUF facilitan integrarlo en demos y pruebas de concepto con Ollama u otras herramientas.
- Tareas de resumen corto y reescritura: la model card menciona tareas de reduccion de texto entre sus pruebas, util para condensar mensajes o generar titulares breves.
- Filtrado y preprocesado en sistemas mayores: puede actuar como modelo auxiliar para tareas simples (formateo, validacion de estructura) antes de pasar a modelos mas grandes.

## Benchmarks y rendimiento

Los benchmarks publicados en la model card corresponden a las variantes de 4b y 9b, no a la version 0.3b. Se reproducen a continuacion como referencia de la familia, sin que puedan atribuirse a este modelo concreto.

Prueba de 6 tareas (Python, SQL, depuracion, explicacion, JSON, reduccion de texto), mismo hardware, think:false:

| Modelo | Tiempo medio | Codigo en bloque | Respuesta en ruso | JSON valido |
|---|---|---|---|---|
| Base 4b | 2152 ms | 2/2 | 4/5 | 1/1 |
| VoDa-AI4-Lite:4b | 1523 ms | 2/2 | 5/5 | 1/1 |
| Base 9b | 7076 ms | 2/2 | 4/5 | 1/1 |
| VoDa-AI4-Lite:9b | 5067 ms | 2/2 | 4/5 | 1/1 |

Prueba "VoDa AI Test" de 17 tareas con autoverificacion (think:false, temperature 0.1):

| Modelo | Programacion | Matematicas / ruso / cultura | Total |
|---|---|---|---|
| qwen3.8:27b | 4/5 | 7/12 | 11/17 |
| VoDa-AI4-Coder:9b | 4/5 | 7/12 | 11/17 |
| VoDa-AI4-Lite:9b | 3/5 | 5/12 | 8/17 |

No se han publicado resultados de benchmarks especificos para la variante 0.3b en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 268 millones de parametros, en cuantizacion de 4 bits el peso ronda los 150-170 MB, por lo que cabria en practicamente cualquier GPU o incluso en CPU.
- GPU recomendadas: cualquier GPU de consumo moderna (GTX 1060, RTX 3060, RTX 4090) es mas que suficiente; tambien puede ejecutarse en CPU y en dispositivos moviles.
- Cabe en GPU de consumo: si, en todas las gamas actuales.
- Opciones de despliegue: Ollama (comando indicado en la model card: `ollama run beebosofficial/VoDa-AI4-Lite:0.3b`), llama.cpp y otras herramientas compatibles con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles para esta variante; la model card reporta tiempos de 1,5 a 5 segundos para las variantes 4b y 9b en sus pruebas, pero no para 0.3b.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| VoDa-AI4-Lite-0.3b | 268 M | no disponible | ru, en | Apache 2.0 | GGUF |
| Qwen3 (variante pequena) | no disponible | no disponible | multilingue | no disponible | no disponible |
| VoDa-AI4-Lite:4b | no disponible | no disponible | ru, en | Apache 2.0 | GGUF |
| VoDa-AI4-Lite:9b | no disponible | no disponible | ru, en | Apache 2.0 | GGUF |

No se dispone de datos de rendimiento comparativos especificos para la variante 0.3b frente a alternativas de tamano similar. La comparativa se limita a la informacion de la propia familia recogida en la model card.

## Limitaciones y advertencias

- Con 268 millones de parametros, la capacidad de razonamiento complejo, matematicas avanzadas y conocimiento factual es muy limitada en comparacion con modelos de mayor tamano.
- Los benchmarks publicados corresponden a variantes de 4b y 9b; no hay evidencia empirica publicada del rendimiento de la version 0.3b.
- Riesgo de alucinacion: aunque la model card afirma que el modelo evita inventar hechos, su tamano reducido aumenta la probabilidad de respuestas incorrectas en temas especializados.
- Cobertura idiomatica limitada a ruso e ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar su uso en conversaciones largas o documentos extensos.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3 del que deriva.
- La model card emplea terminos como "honestidad" y "no inventa" sin aportar metodologia de evaluacion que lo respalde.
- El nombre del repositorio de Ollama (`beebosofficial/...`) difiere del autor en Hugging Face (VoDa-Techno), lo que conviene verificar antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/VoDa-Techno/VoDa-AI4-Lite-0.3b
- Modelo base: https://huggingface.co/Qwen/Qwen3
- Repositorio Ollama (segun la model card): `ollama run beebosofficial/VoDa-AI4-Lite:0.3b`
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
