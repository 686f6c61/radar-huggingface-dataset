# w0ne23/kanana-2-3b-alkong-yakkong-lora-r32

## Resumen

kanana-2-3b-alkong-yakkong-lora-r32 es un adaptador LoRA (QLoRA de 4 bits) entrenado por el equipo Alkong-Yakkong (usuario w0ne23) sobre el modelo base kakaocorp/kanana-2-3b-instruct, un transformer de 3.000 millones de parametros desarrollado por Kakao Corp. El adaptador esta especializado en seguridad de medicacion en coreano: recibe una pregunta sobre farmacos junto con el texto literal de una regla DUR (servicio coreano de uso seguro de medicamentos) y genera una respuesta que explica si existe contraindicacion, el motivo y las condiciones de aplicacion.

El modelo resuelve un problema acotado pero critico: la interpretacion de reglas de contraindicacion farmacologica (combinacion de farmacos, embarazo y grupos de edad especificos) a partir de evidencia documental, con instruccion explicita de abstenerse y pedir informacion adicional cuando la evidencia es insuficiente. No recupera reglas DUR por si mismo; el texto de evidencia debe suministrarse en la entrada.

Es relevante como ejemplo de adaptacion eficiente (5,4 millones de parametros entrenables, 1,7 % del total, 14 minutos en una RTX 4090) que logra mejoras sustanciales en faithfulness (de 0,408 a 0,923) y en abstención ante informacion insuficiente (de 20/29 a 28/29) frente al modelo base. Su uso previsto es investigacion y educacion, no consejo medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only kanana-2-3b-instruct |
| Parametros totales | 5.400.000 entrenables en el adaptador (1,7 % del modelo base); modelo base de 3.000 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (longitud maxima de entrenamiento: 1024 tokens) |
| Tipos de cuantizacion | base cargado en 4 bits NF4 (BitsAndBytes) durante entrenamiento e inferencia; adaptador en safetensors |
| Idiomas soportados | coreano (ko) |
| Licencia | kanana-open-license (Kanana Open License Agreement, Kakao Corp.) |
| Formato de pesos | safetensors (adapter_model.safetensors, adapter_config.json) |
| Rango LoRA | r = 32, alpha = 64, dropout = 0,05 |
| Modulos adaptados | q/k/v/o_proj, gate/up/down_proj |
| Tamano del repositorio | 0,2 GB |
| Revision del modelo base | 6a5d7889964c4c590299d16e309eabab1f73f8a9 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre kanana-2-3b-instruct mediante QLoRA con cuantizacion NF4 de 4 bits y dtype de computo bfloat16. Los modulos LoRA cubren las proyecciones de atencion (query, key, value, output) y las de la MLP (gate, up, down), con rango 32 y alpha 64. El entrenamiento uso una tasa de aprendizaje de 1e-4 con scheduler coseno, calentamiento del 5 %, batch efectivo de 8 (batch 1 con acumulacion de 8), longitud maxima de 1024 tokens y semilla 42. Se ejecuto un maximo de 10 epocas con parada temprana por validation loss (patience 2); el proceso se detuvo en la epoca 3 y se conservo el checkpoint de la epoca 1, el de menor perdida de validacion.

Los datos de entrenamiento son pares de pregunta-respuesta construidos a partir de reglas de contraindicacion de datos publicos DUR: 800 ejemplos de entrenamiento, 100 de validacion y 100 de prueba. Cada ejemplo incluye la pregunta en coreano y el texto literal de la regla DUR como evidencia. El dataset no se publica en el repositorio. Segun el autor, se compararon Kanana-2-3B y Qwen3.5-2B con rangos r8, r16 y r32, seleccionando esta combinacion por resultados de validacion. No se menciona RLHF ni DPO; el ajuste es supervisado sobre el modelo instruct ya alineado.

## Capacidades

- Generacion de texto en coreano orientada a explicar contraindicaciones farmacologicas a partir de evidencia documental.
- Razonamiento sobre tres tipos de reglas DUR: contraindicacion por combinacion de farmacos, contraindicacion en embarazo y contraindicacion por grupo de edad especifico.
- Justificacion estructurada: indica si hay contraindicacion, el motivo y las condiciones o excepciones de aplicacion.
- Abstraccion calibrada: cuando la evidencia o los datos son insuficientes, pospone el juicio y solicita la informacion faltante (28 de 29 casos en el conjunto de prueba).
- Formato de entrada controlado: JSON con los campos `question` y `evidence`, procesado mediante la plantilla de chat del modelo base.
- No incluye recuperacion de reglas DUR: la evidencia debe aportarse externamente.
- No dispone de tool calling, capacidades de agente, vision ni audio documentadas.
- Multilingue limitado al coreano.

## Casos de uso

