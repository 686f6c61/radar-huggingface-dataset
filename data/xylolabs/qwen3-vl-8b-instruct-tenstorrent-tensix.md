# Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix

## Resumen

Qwen3-VL-8B-Instruct-Tenstorrent-Tensix es una cuantización en formato BFP4 (bloque de coma flotante de 4 bits) del modelo visión-lenguaje Qwen3-VL-8B-Instruct de Alibaba Qwen, realizada por Xylolabs para su ejecución sobre aceleradores NPU Tenstorrent Tensix (Wormhole y Blackhole). El modelo base es un transformer multimodal denso de 8.000 millones de parámetros con ventana de contexto nativa de 256.000 tokens, ampliable hasta 1 millón, orientado a tareas de imagen-texto, vídeo, OCR multilingüe y razonamiento visual.

La versión cuantizada reduce el checkpoint a 8,3 GB empaquetados en tiles Tensix, con una divergencia media de KL de 0,0253 respecto al modelo en BF16. La cuantización aplica bfloat4_b en las capas MLP, bfloat8_b en la atención y mantiene el resto en bf16, lo que permite desplegar un modelo multimodal de 8B en hardware Tenstorrent con una pérdida de calidad mínima.

Es relevante porque demuestra la viabilidad de ejecutar modelos visión-lenguaje de última generación fuera de GPUs NVIDIA, sobre silicio diseñado específicamente para inferencia de IA, y porque el formato de cuantización BFP4 empaquetado en tiles Tensix es una alternativa abierta (licencia Apache 2.0) a los formatos propietarios de cuantización para aceleradores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (ViT + LLM) con Interleaved-MRoPE, DeepStack y Text-Timestamp Alignment |
| Parametros totales | 8.000 millones (modelo base Qwen3-VL-8B-Instruct) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 256.000 tokens nativa, ampliable a 1.000.000 |
| Tipos de cuantizacion | BFP4: MLP en bfloat4_b, atención en bfloat8_b, resto en bf16 |
| Idiomas soportados | en, ko (etiquetados en el repo); el modelo base soporta OCR en 32 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (tensix_pack.json, quant4.json); descomprimible a safetensors/bf16 |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct emplea un transformer multimodal denso que combina un codificador visual ViT con un LLM de 8B parámetros. Incorpora tres innovaciones arquitectónicas destacadas: Interleaved-MRoPE, que asigna frecuencias posicionales de forma completa sobre tiempo, anchura y altura para mejorar el razonamiento en vídeo de largo horizonte; DeepStack, que fusiona características ViT de múltiples niveles para capturar detalles finos y mejorar la alineación imagen-texto; y Text-Timestamp Alignment, que sustituye a T-RoPE para localizar eventos con precisión de marca temporal en vídeo.

La versión distribuida por Xylolabs no reentrena el modelo: aplica una cuantización post-entrenamiento con GPTQ a bloques de precisión mixta (bfloat4_b en MLP, bfloat8_b en atención) y empaqueta los pesos en formato de tiles Tensix. El checkpoint resultante ocupa 8,316 GB y presenta una KL media de 0,0253 frente al BF16 de referencia. El proceso de cuantización y empaquetado está implementado en el repositorio tensix-bfp-gptq, y la inferencia se realiza con tensix-runner (versión e4361257 o posterior).

## Capacidades

- Generación de texto y razonamiento multimodal (imagen-texto y vídeo-texto).
- Comprensión visual avanzada: percepción espacial 2D y 3D, posiciones de objetos, oclusiones y puntos de vista.
- Agente visual: reconoce elementos de interfaces PC/móvil, comprende funciones e invoca herramientas para completar tareas.
- Codificación visual: genera diagramas Draw.io, HTML, CSS y JavaScript a partir de imágenes o vídeos.
- OCR en 32 idiomas, robusto en condiciones de baja luz, desenfoque e inclinación; mejor manejo de caracteres raros o antiguos y jerga técnica.
- Comprensión de vídeo de larga duración con indexación a nivel de segundo y recuperación completa.
- Razonamiento STEM y matemáticas con análisis causal y respuestas basadas en evidencia.
- Reconocimiento visual amplio: celebridades, anime, productos, puntos de referencia, flora y fauna.
- Comprensión de texto a la par de LLMs puros, con fusión texto-visión sin pérdida.
- Soporte de contexto largo (256K nativo, hasta 1M ampliable) para libros y documentos extensos.

## Casos de uso

