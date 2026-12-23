# Oulasong/ThunderTalk-Own-Voice

## Resumen

ThunderTalk Own Voice (tt-pse v2) es un modelo de extracción de voz objetivo (target-speaker extraction) y mejora personalizada del habla desarrollado por Oulasong. Resuelve un problema concreto: aislar la voz de un hablante determinado dentro de una grabación en la que otras personas hablan simultáneamente, devolviendo únicamente el audio de esa persona. Es el modelo que impulsa la función "Only my voice" de ThunderTalk, una aplicación gratuita de entrada de voz para macOS.

El modelo es extremadamente pequeño: 2,5 millones de parámetros y 4,7 MB de pesos. Funciona de forma causal a 16 kHz en mono, con un coste de aproximadamente 0,04 segundos de CPU por segundo de audio en un Apple M3 Max, lo que permite ejecutarlo en tiempo real mientras el usuario habla. Requiere un voiceprint de 192 dimensiones generado por CAM++ (3D-Speaker), que no se distribuye con el modelo.

Su relevancia radica en que ofrece separación de voz personalizada en el dispositivo con un consumo de recursos mínimo, algo poco habitual en modelos de separación de habla, que suelen ser mucho más grandes y no causales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo causal de extracción de voz objetivo; detalles de capas no publicados) |
| Parametros totales | 2,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio en streaming causal; ventana no especificada) |
| Tipos de cuantizacion | no disponible (pesos en formato NumPy `.npz`, 4,7 MB) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | ThunderTalk Model License (licencia propia, uso comercial restringido) |
| Formato de pesos | `.npz` (NumPy); ejecución mediante código MLX en `voice_extract.py` |

## Arquitectura y entrenamiento

No se han publicado detalles de la arquitectura interna (número de capas, tipo de bloques, mecanismo de atención o condicionamiento por voiceprint). Lo que sí se indica es que el modelo es causal, procesa audio de 16 kHz en mono y opera en streaming con una latencia compatible con el habla en tiempo real. La entrada de identidad del hablante es un vector de 192 números producido por CAM++ de 3D-Speaker (zh-en), que el usuario debe generar por separado.

El entrenamiento se realizó desde cero sobre AISHELL-1 y AISHELL-3 (Apache-2.0), LibriSpeech y AMI (CC BY 4.0), AliMeeting (CC BY-SA 4.0) y ruido DEMAND (CC BY 4.0), además de efectos de sonido y música generados por el autor. No se menciona el número de tokens ni de horas de audio, ni el uso de RLHF o DPO.

## Capacidades

- Extracción de la voz de un hablante objetivo a partir de un voiceprint de 192 dimensiones (CAM++).
- Separación de habla en escenarios de solapamiento parcial o total con otras voces.
- Mejora personalizada del habla con ruido de fondo (evaluado con ruido a 5 dB SNR en LibriSpeech y AISHELL-1).
- Procesamiento causal en streaming, apto para ejecución en tiempo real durante la dictado.
- Funcionamiento en CPU con coste aproximado de 0,04 s por segundo de audio en Apple M3 Max.
- Soporte de chino e inglés.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Dictado por voz en entornos compartidos: integrado en aplicaciones de entrada de voz como ThunderTalk, el modelo filtra las voces de compañeros de oficina o familiares para que solo se transcriba la del usuario, usando su voiceprint registrado previamente.
- Reuniones y llamadas grabadas: extraer la intervención de un participante concreto de una grabación multiparte antes de pasarla a un sistema de transcripción, reduciendo errores de reconocimiento.
- Accesibilidad y comunicación asistida: personas que necesitan dictar en espacios ruidosos o con varias personas hablando pueden obtener una señal limpia de su propia voz en tiempo real.
- Preprocesado para pipelines de ASR: como etapa previa a un sistema de reconocimiento de voz, especialmente en aplicaciones donde el usuario tiene un perfil de voz registrado y el entorno es ruidoso.
- Edición de audio y pódcasts: aislar la pista de un locutor concreto en grabaciones donde se solapan voces, sin necesidad de disponer de pistas separadas.
- Investigación en separación de habla: modelo de referencia ligero y causal para experimentos de target-speaker extraction con presupuesto computacional muy reducido.
- Aplicaciones en el dispositivo (edge): gracias a sus 4,7 MB y su ejecución en CPU, puede embeberse en aplicaciones de escritorio o móviles sin depender de la nube.

