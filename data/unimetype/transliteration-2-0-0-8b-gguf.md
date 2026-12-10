# UnimeType/Transliteration-2.0-0.8B-GGUF

## Resumen

UnimeType Transliteration 2.0 0.8B (v2.6) es un modelo de lenguaje especializado en transliteración para motores de métodos de entrada (IME) que funciona en local. Lo desarrolla UnimeType y parte del modelo base Qwen/Qwen3.5-0.8B, afinado en BF16 sin cuantizar. Su función es convertir texto escrito en ASCII o romanizado a la escritura nativa de 12 idiomas (13 modos de salida): pinyin chino, romaji japonés en modo natural y kana, hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano, preservando intactos términos en inglés, menciones con arroba, URL, fragmentos de código, rutas de fichero, números y saltos de línea.

El modelo resuelve un problema muy concreto de usabilidad: mantener una única distribución de teclado ASCII para atajos de una tecla en Figma o Blender, comandos LaTeX en Overleaf, controles WASD en juegos, terminal e IDE, y convertir a escritura nativa solo cuando el usuario lo desea, sin cambiar de teclado entre aplicaciones ni a mitad de frase. Con 752.393.024 parámetros reales (etiquetado comercial como 0.8B), está pensado para ejecución en dispositivo, incluyendo navegador mediante WebAssembly, con huellas de 0,5 a 0,7 GB en las cuantizaciones GGUF publicadas.

La relevancia actual del modelo radica en su enfoque determinista y su protocolo compacto `unimetype-convert-short-v3`, que emplea un mensaje de usuario JSON de una sola línea y un system prompt vacío (0 tokens de prefijo), lo que reduce la latencia y el coste por pulsación en un caso de uso interactivo. El repositorio corresponde a la versión v2.6 sobre el dataset v5.1, y el autor ha publicado una versión 3.0 posterior que recomienda para nuevos despliegues, conservando esta 2.0 por reproducibilidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-0.8B) |
| Parámetros totales | 752.393.024 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (4-bit k-quant) y Q8_0 (8-bit casi sin pérdida) en GGUF; BF16 en el repositorio Safetensors asociado; MLX 6-bit en el repositorio MLX |
| Idiomas soportados | 12 idiomas y 13 modos de salida: chino (pinyin), japonés (romaji natural y kana), hindi (hinglish), árabe (arabizi), ruso, griego, vietnamita, español, francés, portugués, alemán e italiano; metadatos de la model card limitados a en, zh, ja, hi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repositorio); safetensors BF16 y MLX 6-bit en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only obtenido por ajuste fino supervisado sobre Qwen/Qwen3.5-0.8B en precisión BF16 sin cuantizar, y después cuantizado a GGUF en dos variantes. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO; el autor solo identifica el dataset como `dataset_v5.1`. La innovación técnica destacable no está en la arquitectura, sino en el protocolo de conversión: `unimetype-convert-short-v3` impone un mensaje de usuario JSON compacto de una línea y un system prompt vacío, de modo que el coste en tokens de prefijo es cero y el modelo resulta compatible de forma directa con todos los clientes de Transliteration-2.0.

El entrenamiento está orientado a una tarea cerrada y determinista: la conversión de romanización a escritura nativa con preservación de elementos no convertibles. La model card menciona el soporte de un glosario dinámico (`lexicon`) para entradas de contactos y marcas, la recuperación de erratas por teclas adyacentes en escritura a ciegas (por ejemplo, `shujuuk` a 数据库, `yanchanghiu` a 演唱会, `yanuhuo` a 验货) y la emisión de una señal explícita `UNIMETYPE_NO_ALTERNATIVE` cuando el conjunto cerrado de alternativas de reconversión no ofrece candidato válido.

## Capacidades

- Transliteración de entrada romanizada o ASCII a escritura nativa en 12 idiomas y 13 modos de salida, con modos separados de romaji natural y kana para japonés.
- Preservación de contenido no convertibles dentro de la misma frase: términos en inglés, menciones con arroba, URL, fragmentos de código, rutas de fichero, números y saltos de línea.
- Recuperación de erratas de mecanografía a ciegas por transposición de teclas adyacentes.
- Respeto de un glosario dinámico (`lexicon`) con entradas de contactos y marcas, sin secuestro homófono con falsos positivos.
- Emisión controlada de la señal `UNIMETYPE_NO_ALTERNATIVE` cuando no existe alternativa válida en el conjunto cerrado de reconversión.
- Funcionamiento determinista y sin system prompt, con protocolo JSON de una línea compatible con clientes existentes.
- Generación de texto como tarea de pipeline (`text-generation`), aunque el ajuste está orientado a la conversión, no a la conversación abierta.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Teclado IME de escritorio y móvil: el modelo convierte en el lugar la entrada romanizada a escritura nativa bajo demanda, con una huella de 0,5 a 0,7 GB en Q4_K_M que permite ejecutarlo en portátiles, dispositivos móviles y runtimes WebAssembly sin conexión.
- Entrada en navegador mediante WebAssembly: la variante 0.8B está dimensionada para inferencia en el propio navegador, lo que habilita un IME sin instalación y sin enviar pulsaciones a un servidor, algo relevante para privacidad y latencia.
- Flujos de trabajo con atajos de una tecla: al mantener la distribución ASCII, el usuario conserva atajos de una sola tecla en Figma o Blender, comandos LaTeX en Overleaf y controles WASD en juegos, y solo activa la conversión cuando necesita escritura nativa.
- Mensajería multiplataforma: permite alternar entre Slack, Mail, WhatsApp, WeChat o LINE sin cambiar de teclado ni a mitad de frase, manteniendo menciones, URL y números intactos en el texto convertido.
- Terminal, IDE y control de versiones: al preservar rutas de fichero, fragmentos de código y números, el modelo puede usarse para escribir comentarios o mensajes de commit en escritura nativa sin romper comandos ni identificadores.
- Corrección de erratas en escritura rápida: la recuperación de transposiciones de teclas adyacentes reduce la fricción en entrada a ciegas, útil en aplicaciones de dictado por teclado o en formularios de alta velocidad.
- Personalización con glosario: el soporte de `lexicon` permite fijar nombres de contactos y marcas para que no se sustituyan por homófonos, adecuado para entornos corporativos con terminología propia.
- Despliegue local reproducible: al estar bajo Apache 2.0 y en GGUF, puede integrarse en productos comerciales y en pipelines de evaluación propios sin depender de servicios en la nube.

