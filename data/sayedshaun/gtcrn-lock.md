# SayedShaun/GTCRN-Lock

## Resumen

GTCRN-Lock es un modelo pequeno de aislamiento de voz en tiempo real orientado a reuniones y llamadas online. A diferencia de un reductor de ruido convencional, que conserva todas las voces presentes en la senal, GTCRN-Lock se "bloquea" en una unica voz: aprende la del usuario a partir de unos segundos de muestra (o de las primeras palabras pronunciadas) y atenua el ruido de fondo, las multitudes y las voces cercanas de otras personas.

Lo desarrolla SayedShaun y se distribuye en formato ONNX dentro de la libreria `onnx`, con pipeline `audio-to-audio`. El modelo es muy ligero: 2,0 millones de parametros, un fichero de 8 MB mas un modelo de huella de voz de 29 MB, y funciona a 16 kHz mono. Segun la model card, consume alrededor del 4 % de un nucleo de CPU (i9-14900K) en Python y el 9 % en Chrome, con una latencia de 32 ms en Python y 80 ms en navegador, sin necesidad de GPU.

Su relevancia actual radica en que ejecuta aislamiento de voz centrado en un hablante en el propio dispositivo, tanto en Python como en el navegador, lo que permite integrarlo en clientes de videollamada o procesos de audio sin infraestructura de servidor. Esta inspirado en GTCRN (repositorio de Xiaobin-Rong), aunque no es una version oficial de ese proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ligera basada en GTCRN (modelo de mejora de voz) con bloqueo de hablante objetivo; detalles completos en `ARCHITECTURE.md` del repositorio |
| Parametros totales | 2,0 M (modelo principal) mas un modelo de huella de voz de 29 MB |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (procesamiento por tramas de audio; ejemplo de 320 muestras por bloque) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX; no se especifican variantes cuantizadas) |
| Idiomas soportados | Independiente del idioma; entrenado con 1.174 horas de audio en aproximadamente 40 idiomas |
| Licencia | Modelo: CC BY-SA 4.0; codigo: MIT |
| Formato de pesos | ONNX (carpeta `models/`) y pesos PyTorch (carpeta `pytorch/`) |

## Arquitectura y entrenamiento

GTCRN-Lock se apoya en GTCRN, una arquitectura compacta de mejora de voz, a la que anade un mecanismo de identificacion de hablante objetivo: el modelo compara la senal entrante con una huella de voz aprendida y atenua lo que no coincide con ese perfil. El sistema se compone de dos piezas, un "noise remover" y un "speaker check", segun la figura de arquitectura incluida en la model card. El procesamiento se realiza a 16 kHz, mono, con tramas de 320 muestras en el ejemplo de streaming.

El entrenamiento utilizo 1.174 horas de audio en cerca de 40 idiomas, lo que lo hace independiente del idioma. La model card no detalla la composicion del dataset, el numero de tokens (no aplica a audio) ni si se emplearon tecnicas de RLHF o DPO. Si se documenta que el modelo sigue aprendiendo la voz del usuario durante la llamada, tanto en modo `stream` (con muestra previa de 3 a 20 segundos) como en modo `live` (sin muestra, bloqueando la primera voz que escucha). El modelo puede ejecutarse en tiempo real en un solo nucleo de CPU o en el navegador, sin GPU.

## Capacidades

- Aislamiento de voz de un hablante objetivo en audio de entrada (audio-to-audio) a 16 kHz mono.
- Supresion de ruido de fondo: cafes, multitudes y ruido ambiental.
- Atenuacion de otras voces presentes en la sala, aunque con fugas en voces similares.
- Aprendizaje de la voz del usuario con 3 a 20 segundos de muestra (`model.stream(sample)`).
- Modo sin muestra (`model.live()`): bloquea la primera voz que detecta.
- Reaprendizaje de una nueva voz durante la sesion (`lock.relearn()` en navegador).
- Procesamiento en streaming por bloques de tamano arbitrario (`stream.push`).
- Ejecucion en tiempo real en CPU y en navegador (modulo `web/gtcrn-lock.mjs`) sin GPU.
- Independiente del idioma, entrenado con audio de unos 40 idiomas.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.

## Casos de uso

