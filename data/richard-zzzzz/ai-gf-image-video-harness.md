# Richard-ZZZZZ/ai-gf-image-video-harness

## Resumen

`Richard-ZZZZZ/ai-gf-image-video-harness` no es un modelo de pesos en el sentido habitual, sino un repositorio de código, referencias y LoRAs auxiliares (0,8 GB) para construir un pipeline de generación de imagen y vídeo condicionado por diálogo, orientado a contenido para adultos. Lo publica el usuario Richard-ZZZZZ bajo licencia MIT y con fecha de creación en octubre de 2026 y última actualización en noviembre de 2026. El repositorio acumula 36 descargas y 1 like en el momento de la consulta.

El sistema encadena un extractor de estado conversacional (`ChatStateExtractor`) que convierte el diálogo en un delta de estado visual, un supervisor que orquesta la generación, y un módulo denominado "Qwen PE-I2I" (image-to-image con edición de prompts) que produce imágenes condicionadas por una secuencia de referencias (imagen previa, cara, acción, anatomía y pose). Opcionalmente, la salida se anima mediante modelos de image-to-video como Wan o PinkCherry. El repositorio no incluye los pesos base (decenas de GB); estos deben obtenerse por separado según `EXTERNAL_WEIGHTS.md`.

Su relevancia es acotada: se trata de un snapshot reproducible de un proyecto personal para continuar el desarrollo tras una migración de máquina, no de un modelo entrenado y publicado con model card técnica. La información disponible no permite caracterizar arquitectura de red, número de parámetros ni datos de entrenamiento del componente generativo, que reside en dependencias externas (Qwen-Image y modelos I2V de terceros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio es un harness de orquestación; el generador subyacente es Qwen-Image PE-I2I según la model card, sin especificar variante ni arquitectura interna) |
| Parametros totales | No disponible (los pesos base no se incluyen; el repo pesa 0,8 GB e incluye LoRA y referencias) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la model card está en inglés y chino; no se declaran idiomas del pipeline) |
| Licencia | MIT |
| Formato de pesos | Safetensors para las LoRA incluidas (`refs/loras/*.safetensors`); los pesos base se obtienen externamente en formato no especificado |

## Arquitectura y entrenamiento

La model card describe un pipeline modular, no una red neuronal única. El flujo es: diálogo → `ChatStateExtractor` → delta de estado visual → supervisor → Qwen PE-I2I (con amplificación de microdetalle erótico y refuerzo NSFW) → imágenes de condición en orden `previous? → face → action → anatomy → pose?` → edición multi-imagen vía AIAPI o `generate.py` local con LoRA opcional → I2V opcional con Wan o PinkCherry. La prioridad declarada es galería de acciones sobre pose, descartando la imagen previa en acciones fuertes y activando anatomía en exposiciones.

No se aportan datos sobre el entrenamiento del generador subyacente: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO. El repositorio incluye una LoRA denominada FemaledVaginus junto con prompts de sistema NSFW y un complemento de microdetalle erótico, pero la model card no documenta su dataset de entrenamiento, hiperparámetros ni evaluación. Se menciona que `diffusers` debe ser lo bastante reciente para `QwenImage21Pipeline`, con commit fijado en `requirements.txt`, lo que sugiere dependencia de una versión concreta de la librería más que de una innovación técnica propia.

## Capacidades

- Generación de imágenes condicionada por estado conversacional: traduce el diálogo en un estado visual y lo usa como condición de edición.
- Edición multi-imagen: acepta varias imágenes de referencia (cara, acción, anatomía, pose) como condiciones simultáneas.
- Image-to-image con amplificación de detalle: el módulo PE-I2I aplica refuerzo de microdetalles tras el "lavado" del prompt.
- Generación de vídeo opcional: integración con modelos I2V (Wan, PinkCherry) para animar la imagen resultante.
- Orquestación por supervisor con reglas de prioridad (acción > pose, descarte de imagen previa en acciones fuertes).
- Modo offline de prueba en seco: `scripts/tests/test_harness_offline.py` y `run_chat_pipeline.py --dry-run --vlm-mock` funcionan sin pesos base.
- Soporte de LoRA: carga de LoRA NSFW obligatoria desde `refs/loras/`.
- No se documentan capacidades de tool calling, agentes multi-paso, matemáticas, código ni multilingüismo del pipeline.

