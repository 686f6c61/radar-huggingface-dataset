# Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix

## Resumen

Qwen3-VL-8B-Instruct-Tenstorrent-Tensix es una versión cuantizada del modelo multimodal Qwen3-VL-8B-Instruct de Alibaba Qwen, adaptada específicamente para ejecutarse en aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). La publica Xylolabs, que aplica su propio esquema de cuantización BFP4 (block floating point de 4 bits) sobre las capas MLP y bfloat8 sobre la atención, manteniendo el resto en bf16. El resultado es un checkpoint de 8,3 GB empaquetado en tiles Tensix, pensado para inferencia nativa en hardware NPU en lugar de GPU.

El modelo base resuelve tareas de imagen-texto-a-texto: comprensión de imágenes y vídeo, OCR multilingüe, razonamiento espacial, generación de código visual y operación de agentes sobre interfaces gráficas. Al heredar las capacidades del Qwen3-VL-8B-Instruct original, ofrece contexto nativo de 256K tokens (ampliable a 1M) y un rendimiento de comprensión de texto cercano a los LLM puros de su tamaño.

La relevancia de esta ficha radica en que es una de las pocas distribuciones públicas de un modelo visual de 8B cuantizado a 4 bits para silicio Tenstorrent, un ecosistema alternativo a NVIDIA y AMD. La licencia Apache 2.0 y la disponibilidad del runner y las herramientas de cuantización en abierto facilitan su evaluación en entornos de borde y centros de datos con NPU Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) basada en Qwen3-VL; pesos empaquetados como tiles Tensix |
| Parametros totales | 8B (heredados del modelo base Qwen3-VL-8B-Instruct) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens nativo, ampliable a 1M (según model card del modelo base) |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en MLP, bfloat8_b en atención, resto bf16; empaquetado en tiles Tensix |
| Idiomas soportados | en, ko (declarados en la model card); el modelo base soporta más idiomas, incluido OCR en 32 lenguas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`tensix_pack.json`, `quant4.json`); desmpaquetables a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un transformer denso multimodal con mejoras arquitectónicas respecto a generaciones anteriores: Interleaved-MRoPE para asignación de frecuencias posicionales sobre tiempo, anchura y altura, lo que mejora el razonamiento sobre vídeo de largo horizonte; DeepStack para fusión profunda de características visuales en el decodificador; y un codificador visual que alimenta representaciones alineadas con el espacio de texto. El entrenamiento del modelo original combina preentrenamiento multimodal a gran escala con ajuste supervisado y optimización por preferencias, aunque la model card de esta versión cuantizada no detalla el número de tokens ni la composición exacta del dataset.

La contribución específica de Xylolabs es la cuantización BFP4 con GPTQ sobre las capas MLP y bfloat8 en atención, manteniendo el resto en bf16. Según la model card, la divergencia media KL respecto a BF16 es de 0,0253, y el empaquetado conserva los valores idénticos a la rejilla sin empaquetar salvo el signo del cero (-0.0 se carga como +0.0). Los pesos se almacenan como bytes de tile TT-NN y requieren tensix-runner e4361257 o posterior para cargarse, o bien la herramienta `tensix_bfp.packed` para desmpaquetar a un checkpoint bf16 utilizable en Transformers.

## Capacidades

- Generación de texto y razonamiento multimodal: responde preguntas sobre imágenes y vídeo combinando percepción visual con razonamiento textual.
- Comprensión de vídeo de larga duración con indexación a nivel de segundo, gracias al contexto de 256K tokens.
- OCR en 32 idiomas, robusto ante baja iluminación, desenfoque, inclinación y caracteres raros o antiguos.
- Percepción espacial avanzada: posiciones de objetos, puntos de vista, oclusiones, grounding 2D y 3D para razonamiento espacial y IA encarnada.
- Agente visual: reconoce elementos de interfaz en PC y móvil, entiende funciones, invoca herramientas y completa tareas.
- Generación de código visual: produce Draw.io, HTML, CSS y JavaScript a partir de imágenes o vídeos.
- Reconocimiento visual amplio: celebridades, anime, productos, monumentos, flora y fauna.
- Razonamiento STEM y matemático con análisis causal y respuestas basadas en evidencia.
- Comprensión de texto a la par de LLM puros, con fusión texto-visión sin pérdida.
- Soporte de tool calling y razonamiento multi-paso (heredado del modelo base).

## Casos de uso

