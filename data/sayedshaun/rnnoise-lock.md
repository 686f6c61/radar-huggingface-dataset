# SayedShaun/RNNoise-Lock

## Resumen

RNNoise-Lock es un modelo experimental de aislamiento y mejora de voz en tiempo real desarrollado por el usuario de Hugging Face SayedShaun. Su propuesta es un filtro de audio que "aprende" la voz del usuario a partir de unos segundos de muestra y, a partir de ahí, atenúa el ruido de fondo, el murmullo de multitudes y las voces cercanas mientras conserva la voz principal. Forma parte de la familia de modelos "Lock" del mismo autor y constituye la variante más ligera, con el mismo módulo de verificación de hablante que GTCRN-Lock pero con un supresor de ruido de estilo RNNoise que reduce el coste de CPU a menos de la mitad.

El modelo ocupa 2,0 M de parámetros y se distribuye como dos artefactos ONNX: un modelo principal de 8 MB y un modelo de huella de voz ("voiceprint") de 29 MB, en un repositorio de 0,1 GB. Trabaja sobre audio mono a 16 kHz con una latencia declarada de 32 ms en Python y 80 ms en Chrome, y se entrenó con 1.174 horas de audio en 51 idiomas. No está ligado a un idioma concreto y el procesado es local, en el dispositivo del usuario.

Su relevancia radica en el nicho de procesado de voz en el borde: es lo bastante pequeño para ejecutarse en una sola hebra de CPU y lo bastante rápido para videollamadas y llamadas en vivo, donde la privacidad del audio y la latencia baja son requisitos críticos. El propio autor advierte de que es una versión experimental y recomienda GTCRN-Lock cuando la calidad de sonido y la estabilidad de la voz importan más que el consumo de CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de mejora de voz de tipo RNNoise (supresor de ruido) combinada con un módulo de verificación de hablante ("speaker check"); detalles internos no disponibles |
| Parámetros totales | 2,0 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de audio en streaming por tramas) |
| Tipos de cuantización | No disponible (se distribuye en ONNX y pesos PyTorch) |
| Idiomas soportados | Multilingüe: entrenado con audio en 51 idiomas, no ligado a un idioma concreto |
| Licencia | CC BY-SA 4.0 para el modelo; MIT para el código |
| Formato de pesos | ONNX (principal, 8 MB; voiceprint, 29 MB) y pesos PyTorch en la carpeta `pytorch/` |

Otros datos de la model card: audio de entrada 16 kHz mono, tamaño del repositorio 0,1 GB, uso de CPU del 1,5 % en una hebra (i9-14900K, en Python), latencia de 32 ms en Python y 80 ms en Chrome.

## Arquitectura y entrenamiento

La arquitectura, según la descripción del autor, combina dos componentes: un removedor de ruido con funcionamiento similar a RNNoise y un módulo de verificación de hablante ("speaker check") idéntico al usado en GTCRN-Lock. El removedor atenúa el fondo mientras que el verificador decide si la voz presente corresponde al hablante de referencia, lo que permite descartar otras voces cercanas. La model card incluye una imagen (`architecture.png`) que representa el sistema completo, el removedor de ruido y el verificador de hablante, y remite a `ARCHITECTURE.md` para el detalle constructivo.

El entrenamiento se realizó con 1.174 horas de audio en 51 idiomas, lo que explica su carácter agnóstico de idioma. No se especifica en la información disponible el número de tokens o horas por fase, la composición detallada del dataset ni si se emplearon técnicas de optimización como RLHF o DPO, algo que, por otra parte, no resulta habitual en modelos de procesado de audio. El autor indica que el modelo no es una versión oficial de RNNoise, sino que está inspirado en él.

## Capacidades