- Videollamadas en entornos ruidosos: el modelo aisla la voz del usuario en un cafe o una oficina compartida, atenuando ruido y voces de fondo, con 32 ms de latencia en Python y 80 ms en navegador, adecuado para comunicacion en tiempo real.
- Clientes de voz en navegador: la carpeta `web/` y el modulo `lockVoice` permiten integrar el aislamiento directamente en una web con WebRTC, sin enviar el audio a un servidor (procesamiento en el dispositivo).
- Limpieza de grabaciones de llamadas: el modo `isolate(call, sample)` procesa ficheros WAV de 16 kHz mono y guarda una version limpia, util para transcripcion posterior o archivado.
- Asistentes de voz y dictado: al suprimir voces ajenas y ruido ambiental, mejora la calidad de la senal que llega a un motor de reconocimiento de voz.
- Sistemas de comunicacion en un solo nucleo de CPU: al consumir cerca del 4 % de un nucleo, puede desplegarse en dispositivos con recursos muy limitados o en procesos en segundo plano.
- Filtrado de audio para reuniones grabadas: con `model.live()` no se necesita una muestra previa, por lo que el modelo bloquea la primera voz que aparece en la sesion, util si el hablante principal es el primero en intervenir.
- Integracion en pipelines de audio con ONNX Runtime: el formato ONNX y el peso reducido (8 MB + 29 MB) facilitan el despliegue multiplataforma sin dependencias de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card si aporta metricas operativas: consumo del 4 % de un nucleo de CPU en Python y del 9 % en Chrome (medido en un i9-14900K), y latencia de 32 ms en Python y 80 ms en Chrome. No se incluyen metricas de calidad como SDR, PESQ o WER.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para ejecutarse en CPU sin GPU. El peso combinado es de 8 MB (modelo) mas 29 MB (huella de voz).
- GPU recomendadas: ninguna; no se requiere GPU. No se aportan datos para ejecucion en GPU.
- GPU de consumo: el modelo no necesita GPU; segun la model card funciona en un unico nucleo de CPU (4 % en Python, 9 % en Chrome sobre un i9-14900K).
- Opciones de despliegue: ONNX Runtime (Python), modulo JavaScript para navegador (`web/gtcrn-lock.mjs`), pesos PyTorch en la carpeta `pytorch/`.
- Latencia y throughput: 32 ms de latencia en Python y 80 ms en Chrome segun la model card. No se indica throughput en tiempo real ni factor de tiempo real medido sobre el audio (RTF).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| GTCRN-Lock v2.1 | 2,0 M (+ modelo de huella de voz de 29 MB) | 16 kHz mono, streaming; independiente del idioma | CC BY-SA 4.0 (modelo) / MIT (codigo) | ONNX y PyTorch; Python y navegador |
| GTCRN (original, Xiaobin-Rong) | No disponible en la informacion | No disponible | No disponible en la informacion | Repositorio en GitHub; no es un liberacion oficial de GTCRN-Lock |
| Otros reductores de ruido con aislamiento de voz | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar GTCRN-Lock con alternativas concretas en parametros, rendimiento o calidad. La unica referencia explicita es GTCRN, del que hereda la arquitectura base, sin que se ofrezcan cifras comparativas.

## Limitaciones y advertencias

- Voces similares pueden filtrarse: segun la model card, cuando otras personas hablan mientras el usuario esta callado, algunas voces, especialmente parecidas a la del usuario, pueden colarse.
- Interrupciones simultaneas: si alguien habla por encima del usuario, el caso mas dificil, muchas palabras pueden perderse.
- Dependencia de la muestra de voz: el modo `stream` requiere entre 3 y 20 segundos de muestra, y un audio mas largo mejora el resultado. El modo `live` bloquea la primera voz que escucha, lo que puede ser un riesgo si no es la del usuario.
- Idioma y contexto: no se especifica un limite de contexto ni una lista cerrada de idiomas; el modelo se describe como independiente del idioma, con entrenamiento en unos 40 idiomas, pero no se documenta cobertura por idioma.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero el procesamiento puede distorsionar o atenuar la propia voz si la huella de voz no esta bien aprendida.
- Licencia: el modelo se distribuye bajo CC BY-SA 4.0, lo que exige atribucion y compartir bajo la misma licencia las obras derivadas; el codigo es MIT. Para uso comercial es necesario revisar y cumplir las condiciones de CC BY-SA 4.0.
- Origen y soporte: el autor indica que es un proyecto basado en GTCRN y no una version oficial; con 13 descargas y 0 "likes" en el momento de la consulta, no hay historial comunitario de validacion.
- Formato y cuantizacion: no se detallan variantes cuantizadas ni pruebas en hardware distinto al indicado (i9-14900K), por lo que las cifras de consumo y latencia en otros equipos no estan verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/SayedShaun/GTCRN-Lock
- Repositorio base GTCRN: https://github.com/Xiaobin-Rong/gtcrn
- Documentacion de arquitectura: ARCHITECTURE.md (en el repositorio de Hugging Face)
- Creditos de fuentes: CREDITS.md (en el repositorio de Hugging Face)
