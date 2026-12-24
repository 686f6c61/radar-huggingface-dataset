# stfkdr/Nexa-1-Nano

## Resumen
Nexa-1-Nano es un modelo de generacion de texto en frances desarrollado por Nexia Group (Burkina Faso), dirigido por Stephane Abdoul Kader Ouedraogo. Se trata de un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-4B (Apache 2.0), orientado a asistir a usuarios burkineses en frances con contexto cultural local: historia, lenguas nacionales, la AES (Alianza de Estados del Sahel) y la vida cotidiana.

El modelo se distribuye unicamente en formato GGUF cuantizado Q4_K_M (2,7 GB), pensado para ejecucion local y sin conexion en telefonos (PocketPal) y ordenadores (LM Studio, Jan, llama.cpp). El entrenamiento combino 486 ejemplos escritos y revisados por Nexia Group con 4.374 conversaciones generales en frances del dataset kurakurai/Luth-2-Post-Training-SFT.

Su relevancia radica en ser un ejemplo de ajuste fino regional de bajo coste sobre un modelo de 4B parametros, con licencia permisiva Apache 2.0 y despliegue en hardware de consumo. No obstante, el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no se publican resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-4B, ajuste LoRA) |
| Parametros totales | 4 mil millones (segun model card: "4 milliards de parametres") |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado, 2,7 GB) |
| Idiomas soportados | frances (fr) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
Nexa-1-Nano es un ajuste fino por LoRA en bf16 sobre Qwen/Qwen3.5-4B, realizado en 2 pasadas. No se detalla la arquitectura interna del modelo base ni la configuracion exacta del adaptador LoRA (rango, alpha, modulos objetivo), por lo que esos datos quedan como no disponibles.

Los datos de entrenamiento suman 4.860 ejemplos: 486 escritos y revisados manualmente por Nexia Group (centrados en Burkina Faso, la identidad de Nexa y la mentalidad local) y 4.374 conversaciones generales en frances procedentes de kurakurai/Luth-2-Post-Training-SFT (CC BY 4.0). Se emplea el gabinete de conversacion (chat template) de Luth-2 (Apache 2.0). No se menciona el uso de RLHF ni DPO. La evaluacion interna se realizo con un banco de 210 respuestas no vistas durante el entrenamiento y una sonda de 77 preguntas nuevas.

## Capacidades
- Generacion de texto en frances, con respuestas concisas y formateo de planes, listas y pasos.
- Conocimiento contextual sobre Burkina Faso: historia, lenguas, la AES y vida cotidiana, con enfoque local.
- Redaccion de correspondencia administrativa burkinesa con formulas de tratamiento ("Camarade Ministre"...).
- Acompanamiento motivacional: animar a usuarios con pasos concretos y sin promesas falsas.
- Gestion de incertidumbre: el autor indica que tiende a decir "no lo se" antes que inventar.
- Conversacion multiturno segun el pipeline text-generation (chat template de Luth-2).
- No soporta vision, audio ni otras modalidades: solo texto.
- Soporte de tool calling / function calling: no disponible (no se menciona).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona).
- Capacidades multilingues: limitadas al frances; el autor advierte que las lenguas nacionales y otros idiomas son menos fiables.

## Casos de uso
- Redaccion de cartas administrativas burkinesas: el modelo conoce las formulas de tratamiento local y puede generar borradores de correspondencia oficial en frances; es adecuado por su ajuste especifico en este dominio.
- Asistencia ciudadana offline en zonas con conectividad limitada: al ejecutarse en GGUF Q4_K_M en un telefono con PocketPal, permite consultas informativas sin internet.
- Apoyo educativo y orientacion sobre historia y cultura de Burkina Faso: el contenido especializado de los 486 ejemplos de Nexia Group cubre identidad nacional, lenguas y la AES.
- Acompanamiento y coaching basico: genera respuestas motivacionales con pasos concretos, util como asistente conversacional de bajo coste.
- Generacion de texto general en frances en aplicaciones de escritorio: integrable en LM Studio, Jan o llama.cpp para tareas de redaccion, listas y resumenes.
- Despliegue en entornos con presupuesto de hardware minimo: al cuantizar a Q4_K_M en 2,7 GB, es viable en portatiles y moviles sin GPU dedicada.
- Prototipado de asistentes en frances con licencia permisiva: Apache 2.0 facilita su integracion en productos comerciales sin obligaciones de copyleft.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona una evaluacion interna propia (banco de 210 respuestas y sonda de 77 preguntas nuevas) que sirve para validar cada version antes de publicarla, pero no ofrece metricas numericas comparables.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo Q4_K_M de 2,7 GB requiere aproximadamente 3-4 GB de memoria disponible para el modelo, mas la cache KV (dependiente del contexto, no disponible).
- GPU recomendadas: no disponible; el modelo esta orientado a CPU/movil mas que a GPU dedicada.
- Compatible con GPU de consumo: si, cabe en cualquier GPU consumer reciente (por ejemplo RTX 3060 12 GB o superior) y en telefonos de gama media-alta con 4-8 GB de RAM.
- Opciones de despliegue: llama.cpp, LM Studio, Jan, PocketPal (movil), compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput estimados: no disponible. El autor recomienda temperatura 0,7 y dejar el prompt de sistema vacio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nexa-1-Nano | 4B | no disponible | sin benchmarks publicos | Apache 2.0 | sola GGUF Q4_K_M en Hugging Face |
| Qwen3.5-4B (base) | 4B | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face (cita del autor) |
| Luth-2 (dataset/gabinete) | no aplica | no aplica | no aplica | Apache 2.0 / CC BY 4.0 | Hugging Face (cita del autor) |

La comparativa con otros modelos del mismo tamano o tarea no puede completarse con datos verificados: la informacion disponible solo permite constatar el modelo base y el dataset de origen. Los resultados comparativos quedan como no disponibles.

## Limitaciones y advertencias
- Tamano pequeno (4B): el autor advierte de errores en nombres, fechas y cifras, y de posibles detalles inventados. Verificar informacion sensible.
- Conocimiento potencialmente desactualizado: el modelo no tiene acceso a internet.
- No sustituye a profesionales sanitarios, juridicos ni servicios de emergencia.
- Mejor rendimiento en frances; las lenguas nacionales y otros idiomas son menos fiables segun el propio autor.
- Solo texto: no procesa imagenes ni audio.
- Sesgo de dominio: el ajuste esta muy orientado a Burkina Faso y a la identidad de Nexa, lo que puede sesgar respuestas en contextos ajenos.
- Riesgo de alucinacion persistente, aunque el autor afirma que el modelo tiende a admitir cuando no sabe.
- Licencia Apache 2.0: permisiva, sin restricciones de uso comercial, pero hereda las condiciones del modelo base Qwen3.5-4B.
- Sin benchmarks publicos ni metricas comparativas, lo que dificulta evaluar su calidad frente a alternativas.
- Repositorio sin traccion aparente (0 descargas, 0 likes) y creado/actualizado en diciembre de 2026; senal de proyecto muy reciente.
- Contexto maximo no documentado: conviene limitar prompts largos hasta conocerlo.
- El autor recomienda no usar prompt de sistema, ya que el modelo incorpora sus propias instrucciones; puede haber comportamiento impredecible si se sobreescribe.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/stfkdr/Nexa-1-Nano
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset Luth-2-Post-Training-SFT: https://huggingface.co/datasets/kurakurai/Luth-2-Post-Training-SFT
