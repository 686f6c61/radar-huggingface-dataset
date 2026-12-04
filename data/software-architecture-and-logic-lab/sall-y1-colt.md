# Software-Architecture-and-Logic-Lab/Sall-y1-Colt

## Resumen

Sall-y1-Colt es un modelo de lenguaje conversacional compacto desarrollado por Software Architecture & Logic Lab, presentado como parte de la línea Sall-y de asistentes ligeros. Con 494 millones de parámetros (494.032.768 según los pesos en safetensors), se posiciona como un modelo de pequeno tamano pensado para ejecutarse en hardware modesto: portatiles con CPU, GPUs de 8 GB o incluso inferencia pura en CPU con cuantizacion. Su proposito no es competir en razonamiento complejo, sino ofrecer conversacion natural, small talk y ayuda basica en tareas cotidianas con un consumo de recursos minimo.

Arquitectonicamente es un transformer decoder-only de 24 capas y hidden size 896, con un vocabulario de 151.936 tokens y una longitud de contexto de 32.768 tokens. Los pesos completos en float16 ocupan menos de 1 GB, lo que lo hace especialmente atractivo para despliegues en el borde (edge) y prototipado rapido. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, modificacion y redistribucion.

Su relevancia actual radica en la demanda de asistentes ligeros y desplegables localmente sin dependencia de la nube. El modelo incorpora una alineacion explicita de identidad (reconoce a Software Architecture & Logic Lab como creador) y se ha afinado mediante LoRA sobre un dataset curado de conversacion e identidad. Es, en definitiva, un modelo de nicho para asistentes personales y pruebas de concepto, no para cargas de trabajo de alta exigencia factual o de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (24 capas, hidden size 896) |
| Parametros totales | 494.032.768 (494M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | float16 (pesos publicados); build GGUF disponible en el repositorio complementario `-GGUF` |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio complementario |

## Arquitectura y entrenamiento

Sall-y1-Colt es un transformer decoder-only de 24 capas con hidden size 896 y un vocabulario de 151.936 tokens. Los pesos se exportaron en float16 y el repositorio contiene los pesos standalone consolidados. El modelo parte de una base preentrenada (no especificada en la model card) sobre la que se aplico un ajuste fino supervisado mediante Low-Rank Adaptation (LoRA) con rango 16 y alpha 32, aplicado a los modulos `q_proj`, `k_proj`, `v_proj` y `o_proj`.

El entrenamiento consistio en 3 epocas con 288 pasos de optimizador, batch size 2 y acumulacion de gradientes de 4, con una perdida que descendio de 4,53 a 0,37. El dataset de ajuste se compone de ejemplos conversacionales e de identidad alineada, disenados para que el modelo reconozca a Software Architecture & Logic Lab como su creador y mantenga un tono de asistente coherente. No se documenta el numero total de tokens de entrenamiento ni la composicion detallada del dataset, ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable es la eficiencia: un modelo de menos de 500M de parametros con contexto de 32K tokens y plantilla de chat completa lista para `transformers`.

## Capacidades

- Generacion de texto conversacional: saludos, small talk, preguntas cotidianas y respuestas breves y claras.
- Alineacion de identidad: reconoce a Software Architecture & Logic Lab como su creador y desarrollador, y mantiene un tono de asistente consistente cuando se le pasa el system prompt recomendado.
- Ayuda ligera en tareas: consejos de estudio, brainstorming y reescritura de frases.
- Generacion de texto creativo corto: chistes y one-liners.
- Soporte de plantilla de chat y tokenizer completos, listos para `transformers`.
- Inferencia en CPU y en GPU de 8 GB, con build GGUF para Ollama.
- No soporta tool calling ni function calling (segun la model card).
- No soporta vision, audio ni memoria entre sesiones.
- No esta pensado para generacion de codigo a escala, recuperacion (RAG) ni documentos largos.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Asistente personal local en portatil: el modelo cabe en CPU con cuantizacion GGUF y puede gestionar conversaciones multi-turno de small talk y preguntas cotidianas sin conexion a la nube, gracias a su ventana de 32.768 tokens.
- Prototipado rapido de chatbots: al ser un modelo de 494M con plantilla de chat incluida, permite iterar en el diseno de flujos conversacionales en `transformers` con un coste de computo minimo antes de escalar a modelos mayores.
- Demos y pruebas de concepto en hardware de gama baja: su peso en float16 inferior a 1 GB permite desplegarlo en una unica GPU de 8 GB o en CPU, ideal para entornos de investigacion con recursos limitados.
- Generacion de contenido creativo corto: chistes, one-liners y reescritura de frases para aplicaciones de entretenimiento o asistentes de escritura ligera.
- Educacion y consejos de estudio: el modelo puede ofrecer sugerencias de estudio y explicaciones breves, adecuado para tutores simples que no requieran precision factual alta.
- Asistente de identidad de marca: integrado con el system prompt recomendado, sirve como interfaz conversacional que refuerza la identidad de Software Architecture & Logic Lab en demos y sitios web.
- Despliegue en el borde (edge): con Ollama y el build GGUF, puede ejecutarse en dispositivos con recursos limitados para tareas de conversacion basica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en float16 (pesos de 494M); menos de 1 GB con cuantizacion GGUF (tamano tipico de 4 bits en torno a 300-400 MB, no confirmado en la informacion disponible).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para float16; una RTX 4090 o A100 no son necesarias y quedarian infrautilizadas.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o menos; tambien en CPU.
- Opciones de despliegue: `transformers` (float16/float32), llama.cpp/Ollama mediante el repositorio complementario `-GGUF`; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sall-y1-Colt | 494M | 32.768 | Apache 2.0 | Hugging Face (transformers + GGUF) |
| Alternativas de ~500M | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card advierte explicitamente de que el modelo puede equivocarse, repetirse o ser inconsistente y no debe confiarse para precision factual.
- Sin memoria entre sesiones: no conserva contexto entre conversaciones.
- Sin tool use ni vision: no soporta llamadas a herramientas, recuperacion ni entrada multimodal.
- Limitacion idiomatica: solo entrenado en ingles; el rendimiento en castellano no esta garantizado.
- Sensibilidad a los parametros de muestreo: las respuestas varian con temperatura, top_p y penalizacion de repeticion; los valores por defecto de la model card son un punto de partida.
- No apto para codigo a escala, documentos largos ni hechos posteriores a su fecha de corte (no especificada).
- La model card incluye "high-stakes advice (medical, legal, financial)" en la seccion "What it is good at", lo que resulta contradictorio con sus propias limitaciones; no debe usarse para asesoramiento medico, legal o financiero.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion, pero conviene revisar las obligaciones de atribucion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validacion comunitaria practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/Software-Architecture-and-Logic-Lab/Sall-y1-Colt
- Repositorio GGUF complementario: https://huggingface.co/Software-Architecture-and-Logic-Lab/Sall-y1-Colt-GGUF
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
