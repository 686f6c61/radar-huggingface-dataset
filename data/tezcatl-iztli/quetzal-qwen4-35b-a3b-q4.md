# tezcatl-iztli/Quetzal-Qwen4-35B-A3B-q4

## Resumen
Quetzal-Qwen4-35B-A3B-q4 es una cuantización a 4 bits de los pesos de Qwen4-35B-A3B, un modelo MoE multimodal (image-text-to-text) de Qwen, redistribuida por el usuario tezcatl-iztli para el motor de inferencia Quetzal, que ejecuta modelos en CPU. El paquete modifica y reempaqueta las matrices de expertos, la atención lineal, las capas densas, la torre visual y el tokenizador en formatos propios del motor (`.nexllm`, `.q4e`, `.q4c`, `.ngv`, `.ngc`), con un total de 43,6 GB.

El objetivo es permitir el despliegue de un modelo MoE de 35 mil millones de parámetros totales y 3 mil millones activos (A3B) en equipos sin GPU, únicamente con un procesador x86-64 con AVX2, unos 7 GB de RAM y 44 GB de disco. Es relevante para entornos de investigación y desarrollo con recursos limitados donde la infraestructura GPU no está disponible.

Al ser una redistribución cuantizada, no es compatible con transformers, llama.cpp ni vLLM; requiere el motor Quetzal. Los pesos derivan de Qwen4-35B-A3B (Apache-2.0), pero esta versión modificada se publica bajo AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con atención lineal (torre visual + capas MoE); detalles completos de la arquitectura base no disponibles |
| Parametros totales | 35B (según el identificador del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (A3B según identificador; confirmado por el diseño MoE 40 capas × 256 expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en expertos (16 niveles no uniformes, Lloyd-Max); 4/5 bits en atención lineal (q y v a 5 bits, k a 4 bits, z a 5 bits); 8 bits en grupos de 64 para atención, normas, MLP densa y embebido; `lm_head` en tabla de dos etapas |
| Idiomas soportados | es, en |
| Licencia | AGPL-3.0 (pesos modificados); modelo base Apache-2.0 |
| Formato de pesos | Formatos propios del motor Quetzal: `.ngc`, `.nexllm`, `.q4e`, `.q4c`, `.tabla`, `.ngv`, `.json` |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) multimodal que procesa entrada imagen-texto. La cuantización aquí aplicada divide los pesos en componentes específicos: 40 capas de 256 expertos cada una, cuantizadas a 4 bits con cuantización escalar no uniforme de 16 niveles mediante Lloyd-Max; la atención lineal con `q` y `v` a 5 bits, `k` a 4 bits y `z` a 5 bits; y el resto de componentes densos (atención, normas, MLP densa, embebido) a enteros de 8 bits en grupos de 64.

La cuantización se calibra mediante el archivo `metacognicion.cal` (266 bytes) que registra "calibración de las dudas". Los archivos de n-gramas, la torre visual y el tokenizador también se empaquetan en formatos propios para el motor Quetzal. No se dispone de información sobre el entrenamiento original del modelo base (dataset, tokens de entrenamiento, RLHF/DPO), ya que este repositorio únicamente aloja la versión cuantizada.

## Capacidades
- Procesamiento de entrada imagen-texto (pipeline `image-text-to-text` con torre visual incluida en `visual_qwen4.ngv`).
- Generación de texto autoregresiva en español e inglés.
- Razonamiento mediante mezcla de expertos (3B parámetros activos por token).
- Capacidades multimodales limitadas a la torre visual presente en el paquete.
- Atención lineal en el mecanismo de atención (según el diseño de cuantización).
- Soporte de tool calling, agentes, multi-step reasoning y thinking mode: no disponible en la información proporcionada (no se documentan en la model card de esta versión cuantizada).

## Casos de uso
- Despliegue de LLM en entornos sin GPU: el modelo corre en CPU con 7 GB de RAM y ~0,25–0,8 s/token, adecuado para estaciones de trabajo, laboratorios o servidores sin aceleradores.
- Prototipado offline de aplicaciones de imagen-texto: la torre visual empaquetada permite extraer descripciones de imágenes y responder preguntas sobre ellas localmente sin conexión a la nube.
- Herramientas de accesibilidad en español: generación de descripciones de imágenes y resúmenes en castellano para usuarios con discapacidad visual, aprovechando el soporte de español e inglés.
- Automatización de tareas de análisis documental: procesamiento de documentos con imágenes (formularios, capturas, PDFs renderizados) para extracción de información estructural.
- Investigación en cuantización de MoE: el paquete incluye métricas de calidad (KL de 0,0825 frente a la copia de 8 bits sobre 2.196 tokens, 90,16% de coincidencia en la palabra elegida), útil para estudiar el impacto de la cuantización Lloyd-Max en modelos MoE.
- Evaluación de motores de inferencia en CPU: el rendimiento medido (0,25–0,8 s/token en un AMD Ryzen 3 7320U de 4 núcleos con 7,2 GB de RAM) sirve como referencia para comparar motores en hardware de bajo consumo.
- Optimización de costes en inferencia por lotes: la reducción del peso total a 43,6 GB frente a los tamaños típicos de bf16/fp16 permite almacenar y ejecutar el modelo en discos de 50 GB sin infraestructura GPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

Métricas declaradas por el autor frente a la copia a 8 bits del mismo modelo, sobre 2.196 tokens:

| Métrica | Valor |
|---|---|
| Distancia KL entre distribuciones | 0,0825 |
| Coincidencia en la palabra elegida | 90,16 % |
| Velocidad (AMD Ryzen 3 7320U, 4 núcleos, 7,2 GB RAM) | 0,25–0,8 s/token |
| Contextos largos | más lento (valor no especificado) |

Nota: la comparación es frente a una copia a 8 bits del mismo modelo, no frente al modelo original sin cuantizar, y no se han realizado pruebas públicas.

## Requisitos de hardware
- CPU: procesador x86-64 con AVX2.
- RAM: ~7 GB.
- Disco: 44 GB.
- No requiere GPU; no cabe considerarse "cabe en consumer GPU" porque está diseñado exclusivamente para CPU.
- GPU recomendadas: no disponibles (no aplica a este formato).
- Despliegue: exclusivamente el motor Quetzal (`github.com/tezcatl-iztli/quetzal`); incompatible con vLLM, llama.cpp, Ollama, TGI y transformers.
- Descarga: el motor, al arrancar por primera vez, descarga los archivos automáticamente y verifica su CRC32C; también pueden descargarse manualmente a `modelos/qwen4/` o a la carpeta indicada con `-Pesos`.
- Latencia/throughput: 0,25–0,8 s/token en Ryzen 3 7320U de 4 núcleos con 7,2 GB de RAM; se degrada con contextos largos.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Quetzal-Qwen4-35B-A3B-q4 (este) | 35B | 3B | no disponible | 90,16% coincidencia vs copia 8-bit sobre 2.196 tokens; KL 0,0825 | AGPL-3.0 (modificada); base Apache-2.0 | Solo motor Quetzal (Google/CPU) |
| Qwen4-35B-A3B original | 35B | 3B | no disponible | no disponible (no se comparó contra él) | Apache-2.0 | Libro de pesos original publicado por Qwen |
| Copia de Qwen4-35B-A3B a 8 bits | 35B | 3B | no disponible | referencia de la comparación | depende del distribuidor | no disponible |

No se dispone de otros modelos comparables en la información proporcionada (mismo tamaño o tarea) con datos verificables.

## Limitaciones y advertencias
- Incompatibilidad total con herramientas estándar (transformers, llama.cpp, vLLM, Ollama, TGI): solo funciona con el motor Quetzal.
- Licencia AGPL-3.0 en los pesos modificados: el uso en redes o servicios puede obligar a liberar el código derivado bajo la misma licencia; se debe revisar el cumplimiento antes de uso comercial.
- Restricción de atribución: se conservan LICENSE-APACHE y NOTICE del modelo base; el autor original (Qwen) no respalda ni está afiliado a esta redistribución.
- Calidad: la comparación es frente a una copia a 8 bits, no frente al modelo original sin cuantizar, y no hay benchmarks públicos (MMLU, HumanEval, etc.).
- Riesgo de alucinación no cuantificado en la documentación; el archivo de calibración de dudas (`metacognicion.cal`) existe pero no se detallan sus efectos.
- Idiomas limitados a español e inglés según tags; no se documentan otros idiomas.
- Rendimiento degradado con contextos largos; la longitud de contexto no está documentada.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes, creado y actualizado el 29 de diciembre de 2026: es un artefacto reciente sin validación comunitaria.
- La velocidad de 0,25–0,8 s/token se midió en un hardware concreto (Ryzen 3 7320U, 7,2 GB RAM) y varía según la carga del sistema.

## Enlaces
- Hugging Face: https://huggingface.co/tezcatl-iztli/Quetzal-Qwen4-35B-A3B-q4
- Repositorio del motor Quetzal: https://github.com/tezcatl-iztli/quetzal
- Modelo base (referenciado): Qwen/Qwen4-35B-A3B (no se proporciona URL directa en la información disponible)
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
