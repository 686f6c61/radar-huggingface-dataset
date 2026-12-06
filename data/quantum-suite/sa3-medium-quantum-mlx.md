# quantum-suite/SA3-Medium-Quantum-MLX

## Resumen

SA3-Medium-Quantum-MLX es una conversión cuantizada del modelo de generación de audio texto-a-audio Stable Audio 3 Medium de Stability AI, empaquetada en formato MLX para su ejecución nativa en Apple Silicon. El autor del repositorio, quantum-suite, no es el desarrollador original del modelo: se trata de una redistribución derivada que convierte los pesos originales en safetensors a MLX y aplica cuantización afín de 8, 6 y 4 bits sobre el transformador de difusión (DiT), manteniendo el codificador de texto T5Gemma y el decodificador de audio en bf16.

El modelo resuelve la generación de clips de audio estéreo a 44,1 kHz a partir de una descripción textual breve, cubriendo tanto música como efectos de sonido, con duraciones que van desde unos pocos segundos hasta varios minutos. Su relevancia actual radica en que permite ejecutar un modelo de audio de tamaño medio en equipos de consumo con Apple Silicon, reduciendo el peso de la parte DiT de 1,49 GB (8 bits) a 0,80 GB (4 bits) y manteniendo una recomendación de memoria unificada de 8 GB para todas las variantes.

