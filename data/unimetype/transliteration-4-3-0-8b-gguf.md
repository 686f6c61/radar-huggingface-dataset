# UnimeType/Transliteration-4.3-0.8B-GGUF

## Resumen

UnimeType Transliteration 3.0 0.8B es un motor de transliteración para métodos de entrada (IME) desarrollado por UnimeType, afinado a partir de Qwen/Qwen3.5-0.8B. Su función es convertir texto romanizado o escrito en ASCII a la escritura nativa de 12 idiomas (13 modos de salida), preservando términos en inglés, URLs, código, rutas de archivo, números y saltos de línea. Resuelve el problema de tener que cambiar de teclado entre aplicaciones o a mitad de frase, permitiendo mantener una distribución ASCII limpia y convertir solo cuando se desea escritura nativa.

El modelo se distribuye en formato GGUF con dos cuantizaciones (Q4_K_M y Q8_0), lo que lo hace apto para inferencia en dispositivo, incluyendo navegador vía WebAssembly y móviles. Con 752 millones de parámetros reales, es un modelo pequeño orientado a baja latencia: el autor reporta una mediana de 67 ms en un Apple M5 Pro para esta variante.

La versión 3.0 introduce una arquitectura de entrenamiento "capability-first anti-crutch" con representación equilibrada en cuatro vías, recuperación de errores de tecleo adyacente y soporte opcional de una retícula de bigramas local. Forma parte de una familia de cuatro tamaños (0.8B, 2B, 4B y 9B) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B), fine-tuning SFT |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4-bit k-quant) y Q8_0 (8-bit) |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 0,8B parámetros afinado mediante SFT sobre Qwen/Qwen3.5-0.8B en precisión BF16. El entrenamiento de la versión 3.0 emplea una representación equilibrada en cuatro vías: un 47,5% de casos "bare" sin hanzi (entrada romanizada pura o con segmentación silábica determinista), un 24,2% de retícula ruidosa o conflictiva con anulación por contexto, y un 28,3% de retícula de bigramas limpia. El protocolo de conversión se denomina `unimetype-convert-short-v3` y opera con 0 tokens de system prompt, aceptando entrada desnuda o segmentada por sílabas, con soporte opcional de retícula de palabras por bigramas.

La innovación destacable es el enfoque "anti-crutch": el modelo funciona de forma autónoma sin diccionario externo, resolviendo pinyin difuso nativo (pares como in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, ü/u) y recuperando intercambios de teclas adyacentes (por ejemplo, "zhegn" → 正, "kaung" → 框). Los clientes de escritorio de UnimeType pueden además aportar una retícula local de bigramas de 0,3 ms que incrementa la recuperación de homófonos entre 13 y 16 puntos porcentuales, permitiendo que el modelo anule candidatos engañosos de la retícula usando el contexto circundante. El entrenamiento incluye code-switching real de entornos de desarrollo y lugar de trabajo, contexto circundante bidireccional con comas iniciales y construcciones "before … after", y un léxico personal.

## Capacidades

- Transliteración determinista de texto romanizado a escritura nativa en 12 idiomas: pinyin chino, romaji japonés (modos natural y kana), hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.
- Preservación de contenido inline: términos en inglés, menciones @handle, URLs, fragmentos de código, rutas de archivo, números y saltos de línea.
- Resolución de pinyin difuso y recuperación de errores de tecleo por intercambio de teclas adyacentes sin diccionario externo.
- Soporte opcional de retícula de bigramas para mejorar la recuperación de homófonos en clientes de escritorio.
- Contexto circundante bidireccional y construcciones con coma inicial para desambiguar según el entorno de la frase.
- Léxico personal para adaptar la salida a vocabulario del usuario.
- Entrada segmentada por sílabas y entrada desnuda sin segmentar.
- Generación de texto conversacional (pipeline text-generation).
- No se menciona soporte de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Escritura multilingüe en el escritorio: el usuario mantiene una distribución ASCII y convierte in-place solo cuando necesita escritura nativa, sin cambiar de teclado entre Slack, Mail, WhatsApp, WeChat o LINE.
- Entrada en navegador vía WebAssembly: la cuantización Q4_K_M (aproximadamente 0,6-0,8 GB) permite ejecutar el modelo en el navegador para formularios y editores web sin backend.
- Teclados móviles en iOS y Android: el tamaño reducido y la latencia de 67 ms en M5 Pro lo hacen viable para autocorrección y transliteración en tiempo real en dispositivos de gama media.
- Flujos de trabajo en terminal e IDE: al preservar rutas de archivo, fragmentos de código y comandos LaTeX, el modelo puede integrarse en editores como Overleaf o terminales sin romper la sintaxis.
- Atajos de una sola tecla en herramientas creativas: mantiene la distribución ASCII para atajos en Figma o Blender y controles WASD en juegos, convirtiendo texto solo cuando se requiere.
- Comunicación con code-switching: en equipos que mezclan inglés técnico con idiomas nativos, el modelo conserva los términos en inglés y translitera el resto, útil en documentación y mensajería laboral.
- Procesamiento por lotes de romanización: dado su carácter determinista, puede usarse para normalizar corpus romanizados a escritura nativa en pipelines de datos.

