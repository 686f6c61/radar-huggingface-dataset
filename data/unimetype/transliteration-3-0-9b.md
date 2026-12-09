# UnimeType/Transliteration-3.0-9B

## Resumen

UnimeType Transliteration 3.0 9B es un modelo de lenguaje especializado en transliteración para motores de entrada (IME, *input method engine*), desarrollado por UnimeType. Parte del modelo base Qwen/Qwen3.5-9B (sin cuantizar, en BF16) y se distribuye en este repositorio como pesos MLX de 6 bits, con 8.953.803.264 parámetros totales. Su función es convertir texto romanizado o escrito en ASCII a escritura nativa en 12 idiomas (13 modos de salida), preservando términos en inglés, menciones `@`, URLs, fragmentos de código, rutas de fichero, números y saltos de línea.

El modelo resuelve un problema concreto de usabilidad: permitir una única disposición de teclado ASCII para todos los idiomas del usuario, sin cambiar de teclado entre aplicaciones ni a mitad de frase, y convertir el texto romanizado en el sitio solo cuando se desea escritura nativa. Cubre pinyin chino, romaji japonés (modos `natural` y `kana`), hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.

La versión 3.0 introduce un entrenamiento SFT híbrido de cuatro vías orientado a capacidades ("anti-crutch"), una plantilla no pensante que elimina la latencia de cadena de razonamiento, y una familia completa de cuatro tamaños (0.8B, 2B, 4B y 9B) en MLX 6 bits, safetensors BF16 y GGUF. Este repositorio concreto es la variante insignia de 9B en MLX 6 bits, pensada para inferencia local en Apple Silicon con la máxima precisión offline.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; tag `qwen3_5`) |
| Parámetros totales | 8.953.803.264 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MLX 6 bits (este repo); BF16 safetensors y GGUF Q4_K_M / Q8_0 en repos hermanos |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); también BF16 safetensors y GGUF en la familia |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del Qwen/Qwen3.5-9B sin cuantizar (BF16), del que hereda la arquitectura transformer. Sobre esa base se aplica un SFT híbrido de cuatro vías descrito por el autor como "Capability-First Anti-Crutch": un 47,5 % de ejemplos con representación "bare" sin hanzi y segmentación silábica determinista (`seg`), un 24,2 % de ejemplos con lattice ruidoso o conflictivo (para que el modelo aprenda a sobrescribir candidatos engañosos), y un 28,3 % con lattice bigrama limpio. El conjunto de entrenamiento incluye code-switching técnico bilingüe auténtico de entornos de desarrollo y trabajo, contexto envolvente (`before … after`, coma inicial), un `lexicon` personal con aciertos positivos y distractores, y reconversión de conjunto cerrado repetida cinco veces.

El protocolo de inferencia es `unimetype-convert-short-v3`, con 0 tokens de system prompt y soporte opcional de lattice de palabras bigrama. Una innovación destacable es la plantilla no pensante incondicional: la secuencia de etiquetas think se integra directamente en `chat_template.jinja`, de modo que el modelo emite texto convertido desde el primer token y elimina la latencia de cadena de razonamiento. El autor reporta que, sin diccionario externo, el modelo recupera pinyin difuso nativo (`in/ing`, `en/eng`, `an/ang`, `zh/z`, `ch/c`, `sh/s`, `n/l`, `ü/u`) y errores de teclas adyacentes (`zhegn` → 正, `kaung` → 框, `xign` → 性, `naincha` → 奶茶); con el lattice bigrama local de 0,3 ms, los clientes de escritorio de UnimeType capturan entre 13 y 16 puntos porcentuales adicionales de recall de homófonos.

## Capacidades

- Transliteración determinista de texto romanizado o ASCII a escritura nativa en 12 idiomas y 13 modos de salida.
- Pinyin chino (incluido pinyin continuo sin espacios), romaji japonés en modos `natural` y `kana`, hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.
- Preservación de elementos inline: términos en inglés, `@handles`, URLs, fragmentos de código, rutas de fichero, números y saltos de línea.
- Recuperación de pinyin difuso y de teclas adyacentes sin diccionario externo.
- Soporte opcional de lattice bigrama y de contexto envolvente para desambiguar homófonos.
- Uso de `lexicon` personal con resistencia a distractores.
- Reconversión de conjunto cerrado (`rejected_outputs`).
- Plantilla no pensante: salida en el primer token, sin latencia de CoT.
- Generación de texto conversacional (pipeline `text-generation`).
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Escritura multilingüe con un solo teclado: el usuario mantiene una disposición ASCII limpia para atajos de una tecla en Figma o Blender, comandos LaTeX en Overleaf, controles WASD en juegos y flujos de terminal o IDE, y convierte el texto romanizado en el sitio solo cuando necesita escritura nativa, sin cambiar de teclado entre Slack, Mail, WhatsApp, WeChat o LINE.
- Motores IME de escritorio en macOS, Windows y Linux: integrado en la aplicación UnimeType, el modelo de 9B actúa como motor de conversión local con la máxima precisión offline, aprovechando el lattice bigrama y el `lexicon` personal para mejorar el recall de homófonos.
- Entrada en chino con pinyin continuo: adecuado para usuarios que escriben pinyin sin espacios entre sílabas, un escenario en el que el autor reporta un 43,9 % en su suite Holdout-Unspaced 41, por encima de DeepSeek V4.1 Flash (29,3 %).
- Comunicación en árabe con arabizi y en hindi con hinglish: permite a usuarios que escriben con caracteres latinos por costumbre obtener escritura nativa sin aprender un teclado específico.
- Flujos de trabajo de desarrollador con code-switching: al preservar términos en inglés, rutas y fragmentos de código, el modelo sirve para redactar documentación, mensajes de commit o notas técnicas mezclando idioma nativo y términos técnicos en inglés.
- Despliegue en movilidad y navegador: la familia incluye el tier 0.8B para WASM en navegador y edge móvil (0,6–0,8 GB, P50 67 ms en M5 Pro), de modo que la misma tecnología de conversión puede llevarse a entornos con recursos limitados.
- Procesamiento por lotes de texto romanizado: al ser determinista y sin CoT, puede usarse para normalizar grandes volúmenes de texto romanizado a escritura nativa en pipelines offline.

