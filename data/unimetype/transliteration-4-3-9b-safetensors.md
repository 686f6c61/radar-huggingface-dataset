# UnimeType/Transliteration-4.3-9B-Safetensors

## Resumen

UnimeType Transliteration 4.3 9B es un modelo de transliteración para teclados (IME, *input method editor*) desarrollado por UnimeType y afinado a partir de Qwen/Qwen3.5-9B en BF16 sin cuantizar. Su propósito es convertir texto romanizado o ASCII —pinyin, romaji, hinglish, arabizi, cirílico latinizado, greeklish, vietnamita y lenguas europeas— al alfabeto nativo correspondiente, preservando en línea términos en inglés, handles, URL, fragmentos de código, rutas de fichero, números y saltos de línea. Resuelve el problema de tener que cambiar de teclado entre aplicaciones o a mitad de frase: el usuario mantiene una distribución ASCII limpia y solo convierte cuando lo desea.

Técnicamente es un transformer denso de 9B parámetros (8.953.803.264 según safetensors), con licencia Apache 2.0 y pesos en safetensors BF16, pensado para inferencia local determinista con temperatura 0. La versión 4.3 introduce una arquitectura "capability-first anti-crutch": el modelo funciona de forma autónoma con recuperación difusa de pinyin y errores de teclas adyacentes, y opcionalmente aprovecha una retícula de bigramas local para mejorar el recuerdo de homófonos.

