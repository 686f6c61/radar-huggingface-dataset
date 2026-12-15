# olenkadovb/ukrainian-school-math-gemma-ft01

## Resumen

`olenkadovb/ukrainian-school-math-gemma-ft01` es un adaptador QLoRA de ajuste supervisado (SFT) sobre el modelo base `google/gemma-3-4b-it`, orientado a la resolucion de problemas de matematicas escolares en ucraniano. Lo publica el usuario olenkadovb en Hugging Face y el repositorio ocupa 0,2 GB, lo que corresponde unicamente a los pesos del adaptador PEFT y no al modelo base completo.

El adaptador se entrena con 1127 ejemplos verificados por respuesta, generados por un modelo profesor Qwen3-4B y auditados manualmente en solo 13 casos. La motivacion es elevar la precision en tareas aritmeticas y de razonamiento escolar sobre el modelo base Gemma 3 de 4 mil millones de parametros, que ya obtiene un 80,89% de exactitud en el split de validacion fijo y pasa a un 96,34% con el adaptador y prompting de cadena de pensamiento.

Su relevancia practica es limitada pero clara: demuestra un flujo de trabajo reproducible de QLoRA sobre un modelo pequeno y abierto, con evaluacion exact-match sobre un split fijo de 382 ejemplos y una pipeline hibrida que combina el adaptador con uso de herramientas few-shot para redondeo, multiplicacion multidigito y divisibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA SFT) sobre transformer decoder-only `google/gemma-3-4b-it` |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento uso secuencia maxima de 1024 tokens |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Ucraniano (`uk`) segun la model card; el modelo base soporta multiples idiomas |
| Licencia | Gemma Terms of Use y Gemma Prohibited Use Policy |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-it` (revision `093f9f388b31de276ce2de164bdc2081324b9767`) mediante PEFT. El metodo es QLoRA SFT con cuantizacion 4-bit NF4, rango LoRA 16, alpha 32, dropout 0,05, tasa de aprendizaje 0,0001, 142 pasos de optimizador, acumulacion de gradiente 16, tamano de micro lote 1, longitud maxima de secuencia 1024 y semilla 42. No se especifica el numero de epocas ni el hardware de entrenamiento.

Los datos de entrenamiento son 1127 ejemplos verificados por respuesta generados por un profesor Qwen3-4B (revision `1cfa9a7208912126459214e8b04321603b3df60c`), sin ejemplos procedurales generados de forma independiente y sin aumento sintetico. Solo se usan identificadores del split de entrenamiento. La auditoria manual cubrio 13 ejemplos, no todo el razonamiento del profesor, lo que constituye una limitacion de calidad del dataset. No se documenta RLHF, DPO ni otras etapas de alineamiento adicionales.

## Capacidades

- Generacion de texto conversacional en ucraniano con la plantilla de chat original de Gemma.
- Resolucion de problemas de matematicas escolares mediante prompting de cadena de pensamiento (CoT).
- Razonamiento aritmetico: redondeo, multiplicacion multidigito y divisibilidad cuando se combina con uso de herramientas few-shot.
- Generacion de expresiones matematicas evaluables por un ejecutor AST restringido en la pipeline hibrida F11.
- Uso de herramientas (tool use) en modo few-shot dentro de la pipeline F11.
- Capacidades multilingues heredadas del modelo base Gemma 3, aunque el ajuste se orienta al ucraniano.
- No se documentan capacidades de vision, audio, agentes autonomos ni modo de razonamiento extendido mas alla del CoT por prompting.

## Casos de uso

- Tutoria de matematicas escolares en ucraniano: el adaptador responde a problemas de primaria y secundaria con CoT y alcanza un 96,34% de exactitud exact-match en el split de validacion, adecuado para un asistente educativo con revision humana.
- Generacion de ejercicios resueltos paso a paso: el modelo produce cadenas de razonamiento en ucraniano que pueden revisarse y publicarse como material didactico.
- Evaluacion automatica de respuestas numericas: combinado con el ejecutor AST restringido de la pipeline F11, permite validar expresiones aritmeticas generadas por el modelo antes de mostrarlas al usuario.
- Integracion en un chatbot educativo ligero: al ser un adaptador sobre un modelo de 4B, puede desplegarse en una unica GPU consumer con cuantizacion, sirviendo a un aula o a un producto de bajo coste.
- Investigacion sobre QLoRA en dominios acotados: el repositorio documenta configuracion, revisiones del modelo base y del profesor y un evaluador exact-match compartido, util como referencia reproducible.
- Prototipado de pipelines hibridas modelo-herramienta: el caso F11 muestra como enrutar ciertas habilidades (redondeo, multiplicacion, divisibilidad) a un ejecutor externo y mantener CoT para el resto.
- Filtrado previo de soluciones en plataformas de correccion: el modelo puede proponer una respuesta candidata que luego se contrasta con el ejecutor o con un corrector humano.

## Benchmarks y rendimiento

Evaluacion sobre un split de validacion fijo de 382 ejemplos con un evaluador exact-match V1 compartido:

| Configuracion | Correctas | Exactitud |
|---|---:|---:|
| Gemma base con prompting CoT | 309/382 | 80,89% |
| FT01 con prompting CoT | 368/382 | 96,34% |
| FT01 + uso de herramientas few-shot (F09b) | 374/382 | 97,91% |
| Pipeline hibrida final (F11) | 376/382 | 98,43% |

El resultado del 98,43% corresponde a la pipeline completa de inferencia (adaptador mas ejecutor AST restringido y logica de enrutamiento), no al adaptador por si solo. El ejecutor externo y el enrutamiento no estan incluidos en los pesos del adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo base de 4B en 4-bit se situa tipicamente en torno a 3-4 GB de pesos mas overhead de contexto, y en bf16/fp16 alrededor de 8-10 GB, aunque son estimaciones generales no publicadas por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU consumer: previsiblemente si en tarjetas con 8 GB o mas en cuantizacion de 4 bits, aunque no se documenta en la model card.
- Opciones de despliegue: Transformers con PEFT cargando la revision especifica del modelo base y aplicando la plantilla de chat original de Gemma. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el split | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `google/gemma-3-4b-it` (base) | 4B | No disponible | 80,89% exact-match con CoT | Gemma Terms of Use | Hugging Face |
| `olenkadovb/ukrainian-school-math-gemma-ft01` (adaptador) | Adaptador LoRA sobre 4B | No disponible | 96,34% con CoT; 98,43% en pipeline F11 | Gemma Terms of Use | Hugging Face |
| Qwen3-4B (profesor usado para generar datos) | 4B | No disponible | No disponible en la informacion proporcionada | No disponible | No disponible |

No se dispone de datos de benchmarks de otros adaptadores comparables de matematicas escolares en ucraniano en la informacion proporcionada.

## Limitaciones y advertencias

- La coincidencia de respuesta (exact-match) no demuestra correccion del razonamiento; el modelo puede acertar con pasos intermedios erroneos.
- La auditoria manual solo cubrio 13 ejemplos de los 1127 de entrenamiento, por lo que la calidad del razonamiento del profesor no esta verificada de forma exhaustiva.
- Posibles debilidades con formatos fraccionarios poco frecuentes y con similitud de plantillas en las respuestas.
- El entrenamiento se limita a 1127 ejemplos y a una longitud maxima de secuencia de 1024 tokens, lo que restringe problemas largos.
- El resultado del 98,43% depende de una pipeline externa (ejecutor AST y enrutamiento) que no forma parte del adaptador.
- Uso y redistribucion sujetos a Gemma Terms of Use y Gemma Prohibited Use Policy; es necesario revisar ambas para uso comercial.
- El adaptador requiere cargar la revision concreta del modelo base indicada; usar otra revision puede degradar el rendimiento.
- No se documentan sesgos especificos, pero el ajuste en un unico dominio e idioma puede reducir el rendimiento fuera del ambito de matematicas escolares en ucraniano.
- Riesgo de alucinacion inherente al modelo base; se recomienda validar las salidas numericas con el ejecutor o con revision humana.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/olenkadovb/ukrainian-school-math-gemma-ft01
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