## Benchmarks y rendimiento

El autor reporta resultados sobre una suite ciega de 648 casos sin solapamiento y sobre un conjunto de pinyin chino continuo sin espacios (Holdout-Unspaced 41).

| Benchmark | Modelo | Resultado |
|---|---|---|
| Suite ciega 648 casos | Transliteration-3.0-4B (BF16) | 81,0% |
| Suite ciega 648 casos | Transliteration-3.0-4B (MLX 6-bit) | 80,7% (P50 173 ms) |
| Suite ciega 648 casos | Transliteration-3.0-0.8B | 70,7% |
| Suite ciega 648 casos | Transliteration-2.0-4B | 65,0% |
| Suite ciega 648 casos | Transliteration-2.0-9B | 68,7% |
| Holdout-Unspaced 41 (pinyin sin espacios) | Transliteration-3.0-9B | 43,9% |
| Holdout-Unspaced 41 (pinyin sin espacios) | Transliteration-3.0-4B | 41,5% |
| Holdout-Unspaced 41 (pinyin sin espacios) | DeepSeek V4.1 Flash (cloud) | 29,3% |

Latencia reportada para la variante 0.8B: P50 de 67 ms en Apple M5 Pro. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 0,6-0,8 GB para la variante 0.8B según el autor (Q4_K_M en el extremo inferior, Q8_0 en el superior).
- GPU recomendadas: no se especifican modelos concretos; el autor reporta latencia en Apple Silicon (M5 Pro). Por tamaño, cabe en cualquier GPU consumer moderna (RTX 3060 en adelante) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM libre, e incluso en CPU.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (el autor publica Modelfiles), MLX 6-bit para Apple Silicon, y BF16 Safetensors para PyTorch/vLLM. También WebAssembly para navegador.
- Latencia y throughput: P50 de 67 ms en Apple M5 Pro para la variante 0.8B. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (suite ciega 648) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Transliteration-3.0-0.8B (este) | 752 M | no disponible | 70,7% | Apache 2.0 | GGUF, MLX, Safetensors |
| Transliteration-3.0-4B | no disponible | no disponible | 81,0% | Apache 2.0 | GGUF, MLX, Safetensors |
| Transliteration-3.0-9B | no disponible | no disponible | no disponible en suite ciega; 43,9% en Holdout-Unspaced 41 | Apache 2.0 | GGUF, MLX, Safetensors |
| Transliteration-2.0-4B (versión previa) | no disponible | no disponible | 65,0% | Apache 2.0 | GGUF, MLX, Safetensors |
| DeepSeek V4.1 Flash (cloud) | no disponible | no disponible | 29,3% en Holdout-Unspaced 41 | no disponible | API cloud |

La comparativa se limita a la propia familia del autor y a una referencia cloud citada en la model card. No se dispone de datos de otros modelos de transliteración comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en transliteración e IME; no es un modelo de propósito general y su rendimiento en tareas de razonamiento, código o matemáticas no está documentado.
- Los benchmarks reportados proceden del propio autor sobre suites internas; no hay validación independiente.
- El rendimiento en pinyin chino continuo sin espacios es bajo en términos absolutos (43,9% en el tier 9B, no reportado para 0.8B), lo que limita su uso en entradas sin segmentar.
- La recuperación de homófonos mejora con la retícula de bigramas local, disponible solo en clientes de escritorio de UnimeType; los usuarios de API, Ollama o LM Studio no se benefician de ese incremento de 13-16 puntos.
- Riesgo de alucinación y de transliteraciones incorrectas en vocabulario fuera de distribución, especialmente en nombres propios y términos técnicos poco frecuentes.
- La longitud de contexto no está documentada, lo que dificulta planificar su uso en conversaciones o documentos largos.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo deriva de Qwen3.5-0.8B; conviene verificar las condiciones de la licencia del modelo base para producción.
- No se documentan sesgos específicos ni evaluaciones de idioma por separado; el soporte de 12 idiomas no implica calidad homogénea entre ellos.

## Enlaces

- Hugging Face: https://huggingface.co/UnimeType/Transliteration-4.3-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3 (GitHub): https://github.com/UnimeType/transliteration
- Playground interactivo (Space): https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la app de teclado UnimeType: https://unimetype.com/download
- Sitio del proyecto: https://unimetype.com
- Variante MLX 6-bit 0.8B: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B
- Variante BF16 Safetensors 0.8B: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B-Safetensors
- Variante GGUF 2B: https://huggingface.co/UnimeType/Transliteration-3.0-2B-GGUF
- Variante GGUF 4B: https://huggingface.co/UnimeType/Transliteration-3.0-4B-GGUF
- Variante GGUF 9B: https://huggingface.co/UnimeType/Transliteration-3.0-9B-GGUF
