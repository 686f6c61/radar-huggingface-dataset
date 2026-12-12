# Thelivu/Thelivu-750M-Answering

## Resumen

Thelivu-750M-Answering es un adaptador LoRA de rango 16 (18,29 M de parametros entrenables, fichero de 73 MB) que se monta sobre el modelo base Thelivu-750M, un encoder-decoder de 752 M de parametros. Lo desarrolla Saravanan Arjuna Ravi bajo el proyecto Thelivu y resuelve un problema muy concreto dentro de un pipeline RAG: la fase de respuesta. El adaptador recibe una pregunta, opcionalmente el historial de una conversacion y hasta 2.048 tokens de pasajes recuperados, y genera una respuesta de hasta 512 tokens en la que cada frase lleva una cita `[n]` que apunta al pasaje del que procede.

Su interes practico esta en que no es un modelo de chat ni de conocimiento general: esta especializado en responder exclusivamente a partir de los documentos que se le entregan, combinar informacion de varios pasajes, redactar procedimientos como pasos numerados y declinar responder cuando los pasajes no contienen la respuesta. Ese comportamiento de abstenerse ("I don't know") es una de sus caracteristicas diferenciales, con una tasa de rechazo del 79% en preguntas no respondibles y solo un 2,8% de rechazos erroneos en preguntas que si lo eran.

El modelo esta pensado para asistentes de ayuda y documentacion, con un enfoque de despliegue ligero: existe una variante ONNX en int8 que ejecuta todo el pipeline en el navegador del usuario, sin enviar texto a ningun servidor, a unos 10 segundos por respuesta en la CPU de un portatil. Es, por tanto, una pieza de infraestructura RAG mas que un modelo de proposito general, y debe evaluarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (modelo base) con adaptador LoRA de rango 16 |
| Parametros totales | 752 M (modelo base); 18,29 M entrenables en el adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens de entrada (pregunta + historial + pasajes); salida de hasta 512 tokens |
| Tipos de cuantizacion | int8 (variante ONNX para navegador); no se documentan otras |
| Idiomas soportados | Ingles unicamente |
| Licencia | Adaptador: CC BY-SA 4.0; el modelo base tiene su propia licencia |
| Formato de pesos | `adapter.safetensors` + `adapter_config.json` en formato propio de Thelivu (no PEFT); ONNX int8 para el base |

## Arquitectura y entrenamiento

El adaptador se monta sobre Thelivu-750M, un transformer encoder-decoder de 752 M de parametros, y es un LoRA de rango 16 con 18,29 M de parametros entrenables. Usa el formato de adaptador propio de Thelivu, que verifica una huella (fingerprint) de los pesos del base y solo carga sobre Thelivu-750M, por lo que no es portable a otros modelos ni compatible con PEFT. Los pesos ocupan 73 MB, lo que refleja que solo se distribuye el delta del adaptador, no el modelo completo.