- Digitalización de documentos con OCR multilingüe: el modelo procesa escaneos en 32 idiomas, incluyendo manuscritos o documentos históricos, y devuelve texto estructurado; su robustez ante inclinación y baja iluminación lo hace adecuado para archivos reales.
- Automatización de atención al cliente con soporte visual: un agente puede recibir capturas de pantalla o fotos del producto del cliente y responder con contexto de hasta 256K tokens, manteniendo el hilo de conversación multi-turno.
- Operación de interfaces gráficas (RPA visual): el modelo identifica botones, campos y menús en capturas de PC o móvil, invoca herramientas y completa flujos de trabajo, útil para pruebas automatizadas de UI y asistentes de accesibilidad.
- Análisis de vídeo de vigilancia o deportes: con indexación a nivel de segundo y contexto largo, permite buscar eventos concretos en grabaciones de horas y responder preguntas temporales sobre lo ocurrido.
- Generación de prototipos de interfaz a partir de bocetos: convierte imágenes o wireframes en HTML/CSS/JS o diagramas Draw.io, acelerando el diseño front-end.
- Razonamiento espacial para robótica y sistemas embebidos: el grounding 3D y la percepción de oclusiones permiten planificar manipulaciones y navegación en entornos físicos.
- Evaluación de modelos en hardware Tenstorrent: investigadores que comparan NPU Tensix frente a GPU pueden desplegar este checkpoint con tensix-runner para medir latencia y calidad en tareas visuales.
- Asistente educativo STEM: resuelve problemas de matemáticas y ciencias a partir de fotos de pizarras o ejercicios, explicando el razonamiento paso a paso.

## Benchmarks y rendimiento

La información proporcionada no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para esta versión cuantizada. La model card sí reporta una métrica de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| Divergencia KL media respecto a BF16 | 0,0253 |
| Tamano empaquetado | 8,316 GB |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el checkpoint está diseñado para NPU Tensix, no para GPU. El tamaño empaquetado es de 8,3 GB.
- Hardware objetivo: aceleradores Tenstorrent Wormhole y Blackhole (Tensix NPU).
- GPU consumer: no es compatible de forma nativa; para ejecutarlo en GPU habría que desmpaquetar a bf16 (aproximadamente 16 GB en bf16) y usar Transformers, lo que requiere al menos una RTX 4090 (24 GB) o A100/H100.
- Opciones de despliegue: tensix-runner (e4361257 o posterior) para NPU Tensix; `tensix_bfp.packed` de tensix-bfp-gptq para desmpaquetar a bf16 y usar con Transformers, vLLM o llama.cpp según el formato resultante.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3-VL-8B-Instruct-Tenstorrent-Tensix | 8B | 256K (1M) | Apache 2.0 | NPU Tensix | Cuantización BFP4, KL 0,0253 |
| Qwen/Qwen3-VL-8B-Instruct | 8B | 256K (1M) | Apache 2.0 | GPU/CPU | Modelo base en bf16, sin cuantizar |
| Qwen2.5-VL-7B-Instruct | 7B | 128K | Apache 2.0 | GPU/CPU | Generación anterior, OCR en 19 idiomas |
| Llama 3.2 11B Vision | 11B | 128K | Llama 3.2 Community | GPU/CPU | Multimodal de Meta, licencia restrictiva |

La comparativa con alternativas cuantizadas para NPU es limitada: no se dispone de datos de otros modelos Tensix en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia media KL de 0,0253 respecto a BF16; puede degradar tareas sensibles a precisión como OCR de caracteres raros o razonamiento matemático fino.
- El modelo hereda los sesgos del Qwen3-VL-8B-Instruct original; no se han publicado evaluaciones de sesgo específicas para esta versión cuantizada.
- Riesgo de alucinación en descripciones visuales y respuestas de razonamiento, especialmente con imágenes ambiguas o de baja calidad.
- Idiomas declarados oficialmente: en y ko; el resto de idiomas del modelo base no están garantizados en esta distribución.
- Requiere hardware Tenstorrent Tensix y tensix-runner e4361257 o posterior; no es un checkpoint plug-and-play para GPU sin desmpaquetado previo.
- El formato de pesos empaquetado en tiles Tensix no es directamente legible por herramientas estándar de Hugging Face; hay que usar las utilidades de Xylolabs.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el NOTICE por los cambios introducidos respecto al modelo base.
- El contexto de 1M tokens es una capacidad del modelo base; no se confirma que esté validada en esta versión cuantizada para NPU.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Qwen Chat: https://chat.qwenlm.ai/
- Paper Qwen3-VL (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Paper Qwen2.5-VL (arXiv:2502.13923): https://arxiv.org/abs/2502.13923
- Paper Qwen2-VL (arXiv:2409.12191): https://arxiv.org/abs/2409.12191
- Paper Qwen-VL (arXiv:2308.12966): https://arxiv.org/abs/2308.12966
