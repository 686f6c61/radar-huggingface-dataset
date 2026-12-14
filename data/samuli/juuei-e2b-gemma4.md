# samuli/juuei-E2B-gemma4

## Resumen

juuei-E2B-gemma4 es un modelo de decisión (también llamado modelo de "sistema uno") especializado en finés, desarrollado por el usuario samuli. No es un modelo generativo al uso: recibe un estado (un caso, un documento, un registro) y una o varias preguntas tipadas sobre él, y devuelve en un único forward pass, sin generar texto, una probabilidad calibrada para cada opción. Los tres tipos de pregunta soportados son `choice` (entre 2 y 255 opciones), `noul` (sí/no) y `score` (un nivel en una escala ordenada de 2 a 10 niveles).

El modelo deriva de StrandsAgents/strands-decider-E2B-gemma4-v2-2611, que a su vez es un fine-tune de google/gemma-4-E2B-it. Cuenta con 2,3B de parámetros efectivos y 5,1B incluyendo embeddings, con pesos en bf16 que ocupan 10,3 GB. Se ha afinado sobre decisiones tipadas finlandesas de fuentes abiertas: resoluciones de autoridades y tribunales de apelación, recomendaciones de juntas de reclamación, concesiones de subvenciones y permisos, y tareas de habilidad finlandesas (lectura, clasificación, relevancia).

Su relevancia radica en que ofrece una alternativa más rápida y barata que un LLM generativo para tareas de clasificación y decisión estructurada en el dominio de la administración pública finlandesa, con probabilidades calibradas en lugar de texto libre. Requiere el runtime strands-decider, ya que vLLM, llama.cpp (GGUF) y `transformers serve` no soportan este checkpoint al leerlo como un Gemma 4 plano y perder su cabecera de decisión y su atención específica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basada en Gemma 4 con cabecera de decisión (readout) y atención específicas de Strands Decider; modelo de decisión no generativo |
| Parámetros totales | 5.123.178.051 (5,1B con embeddings) |
| Parámetros activos | 2,3B efectivos |
| Longitud de contexto | 8.192 tokens por pregunta (estado y pregunta juntos); el modelo base acepta 32.768, pero este se entrenó y validó hasta 8.192 |
| Tipos de cuantización | no disponible (pesos publicados en bf16; el runtime admite fp32 en CPU y bf16 en GPU) |
| Idiomas soportados | Finés (entrenamiento y evaluación); otros idiomas no medidos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (10,3 GB en bf16) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, pasa por el fine-tune intermedio StrandsAgents/strands-decider-E2B-gemma4-v2-2611 y se afina finalmente sobre decisiones tipadas finlandesas de acceso abierto. La arquitectura conserva la base transformer de Gemma 4, pero incorpora una cabecera de lectura de decisión y un mecanismo de atención propios del runtime Strands Decider, que permiten obtener probabilidades calibradas por opción en un solo forward pass sin decodificación autorregresiva.

El entrenamiento se realizó exclusivamente en finés y sobre tres tipos de decisión: elección entre opciones, sí/no y puntuación en escala ordenada. Los datos provienen de resoluciones de autoridades y tribunales de apelación, recomendaciones de juntas de reclamación, concesiones de subvenciones y permisos, y tareas de habilidad finlandesas. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es el formato compartido de petición (estado, preguntas tipadas y respuestas permitidas de entrada; decisiones con probabilidades de salida) servido en `POST /v1/systemone`.

## Capacidades

- Clasificación con elección entre 2 y 255 opciones, devolviendo una probabilidad calibrada por opción y una medida de confianza.
- Respuestas sí/no (`noul`) con probabilidad asociada.
- Puntuación en escalas ordenadas de 2 a 10 niveles (`score`).
- Decisión en un único forward pass sin generación de texto, lo que reduce la latencia frente a un LLM generativo.
- Procesamiento de estados de hasta 8.192 tokens por pregunta; las peticiones más largas se rechazan.
- Soporte de múltiples preguntas tipadas sobre un mismo estado en una sola petición.
- Integración mediante línea de comandos, Python y HTTP en el endpoint `POST /v1/systemone`.
- Capacidad multilingüe: no disponible (solo finés entrenado y evaluado).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso generativo, al no ser un modelo generativo.

## Casos de uso

