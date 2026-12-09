# UnimeType/Transliteration-4.3-9B

## Resumen

UnimeType Transliteration 4.3 9B es un modelo de lenguaje especializado en transliteración, desarrollado por UnimeType como motor de método de entrada (IME) determinista para ejecución local. Se trata de un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-9B en precisión BF16 sin cuantizar, y se distribuye en este repositorio en formato MLX con cuantización de 6 bits para Apple Silicon. Su función es convertir texto romanizado o escrito en ASCII a la escritura nativa de 12 idiomas (13 modos de salida), preservando términos en inglés, menciones, URLs, fragmentos de código, rutas de fichero, números y saltos de línea.

El modelo resuelve el problema de la conmutación de teclados: permite mantener una disposición ASCII limpia para atajos, comandos LaTeX, controles de juegos o flujos de terminal, y convertir el texto romanizado in situ solo cuando se desea la escritura nativa. Cubre pinyin chino, romaji japonés (modos natural y kana), hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.

La familia oficial incluye cuatro tamaños (0.8B, 2B, 4B y 9B) distribuidos en tres formatos: MLX 6-bit, BF16 safetensors y GGUF (Q4_K_M y Q8_0). Esta variante de 9B es la de mayor precisión offline de la familia, con un peso de repositorio de 7,3 GB y 8.953.803.264 parámetros totales. La versión 4.3 introduce un entrenamiento híbrido de cuatro vías orientado a capacidades y un protocolo compacto de conversión en JSON de una sola línea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B); no se detalla la variante interna |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit (este repo); BF16 safetensors y GGUF Q4_K_M / Q8_0 en repositorios hermanos |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX 6-bit); GGUF y BF16 safetensors en variantes hermanas |
| Modelo base | Qwen/Qwen3.5-9B |
| Libreria | MLX |
| Tamano del repositorio | 7,3 GB |
| Protocolo de inferencia | unimetype-convert-short-v3 (JSON compacto, system prompt vacio, temperatura 0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer de 8,95B parámetros, y se ajusta mediante SFT con una estrategia que el autor denomina "Capability-First Anti-Crutch Hybrid SFT" de cuatro vías. La composición del entrenamiento se reparte en un 47,5 % de representación bare sin hanzi (incluyendo separación silábica determinista "seg"), un 24,2 % de lattice ruidoso o conflictivo con instrucción de override, y un 28,3 % de lattice Bigram limpio. Esta mezcla busca que el modelo funcione tanto de forma autónoma, sin diccionario externo, como acoplado a una lattice Bigram local de 0,3 ms en los clientes de escritorio de UnimeType, donde se captura un incremento de 13 a 16 puntos porcentuales en recall de homófonos.

El entrenamiento incluye code-switching real de entornos técnicos y de oficina, contexto circundante bidireccional (leading-comma y formato "before … after"), un lexicon personal con refuerzo de aciertos y resistencia a distractores, y cinco rondas de reconversión de conjunto cerrado sobre salidas rechazadas. El chat template incorpora de forma incondicional las etiquetas think vacías directamente en chat_template.jinja, de modo que el modelo no genera latencia de razonamiento en cadena y emite texto convertido desde el primer token. No se especifican en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Transliteración determinista de entrada romanizada a escritura nativa en 12 idiomas y 13 modos de salida.
- Pinyin chino con recuperación de errores difusos nativos: in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l y ü/u, además de recuperación de intercambio de teclas adyacentes (por ejemplo, zhegn a 正, kaung a 框, xign a 性, naincha a 奶茶).
- Romaji japonés en modo natural y modo kana.
- Hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.
- Preservación de términos en inglés inline, menciones con arroba, URLs, fragmentos de código, rutas de fichero, números y saltos de línea.
- Soporte de contexto circundante bidireccional para desambiguar candidatos homófonos.
- Soporte de lexicon personal con refuerzo de coincidencias positivas y resistencia a distractores.
- Reconversión de conjunto cerrado sobre salidas rechazadas (rejected_outputs).
- Integración opcional con lattice Bigram local para mejorar el recall de homófonos.
- Plantilla sin modo de razonamiento: salida directa desde el primer token.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión o audio.

## Casos de uso

- Escritura multilingüe en el escritorio: el usuario mantiene una disposición ASCII y convierte pinyin, romaji o hinglish a escritura nativa solo cuando lo necesita, sin cambiar de teclado entre Slack, Mail, WhatsApp, WeChat o LINE.
- Atajos de una sola tecla en herramientas creativas: al conservar el layout ASCII, el modelo permite seguir usando atajos de Figma o Blender, comandos LaTeX en Overleaf, controles WASD en juegos y flujos de terminal o IDE sin conflicto con la entrada nativa.
- Mensajería con code-switching técnico: el modelo preserva términos en inglés, rutas y fragmentos de código dentro de frases en otro idioma, lo que encaja en conversaciones de desarrolladores que mezclan vocabulario técnico y lengua nativa.
- Entrada en dispositivos móviles y navegador: la variante de 0.8B de la familia está pensada para WASM en navegador y edge móvil, mientras que esta de 9B cubre el caso de máxima precisión offline en equipos de sobremesa.
- Desambiguación asistida por contexto: en frases donde el pinyin es ambiguo, el modelo emplea el contexto circundante ("before … after") para elegir el candidato correcto, útil en redacción de correos y documentos.
- Personalización con lexicon: un usuario puede reforzar nombres propios, jerga de equipo o marcas para que la conversión respete sus términos habituales y resista distractores del lexicon.
- Integración en pipelines de entrada locales: mediante el protocolo JSON compacto y temperatura 0, el modelo se puede invocar desde una app de escritorio o un servicio local con salida determinista y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente aporta una referencia de latencia: P50 de aproximadamente 185 ms para la variante 4B en MLX sobre Apple M5 Pro, y un tiempo de 0,3 ms para la lattice Bigram local. No se ofrecen cifras equivalentes para la variante de 9B ni métricas de precisión (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada: el repositorio MLX 6-bit ocupa 7,3 GB; la model card sitúa la huella de la variante 9B en el rango de 5,7 a 7,5 GB.
- GPU recomendadas: Apple Silicon para el formato MLX (este repositorio); para BF16 safetensors se requiere hardware con suficiente memoria para un modelo de 8,95B en precisión completa; para GGUF, GPU de consumo con memoria suficiente según cuantización.
- Cabe en GPU de consumo: sí, en configuraciones con al menos 8 GB de memoria para la cuantización de 6 bits o Q4_K_M; la variante BF16 exige bastante más memoria.
- Opciones de despliegue: MLX en Apple Silicon, llama.cpp, LM Studio, Ollama (la model card enlaza Modelfiles de Ollama), PyTorch y vLLM para BF16 safetensors, y el toolkit de inferencia local del repositorio de GitHub.
- Latencia y throughput: solo se documenta P50 de aproximadamente 185 ms para la variante 4B en Apple M5 Pro; no hay cifras para la variante 9B ni datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| UnimeType Transliteration 4.3 9B | 8,95B | no disponible | MLX 6-bit, BF16, GGUF | Apache 2.0 | Transliteración IME en 12 idiomas |
| UnimeType Transliteration 4.3 4B | no disponible | no disponible | MLX 6-bit, BF16, GGUF | Apache 2.0 | Igual, tier intermedio con P50 de unos 185 ms en Apple M5 Pro |
| UnimeType Transliteration 4.3 2B | no disponible | no disponible | MLX 6-bit, BF16, GGUF | Apache 2.0 | Igual, tier compacto para portátil |
| UnimeType Transliteration 4.3 0.8B | no disponible | no disponible | MLX 6-bit, BF16, GGUF | Apache 2.0 | Igual, tier ultraligero para edge y WASM |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a modelos de transliteración de otros autores.

## Limitaciones y advertencias

- El modelo está especializado en transliteración y conversión de entrada; no se documentan capacidades generales de razonamiento, código o matemáticas más allá de preservar fragmentos técnicos en el texto.
- No se especifican sesgos conocidos ni evaluaciones de robustez en la información disponible.
- Riesgo de alucinación en la selección de candidatos homófonos cuando el contexto es insuficiente o ambiguo, especialmente en modo autónomo sin lattice Bigram.
- La longitud de contexto no está documentada, lo que limita la planificación de entradas largas en producción.
- El formato principal de este repositorio es MLX 6-bit, orientado a Apple Silicon; para otras plataformas hay que acudir a las variantes BF16 o GGUF.
- El protocolo requiere system prompt vacío y temperatura 0 para un comportamiento determinista; desviarse de estas condiciones puede degradar la salida.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B y de los componentes de terceros.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-4.3-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación de teclado UnimeType: https://unimetype.com/download
- Sitio de UnimeType: https://unimetype.com/
- Variante 0.8B MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-4.3-0.8B
- Variante 0.8B BF16 safetensors: https://huggingface.co/UnimeType/Transliteration-4.3-0.8B-Safetensors
- Variante 0.8B GGUF: https://huggingface.co/UnimeType/Transliteration-4.3-0.8B-GGUF
- Variante 2B MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-4.3-2B
- Variante 2B BF16 safetensors: https://huggingface.co/UnimeType/Transliteration-4.3-2B-Safetensors
- Variante 2B GGUF: https://huggingface.co/UnimeType/Transliteration-4.3-2B-GGUF
- Variante 4B MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-4.3-4B
- Variante 4B BF16 safetensors: https://huggingface.co/UnimeType/Transliteration-4.3-4B-Safetensors
- Variante 4B GGUF: https://huggingface.co/UnimeType/Transliteration-4.3-4B-GGUF
- Variante 9B BF16 safetensors: https://huggingface.co/UnimeType/Transliteration-4.3-9B-Safetensors
- Variante 9B GGUF: https://huggingface.co/UnimeType/Transliteration-4.3-9B-GGUF
