# omayib/Llama-yngwie-fans

## Resumen

Llama-yngwie-fans es un modelo de lenguaje especializado en generación de música simbólica (MIDI) que funciona como compañero de improvisación ("jam partner") en estilo de guitarra neoclásica de shred, inspirado en el guitarrista Yngwie Malmsteen. Lo desarrolla el usuario omayib y se construye sobre MIDI-LLM, un Llama 3.2 de 1B de parámetros al que se le añadieron 55.030 tokens MIDI específicos, y que después se ajustó con LoRA (rango 32 sobre todas las capas de atención y MLP) y se fusionó para cargarse como cualquier modelo causal de `transformers`.

El modelo resuelve un problema muy concreto: dado un "call" (una frase musical de 4 compases de entrada), devuelve un "response" de 4 compases en estilo neoclásico, con notas codificadas como tripletas (onset, duración, altura MIDI). No es un modelo de texto general: la generación de texto plano con `model.generate()` no funciona; requiere un formato de prompt, una codificación de notas y unas reglas de decodificación específicas.

Es relevante ahora porque demuestra una aplicación práctica de modelos pequeños (1.723.885.568 parámetros reales) en dominios creativos especializados, con un pipeline de datos cuidadosamente documentado (4.668 ventanas de 4+4 compases extraídas de 120 transcripciones de fans) y una evaluación honesta contra respuestas reales de Yngwie. La licencia heredada es Llama 3.2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B) con vocabulario extendido de 55.030 tokens MIDI |
| Parametros totales | 1.723.885.568 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 3.2 1B soporta 128k, pero no se especifica en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, dtype bfloat16 en el ejemplo) |
| Idiomas soportados | no disponible (modelo de música simbólica, no de texto) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |
| Modelo base | slseanwu/MIDI-LLM_Llama-3.2-1B |
| Tamano del repo | 3.5 GB |
| Pipeline | text-generation |
| Libreria | transformers |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only basado en Llama 3.2 1B, al que se le añadieron 55.030 tokens MIDI al vocabulario. El ajuste se realizó con LoRA (rank 32) aplicado a todas las capas de atención y MLP, y posteriormente se fusionó, de modo que el modelo se carga como un causal LM estándar de `transformers`. La codificación de notas es explícita: cada nota ocupa tres tokens (onset en ticks de 10 ms, duración y altura MIDI), desplazados por un offset de 128256 (el id de `<|midi_token_0|>`). Antes de las notas se inserta un token `AUTOREGRESS` (id 128256 + 55026).

Los datos de entrenamiento provienen de 210 transcripciones MIDI hechas por fans, reducidas a 120 canciones tras eliminar duplicados, archivos con menos de 200 notas de lead o menos de 8 compases de 4/4, y archivos sin pista de lead. Solo se usó la pista de guitarra lead, monofónica, transpuesta al rango 40–96 y sin silencio inicial. Se cortaron en ventanas de 4 compases de call + 4 de response sobre las líneas de compás (paso de 2 compases), con 0–2 frases de historial, y con tonalidad y acordes por compás estimados de la acompañamiento. Resultaron 4.668 ventanas de 119 canciones; las copias de entrenamiento se transpusieron −5…+6 semitonos y se estiraron en tempo ×0.9/×1.1, dando 15.288 ejemplos. Se reservaron 10 canciones (457 ventanas) para validación. La pérdida se calculó solo sobre los tokens de respuesta, con 1 época máxima, LR 1e-4, coseno, batch efectivo 16 y early stopping; la mejor pérdida de validación fue 0.789.

La innovación técnica destacable es el uso de reglas de decodificación obligatorias implementadas como `LogitsProcessor` (`AMTGrammar` en `example.py`): generación en tripletas, tiempos monótonos dentro de los 4 compases de respuesta, y EOS permitido solo al alcanzar el 75% de los 4 compases, lo que reduce las respuestas vacías del 30% al 0%.

## Capacidades

