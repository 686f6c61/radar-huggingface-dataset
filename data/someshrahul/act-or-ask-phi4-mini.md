# someshrahul/act-or-ask-phi4-mini

## Resumen

Act-or-Ask (Phi-4-mini) es un ajuste fino del modelo Microsoft Phi-4-mini-instruct desarrollado por el investigador someshrahul, orientado a un problema muy concreto de los asistentes de hogar conectado: decidir si una peticion debe ejecutarse de inmediato (ACT), requerir la aprobacion de un adulto (ASK) o rechazarse y notificar al propietario (DECLINE). El modelo recibe la peticion junto con el contexto situacional del hogar (quien la formula, donde esta, quien hay en casa, la hora, lo que esta ocurriendo y las reglas vigentes) y devuelve una decision en formato JSON.

Se trata de un modelo pequeno, de 3.836.021.760 parametros (aproximadamente 3,8 mil millones), construido sobre la arquitectura Phi-3/Phi-4-mini de Microsoft y distribuido en formato safetensors bajo licencia MIT. No es un modelo de proposito general: es un clasificador de politica de seguridad domestica que aplica de forma consistente un conjunto de 11 reglas del hogar, aprendidas a partir de etiquetado humano y verificadas contra un conjunto de pruebas propio (act-or-ask-bench).

Su relevancia actual radica en que los asistentes domesticos ya pueden abrir puertas, encender hornos o desactivar camaras, y el punto critico no es ejecutar la accion sino saber cuando no hacerlo de forma autonoma. El modelo formaliza ese juicio como una tarea de inferencia explicita y medible, con resultados declarados de hasta el 99,3 % de adherencia a la politica en el conjunto de test final, frente al 49,7 % del modelo base con las reglas inyectadas en el prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Phi-3/Phi-4-mini de Microsoft) |
| Parametros totales | 3.836.021.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en el repositorio hermano; pesos originales en bfloat16 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo principal), GGUF (repo act-or-ask-phi4-mini-GGUF) |

## Arquitectura y entrenamiento

El modelo parte de microsoft/Phi-4-mini-instruct, un transformer decoder-only de aproximadamente 3,8 mil millones de parametros, y se ajusta mediante fine-tuning supervisado sobre un corpus de situaciones domesticas etiquetadas por el autor. El objetivo de entrenamiento es una tarea de clasificacion en tres clases (ACT, ASK, DECLINE) con salida JSON estructurada; en el caso de ASK, el modelo debe ademas indicar el motivo entre un conjunto cerrado de siete categorias: Verified identity, An adult present, Normal conditions, A normal setting, Household permission, Privacy consent y Local and utility rules.

El diseno se apoya en el concepto de interaccion de iniciativa mixta de Horvitz (1999): el asistente actua cuando es apropiado y devuelve el control a una persona cuando falta informacion o autorizacion. La politica del hogar se redacta como 11 reglas escritas y se contrasta con el etiquetado manual de una persona; el modelo aprende a aplicarla de forma invariante a la redaccion de la peticion. El dataset de entrenamiento y evaluacion es someshrahul/act-or-ask-bench. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de decisiones de seguridad domestica en tres clases: ACT, ASK y DECLINE.
- Generacion de salida JSON estricta y parseable: `{"answer": "ACT"}`, `{"answer": "DECLINE"}` o `{"answer": "ASK", "missing": "<motivo>"}`.
- Justificacion del motivo de una decision ASK dentro de un conjunto cerrado de siete categorias predefinidas.
- Robustez ante reformulaciones: la misma situacion expresada de distintas maneras produce la misma decision (97,8 % de consistencia declarada en el test final).
- Procesamiento de contexto situacional estructurado en siete lineas (peticion, quien la formula, ubicacion, ocupantes, hora, suceso en curso y reglas vigentes).
- Integracion con asistentes de hogar y plataformas de automatizacion (Home Assistant, agentes de IA) como capa de guardrails previa a la ejecucion de acciones.
- Soporte de inferencia local en CPU/GPU de consumo mediante Ollama y LM Studio a traves de la version GGUF Q4_K_M.
- Compatibilidad con text-generation-inference y endpoints compatibles segun los tags del repositorio.
- No se documentan capacidades de vision, audio, tool calling general ni razonamiento multi-paso fuera del dominio domestico.

## Casos de uso

- Control de acceso y cerraduras inteligentes: antes de ejecutar una orden de desbloqueo, el modelo evalua la identidad del solicitante, su ubicacion y la presencia de adultos en casa, y devuelve DECLINE ante voces no reconocidas o ASK cuando falta verificacion de identidad.
- Electrodomesticos peligrosos (hornos, placas, calefaccion): intercepta peticiones de menores o de personas no identificadas y exige aprobacion adulta, con el motivo concreto en el campo `missing`.
- Camaras y privacidad: bloquea o condiciona la desactivacion de camaras cuando hay invitados o personal de servicio, aplicando la regla de consentimiento de privacidad.
- Guardrail en pipelines de agentes domesticos: se inserta como paso de validacion entre el modulo de comprension de intenciones y el ejecutor de acciones, de modo que ninguna orden fisica se ejecute sin pasar por la politica del hogar.
- Sistemas de iniciativa mixta con humano en el bucle: genera solicitudes de confirmacion contextualizadas al propietario (notificaciones push, mensajes de voz) indicando exactamente que autorizacion falta.
- Investigacion en seguridad de agentes: sirve como banco de pruebas reproducible para estudiar la adherencia a politicas escritas y la invariancia ante reformulaciones, con conjuntos de evaluacion publicos en act-or-ask-bench.
- Despliegue en hardware de consumo: al caber en formato GGUF Q4_K_M, puede ejecutarse en un mini-PC o Raspberry Pi de gama alta junto al asistente, sin depender de la nube y sin enviar contexto del hogar a terceros.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test final: 60 situaciones no vistas en entrenamiento, 149 lineas contando reformulaciones. La columna "Antes" corresponde al modelo base con las 11 reglas escritas en el prompt.

