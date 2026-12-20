# sripathi-yadav/sprichst-tutor-gemma4-gguf

## Resumen

Sprichst German tutor (Gemma 4, GGUF) es un modelo afinado para tutorizacion de aleman como lengua extranjera, desarrollado por el usuario de Hugging Face sripathi-yadav como parte de la aplicacion Sprichst. Se construye sobre Gemma 4 E2B IT de Google mediante un ajuste LoRA (QLoRA) fusionado al 50 % de fuerza, y se distribuye como un unico archivo GGUF cuantizado en Q4_K_M para su ejecucion con llama.cpp en dispositivos moviles.

El modelo resuelve una tarea muy concreta: responder en JSON segun el esquema que exige la app, corrigiendo los errores reales del estudiante, manteniendo una conversacion breve en aleman sencillo y formulando una pregunta de seguimiento. Es relevante para desarrolladores de aplicaciones de aprendizaje de idiomas que necesitan un tutor local con requisitos de memoria muy bajos (6-8 GB) en telefonos que no pueden ejecutar modelos de mayor tamano.

La ficha se basa en la informacion disponible en la model card; muchos datos tecnicos del modelo base (arquitectura exacta, contexto, parametros) no estan detallados y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, segun el modelo base; detalles no disponibles) |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (un unico archivo de 3,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E2B IT de Google (licencia Apache 2.0) y se ajusta con QLoRA de rango 16 y alpha 16, aplicado a las capas de lenguaje, durante 2 epocas y entrenando solo sobre las respuestas. El adaptador resultante se fusiona con el modelo base al 0,5 de fuerza, lo que suaviza el efecto del ajuste y reduce el riesgo de sobreajuste a los datos del curso. La model card menciona tambien Gemma 4 E4B IT como modelo base en los metadatos, aunque la tabla de archivos solo lista el E2B.

Los datos de entrenamiento combinan oraciones del curso Sprichst (dejadas intactas o con un error inyectado y su correccion conocida), pares de oraciones del curso para traduccion, conversaciones de tutor y escenas de rol escritas a mano, y oraciones reales de aprendices procedentes del corpus MERLIN. No se indican el numero total de tokens ni detalles sobre tecnicas de alineacion adicionales (RLHF, DPO) mas alla del ajuste supervisado descrito.

## Capacidades

- Chat de tutor y escenas de rol: corrige el mensaje del aprendiz, responde brevemente en aleman sencillo y plantea una pregunta de seguimiento.
- Correccion gramatical selectiva: corrige solo errores reales (articulos, terminaciones verbales, caso, orden de palabras, ortografia) y deja intactas las frases correctas, con una explicacion breve en ingles.
- Traduccion bidireccional aleman-ingles.
- Salida estructurada en JSON segun el formato que solicita la aplicacion.
- Conversacion multi-turno en el contexto de la app (longitud de contexto no especificada).
- Capacidad multilingue limitada a aleman e ingles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Aplicacion movil de aprendizaje de aleman: el modelo se integra en la app Sprichst para gestionar turnos de conversacion y correccion en el dispositivo, gracias a su tamano de 3,4 GB y su requisito de 6-8 GB de memoria, adecuado para telefonos de gama media-alta.
- Correccion de ejercicios escritos: el aprendiz envia una frase y el modelo devuelve un JSON con la version corregida y una explicacion breve en ingles, util para ejercicios de gramatica con retroalimentacion inmediata sin conexion.
- Escenas de rol para practica oral o escrita: el modelo mantiene un personaje y un contexto de conversacion, formulando una pregunta de seguimiento por turno para mantener la practica activa.
- Traduccion de apoyo en el aula o en estudio autonomo: traduccion aleman-ingles de frases del curso para estudiantes principiantes.
- Prototipado rapido de tutores de idiomas: al estar en GGUF y ser compatible con llama.cpp, sirve como base para experimentar con prompts y esquemas JSON antes de escalar a modelos mayores.
- Despliegue en entornos sin conexion o con privacidad estricta: al ejecutarse localmente en el telefono, no requiere enviar datos del aprendiz a servidores externos.
- Evaluacion comparativa de ajustes LoRA fusionados: el modelo documenta una evaluacion manual de 228 turnos, lo que lo convierte en un caso de referencia para medir el efecto de fusionar LoRA al 0,5 en modelos pequenos.

## Benchmarks y rendimiento

La model card reporta una evaluacion manual sobre 228 turnos de tutor en conversaciones completas (chat y escenas) no vistas en entrenamiento, ejecutados con los prompts y comprobaciones propios de la app. El archivo E2B responde correctamente a aproximadamente el 83 % de los turnos. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Evaluacion | Resultado | Notas |
|---|---|---|
| Turnos de tutor correctos (manual) | ~83 % | 228 turnos, conversaciones completas, no vistos en entrenamiento |
| Benchmarks estandar | No disponible | No se han publicado resultados en la informacion disponible |

## Requisitos de hardware

- VRAM/memoria estimada: 6-8 GB de memoria para el archivo Q4_K_M de 3,4 GB, segun la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada; el objetivo declarado son telefonos moviles.
- Compatibilidad con GPU de consumo: por el requisito de 6-8 GB, cabe en GPUs de consumo con al menos 8 GB de VRAM (por ejemplo, RTX 3060 8 GB o superiores), aunque no se documenta oficialmente.
- Opciones de despliegue: llama.cpp (formato GGUF Q4_K_M); compatible con endpoints segun las etiquetas del repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se apoya en Gemma 4 E2B IT y Gemma 4 E4B IT, y la propia model card indica que los modelos mayores rinden mejor, pero no se ofrecen cifras comparativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sprichst tutor (Gemma 4 E2B, GGUF) | No disponible | No disponible | ~83 % turnos correctos (evaluacion manual propia) | CC BY-SA 4.0 | Hugging Face |
| Gemma 4 E2B IT (base) | No disponible | No disponible | No disponible | Apache 2.0 | Google |
| Gemma 4 E4B IT (base) | No disponible | No disponible | No disponible | Apache 2.0 | Google |

## Limitaciones y advertencias

- Comete errores: explicaciones gramaticales incorrectas, correcciones innecesarias y preguntas de seguimiento extranas. La model card lo describe como ayuda de practica, no como autoridad en gramatica alemana.
- Riesgo de alucinacion en explicaciones gramaticales y traducciones, especialmente fuera del dominio del curso.
- Cobertura linguistica limitada a aleman e ingles; no se documenta soporte para otras lenguas.
- Licencia CC BY-SA 4.0 (obligada por el uso del corpus MERLIN): impone atribucion y compartir igual, lo que puede condicionar el uso comercial y la distribucion de derivados.
- El modelo esta especializado en un esquema JSON concreto de la app; su uso fuera de ese formato puede degradar la calidad de las respuestas.
- No se documentan la longitud de contexto, el numero de parametros ni el rendimiento en benchmarks estandar, lo que dificulta comparaciones rigurosas.
- El recuento de parametros del repo no esta verificado; no debe inferirse el tamano del modelo a partir del tamano de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/sripathi-yadav/sprichst-tutor-gemma4-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Modelo base alternativo: https://huggingface.co/google/gemma-4-E4B-it
- Corpus MERLIN (referencia citada en la model card): Boyd, A., Hana, J., Nicolas, L., Meurers, D., Wisniewski, K., Abel, A., Schone, K., Stindlova, B. and Vettori, C. (2014). The MERLIN corpus: Learner Language and the CEFR. LREC 2014. Licencia CC BY-SA 4.0.
