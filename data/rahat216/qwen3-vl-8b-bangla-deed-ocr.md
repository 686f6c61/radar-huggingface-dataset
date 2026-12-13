# rahat216/Qwen3-VL-8B-Bangla-Deed-OCR

## Resumen

Qwen3-VL-8B-Bangla-Deed-OCR es un modelo de OCR especializado en escrituras de tierras de Bangladesh (দলিল) y documentos legales similares. Lo desarrolla el usuario de Hugging Face rahat216 como fine-tuning QLoRA (r=16) sobre Qwen3-VL-8B-Instruct, un modelo vision-language denso de 8.190 millones de parámetros en el transformer de lenguaje más un codificador visual de 0,58 mil millones, lo que da un total de 8,77 mil millones según el recuento de tensores GGUF. El objetivo declarado es reducir la invención de dígitos: en el modelo base aproximadamente la mitad de las cifras de importes, superficies y fechas no existían en la página, y tras el ajuste esa tasa cae al 11 % aproximadamente.

El modelo forma parte del motor OCR de Ainsheba, un asistente de información legal bangladesí, donde se ejecuta junto a Tesseract con verificación cruzada de números entre ambos motores. Se distribuye en formato GGUF cuantizado Q4_K_M (5,03 GB) más un proyector visual f16 (1,16 GB), pensado para ejecutarse en Ollama o llama.cpp con unos 7 GB de VRAM. Está entrenado específicamente sobre tiras horizontales de página (strips) de 1400 px de ancho, no sobre páginas A4 completas.

La relevancia actual radica en su enfoque de dominio muy estrecho: en lugar de competir en OCR generalista, ataca un problema concreto de alta criticidad (documentos legales con cifras que no pueden inventarse) y publica métricas de recall e invención de números sobre páginas reales, además de integrarse en un pipeline híbrido con un motor determinista. Es un ejemplo de fine-tuning LoRA pequeño (51,3 millones de parámetros entrenables, 0,59 % del total) sobre datos sintéticos con degradaciones controladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language denso (Qwen3-VL): 36 capas en el LM, hidden 4096, FFN 12288, 32 cabezas de atención / 8 KV heads (GQA), vocab 151.936; codificador visual de 27 capas, hidden 1152, patch 16, proyector a 4096 |
| Parametros totales | 8.190.735.360 en safetensors; 8,77 B contados desde tensores GGUF (8,19 B LM + 0,58 B vision) |
| Parametros activos | 8,77 B por token (modelo denso, no MoE) |
| Longitud de contexto | Entrenado con máximo 2048 tokens por strip; el modelo base soporta 256 K |
| Tipos de cuantizacion | Q4_K_M para el LM (llama.cpp) y f16 para el codificador visual/proyector; el entrenamiento usó bitsandbytes de 4 bits |
| Idiomas soportados | Bengalí (bn) e inglés (en) |
| Licencia | Apache-2.0 (igual que el modelo base) |
| Formato de pesos | GGUF (Qwen3-VL-8B-Bangla-Deed-OCR-Q4_K_M.gguf y mmproj-Qwen3-VL-8B-Bangla-Deed-OCR-f16.gguf); safetensors para el recuento de parámetros |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer denso con codificador visual acoplado mediante proyector. El fine-tuning se realizó con QLoRA de rango 16 sobre 51,3 millones de parámetros (0,59 % del total), abarcando capas del lenguaje y de la visión, y los adaptadores se fusionaron en los pesos antes de la cuantización. El entrenamiento usó 4000 strips sintéticos (3800 de entrenamiento y 200 reservados), todos con contenido ficticio: nombres, lugares y números aleatorios, líneas de formulario, encabezados, prosa, tablas de parcelas (দাগ), importes en cifras y en palabras, fechas con separadores `/`, `.` y `-`, números de caso de mutación y unidades de acre/decimal. El 70 % de los dígitos son bengalíes (০-৯) y el 30 % ingleses (0-9).

