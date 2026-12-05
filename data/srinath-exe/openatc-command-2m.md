# srinath-exe/openatc-command-2m

## Resumen

OpenATC command model (S1-2M, free wording, v5) es un transformer de 2.030.208 parámetros desarrollado por el usuario srinath-exe para OpenATC, un juego de navegador en el que el jugador ejerce de controlador aéreo y emite instrucciones por voz a aeronaves simuladas. El modelo resuelve un problema muy concreto: convertir la transcripción de lo que dijo el controlador en una línea de comando que el simulador pueda ejecutar, resolviendo además a qué aeronave se refiere cuando el controlador usa el nombre hablado ("emirates eight six five") en lugar del indicativo formal.

Se trata de un modelo minúsculo (2 MB en exportación int8) diseñado para ejecutarse íntegramente en el navegador sobre una CPU de gama de teléfono, sin servidor: 0,24 s de carga y 110-170 ms por comando. La arquitectura es de estilo Llama (bloques pre-norm, RoPE, SwiGLU, embeddings atados, KV cache) con 4 capas, anchura 192, 6 cabezas y una ventana de contexto de 512 tokens.

Su relevancia es metodológica más que de escala: demuestra que un modelo de 2 millones de parámetros, entrenado desde cero con datos generados por simulador y afinado con GRPO usando el propio simulador como recompensa, puede resolver una tarea de lenguaje estructurada con una tasa de acierto del 85,4 % en el conjunto agregado de siete exámenes (485 de 568 comandos correctos) y solo 7 comandos erróneos enviados. Es un caso de estudio de destilación de una tarea cerrada en un modelo desplegable en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama: pre-norm, RoPE, SwiGLU, embeddings atados, KV cache |
| Parametros totales | 2.030.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | fp32 (pesos originales) e int8 row-wise (exportación web, formato `atc-s1-web-1`) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32), model.json + model.bin (int8 para navegador) |

Otros datos de arquitectura: 4 capas, anchura 192, 6 cabezas de atención, vocabulario de 1.349 tokens BPE entrenado sobre texto ATC.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 4 capas con anchura 192 y 6 cabezas, con normalización pre-norm, embeddings rotatorios (RoPE), activación SwiGLU, embeddings de entrada y salida atados y caché KV para generación incremental. El tokenizador es un BPE de 1.349 tokens entrenado específicamente sobre texto de control de tráfico aéreo, lo que mantiene el vocabulario pequeño y adaptado al dominio. La implementación completa de la arquitectura está incluida en el repositorio (`model.py`).

El entrenamiento parte de cero y se apoya exclusivamente en datos generados por el simulador: unos 205.000 ejemplos procedentes de 11 aeropuertos (SFO, Heathrow, JFK, LAX, CDG, Dubái, Boston, Hong Kong, Haneda, Delhi y Singapur), en los que el controlador basado en reglas del juego gestiona tráfico real y cada instrucción emitida se convierte en un ejemplo en su situación de contexto. Se añade ruido tipo habla (muletillas, repeticiones, palabras mal oídas, intercambio de indicativos) y se incluyen no-comandos etiquetados como `SAY AGAIN`. Tras el preentrenamiento se aplica GRPO con el simulador como función de recompensa: un comando solo recibe recompensa si el juego lo acepta y hace lo que se pretendía. Después se hace un ajuste fino de lenguaje libre con 26.000 situaciones mezcladas con 50.000-60.000 filas de los datos originales, y sucesivas rondas (v4 con 54.000 filas, de ellas 14.000 nuevas; v5 como mejor de cuatro ejecuciones) centradas en habla real, correcciones a mitad de llamada y preguntas a la tripulación. No se usaron grabaciones reales de ATC ni transcripciones de terceros.

## Capacidades

- Conversión de lenguaje natural de controlador aéreo a línea de comando estructurada (indicativo + acción + valor), por ejemplo "emirates eight six five, come on down to seven thousand" → `UAE865 Altitude 7000`.
- Resolución de referencias a aeronaves a partir del contexto de frecuencia: asocia nombres hablados ("the Qantas", "emirates eight six five") con el indicativo correcto presente en el contexto.
- Emisión de `SAY AGAIN` cuando no puede determinar la intención o el destinatario.
- Manejo de ruido de habla: muletillas, repeticiones, palabras mal oídas e intercambio de indicativos.
- Comprensión de fraseología estándar y de lenguaje coloquial ("come on down to", "give me two one zero").
- Procesamiento de correcciones a mitad de llamada, preguntas a la tripulación y llamadas cortadas antes de su valor.
- Generación restringida: el juego limita los primeros tokens a los indicativos presentes en frecuencia, de modo que el modelo no puede inventar aeronaves.
- Ejecución en navegador sobre CPU de gama de teléfono, sin servidor, con exportación int8.

## Casos de uso

