# tarirozw/MedGemma2-Maternal-loRA

## Resumen

MedGemma2-Maternal-loRA es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base google/medgemma-2-e4b-it, desarrollado por Dawa Health. Su objetivo es especializar un modelo multimodal sanitario en informacion sobre salud materna y reproductiva para mujeres de Zimbabue y Zambia, a partir de datos de preguntas y respuestas de Dawa Health combinados con las mejores respuestas generadas por el propio modelo base.

El adaptador solo modifica las capas de atencion y MLP del componente de lenguaje; las partes de vision y audio del modelo base quedan congeladas y el entrenamiento fue exclusivamente textual. Es un artefacto de investigacion para el desarrollo de asistentes de salud materna, no un dispositivo medico, y no ha sido validado clinicamente.

Su relevancia radica en que documenta de forma transparente el impacto real del ajuste fino: mejora ligera en respuestas libres (94,6 % juzgadas precisas frente a 93,3 % del base) pero rendimiento pobre en preguntas de opcion multiple (31,9 % de acierto), lo que lo convierte en un caso instructivo sobre los limites de los adaptadores LoRA en dominios clinicos sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA) sobre modelo decoder-only multimodal (MedGemma 2 E4B); afecta a capas de atencion y MLP del LM |
| Parametros totales | No disponible (el adaptador ocupa 0,3 GB en el repositorio; el modelo base es google/medgemma-2-e4b-it) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA durante el entrenamiento; cuantizaciones del adaptador no especificadas |
| Idiomas soportados | Ingles (en); el autor indica que el soporte en lenguas locales esta pendiente de completar |
| Licencia | agpl-3.0-and-hai-def (AGPL-3.0 para las contribuciones de Dawa Health, sujeto ademas a los terminos de Health AI Developer Foundations) |
| Formato de pesos | safetensors (formato PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre MedGemma 2 E4B en su variante instruction-tuned (google/medgemma-2-e4b-it), un modelo decoder-only multimodal con componentes de texto, vision y audio. El adaptador solo modifica las capas de atencion y MLP del modelo de lenguaje; los modulos de vision y audio permanecen congelados y no se entrenaron. La libreria utilizada es PEFT, con TRL para el entrenamiento.

Esta version es un reentrenamiento de un adaptador anterior con una tasa de aprendizaje menor (5e-5, la mitad de la anterior, 1e-4) para reducir el desplazamiento respecto al conocimiento del modelo base, y con datos revisados que incorporan las mejores respuestas generadas por el propio modelo base a las mismas preguntas y a preguntas adicionales. Los datos de entrenamiento provienen de preguntas y respuestas de salud materna de Dawa Health. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en el dominio de salud materna, neonatal y reproductiva (embarazo, cuidados del recien nacido, anticoncepcion, fertilidad).
- Respuestas a preguntas de estilo consumidor en formato libre, con un 94,6 % juzgadas como precisas por un juez LLM sobre 1.588 preguntas.
- Capacidad multilingue limitada: el entrenamiento y la evaluacion son en ingles; el autor deja sin completar la informacion sobre lenguas locales.
- No soporta tool calling ni function calling (no documentado).
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No ha sido entrenado ni evaluado para entrada de imagen o audio, pese a que el modelo base es multimodal.
- Rendimiento debil en preguntas de opcion multiple: 31,9 % de acierto en 141 preguntas, con un tercio de respuestas sin opcion utilizable.

## Casos de uso

- Asistente de salud materna en aplicaciones de mensajeria: integracion en el asistente de WhatsApp de Dawa Health (Rudo) o en la app DawaMom para responder preguntas frecuentes sobre embarazo y cuidados del recien nacido, con recuperacion de guias validadas y revision humana en casos sensibles.
- Educacion sanitaria comunitaria: generacion de explicaciones en lenguaje sencillo sobre anticoncepcion, fertilidad y salud sexual y reproductiva para personal no clinico, siempre con revision previa por profesionales.
- Investigacion sobre adaptacion de modelos medicos: uso como referencia metodologica para estudiar el efecto de LoRA/QLoRA en dominios clinicos, dado que el autor publica de forma transparente las metricas antes y despues del ajuste.
- Prototipado de flujos de triaje informativo: generacion de respuestas preliminares que derivan a un profesional sanitario, adecuado por su dominio acotado y su tasa baja de respuestas marcadas como daninas (1,8 %).
- Evaluacion de calidad con jueces LLM: el modelo y sus resultados sirven para disenar pipelines de evaluacion automatica en salud materna, comparando respuestas frente al modelo base.
- Generacion de material formativo para matronas y trabajadores comunitarios de salud en Zimbabue y Zambia, como borradores que requieren validacion clinica local antes de su difusion.

## Benchmarks y rendimiento

| Metrica | Adaptador | MedGemma 2 base |
|---|---|---|
| Perdida en held-out | 2,08 (desde 3,47) | No disponible |
| Precision de token en held-out | 0,56 (desde 0,42) | No disponible |
| Respuestas libres juzgadas precisas (1.588 preguntas) | 94,6 % | 93,3 % |
| Puntuacion media del juez LLM | 4,83 | 4,73 |
| Respuestas marcadas como daninas | 28 (1,8 %) | 31 |
| Opcion multiple: acierto (141 preguntas) | 31,9 % (45/141) | 7,8 % |
| Opcion multiple: respuestas sin opcion utilizable | 33,3 % (47/141) | 63,1 % |
| Opcion multiple: acierto cuando hay opcion (94 preguntas) | 47,9 % | No disponible |
| Respuestas cortas: aprobados | 70/82 | 71/82 |

Los datos provienen de la model card del autor. El juez es otro modelo de lenguaje y no ha sido validado frente a clinicos.

## Requisitos de hardware

- El adaptador pesa 0,3 GB; el requisito real de VRAM depende del modelo base google/medgemma-2-e4b-it, cuyo tamano exacto no se detalla en la informacion disponible.
- Al ser un modelo de aproximadamente 4.000 millones de parametros (segun el nombre E4B del base), es previsible que quepa en GPUs de consumo como RTX 4090 o RTX 3090 en cuantizacion de 8 o 4 bits, aunque no hay datos confirmados en la informacion proporcionada.
- Para inferencia en precision completa o bf16 se recomiendan GPUs de datacenter como A100 o H100, sin cifras confirmadas.
- Opciones de despliegue: al ser un adaptador PEFT, se carga sobre el modelo base con la libreria transformers y PEFT; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma2-Maternal-loRA | Adaptador sobre base E4B | No disponible | 94,6 % respuestas precisas (juez LLM); 31,9 % opcion multiple | agpl-3.0-and-hai-def | Hugging Face (14 descargas) |
| google/medgemma-2-e4b-it (base) | ~4B (E4B) | No disponible | 93,3 % respuestas precisas; 7,8 % opcion multiple | Health AI Developer Foundations | Hugging Face |
| Adaptador anterior de Dawa Health | Adaptador sobre base E4B | No disponible | Entrenado con lr 1e-4; sin metricas publicadas aqui | agpl-3.0-and-hai-def | Hugging Face (dawahealth/MedGemma2-Maternal-loRA) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo puede afirmar informacion incorrecta con seguridad: un 5,4 % de 1.588 respuestas libres fueron juzgadas como no precisas y un 1,8 % como daninas, con 27 de las 28 marcadas en la categoria materna y neonatal. Ninguna respuesta fue revisada manualmente.
- El ajuste fino no elimino el riesgo de respuestas daninas: el modelo base tenia 31 marcas daninas frente a 28 del adaptador.
- Rendimiento pobre en preguntas de opcion multiple (31,9 % de acierto) y un tercio de respuestas sin opcion utilizable; no debe usarse para examenes medicos.
- Las puntuaciones del juez LLM no detectan todos los errores y su concordancia con clinicos no ha sido validada.
- No ha sido entrenado ni evaluado para imagen o audio, pese a que el modelo base es multimodal.
- No debe usarse para diagnostico, triaje de emergencias, decisiones de tratamiento, consejo de medicacion o dosificacion, ni como sustituto de un profesional sanitario.
- El soporte de lenguas locales (Zimbabue y Zambia) no esta documentado ni revisado por hablantes nativos.
- Uso comercial restringido: la licencia AGPL-3.0 y los terminos de Health AI Developer Foundations imponen obligaciones de copyleft y condiciones adicionales de uso.
- Es un artefacto de investigacion sin validacion clinica; cualquier salida mostrada a pacientes debe ser revisada por clinicos.
- La model card contiene secciones sin completar (financiador, idiomas del entrenamiento, enlace al dataset, confirmacion de licencia), lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tarirozw/MedGemma2-Maternal-loRA
- Modelo base: https://huggingface.co/google/medgemma-2-e4b-it
- Repositorio de Dawa Health: https://huggingface.co/dawahealth/MedGemma2-Maternal-loRA
- Web de Dawa Health: https://dawa-health.com/
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.en.html
- Paper de referencia (QLoRA): https://arxiv.org/abs/1910.09700
- Paper de referencia (MedGemma 2): https://arxiv.org/abs/2507.05201