- Clasificación de resoluciones administrativas: dado el texto de una resolución, asignar el área temática correspondiente (por ejemplo, transporte e infraestructura, servicios sociales y sanitarios, educación y cultura) con probabilidad calibrada.
- Detección de compras públicas: determinar con una pregunta sí/no si un expediente constituye una contratación pública, útil para triaje masivo de expedientes.
- Triaje de reclamaciones: clasificar reclamaciones recibidas por una junta o defensoría según su tipo y estimar su relevancia antes de la revisión humana.
- Evaluación de solicitudes de subvención o permiso: puntuar solicitudes en una escala ordenada según criterios predefinidos, aprovechando la calibración de las probabilidades para priorizar revisiones.
- Enrutamiento de casos en atención al ciudadano: decidir a qué unidad o departamento corresponde un documento entrante mediante una pregunta de elección entre las unidades disponibles.
- Evaluación de tareas de habilidad finlandesas: clasificar respuestas de lectura o relevancia en entornos de evaluación educativa o de oposiciones.
- Filtrado previo en pipelines de gestión documental: descartar o etiquetar automáticamente documentos con decisiones de bajo coste computacional antes de pasarlos a un LLM generativo más caro.

## Benchmarks y rendimiento

| Métrica | juuei-E2B-gemma4 | Modelo base |
|---|---|---|
| Exactitud macro en casos retenidos de tipos entrenados | 0,653 | 0,559 |
| Exactitud macro en tipos nunca entrenados | 0,632 | 0,611 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ya que el modelo no es generativo y se evalúa con exactitud macro sobre decisiones tipadas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,3 GB en bf16 en GPU; en CPU se ejecuta en fp32 con `--device cpu`.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por tamaño de pesos, encaja en GPU con al menos 12-16 GB de VRAM en bf16.
- Cabe en GPU de consumo con 16 GB o más de VRAM; el hermano mayor juuei-E4B-gemma4 requiere unos 16 GB de GPU.
- Opciones de despliegue: exclusivamente el runtime strands-decider (línea de comandos, Python o servidor HTTP en `POST /v1/systemone`). vLLM, llama.cpp (GGUF) y `transformers serve` no soportan este checkpoint a fecha de diciembre de 2026.
- Latencia y throughput: no se publican cifras concretas; el modelo base declara ser aproximadamente el doble de rápido por decisión que juuei-E4B-gemma4. El servidor HTTP se enlaza a 127.0.0.1 sin autenticación y está pensado para experimentos locales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exactitud | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| juuei-E2B-gemma4 | 2,3B efectivos (5,1B con embeddings) | 8.192 tokens | 0,653 / 0,632 (macro) | Apache 2.0 | Runtime strands-decider |
| juuei-E4B-gemma4 | no disponible | no disponible | ~5 puntos más de exactitud que E2B | no disponible | Runtime strands-decider; ~16 GB de GPU |
| juuei-0.8B-d3-lite | 0,8B | no disponible | menor que E2B | no disponible | vLLM y llama.cpp |

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en finés; el comportamiento en otros idiomas no está medido.
- Límite estricto de 8.192 tokens por pregunta (estado y pregunta juntos); las peticiones más largas se rechazan, pese a que el modelo base admite 32.768.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de calibración deficiente fuera de los tipos de decisión y dominios entrenados; la exactitud en tipos nunca vistos (0,632) es inferior a la de tipos entrenados (0,653).
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades pueden ser erróneas o estar mal calibradas en dominios alejados de los datos de entrenamiento.
- El servidor HTTP del runtime se enlaza a 127.0.0.1 sin autenticación; no debe exponerse en producción sin una capa de seguridad adicional.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-E2B-it y del fine-tune intermedio.
- Dependencia de un runtime específico (strands-decider); no es desplegable con las herramientas estándar de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuli/juuei-E2B-gemma4
- Modelo base intermedio: https://huggingface.co/StrandsAgents/strands-decider-E2B-gemma4-v2-2611
- Modelo original de Google: https://huggingface.co/google/gemma-4-E2B-it
- Hermano mayor: https://huggingface.co/samuli/juuei-E4B-gemma4
- Hermano ligero: https://huggingface.co/samuli/juuei-0.8B-d3-lite
- Blog sobre modelos de decisión: https://huggingface.co/blog/decision
- Runtime strands-decider: https://github.com/strands-labs/strands-decider
