# Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen
Este repositorio contiene una cuantización de Qwen3-VL-8B-Instruct, el modelo de visión-lenguaje de 8B parámetros de la serie Qwen3-VL de Alibaba, adaptada específicamente para NPUs Tenstorrent Tensix (Wormhole y Blackhole) por Xylolabs. El modelo base resuelve tareas de razonamiento multimodal: comprensión de imágenes y vídeo, OCR multilingüe, grounding espacial, agentes visuales y generación de texto a la par con LLMs puros. La cuantización emplea BFP4 (bfloat4) en las capas MLP y BFP8 (bfloat8) en la atención, manteniendo el resto en BF16.

El interés de esta ficha no reside en el modelo base, ampliamente documentado, sino en la cuantización para hardware no-GPU. Xylolabs reporta una divergencia media de KL de 0,0253 frente a los pesos BF16, con un tamaño empaquetado de 7,152 GB frente a los 17,5 GB del repositorio completo. Esto permite ejecutar un VLM de 8,7B parámetros en aceleradores Tensix con pérdida de calidad medida y documentada.

La licencia Apache 2.0 del modelo base se mantiene, lo que facilita uso comercial. El modelo fue creado el 17 de noviembre de 2026 y actualizado el 8 de diciembre de 2026, con 106 descargas y 0 likes en el momento de redacción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (visión-lenguaje) con Interleaved-MRoPE en el codificador de visión |
| Parametros totales | 8.767.123.696 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens nativos, expandible a 1M (según model card del modelo base) |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en MLP, BFP8 (bfloat8_b) en atención, BF16 en el resto |
| Idiomas soportados | en, ko (según etiquetas del repo); el modelo base declara soporte OCR para 32 idiomas y capacidades multilingües amplias |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`), con scripts `pack_tensix.py` y `verify_grid.py` para despliegue en Tensix |
| Tamano empaquetado | 7,152 GB (frente a 17,5 GB del repo completo) |
| Divergencia KL media vs BF16 | 0,0253 |
| Libreria | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento
El modelo base Qwen3-VL-8B-Instruct es un transformer denso que combina un codificador visual con un LLM de 8B parámetros. Incorpora Interleaved-MRoPE, que asigna frecuencias completas a lo largo del tiempo para mejorar la comprensión de vídeo de larga duración, y soporta contexto nativo de 256K tokens expandible a 1M. La model card del modelo base menciona ediciones Instruct y Thinking; esta cuantización corresponde a la edición Instruct.

Sobre el entrenamiento del modelo base no se detallan en la información disponible el número de tokens, la composición del dataset ni si se aplicaron RLHF o DPO. La model card upstream cita mejoras en pretraining visual ("broader, higher-quality pretraining") y en OCR (32 idiomas frente a 19 de la generación anterior), pero sin cifras concretas.

La innovación técnica de este repositorio es la cuantización BFP (block floating point) para Tensix: los pesos MLP se almacenan en bfloat4_b y los de atención en bfloat8_b, con el resto en BF16. Xylolabs documenta el proceso en el repositorio `tensix-bfp-gptq` v0.1.0 y proporciona scripts de empaquetado y verificación (`pack_tensix.py`, `verify_grid.py`) para validar el round-trip de valores en el dispositivo.

## Capacidades
- Generación de texto y comprensión de imágenes en un único modelo multimodal (image-text-to-text).
- Razonamiento visual avanzado: análisis causal, respuestas lógicas basadas en evidencia en dominios STEM y matemáticas.
- Percepción espacial: posiciones de objetos, puntos de vista, oclusiones, grounding 2D y 3D para razonamiento espacial y embodied AI.
- Comprensión de vídeo de larga duración con recuperación completa e indexación a nivel de segundo, gracias al contexto de 256K-1M tokens.
- OCR ampliado a 32 idiomas, robusto ante poca luz, desenfoque, inclinación y caracteres raros o antiguos; mejor análisis de estructura de documentos largos.
- Agente visual: reconoce elementos de GUI de PC y móvil, entiende funciones, invoca herramientas y completa tareas.
- Generación de código visual: produce Draw.io, HTML, CSS y JS a partir de imágenes o vídeos.
- Reconocimiento visual amplio: celebridades, anime, productos, monumentos, flora y fauna.
- Comprensión de texto a la par con LLMs puros, con fusión texto-visión sin pérdida.

## Casos de uso
- Digitalización de documentos con OCR multilingüe: el modelo procesa documentos largos en 32 idiomas, mantiene la estructura (tablas, secciones) y tolera escaneos de baja calidad, lo que lo hace adecuado para pipelines de extracción de datos en back office.
- Automatización de interfaces (RPA visual): al reconocer elementos de GUI de PC y móvil e invocar herramientas, puede operar flujos de trabajo repetitivos en aplicaciones legacy sin API.
- Análisis de vídeo de vigilancia o industrial: con contexto de 256K tokens y recuperación a nivel de segundo, permite consultas sobre horas de grabación ("¿en qué minuto aparece el operario sin casco?") sin trocear el vídeo.
- Generación de prototipos de interfaz a partir de capturas: convierte una imagen de diseño en HTML/CSS/JS o en diagrama Draw.io, útil para equipos de front-end que iteran sobre mockups.
- Asistencia en robótica y embodied AI: el grounding 3D y la percepción espacial permiten interpretar escenas y localizar objetos para planificación de manipulación.
- Tutoría STEM multimodal: resuelve problemas de matemáticas y ciencias a partir de fotos de pizarras o enunciados, con razonamiento causal paso a paso.
- Despliegue en edge con NPUs Tenstorrent: al ocupar 7,15 GB empaquetados y ejecutarse en Wormhole/Blackhole, encaja en servidores de bajo consumo para inferencia multimodal en entornos con restricciones térmicas o energéticas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato cuantitativo reportado por el autor es la divergencia de la cuantización:

| Metrica | Valor |
|---|---|
| Mean KL to BF16 (BFP4 MLP + BFP8 attention) | 0,0253 |
| Tamano empaquetado | 7,152 GB |
| Evolucion (2026-11-27) | KL de 0,0318 a 0,0253; tamano de 6,40 a 7,15 GB |

## Requisitos de hardware
- VRAM: no aplica en el sentido habitual; el destino son NPUs Tenstorrent Tensix (Wormhole, Blackhole), no GPUs.
- Inferencia en GPU: los pesos en `bfp4/` pueden cargarse con `transformers` usando `dtype="bfloat16"` y `device_map="auto"`, pero la cuantización BFP está pensada para Tensix; el rendimiento en GPU no está documentado.
- Huella de almacenamiento: 7,152 GB empaquetados, lo que permite caber en GPUs de consumo con 8 GB o más si se carga en BF16 parcial, aunque no es el objetivo del repo.
- Despliegue en Tensix: `pack_tensix.py` y `verify_grid.py` (tensix-bfp-gptq v0.1.0) para empaquetar y verificar; documentación en docs.tenstorrent.com.
- Despliegue en GPU: compatible con el ecosistema `transformers` (`AutoModelForImageTextToText`, `AutoProcessor`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para esta cuantización.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Destino | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3-VL-8B-Instruct-Tenstix-BFP4 | 8,77B | 256K-1M | Apache 2.0 | NPU Tensix | Cuantización BFP4/BFP8, KL 0,0253 |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8,77B | 256K-1M | Apache 2.0 | GPU/cloud | Pesos BF16, referencia de calidad |
| Qwen3-VL-8B-Thinking | 8,77B | 256K-1M | Apache 2.0 | GPU/cloud | Edición con modo de razonamiento extendido |
| Qwen3-VL MoE (variantes mayores) | No disponible | 256K-1M | Apache 2.0 | Cloud | Arquitectura MoE para escala mayor |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias
- La cuantización introduce pérdida de calidad medible (KL 0,0253 frente a BF16); en tareas sensibles a precisión numérica (matemáticas complejas, OCR de caracteres poco frecuentes) puede degradarse más que la media.
- El repositorio declara solo los idiomas en y ko en sus etiquetas, aunque el modelo base soporta más; verificar el rendimiento en castellano antes de usarlo en producción.
- Riesgo de alucinación inherente al modelo base, especialmente en descripciones de imágenes ambiguas o documentos de baja calidad.
- El soporte está centrado en hardware Tenstorrent; el uso en GPU no está optimizado ni documentado y puede no aprovechar la cuantización BFP.
- Los scripts `pack_tensix.py` y `verify_grid.py` dependen de tensix-bfp-gptq v0.1.0; cambios de versión pueden romper el flujo de empaquetado.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse `LICENSE`, `NOTICE` y `CODE_LICENSE` según lo indicado por el autor.
- El contexto de 1M tokens es una expansión del modelo base; no se documenta en esta cuantización el comportamiento real a esa longitud ni el coste de memoria en Tensix.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Qwen Chat: https://chat.qwenlm.ai/
- Papers citados en las etiquetas: arXiv:2505.09388, arXiv:2502.13923, arXiv:2409.12191, arXiv:2308.12966
