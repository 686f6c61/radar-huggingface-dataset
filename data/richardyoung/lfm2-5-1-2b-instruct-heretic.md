# richardyoung/LFM2.5-1.2B-Instruct-heretic

## Resumen

LFM2.5-1.2B-Instruct-heretic es una variante "abliterated" (decensored) del modelo LiquidAI/LFM2.5-1.2B-Instruct, publicada por el usuario richardyoung en Hugging Face. El modelo base lo desarrolla Liquid AI, empresa surgida del MIT, y emplea la arquitectura LFM2 (Liquid Foundation Model 2), una arquitectura hibrida de convoluciones y atencion disenada especificamente para inferencia en dispositivos de borde (edge). El resultado de esta variante es un modelo de 1.170.340.608 parametros que mantiene la ventana de contexto y el perfil de eficiencia del original, pero con las capas de rechazo suavizadas mediante tecnicas de abliteration.

La relevancia de esta ficha radica en dos factores: por un lado, LFM2.5 es una de las familias mas eficientes en la relacion calidad/parametros para despliegue local; por otro, las variantes heretic permiten estudiar y utilizar modelos sin los sesgos de rechazo del alineamiento original, algo util en investigacion sobre seguridad, red teaming y generacion creativa sin restricciones. No obstante, la licencia LFM1.0 y el acceso restringido (gated) imponen condiciones que deben revisarse antes de cualquier uso comercial.

