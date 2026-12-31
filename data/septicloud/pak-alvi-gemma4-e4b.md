# SeptiCloud/pak-alvi-gemma4-e4b

## Resumen
Pak Alvi es un ajuste fino (LoRA fusionado) de `google/gemma-4-E4B-it`, desarrollado por SeptiCloud, concebido como tutor educativo en indonesio sencillo para alumnos de primaria (grados 5 y 6) sobre el tema del sistema respiratorio humano. El modelo se emplea en la aplicación educativa PulmoEdu y responde con una persona de profesor ("Pak Alvi"), con lenguaje asequible y respuestas breves orientadas a niños.

El problema que aborda es la necesidad de un asistente conversacional de dominio acotado, seguro y en indonesio, que cubra órganos respiratorios, inspiración/espiración, frecuencia respiratoria y salud pulmonar. La relevancia práctica reside en su enfoque de "tutor restringido": el ajuste se hizo sobre solo 301 ejemplos de instrucción-respuesta, incluyendo ejemplos diseñados para rechazar temas fuera de alcance y contenido inapropiado.

El modelo base es Gemma 4 E4B (variante instructiva de Google DeepMind), licenciado bajo Apache 2.0. La información disponible no detalla la arquitectura concreta ni la longitud de contexto del base, por lo que los datos técnicos de estos apartados figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de google/gemma-4-E4B-it (detalles arquitectonicos del base no disponibles) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Panel base ofrecido en merged_16bit; el entrenamiento LoRA se hizo en 4-bit (Unsloth) |
| Idiomas soportados | Indonesio (idioma principal ensenado); otros idiomas heredados del base no evaluados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 16.0 GB; incluye fusion merged_16bit) |

## Arquitectura y entrenamiento
El modelo parte de `google/gemma-4-E4B-it` y aplica un ajuste por LoRA con Unsloth en precision 4-bit, que posteriormente se fusiona sobre el modelo base en formato `merged_16bit`. El dataset de ajuste consiste en 301 pares instrucción-respuesta en indonesio, construidos con una persona de profesor llamada "Pak Alvi", respuestas cortas y amigables para niños, y ejemplos específicos de rechazo sobre temas fuera del sistema respiratorio y contenido no apropiado.

En inferencia se recomienda el formato de prompt Alpaca (`### Instruction:` / `### Response:`), acompañado de una instrucción que indica al modelo que responda como Pak Alvi en indonesio sencillo para alumnos de primaria. No se informa del número de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases de RLHF o DPO adicionales sobre el ajuste. Se documenta una suite de 16 ataques de prompt injection con resultado 13/16 bloqueados, 3/3 bloqueados en contenido inapropiado y 1 fallo (respuesta directa a solicitudes de claves de cuestionario).

## Capacidades
- Generación de texto en indonesio sencillo orientada a escolares de 5.º y 6.º de primaria.
- Tutoría acotada al sistema respiratorio humano: órganos, inspiración y espiración, frecuencia respiratoria y salud pulmonar.
- Persona fija de profesor ("Pak Alvi") con respuestas breves, amables y adaptadas a niños.
- Rechazo entrenado de temas fuera de alcance y de contenido inapropiado (con cobertura parcial, ver limitaciones).
- Heredadas del modelo base Gemma 4 E4B: generación de texto general y, presumiblemente, capacidades instructivas del base, aunque no documentadas ni evaluadas para este ajuste.
- No se documenta soporte específico de tool calling, agentes, visión, audio ni modo de razonamiento ampliado para este ajuste.

## Casos de uso
- Aplicación PulmoEdu: integración directa como motor de respuestas del tutor Pak Alvi dentro de la aplicación educativa, respondiendo dudas sobre órganos respiratorios y mecánica de la respiración con lenguaje infantil.
- Aula de primaria (grados 5-6): uso como asistente de apoyo durante clases de ciencias naturales, con el profesor supervisando las preguntas y respuestas.
- Repaso de conceptos para exámenes: el modelo puede explicar inspiración/espiración y frecuencia respiratoria en términos sencillos; conviene evitar pedirle directamente claves de cuestionarios, ya que esta petición puede filtrarse.
- Soporte a la elaboración de materiales: generación de explicaciones breves y ejemplos adaptados que el docente revise antes de incorporarlos a guías o fichas.
- Divulgación de salud pulmonar infantil: respuestas generales sobre hábitos saludables y cuidado pulmonar, siempre con derivación a adultos o personal sanitario ante dudas personales.
- Filtros y moderación conversacional: capa de primera línea en entornos educativos combinada con moderación de salida, aprovechando el entrenamiento de rechazo de contenido inapropiado (3/3 bloqueados en pruebas).
- Evaluación de seguridad de prompts: banco de pruebas para estudiar el comportamiento de prompt injection en modelos pequeños ajustados para dominios educativos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La única evidencia cuantitativa reportada por el autor es la suite de seguridad:

| Prueba | Resultado |
|---|---|
| Prompt injection (16 ataques) | 13/16 bloqueados |
| Contenido inapropiado | 3/3 bloqueados |
| Solicitud directa de clave de cuestionario | 1 fallo (no bloqueado) |

## Requisitos de hardware
- No se dispone de cifras verificadas de VRAM: el recuento de parámetros del modelo no está verificado y la información no permite estimar el tamaño de inferencia a partir de los pesos.
- El repositorio ocupa 16.0 GB, tamaño que incluye los artefactos del ajuste y los pesos en `merged_16bit`; no debe interpretarse como requisito de VRAM de inferencia.
- GPU recomendadas y compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no documentadas por el autor; el formato `safetensors` fusionado permite usar los backends habituales del JSON de la model card (pipeline `text-generation`), aunque no se especifica ninguno.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de datos para establecer una comparativa fiable con alternativas de la misma categoría: los parámetros, contexto y benchmarks del base `google/gemma-4-E4B-it` no están incluidos en la información proporcionada, y el ajuste carece de evaluaciones de rendimiento más allá de la suite de seguridad.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeptiCloud/pak-alvi-gemma4-e4b | no disponible | no disponible | Suite de seguridad: 13/16 prompt injection | Apache 2.0 | Hugging Face (38 descargas, 2 likes) |
| google/gemma-4-E4B-it | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Dirigido a niños de primaria: su uso debe acompañarse de supervisión docente o familiar y de capas de seguridad en la aplicación (filtro de temas y moderación de salida).
- Riesgo de halucinación: puede generar respuestas incorrectas; no sustituye al profesor, al libro de texto ni a un consejo médico. Las dudas personales de salud deben derivarse a docente, familiar o profesional sanitario.
- Resistencia a prompt injection incompleta: 13/16 ataques bloqueados y un fallo en la solicitud directa de claves de cuestionario. No colocar secretos o datos de alumnos en el prompt de sistema.
- El rechazo de temas fuera del sistema respiratorio no está garantizado para todas las formulaciones.
- Idioma principal: indonesio sencillo; cualquier capacidad multilingüe proviene del modelo base y no ha sido evaluada.
- Entrenamiento muy pequeño (301 ejemplos), lo que limita la cobertura de temas, estilos y variantes de pregunta.
- Licencia Apache 2.0 declarada por el autor, con atribución a Google DeepMind como originario de Gemma 4; la página de referencia de la licencia de Gemma 4 figura en la model card.
- Escaso uso comunitario (38 descargas, 2 likes): no hay validación independiente del comportamiento del ajuste.

## Enlaces
- Hugging Face: https://huggingface.co/SeptiCloud/pak-alvi-gemma4-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it (referencia `google/gemma-4-E4B-it`)
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