## Casos de uso

- Desarrollo y depuración de pipelines de generación condicionada por diálogo: el modo dry-run con VLM simulado permite iterar sobre el orquestador (`ChatStateExtractor`, supervisor) sin descargar decenas de GB de pesos, útil para validar lógica de estados antes de invertir en infraestructura.
- Reproducción de experimentos tras migración de hardware: el snapshot incluye runs de continuidad, notas COMPARE y una nota de investigación, lo que facilita retomar el proyecto en otra máquina con resultados comparables.
- Investigación sobre condicionamiento multi-referencia: la secuencia cara → acción → anatomía → pose sirve como banco de pruebas para estudiar cómo interactúan múltiples condiciones visuales en un modelo de edición de imágenes.
- Integración de generación de vídeo I2V: el harness permite encadenar la imagen editada con Wan o PinkCherry para evaluar la coherencia temporal de la animación a partir de una condición visual concreta.
- Automatización de personajes conversacionales con estado visual persistente: el delta de estado visual permite que un personaje mantenga coherencia de apariencia a lo largo de turnos de diálogo, aplicable a prototipos de experiencias interactivas (siempre dentro del marco legal aplicable).
- Estudio de técnicas de refuerzo de detalle en edición de imagen: los informes `PE_NSFW_UNLOCK_REPORT.md` y `PE_EROTIC_DETAIL_BOOST_REPORT.md` documentan ajustes de prompt que pueden analizarse como caso de estudio de control fino mediante prompting.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. La model card indica que los pesos base ocupan "decenas de GB" y no se incluyen, pero no desglosa requisitos por componente.
- GPU recomendadas: no disponible. No se especifican modelos de GPU en la documentación proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ejecución local vía `generate.py` con `diffusers` (commit fijado en `requirements.txt`, requiere `QwenImage21Pipeline`), o edición remota vía AIAPI con URLs CDN públicas. No se mencionan vLLM, llama.cpp, Ollama ni TGI, coherente con un pipeline de difusión más que de LLM.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica modelos comparables de la misma categoría (harness de generación condicionada por diálogo con soporte I2V), y el repositorio no publica métricas que permitan una comparación objetiva.

## Limitaciones y advertencias

- Contenido NSFW explícito: el repositorio incluye imágenes de referencia anatómica, una LoRA NSFW y demos con contenido sexual. La licencia MIT no otorga permiso legal en jurisdicciones que prohíben la generación de medios adultos; la propia model card lo advierte.
- No es un modelo entrenado publicable: es un snapshot de código y referencias para continuidad de desarrollo, sin model card técnica ni evaluación.
- Pesos base ausentes: sin descargar los modelos externos (Qwen-Image, Wan/PinkCherry), el pipeline solo funciona en modo dry-run.
- Galería de poses incompleta: `refs/pose_gallery/` es solo un stub de metadatos; requiere clonar un repositorio externo o configurar `AIGF_POSE_GALLERY_ROOT`.
- Credenciales: las claves de API y URLs de túnel han sido redactadas; es necesario configurar `api/.env` desde `.env.example`.
- Dependencia frágil de versiones: `diffusers` debe incluir `QwenImage21Pipeline` con un commit concreto, lo que puede romper la reproducibilidad con actualizaciones de la librería.
- Sin datos de sesgo, alucinación o rendimiento multilingüe: no disponibles.
- Riesgo de uso indebido: la combinación de generación de imágenes de personas y contenido sexual plantea riesgos de deepfake y suplantación; no se documentan salvaguardas técnicas en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Richard-ZZZZZ/ai-gf-image-video-harness
- Galería de poses externa: https://github.com/fairyliuying/ai-pose-gallery-zh
- Documentación interna referenciada (rutas dentro del repo, no URLs públicas): `EXTERNAL_WEIGHTS.md`, `REPRODUCE.md`, `docs/USAGE_SKILL.md`, `docs/QWEN_IMAGE_PE.md`, `docs/ACTION_GALLERY.md`, `docs/POSE_GALLERY.md`, `docs/PE_NSFW_UNLOCK_REPORT.md`, `docs/PE_EROTIC_DETAIL_BOOST_REPORT.md`
- No se han encontrado en la búsqueda web papers, blogs ni demos adicionales.