- Asistencia farmaceutica en mostrador: el farmaceutico introduce la pregunta del paciente y el texto de la regla DUR consultada, y el adaptador devuelve una explicacion en coreano de la contraindicacion con sus condiciones, agilizando la verificacion.
- Formacion de personal sanitario: generacion de explicaciones razonadas sobre por que un farmaco esta contraindicado en embarazo o en un rango de edad, usando el texto normativo como material de practica.
- Validacion de sistemas de recuperacion DUR: el adaptador puede emplearse como componente de explicacion en una arquitectura RAG donde un recuperador externo obtiene la regla y el modelo la interpreta; su capacidad de abstenerse senala fallos del recuperador.
- Revision de calidad de respuestas medicas: comparar la salida del adaptador con la del modelo base para detectar respuestas que afirman contraindicaciones sin respaldo en la evidencia.
- Investigacion en calibracion y abstención: el comportamiento de posponer el juicio ante evidencia insuficiente (96,5 % de exito en prueba) lo convierte en un banco de pruebas para estudiar alineacion con evidencia en dominios de alto riesgo.
- Prototipado de asistentes clinicos en coreano: integracion en demos de conversacion multi-turno sobre seguridad de medicacion, con la advertencia de que no sustituye el criterio de un profesional.
- Generacion de material divulgativo controlado: redaccion de fichas explicativas sobre interacciones y contraindicaciones a partir de textos regulatorios, siempre con revision humana.

## Benchmarks y rendimiento

Evaluacion sobre 100 preguntas de prueba, generacion greedy con maximo de 256 tokens:

| Metrica | Modelo base | Adaptador |
|---|---|---|
| ROUGE-L | 0,040 | 0,502 |
| BERTScore F1 | 0,635 | 0,853 |
| Faithfulness | 0,408 | 0,923 |
| Abstención correcta (casos insuficientes) | 20 / 29 | 28 / 29 |

La metrica de faithfulness fue asignada por un modelo juez (Qwen3.5-4B) que contrasta cada afirmacion de la respuesta con el texto de evidencia. Los resultados corresponden a una unica ejecucion con semilla 42. No se han publicado comparaciones con otros adaptadores o modelos en la informacion disponible.

## Requisitos de hardware

- VRAM en inferencia: el autor reporta un maximo de 4,9 GB de GPU durante el entrenamiento con QLoRA de 4 bits; la inferencia con la misma configuracion (base en NF4, computo bfloat16) cabe en ese orden de magnitud.
- GPU recomendadas: RTX 4090 (usada en el entrenamiento, 14 minutos), asi como A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM al cargar el base en 4 bits; en fp16 el base de 3.000 millones requiere aproximadamente 6 GB solo para pesos, mas cache KV.
- Opciones de despliegue: transformers con BitsAndBytes y PEFT (procedimiento documentado por el autor); vLLM y TGI requieren fusionar el adaptador con el modelo base (merge) o soporte de adaptadores LoRA; llama.cpp y Ollama requeririan conversion a GGUF del modelo fusionado.
- Latencia y throughput: no disponibles. El entrenamiento completo consumio aproximadamente 14 minutos en una RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-3b-alkong-yakkong-lora-r32 | 3.000 M base + 5,4 M adaptador | no disponible (entrenado a 1024) | Explicacion de reglas DUR en coreano | kanana-open-license (uso comercial con licencia aparte de Kakao) | Hugging Face, 0 descargas |
| kakaocorp/kanana-2-3b-instruct | 3.000 M | no disponible | Modelo instruct generalista en coreano | kanana-open-license | Hugging Face (modelo base) |
| Qwen3.5-2B (variantes r8/r16/r32 probadas por el autor) | 2.000 M | no disponible | Modelo generalista multilingue | no disponible en esta ficha | Hugging Face |

El autor indica que comparo Kanana-2-3B y Qwen3.5-2B con rangos r8, r16 y r32 y eligio esta combinacion por validation loss, pero no se publican los resultados desglosados de esa comparacion.

## Limitaciones y advertencias

- Ambito restringido: solo cubre contraindicaciones por combinacion, embarazo y grupo de edad; no aborda otras categorias DUR ni recupera reglas por si mismo.
- Sin evidencia no hay respuesta fiable: si se introduce solo la pregunta sin el texto DUR, no cabe esperar respuestas correctas.
- Errores con evidencia compleja: cuando el texto mezcla varias formas farmaceuticas (oral, topica) o varias condiciones, puede arrastrar contenido de otra forma o omitir condiciones como "final del embarazo".
- Evaluacion limitada: una unica ejecucion con semilla 42 y juicio automatico mediante un modelo, que puede diferir del criterio humano.
- Riesgo de alucinacion: aunque la faithfulness medida es alta (0,923), el modelo sigue siendo generativo y puede formular afirmaciones no respaldadas por la evidencia en entradas fuera de distribucion.
- Uso previsto investigador y educativo: no sustituye consejo ni diagnostico medico; la decision de tomar un farmaco debe consultarse con un medico o farmaceutico.
- Licencia: es una obra derivada sujeta a la Kanana Open License Agreement. El uso comercial descrito en la clausula 4.1 (API o nube para terceros, soluciones SI u on-premise empaquetadas, productos on-device) requiere licencia comercial separada de Kakao. Los redistribuidores deben respetar la clausula 2.2 y notificar las restricciones.
- Idiomas: solo coreano; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/w0ne23/kanana-2-3b-alkong-yakkong-lora-r32
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Codigo y registro de experimentos: https://github.com/DoMaBaem/alkong-yakkong
- Licencia Kanana Open License Agreement: incluida como archivo LICENSE en el repositorio del adaptador
- Aviso legal: incluido como archivo NOTICE en el repositorio del adaptador