La renderización se hizo con Chrome headless para garantizar un shaping correcto del bengalí, a 1400 px de ancho de strip, con un 40 % de degradaciones limpias y el resto con perturbaciones (incluida degradación tipo foto de móvil). El formato de entrada es una tira horizontal de página con aproximadamente un 6 % de solapamiento entre tiras, y el prompt de entrenamiento debe usarse sin modificar. La innovación principal no es arquitectónica sino de proceso: entrenar sobre strips en lugar de páginas completas para mantener la legibilidad del texto, y penalizar la invención mediante un objetivo de transcripción exacta con marcador `[অপাঠ্য]` para texto ilegible en lugar de adivinar.

## Capacidades

- Transcripción OCR de texto bengalí e inglés en escrituras de tierras y documentos legales similares.
- Preservación de dígitos bengalíes (০-৯) y árabes (0-9) tal como aparecen escritos, sin normalización.
- Mantenimiento de saltos de línea en la salida.
- Representación de tablas con el formato `cell | cell`.
- Marcado explícito de texto ilegible como `[অপাঠ্য]` en lugar de generar una suposición.
- Procesamiento de importes en cifras y en palabras, fechas con distintos separadores, números de caso de mutación y unidades de superficie (acre, decimal).
- Entrada image-text-to-text conversacional (pipeline image-text-to-text), compatible con endpoints.
- No se documentan capacidades de tool calling, agentes, audio ni modo thinking en la información disponible.

## Casos de uso

- Digitalización de escrituras de tierras de Bangladesh: el modelo transcribe tiras de 1400 px de ancho procedentes de páginas escaneadas, manteniendo dígitos y saltos de línea, lo que permite construir índices de texto buscable sobre registros de subregistro.
- Verificación cruzada de cifras en pipelines legales: al ejecutarse junto a Tesseract y comparar los números extraídos por ambos motores, se reduce la tasa de cifras inventadas del 26,2 % al 8,4 % en el conjunto combinado, lo que lo hace adecuado para flujos donde un error numérico tiene consecuencias legales.
- Extracción de importes, superficies y fechas para alimentar bases de datos catastrales: el modelo conserva el formato original de los dígitos y las unidades (acre/decimal), lo que facilita el parseo posterior y la trazabilidad.
- Procesamiento de documentos legales fotografiados con móvil: el entrenamiento incluye degradaciones de foto de teléfono y el modelo mantiene un recall de números del 80,6 % en ese escenario, útil para aplicaciones de campo.
- Asistente de información legal (Ainsheba): integrado como motor OCR en un asistente que responde consultas sobre documentos legales, con la salida del modelo como capa de transcripción previa al razonamiento sobre el contenido.
- Procesamiento por lotes en hardware de consumo: con ~7 GB de VRAM cabe en una RTX 3060 de 12 GB, lo que permite desplegar digitalización masiva de escrituras en estaciones de trabajo sin GPU de datacenter.
- Extracción de tablas de parcelas (দাগ): el formato `cell | cell` permite reconstruir tablas de números de parcela y khatian directamente desde la salida del modelo.

## Benchmarks y rendimiento

Perplejidad sobre 200 strips sintéticos reservados (solo se puntúan los tokens de transcripción; ambos modelos en el stack de entrenamiento de 4 bits con transformers, no en GGUF):

| Modelo | Perplejidad | NLL medio por token |
|---|---|---|
| Qwen3-VL-8B-Instruct (base) | 1,0663 | 0,0642 |
| Este modelo | 1,0002 | 0,00015 |

Sobre 68.178 tokens de respuesta en ambos casos. El autor advierte que una perplejidad cercana a 1 indica que el modelo ha aprendido el formato sintético, no que funcione igual en escrituras reales.

Páginas reales de escrituras (GGUF Q4_K_M vía Ollama, solo motor de visión, sin Tesseract; cada página dividida en 3 strips solapados):

| Conjunto de prueba | Páginas | Recall de números: base → este modelo | Números inventados: base → este modelo |
|---|---|---|---|
| Escrituras de muestra de subregistro, escaneos limpios | 54 | 51,4 % → 88,2 % | 47,6 % → 11,6 % |
| Mismas escrituras, degradación tipo foto de móvil | 18 | 58,8 % → 80,6 % | 41,6 % → 11,2 % |
| Otras páginas de escrituras reales | 5 | 51,3 % → 61,5 % | 0 → 0 |

