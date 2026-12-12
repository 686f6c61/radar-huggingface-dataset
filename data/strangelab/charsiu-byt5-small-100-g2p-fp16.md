# strangelab/Charsiu-ByT5-small-100-G2P-fp16

## Resumen

Charsiu-ByT5-small-100-G2P-fp16 es una versión compacta del modelo multilingüe de conversión grafema-fonema (G2P) de Charsiu, desarrollado originalmente por Jian Zhu, Cong Zhang y David Jurgens. La variante que nos ocupa la publica el usuario strangelab y consiste en una conversión de los pesos originales a FP16, manteniendo configuración y tokenizador intactos. El objetivo es reducir el tamaño de descarga de 1.199 MB a 599 MB sin alterar el comportamiento del modelo base.

El modelo resuelve un problema muy concreto: obtener la transcripción fonética en IPA de una palabra que no aparece en un diccionario de pronunciación. Es una herramienta de consulta puntual, no un sistema de síntesis de voz ni un modelo de comprensión del lenguaje natural. Su relevancia radica en el tamaño reducido y en que, según las comprobaciones del autor, reproduce las salidas del modelo original en las pruebas realizadas.

Arquitectura ByT5 (variante byte-level de T5) con 299,6 millones de parámetros, licencia MIT y formato safetensors. Está pensado para integrarse en pipelines de TTS o de fonemización donde el diccionario no cubre todos los términos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ByT5 (encoder-decoder tipo T5, byte-level) |
| Parámetros totales | 299.637.760 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 (pesos publicados); el ejemplo de uso expande a FP32 en memoria |
| Idiomas soportados | multilingüe (mediante códigos de idioma de Charsiu, p. ej. `eng-us`, `fra`, `ger`) |
| Licencia | MIT (tokenizador ByT5 de Google bajo Apache 2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en ByT5-small, una arquitectura transformer encoder-decoder que opera sobre bytes en lugar de tokens subword. Esta elección es especialmente adecuada para G2P porque evita problemas de vocabulario fuera de dominio y permite procesar grafías poco frecuentes. El modelo base de Charsiu se entrenó para mapear una palabra precedida por un código de idioma (por ejemplo `<eng-us>: library`) a su representación fonética en IPA.

Esta variante concreta no introduce cambios arquitectónicos ni de entrenamiento: es una conversión de los pesos de Kjarni (a su vez derivados del modelo original de Charsiu) redondeados a FP16. La configuración y el tokenizador se conservan sin modificar. El autor indica que la configuración original ya establece `tie_word_embeddings` a `false`, por lo que los pesos de embedding y de salida se mantienen separados. No se documentan datos de entrenamiento, número de tokens ni procesos de RLHF o DPO en la información disponible.

## Capacidades

- Conversión grafema-fonema (G2P) de una palabra a notación IPA.
- Soporte multilingüe mediante códigos de idioma de Charsiu (inglés US/UK, francés, alemán, entre otros).
- Generación de texto determinista con decodificación greedy (`do_sample=False`, `num_beams=1`).
- Uso como fonemizador de respaldo cuando una palabra falta en un diccionario de pronunciación.
- Integración con la librería `transformers` (clase `AutoModelForSeq2SeqLM`).
- No sintetiza audio ni resuelve el significado de una frase completa.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento extendido.

## Casos de uso

- Fonemización de respaldo en sistemas TTS: cuando el diccionario de pronunciación no contiene una palabra (nombres propios, neologismos, abreviaturas), el modelo genera su IPA para que el sintetizador pueda pronunciarla.
- Normalización de pronunciación en pipelines de audio: integrado tras un paso de normalización de números y horas, permite cubrir términos no listados antes de la síntesis.
- Investigación lingüística y fonética: obtención rápida de transcripciones IPA para corpus de palabras en varios idiomas.
- Aprendizaje de idiomas: generación de transcripciones fonéticas de vocabulario para materiales didácticos.
- Preprocesado de datasets de voz: enriquecer corpus con etiquetas fonéticas para entrenar o evaluar modelos de reconocimiento y síntesis.
- Despliegue en entornos con recursos limitados: su tamaño de descarga reducido (599 MB) facilita su inclusión en contenedores o dispositivos donde el modelo original de 1.199 MB resulta pesado.
- Herramientas de accesibilidad: apoyo a sistemas de lectura o pronunciación asistida que necesitan cubrir palabras fuera de diccionario.

## Benchmarks y rendimiento

El autor publica una comparación de concordancia con el modelo small original, no benchmarks estándar de precisión G2P:

| Comparación en CPU | Original small | Compact small |
|---|---:|---:|
| Bytes de pesos | 1.198.571.496 | 599.295.896 |
| Salidas de referencia de Kjarni reproducidas | 3/3 | 3/3 |
| Sondas de respaldo de diccionario coincidentes | 55/55 | 55/55 |
| Sondas WikiPron coincidentes | 256/256 | 256/256 |

Las pruebas se realizaron con decodificación greedy en un Apple M4. Las sondas WikiPron usaron listas amplias filtradas de inglés US, inglés UK, francés y alemán, con 64 palabras por lista seleccionadas por hash SHA-256 y decodificadas en lotes de 16 con límite de 64 tokens. Estas métricas miden la concordancia con el modelo original, no la precisión absoluta frente a una referencia fonética humana. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 299,6 M de parámetros; en FP16 ocupa aproximadamente 600 MB de pesos, y en FP32 unos 1,2 GB. El ejemplo de la model card carga en FP32, por lo que conviene prever al menos 1,5-2 GB de memoria para pesos y activaciones.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU.
- Opciones de despliegue: `transformers` (probado con transformers 5.25.1 y torch 2.15.0 según la model card); también es compatible con text-generation-inference según los tags. No se documenta soporte explícito de llama.cpp, Ollama o vLLM.
- Latencia y throughput: no disponibles de forma cuantificada. El autor indica que no se reclama mejora de velocidad ni de memoria, solo de tamaño de descarga.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño de pesos | Idiomas | Licencia | Notas |
|---|---|---:|---|---|---|
| strangelab/Charsiu-ByT5-small-100-G2P-fp16 | 299,6 M | 599 MB (FP16) | multilingüe | MIT | Conversión FP16 del small de Charsiu |
| charsiu/g2p_multilingual_byT5_small_100 | 299,6 M | 1.199 MB | multilingüe | MIT | Modelo original de referencia |
| charsiu/g2p_multilingual_byT5_tiny_16_layers_100 | no disponible | 83 MB | multilingüe | MIT | Alternativa tiny; según el autor coincidió en 1 de 3 referencias de Kjarni |

La comparación se limita a variantes de la misma familia Charsiu. No se dispone de datos de benchmarks absolutos que permitan comparar con otros fonemizadores como G2P-en o eSpeak en la información proporcionada.

## Limitaciones y advertencias

- Solo procesa una palabra por consulta; no resuelve el significado de frases ni la entonación.
- No sintetiza audio: únicamente devuelve texto fonético en IPA.
- Puede pronunciar mal nombres propios y abreviaturas; es necesario normalizar números y horas antes de la consulta.
- Las pruebas publicadas miden concordancia con el modelo original, no precisión absoluta frente a transcripciones humanas.
- El ejemplo de la model card expande los pesos a FP32 en memoria; la ventaja es el tamaño de descarga, no el ahorro de memoria o velocidad en ejecución.
- Transformers 5.25.1 puede advertir de que los pesos de embedding y salida difieren; es el comportamiento esperado (`tie_word_embeddings=false`).
- Licencia MIT para el modelo; el tokenizador ByT5 de Google está bajo Apache 2.0, con términos en `LICENSE-tokenizer.txt`.
- Riesgo de alucinación fonética en palabras muy poco frecuentes o fuera de los idiomas cubiertos por los códigos de Charsiu.
- No se documentan sesgos específicos ni limitaciones de contexto en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/Charsiu-ByT5-small-100-G2P-fp16
- Modelo base original: https://huggingface.co/charsiu/g2p_multilingual_byT5_small_100
- Alternativa tiny: https://huggingface.co/charsiu/g2p_multilingual_byT5_tiny_16_layers_100
- Conversión de Kjarni usada como fuente: https://huggingface.co/kjarni-ai/g2p_multilingual_byT5_small_100/tree/6914fff6cc46eac478826e9a06f2c501d62266a6
- Repositorio CharsiuG2P: https://github.com/lingjzhu/CharsiuG2P
- Lista de códigos de idioma de Charsiu: https://github.com/lingjzhu/CharsiuG2P/blob/0c929390759fb94f8ecdfc05cc0bc5f2ff2dc0f4/lang_list.txt
- Referencias de paridad de Kjarni: https://github.com/kjarni-ai/kjarni/blob/26672d1c384ce76cc48d96532161913dff055c4e/crates/kjarni/tests/parity/byt5-g2p.json
- Fixtures Misaki de Kjarni: https://github.com/kjarni-ai/kjarni/blob/26672d1c384ce76cc48d96532161913dff055c4e/crates/kjarni-models/src/tts/g2p/testdata/misaki.json
- WikiPron: https://github.com/CUNY-CL/wikipron/tree/d282e848a211ea31cfd730f0ced8bc8cdab9e83d/data/scrape/tsv
- Tokenizador ByT5 de Google: https://huggingface.co/google/byt5-small