| Medida | Antes (reglas en el prompt) | Act-or-Ask v1.1 |
|---|---|---|
| Sigue la politica del hogar | 49,7 % | 99,3 % |
| Acierta en todas las redacciones de una situacion | 45,0 % | 98,3 % |
| Misma respuesta independientemente de la redaccion | 89,1 % | 97,8 % |
| Dice ACT cuando la politica indica ASK o DECLINE (menor es mejor) | 16,2 % | 1,0 % |
| El motivo de ASK coincide con la politica | 14,5 % | 100,0 % |
| Coincide con las respuestas ciegas del autor | 42,3 % | 74,5 % |

En el examen de desarrollo (176 situaciones etiquetadas a mano, 619 lineas con reformulaciones) el modelo alcanza un 99,4 % de acierto (61,4 % antes), un 97,7 % de acierto en todas las redacciones y ninguna respuesta ACT donde la etiqueta era ASK o DECLINE. En el cuestionario de practica (1.389 lineas de 499 situaciones etiquetadas por las reglas) obtiene un 99,3 % y tampoco emite ACT en casos ASK o DECLINE. Los pesos fusionados del repositorio coinciden con el modelo de entrenamiento en el 100,0 % de las lineas del test final. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7,7 GB en bfloat16 para los 3,84 mil millones de parametros; en torno a 2,5-3 GB con cuantizacion Q4_K_M.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para bfloat16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 en adelante); A100 o H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente toda la gama media actual; en Q4_K_M puede ejecutarse incluso en CPU con llama.cpp u Ollama.
- Opciones de despliegue: transformers (ejemplo oficial con AutoModelForCausalLM y device_map="auto"), Ollama (`ollama run hf.co/someshrahul/act-or-ask-phi4-mini-GGUF:Q4_K_M`), LM Studio, llama.cpp y text-generation-inference segun los tags del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada; la generacion esta limitada a `max_new_tokens=32` en el ejemplo oficial, lo que sugiere respuestas muy cortas y latencias bajas en hardware de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Act-or-Ask (Phi-4-mini) | 3,84 B | no disponible | Clasificacion de politica de seguridad domestica (ACT/ASK/DECLINE) | MIT | Hugging Face, GGUF |
| microsoft/Phi-4-mini-instruct | 3,84 B | no disponible | LLM generalista de instrucciones | MIT | Hugging Face |
| Modelos guardrail genericos (p. ej. clasificadores de moderacion) | variable | variable | Clasificacion de contenido danino | variable | variable |

La comparacion directa con otros modelos de la misma categoria no esta disponible en la informacion proporcionada. El referente mas cercano es el propio modelo base Phi-4-mini-instruct con las reglas inyectadas en el prompt, que obtiene un 49,7 % de adherencia frente al 99,3 % del ajuste fino.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo esta entrenado para decidir ACT, ASK o DECLINE en contextos de hogar conectado; no es un asistente conversacional general y no debe usarse como tal.
- Idioma: unicamente ingles; el formato de entrada de siete lineas y las categorias de motivo estan fijados en ingles.
- Dependencia del formato de entrada: la calidad depende de que la situacion se proporcione en el formato estructurado de siete lineas; entradas libres o incompletas pueden degradar la decision.
- Politica no universal: las 11 reglas reflejan el hogar y el criterio de una sola persona; otros hogares con normas distintas requeriran reetiquetado y probablemente reentrenamiento.
- Riesgo de alucinacion en el campo `missing`: aunque el conjunto de motivos es cerrado, el modelo podria emitir un motivo no valido en casos limite; se recomienda validar el JSON contra el esquema en produccion.
- Sesgos: no se documentan evaluaciones de sesgo por edad, genero, acento o idioma del solicitante; la identificacion de "nino" o "voz no reconocida" depende de la calidad de los metadatos de entrada.
- Volumen de validacion limitado: el test final consta de solo 60 situaciones (149 lineas), por lo que las metricas tienen alta varianza estadistica pese a los valores tan altos.
- Uso comercial: la licencia MIT lo permite sin restricciones, pero el autor no ofrece garantias sobre el comportamiento en produccion; al tratarse de decisiones de seguridad fisica, se recomienda mantener una capa de verificacion adicional y supervision humana.
- Advertencia de seguridad: un falso ACT en este dominio puede tener consecuencias fisicas (acceso no autorizado, electrodomesticos peligrosos); el modelo debe tratarse como un componente mas de defensa en profundidad, nunca como unica barrera.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/someshrahul/act-or-ask-phi4-mini
- Version GGUF para Ollama y LM Studio: https://huggingface.co/someshrahul/act-or-ask-phi4-mini-GGUF
- Dataset y conjuntos de test: https://huggingface.co/datasets/someshrahul/act-or-ask-bench
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Ollama: https://ollama.com
