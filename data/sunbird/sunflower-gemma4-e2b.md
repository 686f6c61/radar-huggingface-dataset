# Sunbird/Sunflower-Gemma4-E2B

## Resumen

Sunflower-Gemma4-E2B es un modelo multimodal de tipo image-text-to-text desarrollado por Sunbird, obtenido mediante ajuste fino (fine-tuning) del modelo base google/gemma-4-E2B-it de Google. Su propósito principal es cubrir tareas de visión, lenguaje y audio con especial énfasis en lenguas africanas, un nicho tradicionalmente desatendido por los grandes modelos generalistas. El modelo combina capacidades de conversación, traducción automática y reconocimiento automático del habla (ASR) en un único checkpoint.

Con 5.104.297.539 parámetros totales según los metadatos del Hub y un tamaño de repositorio de 30,9 GB, el modelo se distribuye en formato safetensors bajo la librería transformers. Soporta más de 70 idiomas, incluyendo inglés, francés y una amplia lista de lenguas africanas como suajili, yoruba, zulú, hausa, amhárico, wolof, xhosa e igbo, entre muchas otras.

Su relevancia actual radica en la combinación de una licencia permisiva (Apache 2.0), un modelo base moderno de Google (familia Gemma 4) y un enfoque explícito en multilingüismo africano con soporte de audio e imagen, lo que lo convierte en una opción poco común para proyectos de inclusión lingüística y despliegue en contextos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Gemma 4, multimodal image-text-to-text) |
| Parametros totales | 5.104.297.539 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Más de 70: inglés (eng), francés (fra) y lenguas africanas como ach, adh, afr, aka, alz, amh, bam, bem, ber, bfa, cgg, dag, dga, din, ewe, ful, gwr, hau, ibo, ikx, kab, kau, kdi, kdj, keo, kik, kin, kln, koo, kpo, kpz, laj, led, lgg, lin, lsm, lth, luc, lug, luo, luy, mhi, mlg, myx, nbl, nuj, nya, nyn, nyo, orm, pcm, pok, rub, ruc, run, rwm, sna, som, sot, swa, teo, tlj, tsn, ttj, wol, xho, xog, yor, zul |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. Por los metadatos del Hub, se trata de un modelo multimodal de tipo image-text-to-text construido sobre google/gemma-4-E2B-it, lo que implica una arquitectura de la familia Gemma 4 con capacidad de procesar entradas de imagen y texto. El sufijo "E2B" del modelo base sugiere una variante eficiente de la familia Gemma 4, aunque no se especifican detalles de parámetros activos ni de mecanismos de atención.

El entrenamiento se realizó mediante fine-tuning sobre el modelo base ya ajustado para instrucciones (it). Los datasets referenciados en los metadatos son Sunbird/sunflower-pretrain-data, Sunbird/speech y Sunbird/sunflower-posttrain-data, lo que indica un pipeline de preentrenamiento y postentrenamiento con datos propios de Sunbird, incluyendo datos de habla. No se especifica el número de tokens de entrenamiento, la composición exacta de los datasets ni si se emplearon técnicas como RLHF o DPO en el postentrenamiento.

## Capacidades

- Generación de texto y conversación multi-turno en más de 70 idiomas, con especial cobertura de lenguas africanas.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite tareas de comprensión visual y respuesta a consultas sobre imágenes.
- Reconocimiento automático del habla (ASR) y procesamiento de audio, según las etiquetas del modelo.
- Traducción automática entre inglés, francés y lenguas africanas.
- Capacidades conversacionales orientadas a asistencia y diálogo.
- No se documenta explícitamente soporte de tool calling, function calling, agentes o razonamiento multi-paso en la información disponible.
- No se documenta un modo de razonamiento extendido (thinking mode) ni otras capacidades especiales más allá de las etiquetas indicadas.

## Casos de uso