Combinado con Tesseract (unión de ambos motores, como en producción), los números inventados pasan del 26,2 % al 8,4 %. La velocidad es la misma que la del modelo base. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~7 GB con el proyector visual incluido; el autor confirma ejecución en una RTX 3060 de 12 GB.
- Tamaño de archivos: 5,03 GB para el LM Q4_K_M y 1,16 GB para el proyector f16, 6,2 GB de repositorio en total.
- GPU recomendadas: RTX 3060 12 GB como mínimo validado; cualquier GPU consumer con 8 GB o más de VRAM debería poder alojar el modelo cuantizado, aunque no se documenta explícitamente.
- Cabe en GPU consumer: sí, según la validación del autor en RTX 3060.
- Opciones de despliegue: Ollama (con el `Modelfile` incluido) y llama.cpp mediante `llama-mtmd-cli` con los flags `--mmproj`, `--image`, `--temp 0` y `--repeat-penalty 1.2`. El tag `endpoints_compatible` sugiere compatibilidad con endpoints, pero no se detallan integraciones con vLLM o TGI.
- Latencia y throughput: no disponibles; el autor solo indica que la velocidad es la misma que la del modelo base.
- Parámetros de inferencia recomendados: `temperature 0`, `repeat_penalty 1.2`, `num_ctx 8192`, `num_predict 1200`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Bangla-Deed-OCR | 8,77 B (denso) | 2048 por strip en entrenamiento; base 256 K | OCR especializado en escrituras bengalíes, GGUF Q4_K_M | Apache-2.0 | Hugging Face, Ollama, llama.cpp |
| Qwen3-VL-8B-Instruct (base) | 8,19 B LM + 0,58 B vision | 256 K | Vision-language generalista | Apache-2.0 | Hugging Face |
| Tesseract | No aplica (motor OCR clásico) | No aplica | OCR determinista multilingüe | Apache-2.0 | Uso local, ampliamente extendido |
| Otros OCR específicos para bengalí | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación relevante es con el modelo base (mismo tamaño y licencia, pero sin especialización: 47,6 % de números inventados frente al 11,6 % del ajustado en escaneos limpios) y con Tesseract, que en este pipeline no compite sino que complementa: la unión de ambos motores reduce la invención al 8,4 %. No se dispone de datos de otros modelos OCR comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos (4000 strips ficticios); el rendimiento en escrituras reales es notablemente inferior al de los datos sintéticos, como muestran los benchmarks (recall del 88,2 % en escaneos limpios frente a perplejidad casi perfecta en sintéticos).
- El recall de números en páginas reales es del 88,2 % en el mejor caso y del 61,5 % en el conjunto de otras escrituras reales, por lo que no es adecuado como único motor en producción sin verificación.
- Tasa de invención de números del 11,6 % en escaneos limpios incluso tras el ajuste; el autor recomienda explícitamente leer la sección de limitaciones antes de usarlo de forma aislada.
- Diseñado para strips de 1400 px de ancho con ~6 % de solapamiento; una página A4 completa en una sola imagen reduce el recall porque el texto queda demasiado pequeño.
- El prompt de entrenamiento debe usarse sin modificar (`prompt.txt`); alterarlo puede degradar la salida.
- Contexto de entrenamiento limitado a 2048 tokens por strip; no se ha validado el comportamiento con contextos mayores aunque el modelo base soporte 256 K.
- Solo soporta bengalí e inglés; no se documentan otros idiomas.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos sintéticos, los sesgos del corpus base de Qwen3-VL no se han caracterizado para este ajuste.
- Riesgo de alucinación: mitigado parcialmente por el marcador `[অপাঠ্য]` y por el uso conjunto con Tesseract, pero persiste en cifras (11 % de invención).
- Licencia Apache-2.0, que permite uso comercial, pero el autor no ofrece garantías sobre exactitud legal de las transcripciones.
- Los conjuntos de prueba reales no se publican por contener nombres reales, lo que limita la reproducibilidad externa de las métricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rahat216/Qwen3-VL-8B-Bangla-Deed-OCR
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio de archivos GGUF, `Modelfile`, `prompt.txt` y `example_strip.jpg`: incluidos en el repositorio de Hugging Face del modelo
- Ainsheba (asistente de información legal de Bangladesh, motor OCR de destino): no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