## Benchmarks y rendimiento

La información disponible solo recoge resultados del tier 9B de la misma familia, no del 0.8B. Se presentan a título de contexto del proyecto, sin atribuirlos a este modelo.

| Benchmark | Resultado del tier 9B | Referencia comparada |
|---|---|---|
| Suite alineada v4 (708 casos), precisión estricta | 92,09 % | +1,27 pp frente a DeepSeek V4.1 Flash con system prompt de producción de ~2.800 tokens |
| Core-5 | 90,94 % | +0,64 pp frente a la nube |
| Dogfood-30 | 76,7 % | iguala a la nube |
| OOD-Unseen-20 (reparación de sonda) | 90,0 % (18/20) | no disponible |

No se han publicado resultados de benchmarks del modelo 0.8B en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5 a 0,7 GB en Q4_K_M y en torno a 0,8 a 1,0 GB en Q8_0, según la huella indicada por el autor para el tier 0.8B; el tamaño del repositorio completo es de 4,0 GB porque incluye ambas cuantizaciones.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer con 2 GB o más de VRAM debería alojar la variante Q4_K_M, y el modelo está pensado también para CPU y Apple Silicon.
- GPU consumer: sí cabe en tarjetas de gama baja y en iGPU con memoria unificada; el autor orienta esta variante a móvil y navegador.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (el autor publica Modelfiles), MLX en Apple Silicon con cuantización 6-bit, y WebAssembly en navegador; el repositorio Safetensors BF16 permite PyTorch y vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 2.0 0.8B (este) | 752.393.024 | no disponible | Transliteración IME, 12 idiomas, 13 modos | Apache 2.0 | GGUF Q4_K_M y Q8_0, Safetensors BF16, MLX 6-bit |
| UnimeType Transliteration 2.0 4B | no disponible | no disponible | Transliteración IME, misma familia | Apache 2.0 | GGUF, Safetensors, MLX |
| UnimeType Transliteration 2.0 9B | no disponible | no disponible | Transliteración IME, mayor precisión offline | Apache 2.0 | GGUF, Safetensors, MLX |
| UnimeType Transliteration 3.0 0.8B | no disponible | no disponible | Sucesor con recuperación de pinyin difuso y erratas | Apache 2.0 | GGUF |

No se dispone de datos de benchmarks del 0.8B para comparar rendimiento con las alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo especializado: está ajustado para transliteración de conjunto cerrado, no para conversación abierta, razonamiento general ni generación creativa; su uso fuera de la tarea puede degradar la calidad.
- Sesgos: no se documentan en la información disponible; al derivar de Qwen3.5-0.8B, puede heredar sesgos del modelo base en los idiomas cubiertos.
- Alucinación: el riesgo se manifiesta como sustituciones homófonas incorrectas o alternativas no deseadas; el autor mitiga parte con `lexicon` y con la señal `UNIMETYPE_NO_ALTERNATIVE`, pero no elimina el problema.
- Cobertura de idiomas: los metadatos de la model card solo declaran en, zh, ja, hi y ar, aunque el texto describe 12 idiomas; conviene validar cada idioma en producción antes de asumir cobertura completa.
- Longitud de contexto: no documentada, lo que impide garantizar el comportamiento en entradas largas o en conversaciones multi-turno.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B puede tener condiciones propias que conviene revisar antes de redistribuir.
- Versión obsoleta por decisión del autor: el repositorio se conserva por reproducibilidad y se recomienda migrar a Transliteration 3.0, que según el autor mejora hasta 16 pp la precisión a ciegas e incorpora recuperación de pinyin difuso y erratas.
- Despliegue: la cuantización Q4_K_M introduce pérdida de precisión respecto a BF16; para máxima fidelidad debe usarse Q8_0 o el repositorio Safetensors.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio Safetensors BF16: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B-Safetensors
- Repositorio MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B
- Tier 4B GGUF: https://huggingface.co/UnimeType/Transliteration-2.0-4B-GGUF
- Tier 9B GGUF: https://huggingface.co/UnimeType/Transliteration-2.0-9B-GGUF
- Sucesor 3.0: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-GGUF
- Colección Transliteration 3.0: https://huggingface.co/collections/UnimeType/unimetype-transliteration-30-6b195ff092b85e9a6d3a7a80
- Toolkit de inferencia local y especificación short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado: https://unimetype.com/download
- Metodología de evaluación: https://unimetype.com/blog/how-we-evaluate-transliteration-models
- Sitio del autor: https://unimetype.com/
