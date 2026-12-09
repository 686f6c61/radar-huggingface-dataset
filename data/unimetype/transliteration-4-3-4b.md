# UnimeType/Transliteration-4.3-4B

## Resumen

UnimeType Transliteration 4.3 4B es un modelo de lenguaje especializado en transliteración para métodos de entrada (IME), desarrollado por UnimeType y afinado a partir de Qwen/Qwen3.5-4B (4.205.751.296 parámetros totales). Su función es convertir texto escrito en ASCII o en romanización (pinyin, romaji, hinglish, arabizi, etc.) al sistema de escritura nativo correspondiente, de forma determinista y en local, sin depender de diccionarios externos ni de servicios en la nube.

El modelo cubre 12 idiomas con 13 modos de salida: chino (pinyin), japonés (romaji en variantes natural y kana), hindi (hinglish), árabe (arabizi), ruso, griego, vietnamita, español, francés, portugués, alemán e italiano. Preserva términos en inglés insertados, menciones con arroba, URLs, fragmentos de código, rutas de fichero, números y saltos de línea, lo que lo hace apto para flujos de trabajo de desarrollador donde se mezcla código y lenguaje natural.

La relevancia actual del modelo reside en su enfoque de inferencia en dispositivo: se distribuye en formato MLX 6-bit (este repositorio, 3,4 GB) y también en BF16 safetensors y GGUF (Q4_K_M y Q8_0) dentro de la familia oficial de cuatro tamaños (0.8B, 2B, 4B y 9B). La versión 4.3 introduce un protocolo compacto (`unimetype-convert-short-v3`) con cero tokens de system prompt, plantilla sin modo de razonamiento y una arquitectura de entrenamiento que combina representaciones sin caracteres hanzi, con segmentación silábica y con retícula de bigramas opcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B), fine-tuning supervisado (SFT) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit (este repo); BF16 safetensors; GGUF Q4_K_M y Q8_0 en repos hermanos |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX 6-bit); safetensors BF16 y GGUF en variantes de la familia |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B en BF16 sin cuantizar y se afina mediante SFT con una estrategia denominada "Capability-First Anti-Crutch", que equilibra cuatro tipos de representación en el entrenamiento: un 47,5% de ejemplos sin caracteres hanzi (texto "bare" y segmentación silábica determinista), un 24,2% de retículas ruidosas o con conflictos que el modelo debe sobrescribir, y un 28,3% de retículas bigrama limpias. Esta mezcla permite que el modelo funcione de forma autónoma (sin diccionario externo) recuperando pinyin difuso (`in/ing`, `en/eng`, `an/ang`, `zh/z`, `ch/c`, `sh/s`, `n/l`, `ü/u`) y errores de teclas adyacentes (`zhegn` → 正, `kaung` → 框), y que además pueda aprovechar una retícula de bigramas local de 0,3 ms en los clientes de escritorio de UnimeType para ganar entre 13 y 16 puntos porcentuales de recall de homófonos.

El entrenamiento incluye datos de code-switching técnico real de entornos de desarrollo y trabajo, contexto circundante bidireccional (incluido contexto con coma inicial y pares "before … after"), un léxico personal (`lexicon`) con resistencia a distractores y reconversión cerrada de cinco vías (`rejected_outputs`). La plantilla de chat (`chat_template.jinja`) incorpora de forma incondicional las etiquetas think vacías, de modo que el modelo emite texto convertido desde el primer token sin latencia de cadena de pensamiento. El protocolo de inferencia es un objeto JSON de una sola línea en el mensaje de usuario, con system prompt vacío y `temperature: 0`.

## Capacidades

- Transliteración determinista de entrada romanizada a escritura nativa en 12 idiomas y 13 modos de salida.
- Pinyin chino con recuperación de pinyin difuso y teclas adyacentes, con o sin retícula de bigramas.
- Romaji japonés en variante natural y variante kana.
- Hinglish (hindi), arabizi (árabe), ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.
- Preservación de términos en inglés insertados, menciones con arroba, URLs, fragmentos de código, rutas de fichero, números y saltos de línea.
- Soporte de contexto circundante bidireccional para desambiguar homófonos.
- Soporte de léxico personal (`lexicon`) con resistencia a distractores.
- Operación de reconversión cerrada (`reconvert`) con cinco vías y `rejected_outputs`.
- Protocolo JSON compacto (`unimetype-convert-short-v3`) con cero tokens de system prompt.
- Modo sin razonamiento (plantilla con etiquetas think vacías) para latencia mínima.
- No se documentan tool calling, function calling ni capacidades de agente multi-paso.

## Casos de uso