- Automatización de interfaces (GUI agents): el modelo puede operar interfaces de PC o móvil reconociendo elementos, comprendiendo su función e invocando herramientas para completar flujos de trabajo, gracias a su capacidad de agente visual y su contexto de 256K tokens.
- Digitalización de documentos con OCR multilingüe: procesa documentos extensos en 32 idiomas, incluyendo caracteres raros o antiguos, con análisis de estructura de documentos largos y robustez ante condiciones de captura deficientes.
- Análisis de vídeo de vigilancia o deportivo: con indexación a nivel de segundo y contexto ampliable a 1M tokens, permite localizar eventos concretos en grabaciones de horas de duración y razonar sobre dinámicas temporales.
- Generación de código frontend desde maquetas: convierte capturas de pantalla o vídeos de interfaces en código HTML/CSS/JS o diagramas Draw.io, útil en pipelines de diseño a producción.
- Razonamiento STEM asistido: resuelve problemas de matemáticas y ciencias con análisis causal basado en evidencia visual, adecuado para herramientas educativas o de análisis técnico.
- Despliegue en hardware Tenstorrent: al estar cuantizado para NPUs Wormhole y Blackhole, permite ejecutar un modelo multimodal de 8B en entornos sin GPUs NVIDIA, reduciendo costes en centros de datos con aceleradores Tensix.
- Asistencia en robótica y IA encarnada: su percepción espacial 3D y grounding permiten interpretar escenas y posiciones de objetos para planificación de movimiento en sistemas embebidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card referencia gráficas de rendimiento multimodal y de texto puro del modelo base (Qwen3-VL-8B-Instruct) alojadas en los servidores de Qwen, pero no incluye los valores numéricos en el texto. El único dato cuantitativo disponible es la divergencia KL media de la cuantización respecto al BF16: 0,0253.

## Requisitos de hardware

- VRAM estimada: no aplica en sentido estricto, ya que el modelo está empaquetado para NPUs Tenstorrent Tensix (Wormhole, Blackhole), no para GPU. El tamaño del checkpoint es de 8,316 GB.
- GPU recomendadas: no aplica para el formato nativo; para ejecutar el modelo base sin cuantizar se requeriría una GPU con al menos 16 GB de VRAM (BF16) o una cuantización estándar (GGUF, AWQ) en GPUs consumer de 8-12 GB.
- Cabe en consumer GPU: el formato nativo no; el modelo base en cuantización de 4 bits sí cabría en GPUs consumer de 8-12 GB.
- Opciones de despliegue: tensix-runner (e4361257 o posterior) para el formato empaquetado; para el modelo base, vLLM, llama.cpp, Ollama, TGI o Transformers tras desempaquetar con tensix_bfp.packed.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-VL-8B-Instruct-Tenstorrent-Tensix | 8B | 256K (hasta 1M) | Apache 2.0 | Hugging Face (Xylolabs) |
| Qwen3-VL-8B-Instruct (base) | 8B | 256K (hasta 1M) | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-VL-4B-Instruct | 4B | 256K | Apache 2.0 | Hugging Face (Qwen) |

La diferencia principal frente al modelo base es el formato de pesos (tiles Tensix BFP4 frente a safetensors BF16) y el hardware objetivo (NPU Tenstorrent frente a GPU). El rendimiento en tareas debería ser equivalente al base con la pérdida de calidad medida por la KL de 0,0253.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia de KL de 0,0253 respecto al BF16; en tareas sensibles a precisión numérica puede degradarse el rendimiento.
- El formato de pesos está empaquetado en tiles Tensix y requiere tensix-runner e4361257 o posterior; no es directamente cargable en Transformers sin desempaquetar.
- Los idiomas etiquetados en el repo son solo en y ko, aunque el modelo base soporta OCR en 32 idiomas; el soporte multilingüe completo no está verificado en esta versión.
- Riesgo de alucinación inherente a los modelos de lenguaje y visión-lenguaje, especialmente en OCR de documentos degradados o vídeos de baja calidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-8B-Instruct tiene su propia licencia Apache 2.0; los cambios de la cuantización están documentados en NOTICE.
- El repositorio ha sufrido cambios frecuentes de estructura (renombrados, eliminación de carpetas); conviene fijar la versión de tensix-runner y el commit del checkpoint en producción.
- No hay benchmarks publicados en la información disponible que permitan comparar el rendimiento de la versión cuantizada frente a otras alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper Qwen3-VL (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Paper Qwen2.5-VL (arXiv:2502.13923): https://arxiv.org/abs/2502.13923
- Paper Qwen2-VL (arXiv:2409.12191): https://arxiv.org/abs/2409.12191
- Paper Qwen-VL (arXiv:2308.12966): https://arxiv.org/abs/2308.12966
