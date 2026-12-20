# sidharth3210/krishimitra-gemma3-4b-lora

## Resumen
KrishiMitra es un adaptador LoRA (PEFT) construido sobre el modelo base google/gemma-3-4b-it, orientado a asesoramiento agrícola para pequeños agricultores en la India en tres idiomas: inglés, hindi y odia. Lo desarrolla el usuario sidharth3210 en el marco del reto Adaptive Intelligence Challenge (HackCulture x Adaption), con el objetivo de responder preguntas sobre cultivos, plagas, suelo, riego y meteorología con pasos numerados y accionables.

El proyecto se encuentra en estado de diseño: los pesos del adaptador no se han subido al repositorio. Según la model card, los trabajos de generación de datos con Adaption Invent a Dataset permanecieron en estado "launching" durante más de tres horas sin completar bloques, por lo que el entrenamiento con Adaption AutoScientist no llegó a ejecutarse antes de la fecha límite. El repositorio contiene la especificación del comportamiento deseado, un conjunto semilla trilingüe de 25 filas y scripts de evaluación por reglas.

La relevancia del proyecto radica en su enfoque de dominio muy acotado (agricultura de subsistencia en India), su diseño de seguridad integrado (referencia a servicios de extensión agraria y escalado de emergencias) y su apuesta por la eficiencia mediante LoRA sobre un modelo de 4B de parámetros, lo que permitiría despliegue en hardware modesto una vez publicados los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 3 4B Instruct) con adaptador LoRA sobre el base |
| Parametros totales | No disponible (adaptador LoRA sobre un base de 4B; el tamaño del adaptador no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles, hindi y odia (en, hi, or) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | No disponible (los pesos del adaptador no estan subidos; libreria peft) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA (Low-Rank Adaptation) destinado a aplicarse sobre google/gemma-3-4b-it mediante la librería PEFT. El entrenamiento planificado consistía en una receta LoRA co-optimizada por Adaption AutoScientist sobre un conjunto de datos de 1.000 filas generado con Adaption Invent a Dataset. Sin embargo, según la model card, los dos trabajos de generación de datos quedaron bloqueados en estado "launching" con cero bloques completados durante más de tres horas, de modo que el entrenamiento no se llevó a cabo y no existen pesos entrenados publicados.

El diseño del comportamiento está especificado en la model card con siete reglas: responder en el mismo idioma y alfabeto que la pregunta, ofrecer de 3 a 6 pasos numerados con dosis por acre o por litro de agua, priorizar opciones orgánicas y de manejo integrado de plagas (IPM) antes que productos químicos, incluir seguridad en pesticidas (tipo genérico, dosis de etiqueta, guantes y mascarilla, periodo de espera antes de la cosecha), formular una pregunta aclaratoria cuando el problema no esté claro, no inventar importes ni plazos de programas gubernamentales (derivando al KVK, al extensionista o al Kisan Call Centre 1800-180-1551) y escalar intoxicaciones, mordeduras de serpiente y emergencias veterinarias a ayuda médica o veterinaria.

Como referencia de calidad se dispone de un conjunto semilla trilingüe escrito a mano de 25 filas (8 en inglés, 9 en hindi y 8 en odia) que supera todas las comprobaciones de reglas en evaluate_rules.py: coincidencia de idioma 25/25, pasos numerados 25/25, seguridad en pesticidas 6/6 y derivación a programas 2/2.

## Capacidades
- Generación de texto en inglés, hindi y odia, con respuesta en el mismo idioma y alfabeto de la pregunta.
- Asesoramiento agrícola estructurado en 3 a 6 pasos numerados con dosis concretas por acre o por litro de agua.
- Priorización de opciones de bajo coste, orgánicas y de manejo integrado de plagas antes de recomendar productos químicos.
- Inclusión de instrucciones de seguridad en el uso de pesticidas (equipo de protección, periodo de espera antes de la cosecha).
- Formulación de una pregunta aclaratoria cuando la consulta es ambigua.
- Derivación a fuentes oficiales (KVK, extensionista agrario, Kisan Call Centre) sin inventar importes ni plazos de programas gubernamentales.
- Escalado de emergencias (intoxicaciones, mordeduras de serpiente, urgencias veterinarias) a servicios médicos o veterinarios.
- Soporte de conversación multi-turno mediante plantilla de chat del modelo base.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Consulta agronómica en hindi para pequeños agricultores: un agricultor describe síntomas en sus cultivos (por ejemplo, hojas de tomate que se curvan) y el modelo responde en hindi con pasos numerados, dosis por acre y opciones orgánicas antes que químicos, aprovechando la coincidencia de idioma y alfabeto.
- Atención en odia para comunidades con menor acceso a servicios técnicos: el adaptador está diseñado para responder en odia, cubriendo un hueco de cobertura lingüística frente a asistentes agrícolas solo en inglés o hindi.
- Asistente de extensión agraria para técnicos de campo: el técnico introduce una consulta en inglés o hindi y obtiene una respuesta estructurada con dosis y advertencias de seguridad que puede revisar y adaptar antes de transmitirla al agricultor.
- Módulo de seguridad en recomendaciones de pesticidas: el modelo incluye de forma sistemática tipo genérico de producto, dosis de etiqueta, equipo de protección y periodo de espera, lo que reduce el riesgo de malas prácticas en la cadena de asesoramiento.
- Derivación responsable en consultas sobre programas gubernamentales: cuando el agricultor pregunta por subvenciones o plazos, el modelo no inventa cifras y remite al KVK, al extensionista o al Kisan Call Centre (1800-180-1551), lo que resulta adecuado para un asistente con responsabilidad legal limitada.
- Triaje de emergencias agrícolas y veterinarias: ante intoxicaciones por pesticidas, mordeduras de serpiente o urgencias con animales, el modelo escala a servicios médicos o veterinarios en lugar de intentar resolver el caso.
- Punto de partida para ajuste fino adicional: al ser un adaptador LoRA sobre Gemma 3 4B, un equipo puede reentrenarlo con datos propios revisados por agrónomos y desplegarlo con requisitos de hardware reducidos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la evaluación por reglas del conjunto semilla trilingüe de 25 filas (coincidencia de idioma 25/25, pasos numerados 25/25, seguridad en pesticidas 6/6, derivación a programas 2/2), que corresponde al estándar de referencia y no al modelo entrenado. Tampoco hay datos de win rate frente a Gemma 3 4B base, ya que el entrenamiento no se ejecutó.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible para el adaptador (no hay pesos publicados). Como referencia, el modelo base Gemma 3 4B en precisión bf16 requiere del orden de 8-10 GB de VRAM, y en cuantización de 4 bits alrededor de 3-4 GB, aunque estos valores no están confirmados en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del base (4B), cabría esperar ejecución en GPU de consumo como RTX 4090 o RTX 3090, y en GPU de datacenter como A100 o H100, pero no se documenta.
- Cabe en GPU de consumo: previsiblemente sí, dado que el base es de 4B, pero no hay confirmación en la información disponible.
- Opciones de despliegue: la model card muestra uso con transformers y peft (PeftModel sobre google/gemma-3-4b-it con device_map="auto"). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KrishiMitra (este) | Adaptador LoRA sobre base de 4B | No disponible | Sin benchmarks; solo evaluacion por reglas del set semilla | gemma | Pesos no subidos |
| google/gemma-3-4b-it (base) | 4B | No disponible en la informacion | No disponible en la informacion | gemma | Publicado en Hugging Face |
| Otros asistentes agricolas multilingues | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de asesoramiento agrícola en hindi y odia en la información proporcionada.

## Limitaciones y advertencias
- Los pesos del adaptador no están publicados: el repositorio contiene únicamente el diseño y el conjunto semilla, por lo que el modelo no es utilizable tal como está.
- Los datos no han sido revisados por agrónomos; la salida debe tratarse como orientación y siempre debe prevalecer la etiqueta del producto y el consejo del KVK local.
- La calidad en odia puede ser inferior a la de inglés e hindi, según reconoce el autor.
- El modelo no dispone de datos en vivo de precios, meteorología ni programas gubernamentales.
- Riesgo de alucinación en dosis, productos o plazos: el diseño intenta mitigarlo con reglas, pero no hay evaluación del modelo entrenado.
- Licencia gemma: el uso comercial está sujeto a los Gemma Terms of Use, que incluyen condiciones y restricciones de uso aceptable.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto: no disponible en la información proporcionada.
- Al no existir evaluación con benchmarks ni win rate frente al base, no hay evidencia cuantitativa de mejora sobre Gemma 3 4B Instruct.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/sidharth3210/krishimitra-gemma3-4b-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Código y especificación del conjunto de datos: https://github.com/sidharth457/krishimitra
