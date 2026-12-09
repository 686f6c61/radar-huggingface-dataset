# Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix

## Resumen

Qwen3-VL-4B-Instruct-Tenstorrent-Tensix es una cuantización del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba Qwen, adaptada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El trabajo lo publica Xylolabs, que aplica su pipeline tensix-bfp-gptq para comprimir los pesos del transformer de visión-lenguaje a formatos de bloque de coma flotante (BFP4 y BFP8), reduciendo el peso empaquetado a 3,29 GB frente a los aproximadamente 8 GB del modelo base en BF16.

El modelo subyacente es un transformer denso de 4.000 millones de parámetros con capacidades de image-text-to-text: procesa imágenes y vídeo junto con texto y genera respuestas en lenguaje natural. Qwen3-VL incorpora contexto nativo de 256.000 tokens (ampliable a 1 millón), OCR en 32 idiomas, percepción espacial 2D/3D y modo agente visual capaz de operar interfaces gráficas. La cuantización de Xylolabs mantiene una divergencia KL media de 0,0284 respecto a BF16, un dato relevante para quienes necesitan desplegar el modelo en hardware NPU con restricciones de memoria.

La relevancia de esta ficha radica en que es una de las pocas distribuciones públicas de Qwen3-VL optimizadas para silicio no-GPU. Frente a las alternativas GGUF o AWQ orientadas a GPU, esta versión asume el formato de bloque nativo de Tensix, lo que condiciona tanto el hardware objetivo como las herramientas de despliegue disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (visión-lenguaje), base Qwen3-VL; Interleaved-MRoPE en el componente de atención |
| Parametros totales | 4.000 millones (modelo base Qwen3-VL-4B-Instruct) |
| Parametros activos | No aplica (arquitectura densa; la familia Qwen3-VL también tiene variantes MoE, pero esta no lo es) |
| Longitud de contexto | 256.000 tokens nativos, ampliable a 1.000.000 (según model card upstream) |
| Tipos de cuantizacion | BFP4 (MLP en bfloat4_b), BFP8 (atención en bfloat8_b), resto en BF16 |
| Idiomas soportados | Inglés y coreano declarados en la model card de esta distribución; el modelo base declara soporte multilingüe amplio y OCR en 32 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados para Tensix (carpeta `bfp4/`), con scripts `pack_tensix.py` y `verify_grid.py` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-VL-4B-Instruct: un transformer denso que combina un codificador visual con un decodificador de lenguaje, unidos mediante fusión texto-visión. La model card upstream destaca la innovación Interleaved-MRoPE, que distribuye la asignación de frecuencias a lo largo de las dimensiones temporal, de anchura y de altura para mejorar la comprensión de vídeo de larga duración y el razonamiento espacial. El contexto nativo alcanza 256.000 tokens y puede extenderse a 1 millón, lo que permite procesar libros completos o vídeos de varias horas con indexación a nivel de segundo.

El entrenamiento original (número de tokens, composición del dataset, uso de RLHF/DPO) no está detallado en la información proporcionada; la model card upstream solo describe mejoras cualitativas en pretraining visual, OCR ampliado y razonamiento multimodal. La contribución específica de Xylolabs no es reentrenar, sino cuantizar: aplica GPTQ con formatos de bloque BFP sobre el MLP (bfloat4_b) y la atención (bfloat8_b), dejando el resto en BF16. El resultado empaquetado ocupa 3,294 GB y presenta una KL media de 0,0284 frente a BF16 (frente a 0,0423 en una revisión anterior del 27 de noviembre de 2026). Los scripts de empaquetado y verificación provienen de tensix-bfp-gptq v0.1.0.

## Capacidades

- Generación de texto y razonamiento multimodal: responde preguntas sobre imágenes, gráficos, documentos y vídeo.
- Comprensión visual avanzada: reconocimiento de objetos, personajes, productos, landmarks, flora y fauna.
- OCR ampliado: 32 idiomas, robusto ante baja iluminación, desenfoque e inclinación, con mejor parsing de estructura de documentos largos.
- Percepción espacial 2D y 3D: posiciones de objetos, puntos de vista, oclusiones y grounding para IA encarnada.
- Agente visual: reconoce elementos de GUI de PC y móvil, entiende funciones e invoca herramientas para completar tareas.
- Codificación visual: genera diagramas Draw.io y HTML/CSS/JS a partir de imágenes o vídeos.
- Razonamiento STEM y matemático con análisis causal y respuestas basadas en evidencia.
- Comprensión de vídeo de larga duración con recuperación completa e indexación por segundo.
- Capacidades multilingües (el base declara cobertura amplia; esta distribución declara inglés y coreano).
- Soporte de tool calling y flujo agéntico multi-paso (heredado del base).