## Benchmarks y rendimiento

Los resultados publicados miden el error en el texto reconocido (antes → después de aplicar el modelo más la comprobación de segunda voz de la aplicación). Menor es mejor. Las columnas corresponden a dictados reales de un usuario, LibriSpeech (inglés) y AISHELL-1 (chino); en LibriSpeech y AISHELL-1 se añadió ruido de entrenamiento a 5 dB SNR. El autor advierte que son 8-10 grabaciones por columna y deben leerse como una dirección, no como un benchmark.

| Escenario | Dictados reales | LibriSpeech (inglés) | AISHELL-1 (chino) |
|---|---|---|---|
| Hablando solo | 0,2 → 0,2 % | 0,9 → 0,9 % | 2,6 → 2,6 % |
| Alguien habla después | 41,0 → 1,7 % | 55,4 → 8,1 % | 59,2 → 23,0 % |
| Solapamiento en más de la mitad, igual volumen | 27,3 → 11,8 % | 21,8 → 10,3 % | 32,0 → 9,9 % |
| Solapamiento total, igual volumen | 65,5 → 15,7 % | 60,3 → 31,7 % | 54,2 → 19,3 % |
| Solapamiento total, 6 dB más fuerte | 94,3 → 52,6 % | 94,9 → 46,3 % | 84,5 → 31,0 % |

## Requisitos de hardware

- VRAM: no aplica; el modelo pesa 4,7 MB y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; el autor reporta 0,04 s de CPU por segundo de audio en un Apple M3 Max.
- Cabe en cualquier equipo consumer, incluidos portátiles y equipos de gama baja, al ejecutarse en CPU.
- Opciones de despliegue: el código de inferencia publicado usa MLX (`voice_extract.py` en el repositorio de ThunderTalk); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: procesamiento causal en tiempo real; latencia concreta no especificada más allá del coste de CPU indicado.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de extracción de voz objetivo en la información proporcionada. Como referencia cualitativa, los modelos habituales de separación de habla (por ejemplo, familias tipo SepFormer o MossFormer) son órdenes de magnitud mayores en parámetros y no ofrecen condicionamiento por voiceprint ni operación causal en streaming con este nivel de recursos; sin embargo, no se han facilitado cifras concretas para establecer una comparación rigurosa.

| Modelo | Parámetros | Contexto / streaming | Licencia | Disponibilidad |
|---|---|---|---|---|
| ThunderTalk Own Voice (tt-pse v2) | 2,5 M | Causal, streaming | ThunderTalk Model License | Hugging Face + código en GitHub |
| Alternativas de separación de habla | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Si otra persona habla más fuerte que el usuario durante toda la grabación, se pierde entre un tercio y la mitad del texto.
- Una voz mucho más baja durante toda la grabación (−9 dB) empeora ligeramente el resultado: 6,5 → 8,6 %.
- Usado en solitario, sin una comprobación de que existe una segunda voz, puede modificar habla limpia; ThunderTalk solo aplica la salida cuando esta coincide claramente mejor con el voiceprint que la grabación original.
- Evaluado con grabaciones mezcladas artificialmente, no en entornos de multitud reales.
- El voiceprint CAM++ (3D-Speaker) no se incluye y debe obtenerse por separado.
- Licencia restrictiva: gratuita para uso personal, educativo, investigación y no comercial, para organizaciones sin ánimo de lucro y dentro de la app ThunderTalk para empresas con menos de 250 empleados y menos de 10 millones de dólares de ingresos anuales. Empresas más grandes, productos comerciales, servicios alojados o API y redistribución comercial requieren licencia escrita (song@entropinia.com).
- Es obligatorio acreditar a ThunderTalk al compartir el modelo o trabajos derivados.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado es 0,0 GB, lo que sugiere que los pesos pueden no estar subidos o la ficha está incompleta.

## Enlaces

- Hugging Face: https://huggingface.co/Oulasong/ThunderTalk-Own-Voice
- Repositorio ThunderTalk: https://github.com/realAllenSong/ThunderTalk
- Código de inferencia MLX: https://github.com/realAllenSong/ThunderTalk/blob/main/thundertalk/core/voice_extract.py
- CAM++ / 3D-Speaker: https://github.com/modelscope/3D-Speaker
- Licencia: LICENSE en el repositorio de Hugging Face