## Benchmarks y rendimiento

El autor publica resultados de su suite ciega de 648 casos sin solapamiento y de la suite Holdout-Unspaced 41. No se dispone de resultados de MMLU, HumanEval, GSM8K ni de benchmarks estándar de propósito general en la información proporcionada.

| Modelo / variante | Suite ciega 648 casos | Holdout-Unspaced 41 | Latencia P50 (M5 Pro) |
|---|---|---|---|
| Transliteration-3.0-9B (MLX 6 bits, este repo) | no disponible | 43,9 % | 471 ms |
| Transliteration-3.0-4B (MLX 6 bits) | 80,7 % | 41,5 % | 173 ms |
| Transliteration-3.0-4B (BF16) | 81,0 % | no disponible | no disponible |
| Transliteration-3.0-0.8B | 70,7 % | no disponible | 67 ms |
| Transliteration-2.0-4B | 65,0 % | no disponible | no disponible |
| Transliteration-2.0-9B | 68,7 % | no disponible | no disponible |
| DeepSeek V4.1 Flash (nube) | no disponible | 29,3 % | no disponible |

## Requisitos de hardware

- VRAM/RAM estimada para este repo MLX 6 bits: aproximadamente 5,7–7,5 GB según el autor.
- GPU recomendadas: Apple Silicon (el formato MLX está orientado a chips Apple M-series; el autor cita un M5 Pro para las cifras de latencia). Para GPUs NVIDIA se ofrecen los repos hermanos BF16 safetensors y GGUF.
- Cabe en GPU de consumo: sí, en el ecosistema Apple Silicon con memoria unificada; para NVIDIA conviene usar las variantes GGUF Q4_K_M o Q8_0 del mismo tamaño.
- Opciones de despliegue: MLX (este repo), llama.cpp, LM Studio y Ollama (con los Modelfiles publicados en el repositorio de GitHub del autor), vLLM y PyTorch con los safetensors BF16.
- Latencia: P50 de 471 ms en Apple M5 Pro con MLX 6 bits para el tier 9B. No se dispone de cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Transliteration-3.0-9B (este) | 8,95 B | no disponible | Transliteración IME, 12 idiomas | Apache 2.0 | MLX 6 bits, BF16, GGUF |
| Transliteration-3.0-4B | no disponible | no disponible | Transliteración IME, 12 idiomas | Apache 2.0 | MLX 6 bits, BF16, GGUF |
| Transliteration-3.0-0.8B | no disponible | no disponible | Transliteración IME, edge y WASM | Apache 2.0 | MLX 6 bits, BF16, GGUF |
| DeepSeek V4.1 Flash | no disponible | no disponible | Modelo general en nube | no disponible | API en nube |

La comparación con DeepSeek V4.1 Flash solo está respaldada por el dato de Holdout-Unspaced 41 (43,9 % frente a 29,3 %); no hay datos comparables de benchmarks generales ni de otros modelos de transliteración en la información disponible.

## Limitaciones y advertencias

- Modelo especializado: está diseñado para transliteración determinista de formato corto, no como modelo generalista de conversación, razonamiento o código.
- No se documentan en la información disponible sesgos específicos; al ser un fine-tuning sobre Qwen3.5-9B, puede heredar sesgos del modelo base.
- Riesgo de alucinación en la conversión: entradas ambiguas o fuera de distribución pueden producir una transliteración incorrecta; el autor mitiga parte de esto con el lattice bigrama y el contexto envolvente, pero no lo elimina.
- Longitud de contexto no disponible: el protocolo está pensado para conversiones cortas de una línea, por lo que no debe asumirse un rendimiento fiable en documentos largos.
- Cobertura limitada a los 12 idiomas y 13 modos declarados; otros idiomas o sistemas de escritura no están soportados.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B y de los componentes derivados.
- Este repositorio concreto está en formato MLX 6 bits, orientado a Apple Silicon; para otros entornos hay que usar los repos hermanos BF16 o GGUF.
- El rendimiento reportado (P50 471 ms en M5 Pro) corresponde a hardware concreto y a la suite del autor; no debe extrapolarse sin medir en el entorno de producción propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-3.0-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado UnimeType: https://unimetype.com/download
- Sitio del autor: https://unimetype.com/
- Variante 0.8B MLX 6 bits: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B
- Variante 0.8B BF16: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-Safetensors
- Variante 0.8B GGUF: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-GGUF
- Variante 2B MLX 6 bits: https://huggingface.co/UnimeType/Transliteration-3.0-2B
- Variante 2B BF16: https://huggingface.co/UnimeType/Transliteration-3.0-2B-Safetensors
- Variante 2B GGUF: https://huggingface.co/UnimeType/Transliteration-3.0-2B-GGUF
- Variante 4B MLX 6 bits: https://huggingface.co/UnimeType/Transliteration-3.0-4B
- Variante 4B BF16: https://huggingface.co/UnimeType/Transliteration-3.0-4B-Safetensors
- Variante 4B GGUF: https://huggingface.co/UnimeType/Transliteration-3.0-4B-GGUF
- Variante 9B BF16: https://huggingface.co/UnimeType/Transliteration-3.0-9B-Safetensors
- Variante 9B GGUF: https://huggingface.co/UnimeType/Transliteration-3.0-9B-GGUF