## Casos de uso

- Digitalización de documentos con OCR multilingüe: el modelo procesa documentos escaneados en 32 idiomas y reconstruye su estructura, adecuado por su robustez ante baja calidad de imagen y su contexto de 256K tokens para lotes de páginas.
- Automatización de interfaces gráficas: como agente visual, identifica botones, campos y menús en capturas de PC o móvil e invoca acciones, útil para testing de UI y RPA sin selectores frágiles.
- Análisis de vídeo de vigilancia o industrial: con contexto de hasta 1M tokens y grounding temporal por segundo, permite consultar eventos en grabaciones de horas sin recortes manuales.
- Asistencia en diseño front-end: genera HTML/CSS/JS y diagramas Draw.io a partir de mockups o capturas, integrándose en flujos de prototipado rápido.
- Despliegue en edge con NPU Tenstorrent: al ocupar 3,29 GB empaquetados, encaja en tarjetas Wormhole o Blackhole para inferencia local en entornos con restricciones de consumo o sin GPU disponible.
- Razonamiento STEM sobre figuras: resuelve problemas de matemáticas y ciencias que incluyen diagramas, gráficos o esquemas, con explicaciones causales paso a paso.
- Moderación de contenido visual: clasifica y describe imágenes con reconocimiento amplio de entidades, útil en pipelines de revisión automatizada.

## Benchmarks y rendimiento

La model card de esta distribución solo publica la métrica de fidelidad de cuantización; no se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Metrica | Valor |
|---|---|
| Tamano empaquetado (BFP4) | 3,294 GB |
| KL media frente a BF16 | 0,0284 |
| Revision previa (27-11-2026) | KL 0,0423, 2,82 GB |

## Requisitos de hardware

- VRAM/espacio: los pesos empaquetados ocupan 3,294 GB; en ejecución con transformers y dtype BF16 se necesita memoria adicional para activaciones y caché KV, no cuantificada en la información disponible.
- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole.
- GPU consumer: no es el destino de esta distribución; los formatos BFP de bloque no son compatibles de forma nativa con CUDA. Para GPU conviene usar el modelo base o cuantizaciones GGUF/AWQ.
- Despliegue: el ejemplo de la model card usa `transformers` (`AutoModelForImageTextToText`) con `device_map="auto"`; para Tensix se ejecutan `pack_tensix.py` y `verify_grid.py` del repositorio tensix-bfp-gptq v0.1.0. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Destino |
|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-Tenstorrent-Tensix (esta ficha) | 4B denso | 256K (1M ampliable) | Apache 2.0 | NPU Tenstorrent |
| Qwen3-VL-4B-Instruct (base) | 4B denso | 256K (1M ampliable) | Apache 2.0 | GPU/CPU en BF16 |
| Qwen3-VL (variantes MoE de la familia) | MoE, tamaño no disponible en la información | 256K (1M ampliable) | Apache 2.0 | Servidor |
| Cuantizaciones GGUF/AWQ del base | 4B denso | 256K | Apache 2.0 | GPU consumer/CPU |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Divergencia de cuantización: la KL de 0,0284 frente a BF16 implica degradación medible; conviene validar tareas sensibles (OCR de caracteres raros, grounding fino) contra el modelo base.
- Compatibilidad restringida: los formatos BFP de bloque están pensados para Tensix; no funcionan directamente en GPU ni en runtimes estándar sin conversión.
- Idiomas declarados limitados: la model card de esta distribución solo lista inglés y coreano, aunque el base declara cobertura más amplia; verificar el comportamiento en castellano antes de producción.
- Riesgo de alucinación: como todo modelo generativo multimodal, puede describir objetos o texto inexistentes en la imagen, especialmente en escenas ambiguas o documentos degradados.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible; hereda los del corpus de pretraining del base.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar `NOTICE` por los cambios introducidos y la licencia del código auxiliar (`CODE_LICENSE`).
- Fecha de publicación futura (noviembre de 2026) y ausencia de benchmarks de tareas: la madurez del ecosistema de herramientas para estos pesos es incierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Benchmarks de la distribución: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Qwen Chat: https://chat.qwenlm.ai/
- Paper Qwen3-VL (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Paper Qwen2.5-VL (arXiv:2502.13923): https://arxiv.org/abs/2502.13923
- Paper Qwen2-VL (arXiv:2409.12191): https://arxiv.org/abs/2409.12191
- Paper Qwen-VL (arXiv:2308.12966): https://arxiv.org/abs/2308.12966
