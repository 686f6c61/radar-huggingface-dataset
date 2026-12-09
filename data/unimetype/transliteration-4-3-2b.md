# UnimeType/Transliteration-4.3-2B

## Resumen

UnimeType Transliteration 4.3 2B es un modelo de lenguaje especializado en transliteración para motores de métodos de entrada (IME) que funciona en local, desarrollado por UnimeType. Se trata de un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-2B en precisión BF16 sin cuantizar, y se distribuye en este repositorio en formato MLX cuantizado a 6 bits para su ejecución en Apple Silicon. Su función es convertir texto escrito en caracteres ASCII o romanizado (pinyin, romaji, hinglish, arabizi, etc.) al sistema de escritura nativo de doce idiomas, preservando elementos en línea como términos en inglés, menciones con arroba, URLs, fragmentos de código, rutas de archivo, números y saltos de línea.

El modelo resuelve un problema concreto de los teclados modernos: evitar tener que cambiar de distribución de teclado entre aplicaciones o a mitad de una frase. Mantiene una disposición ASCII limpia para atajos de una sola tecla en herramientas como Figma o Blender, comandos LaTeX en Overleaf, controles WASD en juegos o flujos de terminal, y convierte el texto romanizado in situ solo cuando el usuario lo desea. La versión 4.3 introduce una arquitectura denominada "capability-first anti-crutch", que combina entrenamiento con representaciones bare, segmentadas y con retícula (lattice) opcional, de modo que el modelo funciona de forma autónoma sin diccionario externo pero puede aprovechar una retícula de bigramas local cuando está disponible.

Con 1.881.825.088 parámetros reales según los safetensors, el modelo se sitúa en la gama compacta de escritorio y portátil, con un tamaño de repositorio de 1,5 GB en su variante MLX 6-bit. Forma parte de una familia de cuatro niveles (0.8B, 2B, 4B y 9B) y emplea una plantilla de chat no pensante que elimina la latencia de cadena de razonamiento, emitiendo el texto convertido desde el primer token. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-2B), ajuste fino SFT para transliteracion |
| Parametros totales | 1.881.825.088 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 6-bit (este repositorio); BF16 Safetensors y GGUF Q4_K_M y Q8_0 en repositorios hermanos |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX 6-bit); tambien BF16 Safetensors y GGUF en variantes separadas |

## Arquitectura y entrenamiento

El modelo es un transformer denso obtenido por ajuste fino supervisado (SFT) del Qwen3.5-2B en BF16 sin cuantizar, y posteriormente convertido a MLX 6-bit para este repositorio. La innovación principal de la versión 4.3 es la arquitectura "capability-first anti-crutch", entrenada con una representación equilibrada en cuatro vías: un 47,5 % de casos bare sin hanzi o con segmentación silábica determinista, un 24,2 % de retícula (lattice) ruidosa o con conflictos que el modelo debe sobrescribir, y un 28,3 % de retícula bigrama limpia. Este reparto permite que el modelo funcione de forma autónoma con recuperación difusa de pinyin nativo (confusiones como in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, ü/u) y recuperación de intercambios de teclas adyacentes (por ejemplo, zhegn a 正, kaung a 框, xign a 性, naincha a 奶茶) sin diccionario externo, mientras que los clientes de escritorio de UnimeType aprovechan además una retícula de bigramas local de 0,3 ms que aporta entre 13 y 16 puntos porcentuales de recuperación de homófonos.

El entrenamiento incluye datos auténticos de code-switching técnico y de entorno laboral, contexto circundante bidireccional (coma inicial y formato "before … after"), un léxico personal con hits positivos y resistencia a distractores, y una prueba de reconversión cerrada de cinco veces sobre salidas rechazadas. La plantilla de chat incorpora de forma incondicional las etiquetas think vacías directamente en chat_template.jinja, de modo que cualquier runtime emite el texto convertido en el primer token sin latencia de cadena de razonamiento. El protocolo de inferencia es unimetype-convert-short-v3, que recibe un objeto JSON de una sola línea como mensaje de usuario con prompt de sistema vacío y temperatura 0.

## Capacidades

- Transliteración determinista de entrada romanizada o ASCII a escritura nativa en 12 idiomas y 13 modos de salida.
- Conversión de pinyin chino con recuperación difusa y corrección de intercambios de teclas adyacentes.
- Conversión de romaji japonés en modos natural y kana.
- Conversión de hinglish (hindi), arabizi (árabe), ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.
- Preservación de términos en inglés insertados, menciones con arroba, URLs, fragmentos de código, rutas de archivo, números y saltos de línea.
- Soporte de contexto circundante bidireccional (coma inicial y formato "before … after") para desambiguar homófonos.
- Soporte de léxico personal con hits positivos y resistencia a distractores.
- Capacidad de sobrescribir candidatos engañosos de una retícula externa usando el contexto circundante.
- Plantilla de chat no pensante que emite la salida desde el primer token, sin latencia de razonamiento.
- Protocolo JSON compacto de una sola línea con prompt de sistema vacío y temperatura 0 para salidas deterministas.

## Casos de uso

