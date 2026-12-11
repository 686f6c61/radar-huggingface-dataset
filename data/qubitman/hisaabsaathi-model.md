# QubitMan/hisaabsaathi-model

## Resumen

HisaabSaathi es un modelo de lenguaje derivado de Qwen/Qwen3-0.6B, afinado mediante LoRA por Acxelin Labs (publicado bajo el usuario QubitMan) para una aplicación concreta: un libro de cuentas por voz sin conexión destinado a trabajadores con salario diario en India. El modelo no pretende ser un asistente general, sino resolver dos tareas de extracción y clasificación semántica dentro de una app Android que realiza todas las operaciones aritméticas por su cuenta.

La primera tarea consiste en etiquetar los números que aparecen en una frase dictada por el trabajador (horas, piezas, tarifa, salario, cobrado, anticipo, gasto u otro). La segunda clasifica frases que las reglas de la aplicación no han sabido interpretar, decidiendo si constituyen una pregunta sobre los registros del trabajador y a qué periodo se refieren. La app responde con sus propios totales, de modo que el modelo nunca genera cifras.

Técnicamente es un transformer decoder de 0,6 mil millones de parámetros, cuantizado a 8 bits y convertido al formato LiteRT-LM para ejecución en CPU de dispositivos Android. El repositorio incluye además un modelo de reconocimiento de voz en inglés (NVIDIA Parakeet TDT-CTC 110M en ONNX int8). Su relevancia radica en el despliegue totalmente on-device, multilingüe (hindi, odia, telugu, kannada, tamil e inglés) y con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (derivado de Qwen3-0.6B) con fine-tune LoRA fusionado |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (LiteRT-LM); el modelo base admite otras cuantizaciones no documentadas en esta ficha |
| Idiomas soportados | Hindi (hi), odia (or), telugu (te), kannada (kn), tamil (ta), inglés (en) |
| Licencia | Apache-2.0 (modelo de comprensión); CC-BY-4.0 (modelo de voz inglés) |
| Formato de pesos | LiteRT-LM (.litertlm) para el modelo de comprensión; ONNX int8 para el modelo de voz |
| Tamano del repositorio | 9,8 GB |
| Tamano del artefacto principal | 616.873.984 bytes (hisaabsaathi-qwen3-ft-q8.litertlm) |
| Runtime | Google LiteRT-LM (Android), CPU |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder denso de 0,6 mil millones de parámetros con licencia Apache-2.0. Sobre esa base se aplicó un fine-tune LoRA en las dos tareas descritas (etiquetado de números y clasificación de preguntas), en los seis idiomas indicados. Posteriormente se fusionaron los pesos del adaptador y el conjunto se convirtió a 8 bits con la herramienta litert-torch, generando un artefacto LiteRT-LM ejecutable en CPU de Android.

La plantilla de chat empleada es la de Qwen3, con el modo de razonamiento desactivado (etiquetas think deshabilitadas) y sin turno de sistema. El autor indica que el modelo se seleccionó tras comparar Qwen3-0.6B, Gemma 3 1B y Qwen2.5-0.5B, entrenados de forma idéntica sobre los mismos datos. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; la información disponible solo describe el proceso de fine-tune supervisado con LoRA.

## Capacidades

- Clasificación de números en una frase dictada: asigna a cada cifra una etiqueta entre horas, piezas, tarifa, salario, cobrado, anticipo, gasto u otro.
- Detección de preguntas sobre los registros del trabajador y del periodo al que se refieren, para que la app responda con sus totales.
- Comprensión multilingüe en hindi, odia, telugu, kannada, tamil e inglés.
- Ejecución totalmente offline en dispositivo (on-device), sin llamadas a servicios externos.
- Funcionamiento con salida de reconocimiento de voz real (speech-to-text), no solo con texto limpio.
- No realiza aritmética: el cálculo lo asume la aplicación, lo que reduce el riesgo de errores numéricos.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio nativo en el modelo de comprensión.

## Casos de uso

- Libro de cuentas por voz para trabajadores con salario diario: el trabajador dicta una frase como las horas trabajadas y la tarifa, y el modelo etiqueta cada número para que la app registre el asiento correctamente.
- Registro de jornales en zonas con conectividad limitada: al ejecutarse en CPU de Android sin red, permite usar la app en obras y campos donde no hay datos móviles.
- Extracción de entidades numéricas en asistentes de voz multilingües: el etiquetado de cifras según su rol semántico es reutilizable en otras apps de finanzas personales para poblaciones que hablan varios idiomas.
- Atención de consultas sobre registros: cuando el trabajador pregunta por lo cobrado en un periodo, el modelo clasifica la pregunta y su periodo, y la app responde con los totales calculados.
- Filtrado previo en pipelines de voz a texto: integrar el modelo tras un reconocedor de voz para depurar frases ambiguas antes de escribir en la base de datos local.
- Prototipado de asistentes on-device de bajo coste: sirve como referencia de cómo convertir un modelo de 0,6 B a LiteRT-LM de 8 bits y desplegarlo en Android para tareas de clasificación acotadas.
- Aplicaciones de inclusión financiera: el enfoque de etiquetado y consulta puede adaptarse a microcréditos o cooperativas que necesiten registrar transacciones dictadas por voz.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor, que compara tres modelos afinados de forma idéntica sobre oraciones no usadas en entrenamiento.