La arquitectura subyacente combina un transformador de difusión de 24 bloques con atención propia y cruzada, un codificador de texto T5Gemma y un decodificador de audio, todo ello bajo la licencia Stable Audio Community, que restringe el uso comercial. El repositorio no incluye resultados de benchmarks ni datos de rendimiento publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador de difusión (DiT) de 24 bloques con atención propia y cruzada, más codificador de texto T5Gemma y decodificador de audio |
| Parametros totales | No disponible (el repositorio desglosa tamaños por componente, no el recuento de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Afín MLX de 8, 6 y 4 bits sobre las capas lineales del DiT y los embedders de condicionamiento; codificador de texto y decodificador en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Stable Audio Community License (licencia "other"; uso no comercial y de investigación, uso comercial sujeto a registro en Stability AI y con límite de 1 M USD de ingresos anuales) |
| Formato de pesos | MLX (safetensors convertidos con el motor Quantum Music Composer); no es compatible con PyTorch |
| Tamaño del repositorio | 7,79 GB en total |
| Variantes | q8: DiT 1,49 GB + 1,45 GB compartido = 2,94 GB; q6: 1,14 GB + 1,45 GB = 2,60 GB; q4: 0,80 GB + 1,45 GB = 2,25 GB |
| Memoria unificada recomendada | 8 GB para las tres variantes |
| Muestreo de audio | Estéreo a 44,1 kHz |
| Modelo base | stabilityai/stable-audio-3-medium (commit d4d3579395a8ac0df4ab13b5b1d7138ce7290f81) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Stable Audio 3 Medium: un transformador de difusión de 24 bloques que procesa la señal latente de audio condicionada por el texto, con mecanismos de atención propia y cruzada y capas feed-forward en cada bloque. La conversión cuantiza las capas lineales de esos 24 bloques y de los tres embedders de condicionamiento (`to_cond_embed`, `to_global_embed`, `global_cond_embedder`) mediante cuantización afín de MLX, mientras que el codificador de texto T5Gemma (con su tokenizador) y el decodificador de audio se conservan en bf16. El repositorio separa la conversión en dos partes, `dit/` y `shared/`, derivadas del mismo checkpoint original.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card del repositorio derivado no los detalla y los resultados de búsqueda web no aportan datos sobre el modelo original. La innovación técnica destacable de esta distribución es la conversión a MLX con cuantización por bloques y la inclusión de un manifiesto `quantum-model.json` por variante que registra tamaños, hashes SHA-256 y la procedencia de los pesos, lo que facilita la verificación de integridad. El convertidor empleado es el motor de Quantum Music Composer (`qmc-engine convert --family stableaudio3 --part dit|shared --bits 8|6|4`), con reglas por defecto y sin ajuste fino.

## Capacidades

- Generación de audio texto-a-audio: produce clips de música o efectos de sonido a partir de una descripción textual breve.
- Salida estéreo a 44,1 kHz con duraciones configurables desde unos segundos hasta varios minutos.
- Control de duración explícito: el prompt y la duración determinan la longitud del clip generado.
- Generación de efectos de sonido y ambientes, no solo música.
- Condicionamiento por texto mediante el codificador T5Gemma.
- Ejecución nativa en Apple Silicon mediante MLX, con variantes cuantizadas de 8, 6 y 4 bits.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento.

## Casos de uso

- Producción musical asistida: generar pads ambientales, bases rítmicas o texturas a partir de descripciones como "Slow ambient pads, distant bells, soft tape hiss, no drums", con duraciones de 10 segundos o más, útil para maquetas rápidas en un Mac.
- Diseño de efectos de sonido para vídeo y videojuegos: crear ambientes y efectos puntuales mediante prompts descriptivos, ajustando la duración al clip necesario.
- Prototipado de bandas sonoras: iterar sobre descripciones textuales para explorar variaciones musicales antes de una producción final.
- Generación de audio en local sin conexión: al ejecutarse con MLX en Apple Silicon con 8 GB de memoria unificada, permite trabajar con datos sensibles o en entornos sin acceso a la nube.
- Educación y experimentación en generación de audio: estudiar el comportamiento de un DiT de audio cuantizado comparando las variantes q8, q6 y q4 sobre el mismo prompt.
- Creación de contenido para podcasts y multimedia: generar jingles, transiciones y fondos musicales breves integrados en flujos de edición en macOS.
- Investigación sobre cuantización: analizar el impacto de la cuantización afín de 8, 6 y 4 bits en la calidad del audio generado, ya que las tres variantes comparten codificador y decodificador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 8 GB para las tres variantes (q8, q6 y q4).
- Tamaño de descarga por variante: 2,94 GB (q8), 2,60 GB (q6) y 2,25 GB (q4); repositorio completo de 7,79 GB.
- Hardware objetivo: equipos Apple Silicon (MLX); no se documenta soporte para GPU NVIDIA, AMD ni CPU x86.
- GPU de consumo: cabe en Mac con Apple Silicon y 8 GB o más de memoria unificada; no aplica a RTX 4090, A100 o H100 por la dependencia de MLX.
- Despliegue: instalación y carga mediante la aplicación Quantum Music Composer (Quantum Suite) a través de su almacén de modelos compartido; no es un reemplazo directo para PyTorch, vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SA3-Medium-Quantum-MLX (este) | No disponible | No disponible | MLX cuantizado (8/6/4 bits) | Stable Audio Community | Hugging Face, vía Quantum Suite |
| stabilityai/stable-audio-3-medium | No disponible | No disponible | Safetensors (PyTorch) | Stable Audio Community | Hugging Face, oficial |
| Otros modelos texto-a-audio | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Licencia restrictiva: uso no comercial y de investigación únicamente; el uso comercial requiere registro en Stability AI y queda limitado a empresas con ingresos anuales inferiores a 1 M USD.
- El uso debe respetar la Política de Uso Aceptable de Stability AI.
- Las salidas no pueden emplearse para entrenar o mejorar modelos generativos fundacionales.
- El codificador de texto está sujeto a los Términos de Uso y la Política de Uso Prohibido de Gemma.
- No es una versión oficial de Stability AI: es una conversión de terceros y puede diferir del modelo original en comportamiento y calidad.
- No es compatible con PyTorch ni con otras librerías; para esos entornos debe usarse el modelo original.
- Solo funciona en Apple Silicon mediante MLX; no hay soporte documentado para otras plataformas.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma; los idiomas soportados figuran como no disponibles.
- La cuantización de 4 y 6 bits puede degradar la calidad del audio frente a la variante de 8 bits o al modelo original; no se publican métricas que lo cuantifiquen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/quantum-suite/SA3-Medium-Quantum-MLX
- Modelo base: https://huggingface.co/stabilityai/stable-audio-3-medium/tree/d4d3579395a8ac0df4ab13b5b1d7138ce7290f81
- Convertidor Quantum Music Composer: https://github.com/exalandru/Quantum-Music-Composer
- Política de uso de Stability AI: https://stability.ai/use-policy
- Paper referenciado en los tags (arXiv:2605.17991): no disponible en los resultados de búsqueda
