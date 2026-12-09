# UnimeType/Transliteration-4.3-0.8B-GGUF

## Resumen

UnimeType Transliteration 4.3 0.8B es un modelo de transliteración determinista orientado a la conversión de texto romanizado o ASCII a escritura nativa, diseñado como motor de método de entrada (IME) que se ejecuta en el dispositivo. Lo desarrolla UnimeType y deriva de un ajuste fino sobre el modelo base Qwen3.5-0.8B en precisión BF16, cuantizado posteriormente a GGUF. Cubre 12 idiomas con 13 modos de salida: pinyin chino, romaji japonés (en variantes natural y kana), hinglish hindi, arabizi árabe, ruso, griego, vietnamita, español, francés, portugués, alemán e italiano.

El modelo resuelve un problema concreto de productividad: permitir una única disposición de teclado ASCII para escribir en varios idiomas sin cambiar de teclado ni de aplicación, convirtiendo el texto romanizado en escritura nativa solo cuando el usuario lo desea. Para ello conserva en la salida términos en inglés, menciones con arroba, URL, fragmentos de código, rutas de fichero, números y saltos de línea, lo que lo hace apto para flujos de trabajo técnicos.

Con 752 millones de parámetros reales y un repositorio de 1,3 GB, es la variante ultraligera de la familia 4.3 (que incluye también 2B, 4B y 9B). Su relevancia actual radica en que ofrece inferencia local de baja latencia con licencia Apache 2.0, pensada para ejecutarse en portátiles, dispositivos móviles y entornos WebAssembly sin depender de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-0.8B), ajustado para transliteración determinista |
| Parámetros totales | 752.393.024 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (4 bits k-quant) y Q8_0 (8 bits casi sin pérdida) |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también existen BF16 safetensors y MLX 6-bit en repositorios hermanos) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer decoder-only, y se ajusta mediante SFT con un esquema que el autor denomina "4-Way Capability-First Anti-Crutch Hybrid". El entrenamiento combina cuatro representaciones balanceadas: un 47,5 % de casos "bare" sin hanzi y con segmentación silábica determinista, un 24,2 % de casos con lattice ruidoso o conflictivo que el modelo debe sobrescribir, y un 28,3 % de casos con lattice bigrama limpio. Este diseño permite que el modelo funcione de forma autónoma sin diccionario externo, recuperando pinyin difuso nativo (confusiones como in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, ü/u) y errores de teclas adyacentes (por ejemplo, "zhegn" hacia 正 o "kaung" hacia 框), mientras que los clientes de escritorio de UnimeType pueden aportar un lattice bigrama local de 0,3 ms que añade entre 13 y 16 puntos porcentuales de recall de homófonos.

El ajuste incluye datos de code-switching técnico y de entorno laboral, contexto circundante bidireccional (con estructuras "before … after" y comas iniciales), un léxico personal con resistencia a distractores y reconversión en conjunto cerrado. La plantilla de chat incorpora de forma incondicional las etiquetas think vacías directamente en `chat_template.jinja`, de modo que el modelo emite el texto convertido desde el primer token sin latencia de cadena de razonamiento. El protocolo de inferencia es `unimetype-convert-short-v3`, que consiste en un objeto JSON de una sola línea como mensaje de usuario, con prompt de sistema vacío y temperatura 0.

## Capacidades

