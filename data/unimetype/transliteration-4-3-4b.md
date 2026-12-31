# UnimeType/Transliteration-4.3-4B

## Resumen

UnimeType Transliteration 4.3-4B es un modelo de generación de texto de 4B parámetros (tamaño nominal inferido del sufijo del repo y del modelo base, no verificado en la información disponible) desarrollado por UnimeType y afinado a partir de Qwen/Qwen3.5-4B. Su propósito es actuar como motor de transliteración para métodos de entrada (IME) en dispositivo: convierte texto escrito en alfabeto latino o ASCII (pinyin, romaji, hinglish, arabizi, greeklish, etc.) a la escritura nativa correspondiente en 12 idiomas y 13 modos de salida, preservando términos en inglés, URLs, código, rutas, números, menciones y saltos de línea.

La versión publicada en este repositorio se distribuye en formato MLX de 6 bits, orientada a inferencia local en Apple Silicon, y está marcada en la model card como una release sustituida (superseded) que se mantiene pública por compatibilidad hacia atrás. El autor recomienda migrar a UnimeType/Transliteration-3.4-4B para el caso de 12 idiomas y a la familia 3.5-zh (4B o 9B) para chino e inglés.

Su relevancia actual reside en que ofrece una alternativa determinista y ejecutable en local, con licencia Apache 2.0, a servicios de transliteración en la nube, cubriendo un nicho poco atendido por modelos generalistas: la conversión de entrada romanizada en tiempo real con latencia de milisegundos y sin cambiar de teclado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles de atención y capas no disponibles) |
| Parametros totales | No disponible (el recuento no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 6-bit en este repo; la familia ofrece también BF16 safetensors y GGUF (Q4_K_M y Q8_0) |
| Idiomas soportados | 12 idiomas base (en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it) en 13 modos de salida |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors propietario de Apple MLX); tamaño de repo 3.4 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B sin cuantizar (BF16) y se afina mediante SFT bajo lo que el autor denomina "4-Way Capability-First Anti-Crutch Hybrid SFT", con un protocolo de conversión `unimetype-convert-short-v3` que prescinde de tokens de system prompt y admite entrada en forma simple (bare), segmentación silábica determinista ("seg") y, opcionalmente, una red de palabras bigram ("lattice"). El dataset de entrenamiento equilibra cuatro representaciones: aproximadamente un 47,5 % de entradas sin hanzi en forma bare o segmentada, un 24,2 % de entradas con lattice ruidoso o contradictorio (para enseñar al modelo a ignorar sugerencias erróneas) y un 28,3 % de lattice limpio.

La innovación principal es el diseño "anti-crutch": el modelo funciona de forma autónoma sin diccionario externo, recuperando pinyin difuso (confusiones in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, ü/u) y errores de teclas adyacentes (por ejemplo, "zhegn" a 正, "kaung" a 框, "xign" a 性, "naincha" a 奶茶), mientras que los clientes de escritorio de UnimeType pueden añadir un lattice bigram local de 0,3 ms para aumentar la recuperación de homófonos en 13-16 puntos porcentuales y corregir candidatos engañosos mediante el contexto circundante. No se indica en la información disponible si hubo etapas de RLHF o DPO.

## Capacidades

- Transliteración romanizada a escritura nativa en 12 idiomas: chino (pinyin), japonés (romaji, con modos "natural" y "kana"), hindi (hinglish), árabe (arabizi), ruso (cirílico), griego (greeklish), vietnamita, español, francés, portugués, alemán e italiano.
- Recuperación de pinyin difuso y errores tipográficos por teclas adyacentes sin diccionario externo.
- Preservación de contenido no transliterable: términos en inglés inline, @handles, URLs, fragmentos de código, rutas de archivo, números y saltos de línea.
- Modo conversacional y generación de texto (pipeline text-generation).
- Capacidad multilingüe en los 12 idiomas citados.
- Integración opcional con red de palabras bigram (lattice) para desambiguación de homófonos.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Entrada de texto mixto en escritorio: un usuario escribe en ASCII y activa la transliteración en el punto de inserción para obtener la escritura nativa, sin cambiar de teclado ni abandonar aplicaciones como Slack, Mail, WhatsApp, WeChat o LINE.
- Productividad con atajos de una tecla: mantener un layout ASCII limpio permite conservar WASD en juegos, comandos LaTeX en Overleaf o accesos de teclado en Figma y Blender mientras se translitera texto solo cuando conviene.
- Corrección de pinyin difuso: el modelo recovers entradas como "in/ing" o "an/ang" sin diccionario, adecuado para usuarios que escriben pinyin imperfecto o con prisa.
- Terminal e IDE: al preservar rutas, números y fragmentos de código, puede aplicarse a comandos, nombres de archivo o cadenas técnicas sin romper la sintaxis.
- Mensajería multilingüe en entornos de bajo recurso: al funcionar en local sin conexión, sirve en dispositivos aislados o con restricciones de privacidad donde no se desea enviar texto a la nube.
- Aplicaciones de accesibilidad: la latencia reportada en la familia 3.0 (P50 de 173 ms en M5 Pro para el tier 4B) permite conversión en línea mientras se escribe, útil para usuarios con necesidades de escritura asistida.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la familia 3.0 (el repo actual es 4.3-4B, que según la model card está sustituido por 3.4-4B). El autor reporta:

| Benchmark / métrica | Resultado |
|---|---|
| Suite ciega de 648 casos (Transliteration-3.0-4B BF16) | 81,0 % |
| Suite ciega de 648 casos (Transliteration-3.0-4B MLX 6-bit) | 80,7 % |
| Latencia P50 (Transliteration-3.0-4B MLX 6-bit en M5 Pro) | 173 ms |
| Transliteration-2.0-4B (referencia anterior) | 65,0 % (+16 pp en 3.0-4B) |
| Transliteration-3.0-0.8B | 70,7 % |
| Holdout-Unspaced 41, pinyin chino sin espacios, 3.0-9B | 43,9 % |
| Holdout-Unspaced 41, pinyin chino sin espacios, 3.0-4B | 41,5 % |
| DeepSeek V4.1 Flash (referencia en nube, misma prueba) | 29,3 % |

No se publican resultados de MMLU, HumanEval ni GSM8K en la información disponible, ya que el modelo está orientado a transliteración y no a tareas generales.

## Requisitos de hardware

- VRAM/RAM estimada: para el tier 4B en MLX 6-bit, la familia 3.0 reporta aproximadamente 2,7-3,5 GB de huella. El repo actual ocupa 3,4 GB en disco.
- GPU recomendadas: Apple Silicon con soporte MLX (la model card cita M5 Pro con latencia P50 de 173 ms para el tier 4B). Para las variantes safetensors BF16 y GGUF de la familia, el autor referencia despliegue en PyTorch/vLLM y llama.cpp/LM Studio/Ollama, aunque no detalla GPUs concretas.
- Consumer GPU: el tier 4B en 6 bits o GGUF Q4_K_M está dentro del rango de memoria de GPUs de consumo modernas, pero la información disponible no confirma modelos concretos (A100, H100, RTX 4090). Indique "no disponible" para pruebas verificadas en esas GPUs.
- Opciones de despliegue: MLX (nativo en este repo), PyTorch/vLLM con safetensors BF16, llama.cpp, LM Studio y Ollama con GGUF; el kit de inferencia local, Modelfiles de Ollama y la especificación short-v3 están en el repositorio de GitHub del autor.
- Latencia y throughput: P50 de 173 ms para el tier 4B en MLX 6-bit sobre M5 Pro (dato de la familia 3.0); el throughput no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 4.3-4B (este repo) | No verificado (tier 4B) | No disponible | No disponible para 4.3-4B (la familia 3.0-4B reporta 81,0 % en suite de 648 casos) | Apache 2.0 | MLX 6-bit en HF |
| UnimeType Transliteration 3.4-4B (recomendado por el autor) | Tier 4B | No disponible | 74,0 % reportado, supera a 3.0-9B con la mitad de RAM, 0 casos dañados | Apache 2.0 (no confirmado en esta ficha) | HF |
| UnimeType Transliteration 3.5-zh-4B / 9B (recomendado para zh+en) | 4B / 9B | No disponible | 3.5-zh-4B: 197 ms; 3.5-zh-9B: supera a DeepSeek V4.1 Flash en nube | Apache 2.0 (no confirmado) | HF |
| DeepSeek V4.1 Flash (nube) | No disponible | No disponible | 29,3 % en Holdout-Unspaced 41 (pinyin sin espacios) | No disponible | Servicio en nube |

## Limitaciones y advertencias

- Release sustituida: la model card advierte explícitamente de que 4.3-4B se mantiene por compatibilidad y recomienda migrar a Transliteration-3.4-4B (12 idiomas) o a la familia 3.5-zh (chino + inglés).
- Alcance especializado: el modelo está afinado para transliteración y no debe evaluarse como modelo de propósito general; el autor no reporta benchmarks de razonamiento o código.
- Riesgo de alucinación en transliteración: en pinyin chino sin espacios, incluso el tier 9B alcanza solo el 43,9 % (Holdout-Unspaced 41), lo que indica una tasa alta de fallos en entradas continuas sin segmentar.
- Contexto: la longitud de contexto no está disponible, por lo que no debe asumirse ventana extendida para documentos largos.
- Dependencia opcional del lattice: para obtener la recuperación completa de homófonos (+13-16 pp) hace falta el cliente UnimeType con lattice bigram; los usuarios de API, Ollama o LM Studio operan en modo autónomo.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución y la licencia del modelo base Qwen/Qwen3.5-4B.
- Idiomas cubiertos: solo los 12 anunciados; fuera de esa lista la calidad no está garantizada.
- Datos de hardware: no hay números verificados de throughput ni de rendimiento en GPUs NVIDIA concretas.

## Enlaces

- Hugging Face: https://huggingface.co/UnimeType/Transliteration-4.3-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Release recomendada (12 idiomas): https://huggingface.co/UnimeType/Transliteration-3.4-4B
- Release recomendada (chino + inglés, 4B): https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B
- Release recomendada (chino + inglés, 9B): https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B
- Toolkit de inferencia local, Modelfiles de Ollama y especificación short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Aplicación de teclado UnimeType: https://unimetype.com/download
- Sitio del proyecto: https://unimetype.com/
