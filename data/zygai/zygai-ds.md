# ZygAI/ZygAI-DS

## Resumen

ZygAI DS v0.3 es un paquete de modelos de lenguaje y una aplicación homebrew para Nintendo DS Lite, desarrollado por Manikineko LLC (ZygAI). Su objetivo es ejecutar generación de texto e interacción conversacional completamente offline en hardware extremadamente limitado: un ARM9 a 67 MHz con 4 MB de RAM y sin unidad de coma flotante, arrancando desde un flashcart tipo R4. El repositorio incluye la aplicación compilada (`.nds`) y varios modelos en formato propio `.zym`, listos para copiar a una tarjeta microSD.

El sistema combina varias aproximaciones: una GRU de caracteres de 512 unidades y 916K parámetros (int8, 1,1 MB), dos transformers estilo Llama de TinyStories (eeny 999K de sprapp, 7 capas, y stories260K de Karpathy, 5 capas), y modelos n-gram de caracteres de orden 24, 12 y 6 para respuestas rápidas y etiquetas de herramienta. Además, incorpora una enciclopedia de 234.022 artículos de Simple English Wikipedia en un fichero de 141 MB con búsqueda por índice de palabras.

La relevancia del proyecto es fundamentalmente técnica y divulgativa: demuestra que es posible desplegar inferencia de modelos lingüísticos, búsqueda RAG y uso de herramientas en un dispositivo de 2004 sin conexión. No compite con modelos de propósito general, sino que explora los límites del retro-computing y del despliegue on-device extremo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU de caracteres (gru512), transformers estilo Llama (eeny, stories260K), n-gram de caracteres (orden 24, 12 y 6) |
| Parametros totales | 916K (gru512); eeny 999K; stories260K; n-gram: no disponible en parámetros |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelos de caracteres y transformers diminutos; sin ventana documentada) |
| Tipos de cuantizacion | int8 en todos los modelos neuronales; n-gram sin cuantización |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 (modelos propios y eeny); MIT (stories260K); CC BY-SA 4.0 (enciclopedia facts.zkb) |
| Formato de pesos | `.zym` (formato propio); aplicación `.nds`; enciclopedia `.zkb` |

## Arquitectura y entrenamiento

El paquete no es un único modelo, sino un conjunto heterogéneo. `gru512.zym` es una GRU de caracteres de 512 unidades (916K parámetros) cuantizada a int8, entrenada presumiblemente sobre TinyStories y datos conversacionales; es el modelo con el que arranca la aplicación y responde a preguntas. `stories-eeny.zym` y `stories260k.zym` son transformers estilo Llama de 7 y 5 capas respectivamente, derivados de los TinyStories de Karpathy y de sprapp, con tokenizadores BPE de 4.096 y 512 tokens, también en int8. Los modelos n-gram de caracteres (orden 24, 12 y 6) se usan para respuestas instantáneas y para emitir etiquetas de herramienta.

Los datasets citados en la model card son `roneneldan/TinyStories`, `AdvancedDataIntelligence/glm5.2-general-distill` y `wikimedia/wikipedia`. No se documentan el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. La innovación principal no está en el entrenamiento, sino en la ingeniería de despliegue: inferencia int8 sin FPU, síntesis de voz por formantes a 11 kHz con aritmética entera, búsqueda en enciclopedia en 10 ms sobre hardware real y un sistema de 47 etiquetas de herramienta (hora, fecha, calculadora, conversión de unidades, primos, conteo de letras, notas y cronómetro).

## Capacidades

- Generación de texto conversacional breve en inglés mediante la GRU de 512 unidades.
- Generación de cuentos infantiles cortos con los transformers TinyStories (eeny y stories260K).
- Respuestas enciclopédicas mediante búsqueda RAG sobre 234.022 artículos de Simple English Wikipedia, con respuesta en unos 10 ms en DS Lite real.
- Seguimiento de conversación: preguntas de seguimiento ("Where does it live?", "Tell me more"), pronombres y retorno al tema ("go back", "what were we talking about?").
- Corrección de erratas en las consultas ("what is a girafe").
- Desambiguación de entidades ("what is windows" pregunta "Which Windows do you mean?").
- 47 etiquetas de herramienta: hora y fecha del reloj de la DS, nombre y cumpleaños de los ajustes, calculadora, conversión de unidades, comprobación de primos, conteo de letras, notas persistentes y cronómetro.
- Síntesis de voz integrada (formant synthesizer a 11 kHz, solo enteros, sin ficheros externos) para leer la última respuesta.
- Funcionamiento totalmente offline, sin conexión de red.
- No soporta visión, audio de entrada, tool calling genérico ni razonamiento multi-paso complejo.

## Casos de uso