Su relevancia actual radica en el despliegue en dispositivo: la familia cubre 0.8B, 2B, 4B y 9B en MLX 6-bit, safetensors y GGUF, con latencias declaradas de P50 ~185 ms para el 4B en Apple Silicon, lo que lo hace viable como motor de teclado offline sin dependencia de la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5, tag `qwen3_5_text`) |
| Parámetros totales | 8.953.803.264 (~9B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (safetensors); MLX 6-bit; GGUF Q4_K_M y Q8_0 (en repos hermanos) |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso, y se afina mediante SFT (supervised fine-tuning) híbrido denominado "4-Way Capability-First Anti-Crutch". El entrenamiento equilibra cuatro representaciones: un 47,5% de casos "bare" sin hanzi con segmentación silábica determinista, un 24,2% de retícula ruidosa o conflictiva con anulación por contexto, y un 28,3% de retícula bigrama limpia. El conjunto de datos incluye code-switching técnico auténtico de entornos de desarrollo y oficina, contexto envolvente con comas iniciales y formato "before … after", un léxico personal con hits positivos y resistencias a distractores, y reconversión de conjunto cerrado con salidas rechazadas.

Una innovación destacable es la plantilla de chat no pensante incondicional: el `chat_template.jinja` incorpora directamente las etiquetas think vacías, de modo que el modelo emite texto convertido desde el primer token, con cero latencia de cadena de pensamiento. El protocolo de inferencia es `unimetype-convert-short-v3`, un objeto JSON de una sola línea enviado como mensaje de usuario, con system prompt vacío y temperatura 0. La retícula de bigramas local (0,3 ms) es opcional y aporta +13–16 pp de recuerdo de homófonos en los clientes de escritorio de UnimeType; sin ella, el modelo mantiene recuperación difusa de pinyin (`in/ing`, `en/eng`, `an/ang`, `zh/z`, `ch/c`, `sh/s`, `n/l`, `ü/u`) y corrección de teclas adyacentes (`zhegn` → 正, `kaung` → 框).

## Capacidades

- Transliteración determinista de 12 idiomas a 13 modos de salida: pinyin chino, romaji japonés (natural y kana), hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.
- Recuperación difusa de pinyin sin diccionario externo y corrección de errores por teclas adyacentes.
- Preservación en línea de términos en inglés, `@handles`, URL, fragmentos de código, rutas de fichero, números y saltos de línea.
- Aprovechamiento opcional de retícula de bigramas para desambiguación de homófonos y anulación de candidatos engañosos mediante contexto envolvente.
- Léxico personal con hits positivos y resistencia a distractores.
- Reconversión de conjunto cerrado (5×) para salidas rechazadas.
- Plantilla no pensante con cero latencia de CoT.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio según la información disponible.

## Casos de uso

- Escritura multilingüe en aplicaciones de mensajería: el usuario mantiene una distribución ASCII y convierte pinyin, romaji o arabizi in situ en Slack, Mail, WhatsApp, WeChat o LINE, conservando handles y URL intactos.
- Entornos de desarrollo y terminal: al preservar rutas de fichero, fragmentos de código y comandos, permite escribir documentación o mensajes en script nativo sin abandonar el flujo de trabajo en IDE o terminal.
- Atajos de una sola tecla en herramientas creativas: mantiene la distribución limpia para Figma, Blender, Overleaf (comandos LaTeX) y controles WASD en juegos, convirtiendo solo cuando se solicita.
- Corrección de errores tipográficos en transliteración: la recuperación de teclas adyacentes y la fuzzy pinyin corrigen entradas como `zhegn` o `kaung` sin diccionario externo, útil en teclados físicos compactos.
- Despliegue offline en dispositivo: con variantes de 0.8B a 9B en GGUF y MLX, puede integrarse en aplicaciones de escritorio y móviles que requieren privacidad total y funcionamiento sin red.
- Personalización por léxico: un usuario o empresa puede inyectar un léxico propio para nombres propios, jerga interna o marcas, con resistencia a distractores en la desambiguación.
- Motores de IME para sistemas operativos: la familia escalonada permite elegir el equilibrio entre huella de memoria y precisión (0.8B para WASM en navegador, 9B para máxima precisión offline).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara métricas operativas: P50 ~185 ms para el 4B MLX en Apple M5 Pro, 0,3 ms de latencia de la retícula de bigramas local y +13–16 pp de recuerdo de homófonos con retícula en clientes de escritorio. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni de precisión de transliteración por idioma.

## Requisitos de hardware

- VRAM estimada para el 9B en BF16: aproximadamente 17,9 GB de pesos, más overhead de activaciones y KV cache; se recomienda 24 GB o más para inferencia cómoda.
- Huella declarada para el 9B cuantizado: ~5,7–7,5 GB (GGUF Q4_K_M / Q8_0 y MLX 6-bit).
- GPU recomendadas: A100, H100 o RTX 4090 (24 GB) para BF16; RTX 3090/4080 (16 GB) y superiores para cuantizaciones GGUF.
- Cabe en GPU de consumo: sí, en el rango 0.8B–4B sin cuantizar o en 9B con GGUF Q4_K_M/Q8_0 o MLX 6-bit.
- Opciones de despliegue: transformers, vLLM, llama.cpp, LM Studio, Ollama (la model card enlaza Modelfiles), MLX en Apple Silicon y WASM para la variante 0.8B.
- Latencia: P50 ~185 ms para el 4B MLX en Apple M5 Pro; throughput del 9B no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 4.3 9B | ~9B | No disponible | Transliteración IME 12 idiomas | Apache 2.0 | safetensors, MLX, GGUF |
| UnimeType Transliteration 4.3 4B | ~4B | No disponible | Transliteración IME 12 idiomas | Apache 2.0 | safetensors, MLX, GGUF |
| UnimeType Transliteration 4.3 0.8B | ~0.8B | No disponible | Transliteración IME en edge/WASM | Apache 2.0 | safetensors, MLX, GGUF |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible | Modelo de propósito general | No disponible | safetensors |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes ni con modelos de transliteración de otros autores.

## Limitaciones y advertencias

- Modelo especializado: está diseñado para transliteración con el protocolo JSON `unimetype-convert-short-v3`; su uso como modelo conversacional general no está validado.
- Requiere temperatura 0 y system prompt vacío para el comportamiento determinista declarado; otros ajustes pueden degradar la salida.
- La longitud de contexto no está documentada, lo que limita la planificación de entradas largas.
- Riesgo de alucinación en entradas ambiguas o fuera de distribución; la fuzzy pinyin y la corrección de teclas adyacentes pueden producir candidatos incorrectos en nombres propios poco frecuentes.
- Sesgos lingüísticos: el equilibrio de idiomas y modos no está cuantificado; el rendimiento puede variar entre los 12 idiomas soportados.
- La mejora de +13–16 pp depende de la retícula de bigramas local de los clientes de UnimeType; usuarios de API, Ollama o LM Studio no la obtienen.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni garantías del autor.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/UnimeType/Transliteration-4.3-9B-Safetensors
- Repositorio GitHub (toolkit de inferencia local, Modelfiles y especificación short-v3): https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado UnimeType: https://unimetype.com/download
- Sitio de UnimeType: https://unimetype.com/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 9B MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-4.3-9B
- Variante 9B GGUF: https://huggingface.co/UnimeType/Transliteration-4.3-9B-GGUF
- Variante 4B safetensors: https://huggingface.co/UnimeType/Transliteration-4.3-4B-Safetensors
- Variante 2B safetensors: https://huggingface.co/UnimeType/Transliteration-4.3-2B-Safetensors
- Variante 0.8B safetensors: https://huggingface.co/UnimeType/Transliteration-4.3-0.8B-Safetensors