- Simulador de control aéreo por voz en navegador: es el uso nativo del modelo; recibe el contexto de aeronaves en frecuencia y la transcripción del controlador y devuelve el comando ejecutable, con 110-170 ms de latencia por instrucción en CPU de teléfono.
- Juego educativo de fraseología ATC: permite al jugador practicar con lenguaje natural en lugar de comandos memorizados, ya que el modelo acepta variantes coloquiales y devuelve `SAY AGAIN` cuando la instrucción es ambigua.
- Despliegue en el borde sin infraestructura: con 2 MB en int8 y 0,24 s de carga, puede incluirse en aplicaciones web, PWA o entornos offline donde no hay servidor disponible.
- Prototipado de interfaces voz-a-comando en dominios cerrados: la receta (datos de simulador + GRPO con el simulador como recompensa + modelo de 2 M) es replicable para otros dominios de comando estructurado con vocabulario acotado.
- Filtro de seguridad previo a la ejecución: el modelo se acompaña de una puerta de seguridad (`web/gate.json`) con umbrales para enviar, confirmar o pedir repetición, útil como patrón de diseño para sistemas donde un comando erróneo tiene consecuencias.
- Investigación sobre modelos minúsculos: sirve como referencia para estudiar cuánto rendimiento se obtiene de 2 M de parámetros cuando el dominio, el vocabulario y la tarea están fuertemente acotados.
- Evaluación de cuantización agresiva: el export int8 logra 95,0 % de coincidencia exacta frente a 95,3 % en fp32 sobre 300 líneas, un caso práctico para medir la pérdida de un modelo pequeño al cuantizar.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la cadena completa del juego (limpieza de texto, reglas, modelo y puerta de seguridad), no al modelo aislado.

| Conjunto de prueba | Comandos correctos | Comandos erróneos enviados | No-comandos enviados por error |
|---|---|---|---|
| Examen independiente (fraseo cotidiano, autor distinto) | 51 de 60 | 1 | 0 de 12 |
| Examen de estrés (12 categorías difíciles) | 82 de 86 | 0 | 1 de 34 |
| Fraseo cotidiano reservado | 58 de 62 | 0 | 0 de 5 |
| Fraseo cotidiano con indicativos SkyWest | 54 de 55 | 0 | no disponible |
| Taxi y cruce de pista paso a paso | 42 de 84 | 2 | 0 de 12 |
| Habla: correcciones, preguntas a la tripulación, llamadas cortadas | 15 de 31 | 1 | 0 de 26 |
| Fraseología estándar | 183 de 190 | 3 | 0 de 13 |
| **Los siete conjuntos** | **485 de 568** | **7** | **1 de 102** |
| Controladores reales: 211 llamadas transcritas nunca vistas | 163 de 211 | 0 | no disponible |
| Las mismas 211 llamadas a través del modelo de voz (v2) | 154 de 211 | 0 | no disponible |
| Trabajo de tierra difícil: 156 llamadas largas de taxi y cruce | 96 de 156 | 3 | no disponible |
| Examen ciego: fraseo no visto, 279 líneas | 92 de 234 | 10 | 7 de 45 |

Comparación con la versión anterior: v4 obtuvo 458 correctos, 15 erróneos y 7 no-comandos enviados en los mismos siete exámenes. La cuantización int8 alcanza 95,0 % de coincidencia exacta frente a 95,3 % en fp32 sobre una comprobación de 300 líneas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en fp32 (2,03 M de parámetros × 4 bytes) y aproximadamente 2 MB en int8; irrelevante para cualquier GPU.
- GPU recomendadas: no requiere GPU; está diseñado para CPU de gama de teléfono en el navegador. Cualquier GPU moderna (RTX 4090, A100, H100) lo ejecuta con holgura sobrada.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores con suficiente memoria; el límite práctico es el navegador, no el hardware.
- Opciones de despliegue: exportación web propia (`web/model.json` + `web/model.bin`, formato `atc-s1-web-1`) cargada en el navegador; en Python, PyTorch con `safetensors` (el repositorio incluye `example.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,24 s de carga y 110-170 ms por comando en CPU de gama de teléfono; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los modelos de comando estructurado de dominio cerrado y escala de 2 M de parámetros no forman una categoría con referencias públicas establecidas, y el autor no incluye comparaciones con alternativas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OpenATC command S1-2M v5 | 2.030.208 | 512 | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Números: el modelo espera el texto tal como lo deja el paso de limpieza del juego, con números hablados convertidos a dígitos ("heading 300", "180 knots"). El habla dígito a dígito sin procesar ("three zero zero") produce a menudo `SAY AGAIN`.
- Fraseo no visto: en el examen ciego solo unos 4 de cada 10 comandos se envían correctamente; la mayoría del resto se retienen para confirmación y 17 de 279 líneas se enviaron mal. Es la debilidad principal declarada por el autor.
- Trabajo de tierra complejo: en el conjunto de taxi y cruce de pista paso a paso solo 42 de 84 comandos se envían bien, con 2 erróneos.
- Habla real: sobre 211 llamadas reales transcritas nunca vistas, 163 se resuelven correctamente; a través del modelo de voz, 154.
- Dominio y idioma: solo inglés y exclusivamente fraseología ATC de un simulador concreto; no es un modelo de propósito general y no debe usarse fuera de ese dominio.
- Dependencia del contexto: la resolución de indicativos requiere que la aeronave esté presente en el contexto de frecuencia; el juego restringe además los primeros tokens para impedir aeronaves inventadas, una salvaguarda que no está en el modelo en sí.
- Datos sintéticos: todo el entrenamiento proviene del simulador, sin grabaciones reales de ATC, lo que limita la generalización al habla real fuera de la distribución generada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo depende de la puerta de seguridad y de las reglas del juego para su comportamiento seguro; usarlo aislado elimina esas salvaguardas.
- Escala: 2 M de parámetros y 512 tokens de contexto lo hacen inadecuado para tareas de razonamiento abierto, generación libre o conversación general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/srinath-exe/openatc-command-2m
- Juego OpenATC: https://openatc.aeon-labs.site