- Mejora de voz y supresión de ruido en tiempo real sobre audio mono a 16 kHz.
- Extracción de hablante objetivo: aprende la voz del usuario a partir de una muestra de 3 a 20 segundos y la conserva mientras atenúa otras voces.
- Modo sin muestra (`model.live()`): aprende la primera voz que escucha durante la llamada.
- Aprendizaje continuo de la voz del usuario durante la conversación en ambos modos.
- Procesado local en el dispositivo, sin envío de audio a servidores.
- Multilingüe por entrenamiento: 51 idiomas en el conjunto de datos, sin dependencia de un idioma concreto.
- Integración en navegador mediante `web/rnnoise-lock.mjs`, con salida de audio limpio apta para WebRTC, grabación o reproducción.
- Interfaz en Python (`infer.py`, clase `RNNoiseLock`) con métodos `isolate`, `stream` y `live`.
- No dispone de capacidades de generación de texto, razonamiento, código ni visión; es exclusivamente un modelo de audio a audio.

## Casos de uso

- Videollamadas y reuniones online: el modelo se integra en el flujo de micrófono y reduce ruido de fondo y voces de otras personas con una latencia de 32 ms en Python y 80 ms en Chrome, lo que permite mantener una conversación natural sin sensación de retardo perceptible.
- Limpieza de grabaciones de llamadas: la función `model.isolate(call, sample)` procesa un fichero WAV de 16 kHz mono y devuelve una versión limpia, útil para archivado, transcripción posterior o análisis de calidad.
- Aplicaciones de voz en el navegador: el módulo `web/rnnoise-lock.mjs` expone `lockVoice(mic)` y un stream de audio limpio que puede enviarse por WebRTC, lo que facilita su uso en servicios de telefonía web sin infraestructura de servidor de audio.
- Transcripción y reconocimiento del habla: al atenuar ruido y voces ajenas antes de la transcripción, el modelo puede colocarse como etapa previa a un sistema ASR en entornos ruidosos como oficinas compartidas o cafeterías.
- Sistemas embebidos y de bajo consumo: con 2,0 M de parámetros y un 1,5 % de una hebra de CPU en un i9-14900K, es candidato para dispositivos de borde, grabadoras o hardware con presupuesto de cómputo muy limitado.
- Privacidad en comunicaciones: todo el procesado ocurre en el dispositivo, por lo que puede emplearse en aplicaciones donde el audio no debe salir del cliente, como herramientas internas de empresas o software de vigilancia sobre datos sensibles.
- Prototipado con PyTorch: la carpeta `pytorch/` incluye pesos y código del modelo, lo que permite experimentar, reentrenar o integrar el modelo en pipelines de investigación fuera del entorno ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta cifras operativas (uso de CPU del 1,5 % en una hebra, latencia de 32 ms en Python y 80 ms en Chrome) y una tabla cualitativa de comportamiento:

| Sonido | Resultado declarado |
|---|---|
| Voz del usuario | Conservada, pero puede desaparecer un instante, sobre todo justo después de que otra persona hable |
| Ruido de fondo, cafetería, multitud | Atenuado |
| Otras personas mientras el usuario calla | Atenuadas, pero a menudo se cuelan, especialmente voces similares |
| Alguien hablando a la vez que el usuario | Caso más difícil: se pueden perder muchas palabras |

## Requisitos de hardware

- VRAM: no aplica en sentido estricto, ya que el modelo está pensado para CPU. Con 2,0 M de parámetros y artefactos ONNX de 8 MB y 29 MB, el consumo de memoria es del orden de decenas de MB en RAM.
- GPU recomendadas: no se especifican. Dado su tamaño, cualquier GPU moderna (RTX 4090, A100, H100) lo ejecutaría sin dificultad, pero el diseño está orientado a CPU.
- Cabe en GPU de consumo: sí, con enorme holgura, aunque no es el escenario previsto; el autor destaca el bajo consumo en CPU.
- Opciones de despliegue: ONNX Runtime (Python, dependencia `onnxruntime`), entorno de navegador mediante el módulo `web/rnnoise-lock.mjs`, y PyTorch con los pesos de `pytorch/`. No se menciona soporte específico para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 32 ms de retardo en Python y 80 ms en Chrome; 1,5 % de uso de una hebra de CPU en un i9-14900K. El procesado se realiza por bloques de 320 muestras en el ejemplo de streaming, pero la interfaz `stream.push` acepta fragmentos de cualquier tamaño.

