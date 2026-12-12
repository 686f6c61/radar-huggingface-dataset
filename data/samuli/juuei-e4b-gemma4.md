# samuli/juuei-E4B-gemma4

## Resumen

juuei-E4B-gemma4 es un modelo de decisión (denominado por el autor "system one") especializado en finlandés, desarrollado por el usuario samuli. A diferencia de un modelo de lenguaje generativo, no produce texto: recibe un estado (un caso, un documento, un registro) y una o más preguntas tipadas —`choice` (elegir entre 2 y 255 opciones), `noul` (sí/no) o `score` (nivel en una escala ordenada de 2 a 10)— y devuelve, en un único forward pass, una probabilidad calibrada para cada opción.

El modelo parte de StrandsAgents/strands-decider-E4B-gemma4-v2-2611, a su vez afinado desde google/gemma-4-E4B-it, y se ha ajustado sobre decisiones tipadas finlandesas de acceso abierto: resoluciones de autoridades y juntas de apelación, recomendaciones de órganos de reclamación, concesiones de subvenciones y permisos, y tareas de habilidades finlandesas (lectura, clasificación, relevancia). Con 7.996.156.490 parámetros en safetensors (4,5B efectivos según la model card, 8B con embeddings), 16 GB de pesos en bf16 y un límite de entrada de 8.192 tokens por pregunta, está pensado para clasificación y calibración en el ámbito de la administración pública finlandesa.

Es relevante ahora porque propone un paradigma distinto al de los LLM generativos para tareas de decisión acotadas: menor latencia (sin generación de texto), probabilidades calibradas directamente utilizables y un formato de petición compartido servido en `POST /v1/systemone`. La model card advierte que, a fecha de diciembre de 2026, vLLM, llama.cpp (GGUF) y `transformers serve` no soportan este checkpoint, por lo que requiere el runtime strands-decider.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 (E4B) con readout de decisión y atención propios de Strands Decider; no disponible el detalle completo |
| Parametros totales | 7.996.156.490 (4,5B efectivos; 8B con embeddings) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens por pregunta (estado y pregunta juntos); el modelo base acepta 32.768, pero este se entrenó y validó hasta 8.192 |
| Tipos de cuantizacion | bf16 (pesos publicados); fp32 en CPU según la model card; no se listan otras cuantizaciones |
| Idiomas soportados | Finés (entrenamiento y evaluación); otros idiomas no medidos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16,0 GB en bf16) |

## Arquitectura y entrenamiento

El modelo se construye sobre Gemma 4 E4B mediante un ajuste fino en dos etapas: primero StrandsAgents/strands-decider-E4B-gemma4-v2-2611 y después este juuei-E4B-gemma4. La arquitectura conserva el transformer del modelo base, pero incorpora un mecanismo de lectura de decisión (decision readout) y un esquema de atención propios del runtime Strands Decider, que impiden que herramientas estándar lo interpreten como un Gemma 4 convencional. La salida no es texto generado, sino una distribución de probabilidad calibrada sobre las opciones permitidas, calculada en un solo forward pass.

El entrenamiento se realizó sobre decisiones tipadas finlandesas de acceso abierto: resoluciones de autoridades y juntas de apelación, recomendaciones de órganos de reclamación, concesiones de subvenciones y permisos, y tareas de habilidades finlandesas de lectura, clasificación y relevancia. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO. La calibración de las probabilidades es una innovación destacada del modelo, junto con la ausencia de decodificación generativa, que reduce la latencia por decisión.

## Capacidades

- Clasificación de elección múltiple entre 2 y 255 opciones con probabilidades calibradas por opción.
- Preguntas de sí/no (`noul`) con probabilidad calibrada.
- Puntuación en escalas ordenadas de 2 a 10 niveles (`score`).
- Procesamiento de estados y preguntas de hasta 8.192 tokens en una sola pasada.
- Decisión en un único forward pass sin generación de texto, con menor latencia que un LLM generativo.
- Soporte de múltiples preguntas tipadas simultáneas sobre un mismo estado en una sola petición.
- Capacidad multilingüe: no medida; solo finlandés evaluado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo es de decisión, no de razonamiento generativo).
- Capacidades especiales: calibración de probabilidades, tipos de pregunta `choice`, `noul` y `score`.

## Casos de uso