- Transliteración de texto romanizado a escritura nativa en 12 idiomas y 13 modos de salida.
- Conversión de pinyin chino a hanzi con recuperación de pinyin difuso y errores de teclas adyacentes.
- Conversión de romaji japonés en dos modos: natural y kana.
- Conversión de hinglish a devanagari hindi, arabizi a árabe, y transliteración de ruso, griego y vietnamita.
- Conversión de texto ASCII a español, francés, portugués, alemán e italiano con acentos y caracteres propios.
- Preservación de términos en inglés, menciones con arroba, URL, fragmentos de código, rutas de fichero, números y saltos de línea.
- Soporte de contexto circundante bidireccional para desambiguar candidatos.
- Soporte de léxico personal con resistencia a distractores.
- Reconversión en conjunto cerrado con salidas rechazadas.
- Inferencia determinista con temperatura 0 y sin latencia de razonamiento (etiquetas think vacías precompiladas).
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Escritura multilingüe en el escritorio: un usuario con teclado ASCII escribe pinyin, romaji o hinglish en cualquier aplicación y el modelo convierte el texto en escritura nativa en el lugar, sin cambiar de distribución de teclado ni de aplicación.
- Atajos de una sola tecla en herramientas creativas: al mantener una disposición ASCII limpia, el modelo permite conservar atajos de Figma, Blender, Overleaf o controles WASD en juegos mientras se escribe en otros idiomas cuando se solicita la conversión.
- Flujos de terminal e IDE: la preservación de rutas de fichero, fragmentos de código, números y URL hace que el modelo sea adecuado para convertir comentarios o mensajes en escritura nativa sin romper comandos ni rutas.
- Mensajería multiplataforma: en Slack, Mail, WhatsApp, WeChat o LINE, el modelo permite alternar entre idiomas en una misma conversación manteniendo términos en inglés y menciones con arroba intactos.
- Aplicaciones móviles y web sin conexión: con cuantización Q4_K_M y un peso de aproximadamente 0,6 a 0,8 GB, puede integrarse en runtimes móviles y WebAssembly para ofrecer transliteración local sin enviar texto a un servidor.
- Diccionarios personales y corrección de homófonos: el soporte de léxico personal y de contexto circundante permite adaptar la conversión a jerga propia, nombres propios o terminología técnica, reduciendo elecciones erróneas de homófonos.
- Desambiguación contextual en chino: el modelo puede sobrescribir candidatos engañosos de un lattice bigrama externo usando el contexto circundante, lo que resulta útil en clientes de escritorio que ya disponen de un diccionario local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una latencia P50 de aproximadamente 185 ms para la variante 4B en MLX sobre Apple M5 Pro, pero no proporciona cifras equivalentes para la variante 0.8B ni resultados de MMLU, HumanEval, GSM8K u otras pruebas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,6 a 0,8 GB según la cuantización (Q4_K_M en el extremo inferior, Q8_0 en el superior).
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, y en GPUs profesionales A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1 GB de VRAM libre; también en CPU.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (con Modelfiles disponibles en el repositorio de GitHub del autor), y runtimes móviles o WebAssembly para la variante Q4_K_M.
- Latencia y throughput: no disponibles para esta variante de 0.8B; la referencia de 185 ms P50 corresponde al modelo 4B en MLX sobre Apple M5 Pro.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| UnimeType Transliteration 4.3 0.8B | 752 M | no disponible | Apache 2.0 | GGUF, safetensors, MLX | Transliteración IME en 12 idiomas |
| UnimeType Transliteration 4.3 2B | no disponible | no disponible | Apache 2.0 | GGUF, safetensors, MLX | Misma tarea, mayor precisión y huella (1,4 a 2,1 GB) |
| UnimeType Transliteration 4.3 4B | no disponible | no disponible | Apache 2.0 | GGUF, safetensors, MLX | Misma tarea, orientado a escritorio (2,7 a 3,5 GB) |
| UnimeType Transliteration 4.3 9B | no disponible | no disponible | Apache 2.0 | GGUF, safetensors, MLX | Misma tarea, máxima precisión offline (5,7 a 7,5 GB) |

No se dispone de información sobre modelos de terceros comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en transliteración y no es un modelo de propósito general; su uso fuera de esa tarea no está documentado.
- No se han publicado evaluaciones de sesgos; al derivar de Qwen3.5-0.8B, puede heredar sesgos presentes en los datos de entrenamiento del modelo base.
- Riesgo de alucinación en la conversión: aunque el diseño es determinista con temperatura 0, la selección de hanzi u otras formas nativas puede ser incorrecta en entradas ambiguas o poco frecuentes.
- La longitud de contexto no está documentada, lo que limita la planificación de conversaciones o textos largos.
- El rendimiento en idiomas distintos de los 12 declarados no está garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad para producción.
- El protocolo de inferencia requiere prompt de sistema vacío y temperatura 0; desviarse de él puede degradar la calidad de la conversión.
- La variante Q4_K_M introduce pérdida de precisión respecto a Q8_0 y a los pesos BF16 originales.

## Enlaces

- [Hugging Face: UnimeType/Transliteration-4.3-0.8B-GGUF](https://huggingface.co/UnimeType/Transliteration-4.3-0.8B-GGUF)
- [Modelo base: Qwen/Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B)
- [Repositorio GitHub con toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3](https://github.com/UnimeType/transliteration)
- [Playground interactivo en Hugging Face Spaces](https://huggingface.co/spaces/UnimeType/Transliteration-Playground)
- [Descarga de la aplicación de teclado UnimeType](https://unimetype.com/download)
- [Sitio web de UnimeType](https://unimetype.com/)
- [Variante MLX 6-bit 0.8B](https://huggingface.co/UnimeType/Transliteration-4.3-0.8B)
- [Variante BF16 Safetensors 0.8B](https://huggingface.co/UnimeType/Transliteration-4.3-0.8B-Safetensors)
- [Variante GGUF 2B](https://huggingface.co/UnimeType/Transliteration-4.3-2B-GGUF)
- [Variante GGUF 4B](https://huggingface.co/UnimeType/Transliteration-4.3-4B-GGUF)
- [Variante GGUF 9B](https://huggingface.co/UnimeType/Transliteration-4.3-9B-GGUF)