- Traducción automática para servicios públicos en África: el modelo puede traducir entre inglés, francés y decenas de lenguas africanas (suajili, yoruba, hausa, amhárico, wolof, zulú, etc.), lo que resulta adecuado para portales administrativos, sanidad o educación en regiones multilingües donde los modelos generalistas tienen cobertura escasa.
- Reconocimiento automático del habla en contextos de baja representación: gracias a su soporte de audio y lenguas africanas, puede emplearse para transcribir grabaciones en idiomas como suajili o xhosa en aplicaciones de atención telefónica o archivo de audio comunitario.
- Atención al cliente multilingüe: el modelo puede gestionar conversaciones multi-turno en inglés, francés y lenguas locales, integrándose en chatbots de soporte para usuarios que no hablan las lenguas dominantes.
- Accesibilidad visual con descripción de imágenes en lengua local: al ser un modelo image-text-to-text, puede describir imágenes o responder preguntas sobre ellas en lenguas africanas, útil en aplicaciones de asistencia para personas con discapacidad visual.
- Digitalización y análisis de documentos con imagen: puede procesar capturas o fotografías de documentos y extraer o resumir información en el idioma del usuario, aplicable a trámites administrativos o educativos.
- Investigación lingüística y creación de corpus: el modelo puede generar y traducir texto en lenguas africanas de bajos recursos, sirviendo como herramienta de apoyo para lingüistas y para la construcción de datasets paralelos.
- Educación y tutoría multilingüe: puede actuar como asistente conversacional en escuelas que imparten clase en lenguas locales, respondiendo dudas en texto o sobre materiales visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5.104.297.539 parámetros en precisión completa (fp16/bf16), se requieren aproximadamente 10-11 GB solo para los pesos, más memoria adicional para el contexto y los procesadores multimodales. En cuantización de 8 bits, alrededor de 5-6 GB; en 4 bits, alrededor de 3-4 GB. Estas cifras son estimaciones basadas en el número de parámetros, no datos oficiales del modelo.
- GPU recomendadas: para inferencia en fp16 se recomienda al menos una GPU con 16-24 GB de VRAM (RTX 4090, A10, L4). Para despliegues de mayor throughput, A100 (40/80 GB) o H100.
- Cabe en GPU de consumo: sí, en tarjetas con 16-24 GB (RTX 4080, RTX 4090) usando fp16 o cuantización; en tarjetas de 8-12 GB sería necesario cuantizar a 4-8 bits.
- Opciones de despliegue: al estar en formato transformers y safetensors, es compatible con transformers, vLLM y TGI. No se confirma compatibilidad con llama.cpp u Ollama en la información disponible (dependerá de si existen conversiones GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Idiomas africanos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sunflower-Gemma4-E2B | 5,1 mil millones | No disponible | Sí (imagen, texto, audio) | Más de 70 lenguas africanas | Apache 2.0 | Gated en Hugging Face |
| google/gemma-4-E2B-it | No disponible | No disponible | Sí (modelo base) | Cobertura general, sin foco africano | Gemma license (no disponible en detalle) | Público en Hugging Face |
| Modelos generalistas de ~5B (p. ej. variantes de la familia Gemma) | ~5 mil millones | Variable | Algunos con visión | Cobertura limitada | Variable | Público |

No se dispone de información suficiente para comparar con alternativas específicas de modelos centrados en lenguas africanas (como variantes de AfroLM o similares); los datos de rendimiento comparativo no están disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un fine-tuning sobre datos propios de Sunbird, los sesgos dependerán de la composición de Sunbird/sunflower-pretrain-data y Sunbird/sunflower-posttrain-data, no detallada.
- Riesgo de alucinación: no evaluado en la información disponible; como modelo generativo multimodal, es esperable un riesgo de alucinación en tareas de descripción de imagen y traducción, especialmente en lenguas de bajos recursos.
- Limitaciones de contexto o idioma: la longitud de contexto no está especificada. La cobertura de más de 70 idiomas no implica calidad homogénea; las lenguas con menos datos de entrenamiento pueden tener un rendimiento inferior.
- Restricciones de licencia: la licencia es Apache 2.0, permisiva para uso comercial, pero el acceso al modelo es restringido (gated) y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Caveats para producción: el modelo base google/gemma-4-E2B-it puede estar sujeto a su propia licencia de Google; conviene revisar los términos del modelo base además de la licencia Apache 2.0 del fine-tuning. No hay benchmarks publicados que permitan validar el rendimiento en producción.
- El tamaño del repositorio (30,9 GB) es considerable para un modelo de 5,1 mil millones de parámetros, lo que sugiere la inclusión de múltiples archivos o pesos en precisión completa; verificar el formato antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Sunbird/Sunflower-Gemma4-E2B
- Modelo base: google/gemma-4-E2B-it (referenciado en los metadatos del Hub)
- Datasets referenciados: Sunbird/sunflower-pretrain-data, Sunbird/speech, Sunbird/sunflower-posttrain-data
- No se han encontrado en la búsqueda web enlaces relevantes al modelo; los resultados de búsqueda para "Sunbird" corresponden a entidades no relacionadas (una app de mensajería, una empresa de software DCIM, una empresa solar y una especie de ave), por lo que no se incluyen.