- Teclado IME de escritorio en macOS, Windows y Linux: el modelo se integra en el cliente de UnimeType para convertir pinyin, romaji u otras entradas romanizadas in situ, manteniendo la disposición ASCII para atajos de una sola tecla en herramientas como Figma, Blender u Overleaf.
- Escritura multilingüe en aplicaciones de mensajería: permite alternar entre Slack, Mail, WhatsApp, WeChat o LINE sin cambiar de distribución de teclado, convirtiendo solo cuando el usuario lo solicita.
- Entrada en dispositivos móviles y navegador: la variante de 0.8B de la familia cubre WASM y móvil, mientras que el nivel 2B sirve para portátiles y escritorios con poca RAM (aproximadamente 1,4 a 2,1 GB).
- Flujos de trabajo de desarrollador: el modelo preserva fragmentos de código, rutas de archivo, URLs y términos en inglés dentro del texto convertido, lo que lo hace adecuado para terminales, IDE y documentación técnica bilingüe.
- Comunicación con code-switching técnico: entrenado con datos auténticos de cambio de código en entornos laborales, puede convertir frases que mezclan inglés y el idioma nativo sin degradar los términos técnicos.
- Desambiguación contextual de homófonos: gracias al contexto circundante bidireccional y al léxico personal, resulta útil en aplicaciones donde la precisión de la conversión importa, como correo profesional o documentación.
- Procesamiento por lotes determinista: con temperatura 0 y el protocolo JSON compacto, puede integrarse en pipelines que requieran salidas reproducibles para normalización de texto romanizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona datos de latencia para el nivel 4B (P50 de aproximadamente 185 ms en Apple M5 Pro con MLX), pero no proporciona cifras de rendimiento para el nivel 2B objeto de esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 a 2,1 GB para el nivel 2B según la model card (rango que cubre las variantes MLX 6-bit y GGUF).
- GPU recomendadas: Apple Silicon con soporte MLX para este repositorio; para las variantes BF16 Safetensors y GGUF, GPU compatibles con PyTorch, vLLM o llama.cpp.
- Cabe en GPU de consumo: sí, el nivel 2B está pensado para portátiles y escritorios con poca RAM; encaja en equipos con 4 GB o más de memoria disponible para el modelo.
- Opciones de despliegue: MLX (este repositorio), PyTorch y vLLM (BF16 Safetensors), llama.cpp, LM Studio y Ollama (GGUF Q4_K_M y Q8_0). El repositorio de GitHub de UnimeType incluye un kit de inferencia local y Modelfiles de Ollama.
- Latencia y throughput estimados: no disponibles para el nivel 2B; la model card solo reporta P50 de aproximadamente 185 ms para el nivel 4B en Apple M5 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| UnimeType Transliteration 4.3 2B | 1.881.825.088 | No disponible | MLX 6-bit, BF16, GGUF | Apache 2.0 | Transliteracion IME en 12 idiomas |
| UnimeType Transliteration 4.3 0.8B | No disponible | No disponible | MLX 6-bit, BF16, GGUF | Apache 2.0 | Transliteracion IME, nivel ultraligero para movil y WASM |
| UnimeType Transliteration 4.3 4B | No disponible | No disponible | MLX 6-bit, BF16, GGUF | Apache 2.0 | Transliteracion IME, nivel de escritorio cotidiano |
| UnimeType Transliteration 4.3 9B | No disponible | No disponible | MLX 6-bit, BF16, GGUF | Apache 2.0 | Transliteracion IME, maxima precision sin conexion |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estos modelos entre sí ni con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Modelo especializado: está diseñado para transliteración IME y no como un modelo de propósito general; su uso fuera de ese dominio puede dar resultados pobres.
- Sesgos conocidos: no se documentan en la información disponible; al derivar de Qwen3.5-2B podría heredar sesgos del modelo base, aunque el ajuste fino está acotado a la tarea de conversión.
- Riesgo de alucinación: el protocolo exige temperatura 0 y prompt de sistema vacío para salidas deterministas; desviarse de ese protocolo puede producir conversiones incorrectas o texto no solicitado.
- Limitaciones de contexto: la longitud de contexto no está especificada en la información disponible, lo que impide garantizar el comportamiento con entradas muy largas.
- Limitaciones de idioma: cubre 12 idiomas y 13 modos; otros sistemas de escritura o variantes dialectales no están soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-2B y de los datos de entrenamiento.
- Caveat para producción: la recuperación óptima de homófonos (13 a 16 puntos porcentuales adicionales) depende de la retícula de bigramas local de los clientes de escritorio de UnimeType; en despliegues autónomos con API, Ollama o LM Studio la precisión se apoya solo en la recuperación difusa integrada.
- Este repositorio concreto está en formato MLX 6-bit, orientado a Apple Silicon; para otras plataformas deben usarse las variantes BF16 Safetensors o GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-4.3-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio GitHub con kit de inferencia local, Modelfiles de Ollama y especificación short-v3: https://github.com/UnimeType/transliteration
- Espacio interactivo de pruebas: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado UnimeType: https://unimetype.com/download
- Sitio de UnimeType: https://unimetype.com/
- Variante 0.8B MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-4.3-0.8B
- Variante 2B BF16 Safetensors: https://huggingface.co/UnimeType/Transliteration-4.3-2B-Safetensors
- Variante 2B GGUF: https://huggingface.co/UnimeType/Transliteration-4.3-2B-GGUF
- Variante 4B MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-4.3-4B
- Variante 9B MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-4.3-9B
