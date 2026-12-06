# tarirozw/dawamom-medgemma2-maternal

## Resumen

dawamom-medgemma2-maternal es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base google/medgemma-2-e4b-it, un transformer multimodal decoder-only de Google construido a partir de Gemma 4 E4B. Lo desarrolla Dawa Health como componente lingüístico de DawaMom, su asistente de salud materna, con el objetivo de responder en lenguaje llano a preguntas sobre embarazo, seguimiento semana a semana y cáncer de cuello uterino en inglés y seis lenguas de Zimbabue y Zambia: shona, ndebele, chinyanja, bemba, lozi y tonga.

El adaptador modifica únicamente el modelo de lenguaje: los módulos LoRA se aplican a las capas de atención y MLP, mientras que las partes de visión y audio de MedGemma 2 permanecen intactas y no se entrenaron. El adaptador está pensado exclusivamente para texto. Su relevancia actual radica en que cubre un hueco poco atendido: asistentes sanitarios multilingües para lenguas africanas de bajos recursos, con un caso de uso muy concreto (salud materna vía WhatsApp) y una licencia dual que combina AGPL-3.0 con los términos de Health AI Developer Foundations de Google.

El repositorio es pequeño (0,2 GB), coherente con un adaptador LoRA, y se publica con la librería PEFT. La model card es explícita sobre su estado: es un artefacto de investigación y desarrollo, no un dispositivo médico, y aproximadamente el 73 % de sus filas de entrenamiento aún no ha sido revisado por clínicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder-only multimodal (MedGemma 2 E4B, basado en Gemma 4 E4B); LoRA en capas de atención y MLP |
| Parametros totales | no disponible (el adaptador LoRA no declara recuento; el base es MedGemma 2 E4B) |
| Parametros activos | no disponible (no se indica que el base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA durante el entrenamiento; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | en, sn (shona), nd (ndebele), ny (chinyanja), bem (bemba), loz (lozi), toi (tonga) |
| Licencia | agpl-3.0-and-hai-def (AGPL-3.0 para las contribuciones de Dawa Health + términos de Health AI Developer Foundations de Google) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre MedGemma 2 E4B, un transformer decoder-only multimodal del que solo se adapta la parte lingüística mediante LoRA en las capas de atención y MLP. Las torres de visión y audio del modelo base no se tocan ni se entrenan, y el adaptador está pensado para uso exclusivamente textual. No se continúa el adaptador previo dawahealth/medgemma-maternal-lora-v2 (que adaptaba MedGemma 4B), sino que se parte directamente del nuevo base MedGemma 2.

El conjunto de entrenamiento consta de 2.287 filas, de las cuales 1.200 están en inglés. Del total, unas 1.670 (aproximadamente el 73 %) no han sido revisadas por clínicos: 756 borradores de pregunta-respuesta generados por un modelo de IA a partir de documentos médicos y 914 pares semana a semana aún sin verificar por clínicos ni hablantes nativos. Las filas en lenguas locales provienen mayoritariamente de textos propios de Dawa Health (guía y FAQ), y las preguntas de las filas semanales en lenguas locales se redactaron de forma automática a partir de plantillas. 264 filas proceden de conversaciones reales de usuarios aprobadas por revisores. El entrenamiento se realizó con las herramientas TRL/transformers y el modo de razonamiento (thinking) desactivado.

## Capacidades

- Generación de texto conversacional en inglés y seis lenguas de Zimbabue y Zambia sobre temas de salud materna.
- Respuesta a preguntas generales sobre embarazo y seguimiento semana a semana.
- Respuesta a preguntas sobre cáncer de cuello uterino en lenguaje llano.
- Registro divulgativo: respuestas orientadas a personas sin formación médica.
- Uso como motor de lenguaje de un asistente conversacional (por ejemplo, un bot de WhatsApp).
- Marcador de contacto: las respuestas a preguntas de contacto incluyen el literal `[DAWA_CONTACT_DETAILS]` para que la aplicación lo sustituya.
- No soporta tool calling ni function calling de forma declarada.
- No soporta razonamiento multi-paso ni modo thinking (se entrenó con thinking desactivado).
- No soporta entrada de imagen ni audio, pese a que el base es multimodal.
- No se declara soporte fiable de escalado a humano (agent_request, unable_to_solve_query): aparece en solo 4 filas de entrenamiento.

## Casos de uso

- Asistente de salud materna por WhatsApp: el adaptador actúa como motor de lenguaje de DawaMom para responder dudas de embarazo en inglés y lenguas locales; encaja porque el modelo se entrenó específicamente con ese registro y esos idiomas, aunque la app debe gestionar el reemplazo de `[DAWA_CONTACT_DETAILS]` y añadir el aviso de que no sustituye al médico.
- Educación semana a semana del embarazo: responde preguntas sobre el desarrollo del feto por semana; útil para contenido divulgativo, con la advertencia de que las cifras de tamaño y peso presentan inconsistencias entre idiomas en 205 filas y requieren revisión clínica.
- Información sobre cáncer de cuello uterino: responde preguntas generales de prevención y cribado en lenguaje llano; adecuado para campañas de concienciación, no para decisiones clínicas.
- Traducción y adaptación cultural de material sanitario: al cubrir seis lenguas locales, sirve para redactar borradores de FAQ y guías que luego validan hablantes nativos.
- Investigación en PLN sanitario multilingüe: como adaptador PEFT ligero (0,2 GB) sobre MedGemma 2, es un punto de partida reproducible para experimentos con QLoRA en lenguas de bajos recursos.
- Prototipado de triaje conversacional con supervisión humana: puede generar respuestas iniciales a señales de peligro, pero el escalado a un profesional debe implementarse en la aplicación, no delegarse en el modelo.
- Evaluación comparativa de adaptadores sobre MedGemma: útil para medir el efecto del ajuste fino frente al adaptador previo sobre MedGemma 4B en las mismas lenguas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB, pero la inferencia requiere cargar el modelo base MedGemma 2 E4B completo; la VRAM depende del base y de su cuantización, no del adaptador.
- VRAM estimada para el base: no disponible de forma explícita en la información proporcionada; a título orientativo, un modelo de clase E4B en precisión reducida suele requerir del orden de 8-16 GB, pero este dato no está confirmado para MedGemma 2 E4B.
- GPU recomendadas: no disponibles en la información; para el base conviene una GPU con suficiente VRAM para la cuantización elegida (por ejemplo, A100/H100 para precisión completa, RTX 4090 o similar para cuantizaciones reducidas), sin confirmación del autor.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: PEFT + transformers (formato del adaptador); vLLM, llama.cpp, Ollama o TGI no se mencionan en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| dawamom-medgemma2-maternal | MedGemma 2 E4B | adaptador LoRA (base E4B) | no disponible | en + 6 lenguas africanas | agpl-3.0-and-hai-def | Hugging Face (0 descargas) |
| dawahealth/medgemma-maternal-lora-v2 | MedGemma 4B | adaptador LoRA (base 4B) | no disponible | no disponible en la información | no disponible | Hugging Face |
| google/medgemma-2-e4b-it | Gemma 4 E4B | E4B (base multimodal) | no disponible | multilingüe (no detallado) | términos HAI de Google | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: no debe usarse para diagnóstico, tratamiento ni triaje de emergencia como único canal de atención.
- Aproximadamente el 73 % de las filas de entrenamiento (1.670 de 2.287) no han sido revisadas por clínicos, lo que eleva el riesgo de afirmaciones erróneas con seguridad aparente.
- Riesgo de alucinación en datos de contacto: un checkpoint anterior inventó un número de helpline y horarios de Dawa Health; solo 9 filas enseñan el marcador `[DAWA_CONTACT_DETAILS]`. Cualquier teléfono, dirección u horario debe tratarse como no verificado y filtrarse en la app.
- Inconsistencias en cifras semana a semana: el tamaño y peso del bebé para la misma semana difieren entre idiomas en 205 filas, y la cifra inglesa de la semana 6 (19,05 mm) parece errónea frente a las semanas 5 y 7.
- Cobertura lingüística desigual: 1.200 de 2.287 filas son en inglés; las preguntas en lenguas locales de las filas semanales se redactaron automáticamente y no las han revisado hablantes nativos.
- Privacidad y memorización: 264 filas provienen de conversaciones reales aprobadas; el adaptador podría reproducir fragmentos. Se eliminaron datos de contacto de las respuestas, pero las preguntas se usaron tal cual.
- Escalado a humano poco fiable: agent_request y unable_to_solve_query aparecen solo en 4 filas; la app debe gestionar la derivación.
- Sin soporte de imagen ni audio pese a que el base es multimodal; el adaptador es solo texto.
- Modo thinking desactivado: no debe esperarse razonamiento extendido.
- Bucles de repetición en lenguas locales no medidos para este adaptador (afectaron a adaptadores previos de Dawa Health).
- Restricciones de licencia: AGPL-3.0 para las contribuciones de Dawa Health más los términos de Health AI Developer Foundations de Google; cualquier uso clínico requiere la autorización regulatoria definida en esos términos.
- Uso fuera de alcance: consejo de medicación o dosificación, idiomas distintos de los siete listados sin validación separada, y cualquier uso clínico sin autorización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tarirozw/dawamom-medgemma2-maternal
- Modelo base: https://huggingface.co/google/medgemma-2-e4b-it
- Adaptador previo sobre MedGemma 4B: https://huggingface.co/dawahealth/medgemma-maternal-lora-v2
- Términos de Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Paper de referencia (arXiv:2507.05201): https://arxiv.org/abs/2507.05201