| Modelo | Oraciones retenidas etiquetadas correctamente | Preguntas detectadas (de 147, con reglas de la app) | Tiempo por respuesta (PC) |
|---|---|---|---|
| Qwen3-0.6B (este modelo) | 140 / 140 | 118 | 1,0 s |
| Gemma 3 1B | 127 / 140 | 100 | 1,3 s |
| Qwen2.5-0.5B | 127 / 140 | 54 (solo las reglas) | 0,8 s |

Tras la conversión a 8 bits, el modelo etiqueta correctamente 138 de 140 oraciones y tarda aproximadamente 1,1 s por respuesta en PC. Con salida real de reconocimiento de voz, 100 de 168 entradas habladas resultaron completamente correctas con las reglas de la app, frente a 95 usando solo las reglas. El autor indica que ningún modelo confundió una oración ordinaria con una pregunta. No se publican resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El artefacto principal ocupa unos 617 MB en formato LiteRT-LM de 8 bits, de modo que la inferencia en dispositivo requiere un espacio de memoria del orden de 1 GB o menos en CPU.
- Diseñado para ejecutarse en CPU de Android mediante Google LiteRT-LM; no requiere GPU dedicada.
- El modelo base Qwen3-0.6B puede ejecutarse en GPUs de consumo (por ejemplo, RTX 3060 o superiores) si se convierte a otros formatos, aunque esta conversión no está documentada en la ficha.
- Opciones de despliegue documentadas: LiteRT-LM en Android. El modelo base admite otros runtimes como llama.cpp, Ollama o vLLM, pero no se proporcionan artefactos para ellos en este repositorio.
- Latencia medida: aproximadamente 1,0 s por respuesta en PC con el modelo de 8 bits (1,1 s tras conversión); no se documenta throughput ni latencia en dispositivos Android concretos.
- El modelo de voz inglés (Parakeet TDT-CTC 110M, ONNX int8) está pensado para sherpa-onnx y es independiente del modelo de comprensión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HisaabSaathi (Qwen3-0.6B fine-tune) | 0,6 B | No disponible | 140/140 etiquetadas; 118 preguntas detectadas | Apache-2.0 | Hugging Face, formato LiteRT-LM |
| Gemma 3 1B (fine-tune equivalente) | 1 B | No disponible | 127/140; 100 preguntas | Gemma license | Pesos públicos; fine-tune no publicado |
| Qwen2.5-0.5B (fine-tune equivalente) | 0,5 B | No disponible | 127/140; 54 preguntas (solo reglas) | Apache-2.0 | Pesos públicos; fine-tune no publicado |
| Qwen3-0.6B (base) | 0,6 B | No disponible | No evaluado en esta tarea sin fine-tune | Apache-2.0 | Hugging Face |

La comparativa se limita a los tres modelos que el autor evaluó con el mismo procedimiento. No se dispone de datos frente a otros modelos de clasificación de entidades o de preguntas.

## Limitaciones y advertencias

- El modelo está especializado en dos tareas muy acotadas; no es un asistente conversacional general y su uso fuera de ese dominio no está validado.
- No realiza cálculos aritméticos: cualquier cifra debe ser calculada por la aplicación que lo integra.
- La longitud de contexto no está documentada, lo que dificulta planificar entradas largas o conversaciones multi-turno.
- El rendimiento se midió sobre 140 oraciones retenidas y 168 entradas de voz; el tamaño reducido de la evaluación limita la confianza en la generalización a otros acentos, dialectos o ruido de fondo.
- Riesgo de alucinación en la clasificación: una etiqueta incorrecta de un número puede producir un asiento contable erróneo si la app no valida los resultados.
- Sesgos potenciales derivados de los datos de entrenamiento (no publicados) y de la cobertura idiomática limitada a seis lenguas de India.
- La licencia Apache-2.0 permite uso comercial, pero el modelo de voz incluido mantiene CC-BY-4.0, que exige atribución.
- El repositorio ocupa 9,8 GB, aunque el artefacto de comprensión es de unos 617 MB; conviene revisar los archivos antes de descargar.
- No se documentan medidas de seguridad, filtros de contenido ni evaluación de sesgos; para producción conviene añadir validación en la app.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QubitMan/hisaabsaathi-model
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo de voz NVIDIA Parakeet TDT-CTC 110M (referencia del autor): no disponible enlace directo en la información proporcionada
- Google LiteRT-LM: no disponible enlace directo en la información proporcionada
- Repositorio o blog de Acxelin Labs: no disponible en la información proporcionada