## Comparativa con modelos similares

| Modelo | Parámetros | Uso de CPU / latencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| RNNoise-Lock | 2,0 M | 1,5 % de una hebra (i9-14900K); 32 ms en Python, 80 ms en Chrome | CC BY-SA 4.0 (modelo), MIT (código) | Hugging Face: SayedShaun/RNNoise-Lock |
| GTCRN-Lock (mismo autor) | No disponible | Requiere más del doble de CPU que RNNoise-Lock según el autor; mejor calidad de sonido y voz más estable | No disponible en la información provided | Hugging Face: SayedShaun/GTCRN-Lock |
| RNNoise original | No disponible | Referencia del proyecto Xiph; no es un modelo de aislamiento de hablante objetivo | No disponible | https://github.com/xiph/rnnoise |

La diferencia clave frente a RNNoise original es que RNNoise-Lock añade la verificación de hablante y el aprendizaje de la voz del usuario, capacidades que el RNNoise clásico no ofrece. Frente a GTCRN-Lock, la elección es un compromiso entre coste de CPU y calidad de salida: el propio autor recomienda GTCRN-Lock si prima el sonido y RNNoise-Lock si prima el tiempo de CPU.

## Limitaciones y advertencias

- Modelo experimental, según declaración explícita del autor; no debe tratarse como una solución de calidad de producción sin validación previa.
- La voz del usuario puede sufrir cortes momentáneos, especialmente justo después de que otra persona haya hablado.
- Las voces de otras personas tienden a colarse cuando el usuario está en silencio, sobre todo si son similares a la suya.
- En solapamientos de voz (alguien hablando al mismo tiempo que el usuario) se pueden perder muchas palabras; es el caso más difícil según la tabla de comportamiento.
- Sin muestras de voz, el modo `model.live()` asigna la voz del usuario a la primera que escucha, lo que puede fallar si otra persona habla antes.
- No se han publicado métricas objetivas de calidad (PESQ, STOI, DNSMOS u otras), por lo que no es posible cuantificar la mejora frente a alternativas.
- Licencia CC BY-SA 4.0 para el modelo: permite uso comercial, pero impone atribución y compartir bajo la misma licencia las obras derivadas; para el código, licencia MIT.
- No es una versión oficial de RNNoise; el nombre puede generar confusión con el proyecto Xiph.
- Solo trabaja con audio mono a 16 kHz; entradas a otra frecuencia o multicanal requieren remuestreo previo.
- El número de descargas y de likes es muy bajo (5 descargas y 0 likes en el momento de la consulta) y el repositorio se creó el 24 de diciembre de 2026, lo que indica poca validación externa y comunidad reducida.
- Los datos no especifican sesgos conocidos ni limitaciones de idioma concretas; dado el entrenamiento en 51 idiomas, el rendimiento puede variar según el idioma y el tipo de grabación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SayedShaun/RNNoise-Lock
- Modelo relacionado GTCRN-Lock: https://huggingface.co/SayedShaun/GTCRN-Lock
- Proyecto RNNoise original (inspiración, no oficial): https://github.com/xiph/rnnoise
- Documentación de arquitectura: `ARCHITECTURE.md` en el repositorio del modelo
- Código de inferencia en Python: `infer.py` en el repositorio del modelo
- Código de navegador: `web/` en el repositorio del modelo
- Pesos ONNX: `models/` en el repositorio del modelo
- Pesos y código PyTorch: `pytorch/` en el repositorio del modelo
- Fuentes y créditos: `CREDITS.md` en el repositorio del modelo
