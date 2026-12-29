# taiger7196/Skydiver-V1

## Resumen

Skydiver-V1 es un modelo de decisión de tipo "decision model" publicado por el usuario taiger7196 en Hugging Face, presentado por su autor como una alternativa local y sin cuotas de uso a los agentes computer-use en la nube. Se distribuye como un fine-tune de su propio modelo base (taiger7196/Skydiver-V1-Base) y está orientado a asistencia de escritorio en tiempo real, enrutado de tareas supervisado y selección de acciones sobre interfaz de usuario.

Los metadatos del Hub indican 1.728.801.536 parámetros (aproximadamente 1,73 mil millones) y un tamaño de repositorio de 3,5 GB. El etiquetado incluye las categorías `agent`, `computer-use`, `guardrails`, `vision-grounding` y `audio-vad`, lo que sugiere capacidades de grounding visual y detección de actividad de voz, aunque la model card no aporta detalles técnicos sobre cómo se implementan.

La información pública disponible es muy escasa: la propia model card advierte de que "el software no está listo", no se declara licencia, no se especifican idiomas y no se publican benchmarks. Debe tratarse, por tanto, como un modelo experimental de autor individual, no como un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag `lfm3` sugiere una familia tipo LFM, sin confirmar) |
| Parametros totales | 1.728.801.536 (aprox. 1,73 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (con `custom_code`, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna. Los tags del Hub incluyen `lfm3` y `custom_code`, lo que apunta a una implementación basada en la familia LFM (Liquid Foundation Models) con código personalizado que debe cargarse con `trust_remote_code=True`. No se especifica si se trata de un transformer denso, un modelo híbrido o una variante SSM.

El modelo es un fine-tune sobre `taiger7196/Skydiver-V1-Base`, según los campos `base_model` y `base_model:finetune` del Hub. No se publican datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. Tampoco hay información sobre innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y toma de decisiones orientada a acciones, según la descripción del autor como "Decision Model".
- Computer-use: selección de acciones y enrutado de tareas sobre interfaz de escritorio, según los tags `agent` y `computer-use`.
- Vision-grounding: el tag sugiere localización de elementos visuales, sin detalles sobre resolución, encoder o formato de entrada.
- Audio-VAD: el tag indica detección de actividad de voz, sin especificar modelo de audio ni latencias.
- Guardrails: el tag apunta a mecanismos de salvaguarda, sin documentación sobre su funcionamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: declarado de forma genérica ("supervised task routing"), sin detalles de bucle agéntico.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia de escritorio en tiempo real: el modelo está diseñado para ejecutarse en hardware de consumo y decidir la siguiente acción del usuario sobre la UI, con latencia baja al no depender de la nube.
- Enrutado supervisado de tareas: puede clasificar una petición y dirigirla a la herramienta o flujo adecuado, siempre con confirmación humana según la model card.
- Selección de acciones en automatizaciones locales: útil en scripts de automatización de escritorio donde se requiere decidir entre varias acciones discretas sin enviar datos a un servicio externo.
- Grounding visual para asistentes de accesibilidad: el tag `vision-grounding` permitiría localizar controles en pantalla para usuarios con dificultades motoras, aunque no hay documentación de precisión.
- Detección de actividad de voz en pipelines de voz locales: el tag `audio-vad` sugiere su uso como etapa de segmentación en asistentes de voz on-device.
- Filtrado con guardrails en flujos locales: aplicar salvaguardas antes de ejecutar acciones potencialmente destructivas, dado el énfasis del autor en confirmación humana.
- Prototipado de agentes computer-use sin cuotas: alternativa para desarrolladores que quieran experimentar con agentes locales sin coste por uso, asumiendo que el software "no está listo" según el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,73 B parámetros, en FP16 serían unos 3,5 GB de pesos; en cuantización de 8 bits, aproximadamente 1,8 GB; en 4 bits, en torno a 1 GB (estimación a partir del número de parámetros, no confirmada por el autor).
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores, siempre que la implementación `custom_code` sea compatible.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño de 1,73 B parámetros, aunque no hay confirmación oficial.
- Opciones de despliegue: no disponible. Al requerir `custom_code`, es probable que necesite `transformers` con `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de Skydiver-V1 que permitan una comparación rigurosa. Como referencia de categoría (modelos pequeños de 1-3 B orientados a agentes), se listan alternativas sin comparar métricas, ya que no hay benchmarks publicados:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Skydiver-V1 | 1,73 B | no disponible | no disponible | Hugging Face (taiger7196) |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32K (según documentación pública) | Apache 2.0 (según documentación pública) | Hugging Face |
| Llama-3.2-1B-Instruct | 1,2 B | 128K (según documentación pública) | Llama 3.2 Community License | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7 B | 8K (según documentación pública) | Apache 2.0 (según documentación pública) | Hugging Face |

La comparación de rendimiento no está disponible porque Skydiver-V1 no publica benchmarks.

## Limitaciones y advertencias

- El propio autor advierte de que "el software no está listo"; no debe usarse en producción sin validación exhaustiva.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido.
- No se especifican idiomas soportados; el rendimiento multilingüe es desconocido.
- No hay benchmarks ni evaluación de sesgos, por lo que el riesgo de alucinación y los sesgos conocidos son no disponibles.
- La model card excluye explícitamente acciones de alto riesgo sin confirmación humana (transacciones financieras, operaciones destructivas de ficheros).
- Requiere `custom_code` (`trust_remote_code=True`), lo que implica ejecutar código del autor al cargar el modelo: riesgo de seguridad a evaluar.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin historial de uso ni comunidad que lo respalde.
- Los tags `vision-grounding` y `audio-vad` no están respaldados por documentación técnica en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/taiger7196/Skydiver-V1
- Modelo base: https://huggingface.co/taiger7196/Skydiver-V1-Base