- Clasificación de resoluciones administrativas por materia: dado el texto de una resolución municipal o estatal, el modelo asigna probabilidad a cada área competencial (por ejemplo, "liikenne ja infrastruktuuri" frente a "sosiaali- ja terveyspalvelut"), como muestra la model card con un caso de contratación de alumbrado público.
- Detección de procedimientos administrativos: preguntas `noul` para determinar si un expediente constituye contratación pública, subvención o permiso, con probabilidad calibrada para umbrales de revisión.
- Triaje de reclamaciones y recursos: puntuación `score` de la relevancia o gravedad de una reclamación ante órganos de reclamación, ordenando la cola de revisión por probabilidad.
- Enrutado de expedientes en back office: uso de `choice` para dirigir documentos entrantes al departamento u organismo competente, aprovechando la calibración para derivar casos de baja confianza a revisión humana.
- Evaluación de tareas de habilidades finlandesas: clasificación de ítems de lectura y relevancia en plataformas de evaluación educativa, con salida probabilística directamente explotable.
- Análisis de concesiones de subvenciones y permisos: preguntas tipadas sobre elegibilidad y categoría de la concesión en un único forward pass, integrable en un servicio HTTP local.
- Filtrado previo en pipelines documentales: descarte o priorización de documentos antes de pasarlos a un LLM generativo, reduciendo coste y latencia en el procesamiento masivo.

## Benchmarks y rendimiento

| Metrica | juuei-E4B-gemma4 | Modelo base (strands-decider-E4B-gemma4-v2-2611) |
|---|---|---|
| Exactitud macro en casos retenidos de tipos entrenados | 0,700 | 0,623 |
| Exactitud macro en tipos nunca entrenados | 0,678 | 0,669 |

Según la model card, el hermano ligero juuei-E2B-gemma4 es aproximadamente 5 puntos menos preciso, tarda la mitad por decisión y pesa 10,3 GB. No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,0 GB de pesos en bf16; la model card indica que cabe en una GPU de 24 GB.
- GPU recomendadas: una GPU de 24 GB (por ejemplo, RTX 4090 o A10G) es suficiente según la model card; no se especifican A100 ni H100.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con los pesos en bf16.
- Ejecución en CPU: soportada con `--device cpu` en fp32, con números ligeramente distintos a los de GPU.
- Opciones de despliegue: runtime strands-decider (línea de comandos, Python y servidor HTTP en `POST /v1/systemone`). vLLM, llama.cpp (GGUF) y `transformers serve` no soportan este checkpoint a diciembre de 2026.
- Latencia y throughput: no disponible de forma numérica; la model card solo indica que el modelo E2B tarda la mitad por decisión y que este es el más preciso y el más grande de la familia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (macro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| juuei-E4B-gemma4 | 7.996.156.490 (4,5B efectivos) | 8.192 tokens | 0,700 / 0,678 | Apache 2.0 | Runtime strands-decider; 16,0 GB |
| juuei-E2B-gemma4 | no disponible | no disponible | ~5 puntos menos | no disponible | 10,3 GB; runtime strands-decider |
| juuei-0.8B-d3-lite | no disponible | no disponible | claramente menor | no disponible | vLLM y llama.cpp |
| StrandsAgents/strands-decider-E4B-gemma4-v2-2611 (base) | no disponible | no disponible | 0,623 / 0,669 | no disponible | runtime strands-decider |

## Limitaciones y advertencias

- Solo se ha entrenado y evaluado en finés; el rendimiento en otros idiomas no se ha medido.
- Límite estricto de 8.192 tokens por pregunta (estado y pregunta juntos); las peticiones más largas se rechazan, aunque el modelo base admita 32.768.
- No es un modelo generativo: no produce texto, solo elige entre opciones dadas o puntúa en una escala; no sirve para generación libre, tool calling ni razonamiento multi-paso.
- Riesgo de calibración deficiente fuera de los tipos de decisión y dominios de entrenamiento; la exactitud en tipos nunca entrenados (0,678) es solo ligeramente superior a la del modelo base (0,669).
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre resoluciones administrativas finlandesas puede heredar sesgos de esas fuentes.
- El servidor HTTP se enlaza a 127.0.0.1 y no tiene autenticación; solo apto para experimentos locales.
- No compatible con vLLM, llama.cpp (GGUF) ni `transformers serve` a diciembre de 2026; requiere el runtime strands-decider, lo que limita las opciones de despliegue en producción.
- Licencia Apache 2.0, que permite uso comercial; conviene verificar las condiciones de los datos de entrenamiento de origen, no detalladas en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuli/juuei-E4B-gemma4
- Modelo base Strands Decider E4B v2: https://huggingface.co/StrandsAgents/strands-decider-E4B-gemma4-v2-2611
- Modelo original Gemma 4 E4B: https://huggingface.co/google/gemma-4-E4B-it
- Hermano ligero juuei-E2B-gemma4: https://huggingface.co/samuli/juuei-E2B-gemma4
- Hermano ligero juuei-0.8B-d3-lite: https://huggingface.co/samuli/juuei-0.8B-d3-lite
- Blog sobre modelos de decisión en Hugging Face: https://huggingface.co/blog/decision
- Runtime strands-decider: https://github.com/strands-labs/strands-decider