El modelo esta publicado en formato safetensors para transformers, soporta ocho idiomas (ingles, arabe, chino, frances, aleman, japones, coreano y espanol) y esta pensado para generacion de texto conversacional con un consumo de recursos muy bajo, lo que lo hace apto para portatiles, moviles y entornos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (hibrida: convoluciones + atencion), transformer-like para edge |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/MLX no listadas) |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | LFM1.0 (license:other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura LFM2, descrita en el paper arXiv:2510.18892, es un diseno hibrido que combina bloques convolucionales (inspirados en conv nets de estado espacial) con capas de atencion, optimizado para latencia y memoria en hardware de borde. Frente a un transformer denso clasico del mismo tamano, este diseno reduce el coste de atencion cuadratica en secuencias largas y mejora el throughput en CPU y NPU. El modelo base LFM2.5-1.2B-Instruct fue entrenado por Liquid AI con un pipeline de instruccion y alineamiento (SFT + preferencias) del que no se detallan en la informacion proporcionada el numero exacto de tokens ni la composicion del dataset.

Esta variante heretic aplica tecnicas de abliteration sobre el modelo base: se identifican las direcciones de activacion asociadas a la negativa a responder y se proyectan fuera de los pesos, de modo que el modelo pierde el comportamiento de rechazo sin reentrenar desde cero. El autor declara el proceso como "reproducible". No se especifica en la informacion disponible que capas se intervinieron, ni si hubo fine-tuning posterior de recuperacion. Los papers referenciados (arXiv:2406.11717 sobre LFM, arXiv:2510.18892 sobre LFM2 y arXiv:2511.23404) cubren la familia base, no necesariamente el proceso de abliteration.

## Capacidades

- Generacion de texto conversacional multi-turno en ocho idiomas.
- Razonamiento basico y respuesta a instrucciones (modelo Instruct).
- Generacion de codigo y explicaciones tecnicas a nivel de modelo pequeno.
- Matematicas simples y aritmetica de varios pasos (sin garantia de precision en problemas complejos).
- Respuestas sin rechazo por contenido: el abliteration elimina las negativas del alineamiento original.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para esta variante.
- Capacidades de agente multi-paso: no confirmadas; el modelo base esta orientado a conversacion, no a agentes.
- Capacidades multimodales (vision, audio): no disponibles; es un modelo exclusivamente de texto.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: permite estudiar que comportamientos emergen al eliminar las capas de rechazo, comparando respuestas con el modelo base en tareas controladas de red teaming.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa con tematicas adultas o controvertidas donde el modelo original rechazaria la peticion; util para autores que necesitan un asistente sin filtros editoriales.
- Despliegue en dispositivos de borde: con 1,17 mil millones de parametros y arquitectura LFM2, cabe en portatiles, Raspberry Pi de gama alta o moviles, permitiendo asistentes locales sin conexion.
- Prototipado rapido de chatbots: su bajo coste de inferencia permite iterar en local antes de escalar a modelos mayores; adecuado para pruebas de UX conversacional.
- Traduccion y asistencia multilingue ligera: cubre espanol, ingles, frances, aleman, chino, japones, coreano y arabe en tareas de resumen y reescritura.
- Educacion y tutoria offline: explicaciones de conceptos en entornos sin acceso a la nube, con la ventaja de que el contenido no sale del dispositivo.
- Analisis de sesgos: al comparar esta variante con el modelo base se pueden mapear los sesgos que el alineamiento original enmascaraba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de rechazo (tasa de negativas) en la model card proporcionada. Tampoco se dispone de comparaciones cuantitativas frente al modelo base LiquidAI/LFM2.5-1.2B-Instruct.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 2,3 GB solo para pesos, mas overhead de KV cache; en la practica unos 3-4 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,2-1,5 GB.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 0,7-1 GB (si se generan pesos GGUF, no incluidos en el repo).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (RTX 3050, RTX 4060, GTX 1660); en A100/H100 sobra capacidad y el modelo queda limitado por latencia de kernel.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas e incluso en iGPU con memoria unificada.
- Opciones de despliegue: transformers (formato nativo del repo), llama.cpp/Ollama solo si se convierten los pesos a GGUF (no incluidos), vLLM y TGI previsiblemente compatibles al ser safetensors estandar, aunque no confirmado en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el diseno LFM2 se espera un throughput alto en CPU, pero no hay cifras publicadas para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| richardyoung/LFM2.5-1.2B-Instruct-heretic | 1,17 B | no disponible | LFM1.0 (gated) | Variante abliterated del LFM2.5 |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,17 B | no disponible | LFM1.0 | Modelo base con alineamiento intacto |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32k (segun model card publica) | Apache 2.0 | Alternativa densa con contexto largo y licencia permisiva |
| Llama-3.2-1B-Instruct | 1,2 B | 128k (segun model card publica) | Llama 3.2 Community | Referencia de Meta para edge, con restricciones de uso |

La comparativa con Qwen y Llama se basa en datos publicos de sus model cards, no en evaluaciones de esta variante. La ventaja principal de la variante heretic frente a sus alternativas es la ausencia de rechazos; su desventaja, la licencia LFM1.0 y el acceso gated.

## Limitaciones y advertencias

- El abliteration puede degradar capacidades generales: es habitual perder precision en razonamiento y coherencia tras eliminar direcciones de activacion, aunque no hay mediciones publicadas para esta variante.
- Riesgo elevado de generar contenido danino, ilegal o sexualmente explicito sin filtro; no apto para produccion orientada al publico general sin moderacion externa.
- Riesgo de alucinacion alto por el tamano reducido del modelo (1,17 B) y por la posible perdida de calidad tras el abliteration.
- Sesgos conocidos: no documentados en la informacion disponible; el modelo base hereda los sesgos de su dataset de entrenamiento, y el abliteration puede exponerlos con mayor frecuencia.
- Limitaciones de contexto e idioma: la longitud de contexto no esta publicada; el soporte de los ocho idiomas es declarativo y la calidad en espanol, arabe o coreano puede ser inferior a la del ingles.
- Licencia LFM1.0: requiere revisar los terminos de Liquid AI antes de uso comercial; el acceso esta restringido (gated) y exige aceptar condiciones en Hugging Face.
- El autor es un tercero (richardyoung), no Liquid AI: no hay garantia de soporte, mantenimiento ni actualizaciones.
- No usar como sustituto de asesoramiento medico, legal o financiero: la falta de rechazos aumenta el riesgo de respuestas confiadas pero incorrectas en dominios sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/LFM2.5-1.2B-Instruct-heretic
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Paper LFM (arXiv:2406.11717): https://arxiv.org/abs/2406.11717
- Paper LFM2 (arXiv:2510.18892): https://arxiv.org/abs/2510.18892
- Paper adicional referenciado (arXiv:2511.23404): https://arxiv.org/abs/2511.23404
- Liquid AI: https://www.liquid.ai