- Demostración educativa de inferencia de modelos de lenguaje en hardware de 2004: útil en docencia sobre sistemas empotrados y optimización extrema, ya que ejecuta una GRU int8 en un ARM9 a 67 MHz sin FPU.
- Consulta enciclopédica offline en dispositivos retro: la búsqueda sobre Simple English Wikipedia responde en 10 ms en DS Lite real, adecuada para aplicaciones de consulta sin red en entornos con conectividad limitada.
- Generación de cuentos infantiles en una consola portátil: los modelos TinyStories producen historias cortas a 41-55 caracteres por segundo, apropiado para aplicaciones lúdicas infantiles sin conexión.
- Asistente personal básico con herramientas: las 47 etiquetas permiten consultar hora, fecha, hacer cálculos, convertir unidades o tomar notas desde la consola, sin depender de servicios externos.
- Accesibilidad mediante voz: la síntesis de formantes lee las respuestas en voz alta, útil para usuarios con dificultades de lectura en pantallas pequeñas.
- Investigación en despliegue on-device extremo: sirve como banco de pruebas para técnicas de cuantización int8, modelos n-gram y RAG con índices mínimos en dispositivos con 4 MB de RAM.
- Prototipado de interfaces conversacionales con teclado táctil y pantalla doble: el sistema de preguntas de seguimiento y respuestas rápidas es un ejemplo de UX conversacional de bajo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de velocidad en hardware real y en emulador:

| Metrica | Valor |
|---|---|
| Velocidad gru512 (DS Lite) | 16 caracteres/s |
| Velocidad stories-eeny (DS Lite) | 41 caracteres/s |
| Velocidad stories260K (DS Lite) | 55 caracteres/s |
| Busqueda en enciclopedia (DS Lite) | 10 ms por consulta |
| Respuesta enciclopédica con errata (DS Lite) | ~28 ms |
| Modelos n-gram | instantáneo |

## Requisitos de hardware

- Hardware objetivo: Nintendo DS Lite (ARM9 a 67 MHz, 4 MB de RAM, sin FPU), arrancando desde flashcart tipo R4 con microSD.
- RAM necesaria: los modelos ocupan entre 300 KB y 1,8 MB; la enciclopedia requiere 141 MB en la tarjeta SD.
- Almacenamiento: paquete de 63 MB comprimido, 147 MB descomprimido, más la enciclopedia de 141 MB.
- No requiere GPU ni acelerador; toda la inferencia es en CPU int8.
- Despliegue: aplicación `.nds` con driver DLDI para acceso a SD; también ejecutable en el emulador melonDS.
- La síntesis de voz solo se ha probado en melonDS, no en DS Lite real según la model card.
- Latencia: respuestas enciclopédicas en decenas de milisegundos; generación de texto a 16-55 caracteres por segundo según modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZygAI DS v0.3 (gru512) | 916K | no disponible | Nintendo DS Lite | Apache-2.0 | Hugging Face |
| eeny 999K (sprapp) | 999K | no disponible | TinyStories, propósito general | Apache-2.0 | Hugging Face |
| stories260K (Karpathy) | 260K | no disponible | TinyStories, propósito general | MIT | Hugging Face |
| Modelos TinyStories de referencia | 1M-15M | no disponible | CPU/GPU convencional | variable | Hugging Face |

La comparativa directa es limitada porque ZygAI DS es un paquete de despliegue para hardware específico, no un modelo de propósito general. Frente a los TinyStories originales, la diferencia principal es la cuantización int8, el formato `.zym` y la integración con RAG y herramientas en la consola.

## Limitaciones y advertencias

- Los modelos neuronales son extremadamente pequeños (916K-999K parámetros) y su calidad de generación es muy limitada; la GRU produce respuestas breves y los transformers solo cuentos infantiles.
- El idioma soportado es únicamente inglés; no hay capacidades multilingües.
- Riesgo alto de alucinación en las respuestas generadas por la GRU y los n-gram; las respuestas enciclopédicas dependen de la calidad de Simple English Wikipedia.
- La síntesis de voz no se ha probado en hardware real, solo en el emulador melonDS.
- El formato `.zym` es propietario y no compatible con herramientas estándar como llama.cpp, vLLM u Ollama.
- La licencia Apache-2.0 permite uso comercial de los modelos propios, pero la enciclopedia `facts.zkb` es CC BY-SA 4.0 y requiere atribución y compartir igual.
- El modelo base stories260K es MIT, pero el resto del paquete tiene licencias distintas que deben respetarse por separado.
- Requiere un flashcart con soporte DLDI; sin SD la aplicación usa un modelo n-gram interno de menor calidad.
- No dispone de tool calling genérico ni de razonamiento multi-paso; las herramientas son etiquetas predefinidas.
- No se documentan sesgos específicos, pero al entrenar sobre TinyStories y Wikipedia en inglés simple, el conocimiento del mundo es muy reducido y sesgado hacia ese corpus.

## Enlaces

- Hugging Face: https://huggingface.co/ZygAI/ZygAI-DS
- Descarga del paquete SD: https://huggingface.co/ZygAI/ZygAI-DS/resolve/main/ZygAI-DS-sdcard.zip
- Web del proyecto: https://manikineko.com
- Modelo base eeny 999K: https://huggingface.co/sprapp/eeny-tinystories-999k
- Modelo base tinyllamas (Karpathy): https://huggingface.co/karpathy/tinyllamas
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset glm5.2-general-distill: https://huggingface.co/datasets/AdvancedDataIntelligence/glm5.2-general-distill
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