El entrenamiento se realizo en tres etapas incrementales: primero respuestas cortas ancladas con citas y rechazos sobre datos publicos de comprension lectora y QA multi-salto; despues respuestas de formato largo escritas por personas sobre pasajes de Q&A tecnico; y finalmente preguntas multi-pasaje, procedimientos, tablas de configuracion y preguntas de seguimiento sobre documentacion de producto publica y dialogos de help-desk. Cada etapa revisita los datos anteriores para conservar las habilidades previas, y todas las respuestas pasaron comprobaciones automaticas: validez y soporte de cada cita, respondibilidad de la pregunta desde los pasajes y orden correcto de los pasos respecto a la pagina. Todas las fuentes de datos permiten uso comercial. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de respuestas ancladas a pasajes recuperados, con cita `[n]` al final de cada frase o paso.
- Combinacion de informacion de entre dos y cinco pasajes de un mismo documento, incluyendo procedimientos cuyos pasos continuan de un pasaje al siguiente.
- Redaccion de procedimientos como pasos numerados, respetando el orden de la pagina de origen.
- Seguimiento de conversaciones multi-turno mediante historial opcional en formato `user: ...` / `assistant: ...`.
- Abstenerse explicitamente ("I don't know") cuando los pasajes no contienen la respuesta.
- Manejo de tablas de configuracion y ajustes con su ambito de aplicacion.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso autonomo (no documentado).
- Soporte multilingue limitado al ingles.
- No dispone de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Centros de ayuda y documentacion de producto: el modelo responde preguntas de usuarios combinando varios pasajes de los articulos recuperados y cita la fuente de cada afirmacion, lo que permite al usuario verificar la respuesta.
- Asistentes de conocimiento interno autohospedados: desplegado junto a Thelivu-750M-Embedding para la fase de recuperacion, ambos adaptadores comparten un unico modelo base, lo que simplifica la infraestructura y reduce el consumo de memoria.
- Asistentes en el navegador con privacidad estricta: con la variante ONNX int8, todo el pipeline RAG se ejecuta en el dispositivo del usuario en unos 10 segundos por respuesta en CPU de portatil, sin que ningun texto salga de la maquina; adecuado para entornos sanitarios, legales o corporativos con requisitos de residencia de datos.
- Generacion de guias paso a paso a partir de manuales: el adaptador convierte procedimientos dispersos en varios pasajes en listas de pasos numerados en el orden correcto de la pagina.
- Respuestas sobre politicas y normativa interna: el modelo cita el pasaje exacto de la politica que respalda cada frase, lo que facilita la trazabilidad en auditorias.
- Preguntas de seguimiento en conversaciones de soporte: con el historial inyectado en la entrada, el modelo resuelve referencias a turnos anteriores sin necesidad de reescribir la pregunta.
- Filtrado de preguntas fuera de alcance: la tasa de rechazo del 79% en preguntas no respondibles permite derivar a un humano o a otra fuente los casos que la base documental no cubre, reduciendo alucinaciones en produccion.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Mejora vs. version anterior en preguntas de documentacion (held-out) | Gana 66%, pierde 10% (comparacion por pares, ambos ordenes) |
| Mejora vs. version anterior en preguntas de administracion de software (held-out) | Gana 58%, pierde 13% |
| Precisicion de citas (cita apunta a pasaje que soporta la frase) | 89,5% |
| Frases de respuesta soportadas por los pasajes | 92,6% |
| Rechazo correcto de preguntas no respondibles | 79% |
| Rechazo erroneo de preguntas respondibles | 2,8% |
| Latencia en navegador (ONNX int8, CPU de portatil) | ~10 s por respuesta |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 752 M de parametros en fp16 ocupa aproximadamente 1,5 GB, mas el adaptador de 73 MB; en int8 el base baja a unos 750 MB. Cifras orientativas calculadas a partir del numero de parametros, no publicadas por el autor.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; una RTX 3060, RTX 4060 o superior permite inferencia comoda. En entornos de servidor, una T4 o L4 son mas que suficientes; A100 y H100 no aportan ventaja a este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada de los ultimos anos, e incluso en CPU para la variante int8.
- Opciones de despliegue: runtime propio de Thelivu (formato de adaptador no PEFT); variante ONNX int8 para navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 10 segundos por respuesta en la CPU de un portatil con ONNX int8; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thelivu-750M-Answering | 752 M base + 18,29 M adaptador | 2.048 tokens entrada / 512 salida | QA anclada con citas sobre pasajes RAG | CC BY-SA 4.0 (adaptador) | Hugging Face, runtime propio |
| FLAN-T5-base | 250 M | 512 tokens | Instrucciones generales, sin citas | Apache 2.0 | Hugging Face, PEFT, vLLM |
| BART-large | 400 M | 1.024 tokens | Sumarizacion y generacion | MIT | Hugging Face, amplio ecosistema |

La comparacion con modelos encoder-decoder genericos es solo orientativa: ninguno de los alternativos ofrece de forma nativa citas por frase ni absteccion calibrada, que son las funciones centrales de este adaptador. No se dispone de benchmarks comunes para establecer una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Solo responde en ingles; no admite otros idiomas.
- No es un modelo de chat ni de conocimiento general: sin pasajes recuperados no debe usarse, y su comportamiento fuera de ese regimen no esta garantizado.
- El adaptador usa un formato propietario de Thelivu con verificacion de huella del base; no es compatible con PEFT ni con otras herramientas del ecosistema Hugging Face, lo que limita la portabilidad.
- El modelo base tiene su propia licencia, distinta de la CC BY-SA 4.0 del adaptador; es necesario revisarla antes de un uso comercial.
- La licencia CC BY-SA 4.0 del adaptador impone compartir bajo la misma licencia las obras derivadas.
- Riesgo de alucinacion residual: aunque el 92,6% de las frases estan soportadas por los pasajes, queda un margen de frases no respaldadas y de citas incorrectas (10,5%).
- No debe usarse para decisiones con coste legal, medico, financiero o de seguridad sin revision humana de los pasajes citados, segun indica el propio autor.
- La ventana de 2.048 tokens limita el numero y la longitud de los pasajes que se pueden inyectar; documentos largos requieren troceado y seleccion cuidadosa por parte del recuperador.
- No se documentan sesgos especificos, pero al entrenarse sobre documentacion de producto publica puede heredar sesgos de ese corpus.
- El rendimiento de ~10 s por respuesta en navegador puede ser limitante para interacciones de alta frecuencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thelivu/Thelivu-750M-Answering
- Modelo base: https://huggingface.co/Thelivu/Thelivu-750M
- Adaptador de embeddings: https://huggingface.co/Thelivu/Thelivu-750M-Embedding
- Repositorio GitHub: https://github.com/saravanan-a-r/Thelivu
- Licencia: https://huggingface.co/Thelivu/Thelivu-750M-Answering/blob/main/LICENSE
- Perfil del autor: https://www.linkedin.com/in/saravanan-a-r/