- Teclado IME de escritorio en macOS, Windows y Linux: el modelo convierte en el lugar la entrada romanizada a escritura nativa sin cambiar de teclado, manteniendo la distribución ASCII para atajos de una tecla en Figma, Blender o controles WASD en juegos.
- Flujos de desarrollo con LaTeX y terminal: al preservar fragmentos de código, rutas y comandos, permite escribir prosa en chino, ruso o griego dentro de Overleaf o un IDE sin abandonar la distribución ASCII.
- Mensajería multilingüe en Slack, Mail, WhatsApp, WeChat o LINE: convierte texto romanizado en el momento, conservando menciones con arroba y URLs, útil para equipos que alternan idiomas a media frase.
- Aplicaciones móviles y de navegador con presupuesto de memoria reducido: la variante 0.8B de la familia (0,6–0,8 GB) está pensada para WASM en navegador y edge móvil, con el mismo protocolo de conversión.
- Procesamiento por lotes de normalización de texto: pipelines que reciben transcripciones romanizadas y necesitan generar la escritura nativa de forma determinista con `temperature: 0`, sin diccionarios externos.
- Integración en herramientas de escritorio con léxico personal: el soporte de `lexicon` y de contexto circundante permite adaptar la conversión a jerga de equipo, nombres propios o terminología técnica propia.
- Asistentes de escritura para usuarios bilingües: la preservación de términos en inglés y de code-switching técnico reduce la corrección manual en documentos con mezcla de idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente aporta datos de latencia y huella: `P50 ~185 ms` para el 4B en MLX sobre Apple M5 Pro, huella de aproximadamente 2,7–3,5 GB para el 4B, 0,3 ms para la retícula de bigramas local y una ganancia de 13–16 puntos porcentuales de recall de homófonos al usar la retícula en clientes de escritorio.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,7–3,5 GB para el 4B en MLX 6-bit (huella indicada por el autor); el repo ocupa 3,4 GB.
- GPU recomendadas: Apple Silicon (MLX) para este repositorio; para BF16 safetensors se requiere una GPU con memoria suficiente para 4.205.751.296 parámetros en precisión completa, y para GGUF basta con CPU o GPU de gama media.
- Cabe en GPU de consumo: sí, en configuraciones con al menos unos 4 GB disponibles para la variante MLX 6-bit o GGUF Q4_K_M; la variante 0.8B (0,6–0,8 GB) está pensada para móvil y WASM.
- Opciones de despliegue: MLX (este repo), PyTorch/vLLM con BF16 safetensors, llama.cpp, LM Studio y Ollama con GGUF (Q4_K_M y Q8_0); el autor publica un toolkit de inferencia local y Modelfiles de Ollama en GitHub.
- Latencia y throughput: `P50 ~185 ms` por conversión en 4B MLX sobre Apple M5 Pro; no se publican datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 4.3 4B | 4.205.751.296 | no disponible | Transliteración IME en 12 idiomas | apache-2.0 | MLX 6-bit, BF16 safetensors, GGUF |
| UnimeType Transliteration 4.3 2B | no disponible | no disponible | Transliteración IME, tier compacto | apache-2.0 | MLX 6-bit, BF16 safetensors, GGUF |
| UnimeType Transliteration 4.3 9B | no disponible | no disponible | Transliteración IME, máxima precisión offline | apache-2.0 | MLX 6-bit, BF16 safetensors, GGUF |
| Qwen/Qwen3.5-4B (modelo base) | 4B (aproximado) | no disponible | Modelo de propósito general | no disponible en la informacion proporcionada | safetensors |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo especializado: no está diseñado como modelo de propósito general; su uso previsto es la transliteración en el protocolo `unimetype-convert-short-v3`.
- El protocolo exige system prompt vacío y `temperature: 0`; desviarse de estas condiciones puede degradar la determinación de la salida.
- El rendimiento óptimo en recall de homófonos del chino depende de la retícula de bigramas local de los clientes de UnimeType; los usuarios de API, Ollama o LM Studio operan solo con la recuperación autónoma.
- No se documentan resultados de benchmarks ni evaluaciones independientes de sesgo o alucinación.
- No se especifica la longitud de contexto soportada, lo que limita la planificación de cargas con entradas largas.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base Qwen/Qwen3.5-4B.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validación por parte de la comunidad.
- No se documentan capacidades de tool calling ni de agente, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-4.3-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado UnimeType: https://unimetype.com/download
- Sitio del proyecto: https://unimetype.com/
- Variante 0.8B MLX: https://huggingface.co/UnimeType/Transliteration-4.3-0.8B
- Variante 0.8B BF16 safetensors: https://huggingface.co/UnimeType/Transliteration-4.3-0.8B-Safetensors
- Variante 0.8B GGUF: https://huggingface.co/UnimeType/Transliteration-4.3-0.8B-GGUF
- Variante 2B MLX: https://huggingface.co/UnimeType/Transliteration-4.3-2B
- Variante 2B BF16 safetensors: https://huggingface.co/UnimeType/Transliteration-4.3-2B-Safetensors
- Variante 2B GGUF: https://huggingface.co/UnimeType/Transliteration-4.3-2B-GGUF
- Variante 4B BF16 safetensors: https://huggingface.co/UnimeType/Transliteration-4.3-4B-Safetensors
- Variante 4B GGUF: https://huggingface.co/UnimeType/Transliteration-4.3-4B-GGUF
- Variante 9B MLX: https://huggingface.co/UnimeType/Transliteration-4.3-9B
- Variante 9B BF16 safetensors: https://huggingface.co/UnimeType/Transliteration-4.3-9B-Safetensors
- Variante 9B GGUF: https://huggingface.co/UnimeType/Transliteration-4.3-9B-GGUF