- Generación de música simbólica MIDI en estilo neoclásico de shred (guitarra distorsionada, instrumento 30).
- Respuesta call-and-response: recibe una frase de 4 compases y devuelve otra de 4 compases.
- Soporte de historial de hasta 2 frases previas de 4 compases.
- Control de tonalidad (roots C, C#, D, Eb, E, F, F#, G, Ab, A, Bb, B) y de acordes por compás (calidades: ninguna, `m`, `7`, `dim`, `?` para desconocido).
- Control de tempo (BPM) en el prompt.
- Generación nota a nota con onsets, duraciones y alturas MIDI explícitas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step en el sentido de los LLM de texto.
- No soporta visión, audio ni texto general: la generación de texto plano no funciona.
- Capacidades multilingües: no aplica (modelo de música simbólica).

## Casos de uso

- Compañero de improvisación en directo: un guitarrista o teclista toca una frase de 4 compases y el modelo responde con otra de 4 compases en estilo neoclásico; la latencia de primera nota (~65 ms en RTX 4060) permite generar por adelantado respecto a la reproducción.
- Generación de solos de relleno en producción musical: se introducen tonalidad, BPM y acordes por compás, y el modelo produce una línea de lead monofónica que se puede importar a un DAW como MIDI.
- Herramienta educativa de improvisación: el modelo sirve para practicar call-and-response y analizar respuestas en tonalidad (89,8% de notas en clave) y con saltos controlados (6,6% de saltos mayores que una quinta).
- Prototipado rápido de ideas musicales: generar 4 compases de respuesta sobre una progresión (Am Dm E7 Am) para evaluar dirección melódica antes de escribir una partitura.
- Generación de datasets sintéticos de guitarra neoclásica: usar el modelo para producir variaciones transponiendo y cambiando tempo, útiles para entrenar otros modelos o para aumentar datos.
- Integración en aplicaciones de jam interactivo: el `example.py` incluye prompt, codificación, reglas de decodificación y decodificación inversa, lo que permite empaquetar el modelo en una app de escritorio o web con `transformers`.
- Investigación en modelos musicales simbólicos: como caso de estudio de ajuste fino con LoRA sobre un LLM pequeño con vocabulario extendido y reglas de decodificación gramaticales.

## Benchmarks y rendimiento

Evaluación sobre 457 ventanas de validación con las reglas de decodificación indicadas:

| Metrica | Respuesta real de Yngwie | Este modelo |
|---|---|---|
| Respuestas vacias | 0% | 0% |
| Respuestas con menos de la mitad de notas que la real | – | 9,4% |
| Notas por respuesta (mediana) | 30 | 35 |
| Notas en tonalidad (menores incluyen 7ª elevada) | 87,6% | 89,8% |
| Última nota en el acorde de tónica | 55,1% | 50,5% |
| Similitud de clases de altura con el call | 0,74 | 0,74 |
| Amplitud de alturas (mediana, semitonos) | 19 | 17 |
| Saltos mayores que una quinta | 10,3% | 6,6% |
| Notas repetidas | 15,1% | 20,8% |

Sin la regla de EOS al 75%, el mismo modelo devuelve una respuesta vacía aproximadamente el 30% de las veces.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.723.885.568 parámetros en bfloat16, el peso ronda los 3,5 GB, por lo que se necesita al menos ~4 GB de VRAM para los pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: el autor reporta tiempos en una RTX 4060; cabe en GPUs de consumo con al menos 6–8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070). Para mayor throughput, A100 o H100.
- Cabe en GPU de consumo: sí, en RTX 4060 y superiores.
- Opciones de despliegue: `transformers` con `device_map="auto"` y dtype bfloat16, según el ejemplo del autor. No se documentan opciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: en RTX 4060 con `transformers` estándar, primera nota en ~65 ms y respuesta completa en ~2 s (mediana). Los pasajes rápidos pueden superar el streaming en tiempo real; se recomienda generar por adelantado respecto a la reproducción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-yngwie-fans | 1.723.885.568 | no disponible | MIDI simbólico (guitarra neoclásica) | Llama 3.2 Community | Hugging Face |
| MIDI-LLM_Llama-3.2-1B (base) | ~1,7B (con 55.030 tokens MIDI) | no disponible | MIDI simbólico general | Llama 3.2 Community | Hugging Face |
| Llama 3.2 1B (texto) | 1,24B | 128k | Texto general | Llama 3.2 Community | Hugging Face, Ollama, etc. |

No se dispone de datos de benchmarks comparativos con otros modelos de música simbólica en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 120 canciones de transcripciones de fans; los errores y peculiaridades de transcripción están presentes en los datos.
- Solo 4/4, líneas de lead monofónicas y un único instrumento (guitarra distorsionada, instrumento 30).
- El estilo proviene de transcripciones de la interpretación de Yngwie Malmsteen; el modelo no está afiliado ni respaldado por él.
- La generación de texto plano con `model.generate()` no funciona: requiere el formato de prompt, la codificación de notas y las reglas de decodificación del `example.py`.
- Sin la regla de EOS al 75% de los 4 compases, aproximadamente el 30% de las respuestas salen vacías.
- Riesgo de alucinación musical: notas fuera de tonalidad (10,2% en la evaluación) y respuestas con menos de la mitad de notas que la real (9,4%).
- Licencia Llama 3.2 Community: revisar las restricciones de uso comercial y de redistribución heredadas del modelo base.
- Para producción, es necesario implementar el `LogitsProcessor` (`AMTGrammar`) y gestionar la latencia en pasajes rápidos generando por adelantado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omayib/Llama-yngwie-fans
- Modelo base MIDI-LLM: https://huggingface.co/slseanwu/MIDI-LLM_Llama-3.2-1B
- Repositorio del modelo (incluye `example.py`): https://huggingface.co/omayib/Llama-yngwie-fans/tree/main
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
