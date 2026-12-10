# reaperdoesntknow/Qwen3.5-4B-Opus-Distil

## Resumen

Qwen3.5-4B-Opus-Distil es un ajuste fino del modelo Qwen3.5-4B, un transformer denso de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones), distribuido en formato GGUF por el usuario reaperdoesntknow. El modelo se presenta como una destilación orientada a reproducir el comportamiento de un modelo mayor (referido en el nombre como "Opus"), y está etiquetado como vision-language-model, lo que indica soporte multimodal de imagen y texto. El repositorio incluye tanto pesos cuantizados Q4_K_M como un proyector multimodal en BF16.

La relevancia de esta ficha radica en que se trata de un modelo pequeño, empaquetado para ejecución local con llama.cpp, lo que permite desplegarlo en hardware de consumo. Sin embargo, la información pública es muy escasa: no hay model card sustantiva, no se declaran licencia ni idiomas, y no se publican resultados de benchmarks. Cualquier evaluación en producción debe partir de una validación empírica propia.

El autor lo publica bajo el paraguas de Unsloth, herramienta empleada para el ajuste fino y la conversión a GGUF. La fecha de creación del repositorio es el 3 de julio de 2026 y la última actualización el 9 de diciembre de 2026, con 3.264 descargas acumuladas y un único "like", lo que sugiere una adopción limitada y poca validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), con proyector multimodal para vision |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y BF16 (proyector mmproj) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); repo de 3,4 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de aproximadamente 4,2 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino de destilación (denominado "project-opus-distil" en los nombres de fichero) y se añadió un proyector multimodal que habilita la entrada de imágenes, tal como refleja la etiqueta vision-language-model y la presencia del fichero BF16-mmproj.gguf. El entrenamiento y la conversión a GGUF se realizaron con Unsloth, según declara el autor.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de destilación, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá del propio pipeline de cuantización y del proyector visual. La ausencia de model card detallada impide verificar la calidad o el alcance del proceso de destilación.

## Capacidades

- Generación de texto conversacional, según la etiqueta "conversational" del repositorio.
- Procesamiento multimodal de imagen y texto (vision-language-model), con proyector mmproj incluido.
- Ejecución local mediante llama.cpp, con soporte de plantilla de chat vía la opción `--jinja`.
- Compatibilidad declarada con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso y uso como agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse en un equipo de sobremesa con llama.cpp y ofrecer respuestas multi-turno sin conexión, aprovechando su tamaño reducido y su formato GGUF.
- Análisis de imágenes en local: gracias al proyector multimodal, puede emplearse para describir capturas, extraer texto de imágenes o responder preguntas sobre contenido visual en flujos privados.
- Prototipado rápido de aplicaciones de visión y lenguaje: su tamaño de 4,2 B y la cuantización Q4_K_M permiten iterar en estaciones de trabajo sin GPU de datacenter.
- Evaluación de destilaciones: útil como caso de estudio para comparar el comportamiento de un modelo pequeño destilado frente a su base Qwen3.5-4B original.
- Integración en pipelines de llama.cpp: al ser compatible con `llama-cli` y `llama-mtmd-cli`, encaja en scripts y herramientas existentes del ecosistema.
- Experimentación educativa: adecuado para demostrar ajuste fino con Unsloth y conversión a GGUF en cursos o talleres, dado el reducido coste de cómputo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: en torno a 2,5-3 GB para los pesos, más overhead de contexto y del proyector visual; presupuesto práctico de 4-6 GB.
- VRAM estimada para BF16 del proyector: el proyector mmproj en BF16 añade un consumo adicional moderado (del orden de cientos de MB), no cuantificado en la información disponible.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4070) para Q4_K_M; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), y por extensión herramientas compatibles con GGUF como Ollama o LM Studio (no verificadas en la información disponible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Opus-Distil | 4,2 B | no disponible | no disponible | GGUF | Destilación con vision, publicada por un tercero |
| Qwen3.5-4B (base) | 4,2 B | no disponible | no disponible | safetensors/GGUF | Modelo original sin destilar ni proyector visual |
| Gemma 3 4B | aproximadamente 4 B | 128 K (según versión) | Gemma Terms | safetensors/GGUF | Alternativa multimodal de tamaño similar |
| Llama 3.2 3B | 3,2 B | 128 K | Llama Community License | safetensors/GGUF | Alternativa texto de tamaño cercano |

Los datos de los modelos comparativos provienen de conocimiento general y deben verificarse contra sus fichas oficiales; la información proporcionada no incluye comparativas directas.

## Limitaciones y advertencias

- La licencia no está declarada, lo que impide determinar si el uso comercial está permitido; debe consultarse al autor antes de cualquier despliegue en producción.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que limita la planificación de aplicaciones multilingües o de contexto largo.
- Al ser una destilación no oficial de Qwen3.5-4B, puede heredar sesgos del modelo base y presentar alucinaciones no caracterizadas.
- No hay benchmarks publicados, por lo que el rendimiento real es desconocido y debe medirse empíricamente.
- El proceso de destilación hacia un comportamiento "Opus" no está documentado; la fidelidad de la imitación es incierta.
- La adopción comunitaria es muy baja (1 like, 3.264 descargas), lo que reduce la validación externa y el soporte disponible.
- El proyector visual en BF16 requiere gestionar dos ficheros (pesos cuantizados y mmproj) y usar `llama-mtmd-cli`, lo que añade complejidad operativa.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en pipelines automatizados.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Opus-Distil
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- llama.cpp (repositorio): https://github.com/ggml-org/llama.cpp
