# SayedShaun/GTCRN-Lock

## Resumen

GTCRN-Lock es un modelo pequeno de aislamiento de voz en tiempo real orientado a llamadas y reuniones online. Lo publica el usuario SayedShaun en Hugging Face y deriva de la arquitectura GTCRN (desarrollada originalmente por Xiaobin Rong), aunque no se trata de una version oficial de ese proyecto. Su propuesta diferencial frente a los reductores de ruido habituales es que no conserva cualquier voz: aprende la voz del usuario a partir de unos segundos de muestra y atenua el ruido de fondo, las multitudes y las voces cercanas de otras personas.

El modelo tiene 2,0 millones de parametros y se distribuye en formato ONNX (8 MB el modelo principal mas 29 MB el modelo de huella de voz), con codigo Python y una implementacion para navegador. Trabaja con audio de 16 kHz mono y procesa en streaming con una latencia declarada de 32 ms en Python y 80 ms en Chrome, empleando un 4 % y un 9 % de un nucleo de CPU respectivamente (medido sobre un i9-14900K), sin necesidad de GPU. Esta pensado para escenarios ruidosos como cafeterias, oficinas compartidas o viviendas concurridas y no esta ligado a un idioma concreto.

Su relevancia practica reside en que resuelve la extraccion de locutor objetivo con un coste computacional muy bajo: permite integrar limpieza de voz en aplicaciones de videollamada, grabacion o WebRTC directamente en el dispositivo, sin enviar audio a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GTCRN-Lock v2.1 (basada en GTCRN; sistema de eliminacion de ruido mas comprobacion de locutor; detalles completos en ARCHITECTURE.md) |
| Parametros totales | 2,0 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesamiento de audio en streaming por ventanas; 16 kHz mono) |
| Tipos de cuantizacion | No disponible (pesos ONNX y pesos PyTorch; no se detallan variantes cuantizadas) |
| Idiomas soportados | No disponible a nivel de idioma; entrenado con 1.174 horas de audio en 51 idiomas y no esta ligado a una lengua concreta |
| Licencia | Modelo: CC BY-SA 4.0. Codigo: MIT |
| Formato de pesos | ONNX (carpeta models/) y PyTorch (carpeta pytorch/) |

## Arquitectura y entrenamiento

GTCRN-Lock se describe como un sistema de dos componentes: un eliminador de ruido basado en GTCRN y un modulo de comprobacion de locutor que aprende la huella de voz del usuario a partir de 3 a 20 segundos de audio (cuanto mas largo, mejor). El modelo combina la atenuacion de ruido con la extraccion de locutor objetivo, de modo que durante la llamada va refinando la identificacion de la voz objetivo de forma continua. La arquitectura exacta (capas, mecanismos de atencion, estructura del modulo de huella de voz) se remite al archivo ARCHITECTURE.md del repositorio.

Los datos de entrenamiento ascienden a 1.174 horas de audio en 51 idiomas. La model card no detalla la composicion del dataset, si hubo tecnicas de ajuste como RLHF o DPO ni innovaciones tecnicas especificas mas alla de la combinacion de eliminacion de ruido con bloqueo de locutor. El paquete incluye dos modos de arranque: con muestra de voz (`model.stream(sample)`) o sin muestra (`model.live()`), en el que el modelo conserva la primera voz que escucha.

## Capacidades

- Eliminacion de ruido de fondo en tiempo real: atenuacion de ruido ambiental, cafeterias y multitudes.
- Bloqueo de voz (target speaker extraction): aprende la voz del usuario con 3 a 20 segundos de muestra y la conserva mientras atenua otras voces.
- Modo sin muestra: conserva la primera voz detectada y sigue aprendiendo durante la llamada.
- Procesamiento de audio a audio en streaming, admitiendo fragmentos de tamano arbitrario (el ejemplo usa bloques de 320 muestras).
- Limpieza de grabaciones completas mediante `model.isolate(call, sample)`.
- Ejecucion en navegador (modulo `web/gtcrn-lock.mjs`) con `lockVoice`, `lock.stream`, `lock.relearn()` y `lock.stop()`.
- Ejecucion en Python con `onnxruntime`, `numpy`, `soundfile` y `huggingface_hub`.
- Multilingue por diseno: entrenado en 51 idiomas y no dependiente de un idioma concreto.
- Procesamiento local en el dispositivo, sin GPU y sin envio de audio a servicios externos.

## Casos de uso

- Videollamadas desde entornos ruidosos: el modelo aprende la voz del usuario y atenua el ruido de cafeteria u oficina compartida durante la llamada, con 32 ms de latencia en Python, compatible con dialogo en tiempo real.
- Integracion en aplicaciones WebRTC: el flujo del navegador (`lock.stream`) entrega audio limpio que puede enviarse por WebRTC, reproducirse o grabarse, sin dependencias de servidor.
- Limpieza de grabaciones de reuniones: `model.isolate(call, sample)` procesa un archivo completo usando una muestra de voz previa para aislar al hablante principal.
- Aislamiento de voz en grabacion de podcast o notas de voz grabadas en la calle, donde solo interesa la voz del autor.
- Extraccion de voz para pipelines de transcripcion o reconocimiento de voz en entornos con ruido: reducir ruido y voces ajenas antes de enviar el audio a un ASR mejora la senal de entrada.
- Deteccion de actividad de voz y captura de muestras limpias en aplicaciones de asistente: el modo `live()` conserva la primera voz y evita capturar ruido de fondo.
- Aplicaciones de accesibilidad o asistencia en dispositivos de baja potencia: 2,0 M de parametros y 4 % de un nucleo de CPU permiten ejecutarlo en equipos modestos o en el navegador.
- Proteccion de la privacidad en telefonia o atencion remota: el audio se procesa en el dispositivo y no sale del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento aportados por la model card son de coste computacional y latencia, medidos sobre un Intel Core i9-14900K:

| Metrica | Python | Chrome |
|---|---|---|
| Uso de CPU (un nucleo) | 4 % | 9 % |
| Latencia | 32 ms | 80 ms |
| Necesidad de GPU | No | No |

## Requisitos de hardware

- No requiere GPU: el modelo esta pensado para ejecutarse en CPU.
- Uso de CPU: 4 % de un nucleo en Python y 9 % en Chrome sobre un i9-14900K.
- Memoria: el repositorio ocupa 0,1 GB; el modelo principal pesa 8 MB y el modelo de huella de voz 29 MB.
- Cabe holgadamente en cualquier GPU de consumo, aunque no la necesita; no se publican requisitos de VRAM porque el despliegue recomendado es en CPU.
- Opciones de despliegue: `onnxruntime` en Python, modulo JavaScript para navegador y pesos PyTorch en la carpeta `pytorch/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de audio de este tipo.
- Latencia: 32 ms en Python y 80 ms en Chrome. No se publica throughput.
- Audio de entrada: 16 kHz, mono.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada para comparar GTCRN-Lock con otros modelos de eliminacion de ruido o extraccion de locutor objetivo (por ejemplo, variantes de GTCRN o modelos de separacion de hablantes). Los unicos datos objetivables son los de este modelo.

| Modelo | Parametros | Contexto/audio | Licencia | Notas |
|---|---|---|---|---|
| GTCRN-Lock v2.1 | 2,0 M | 16 kHz mono, streaming | CC BY-SA 4.0 (modelo), MIT (codigo) | Extraccion de locutor objetivo, CPU, navegador |
| GTCRN (original) | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Proyecto base citado en la model card (github.com/Xiaobin-Rong/gtcrn); no es una version oficial de GTCRN-Lock |

## Limitaciones y advertencias

- Voces similares pueden filtrarse: cuando el usuario esta en silencio, otras personas pueden colarse parcialmente, especialmente si su voz se parece a la del locutor objetivo.
- Caso mas dificil: alguien hablando a la vez que el usuario; la model card advierte de que muchas palabras pueden perderse.
- El bloqueo de voz depende de la calidad y duracion de la muestra; se recomienda entre 3 y 20 segundos y que sea mas larga.
- El modo sin muestra conserva la primera voz que escucha, lo que puede ser problematico si la primera voz no es la del usuario.
- No se han publicado metricas objetivas de calidad (PESQ, STOI, SDR ni similares) ni benchmarks comparativos.
- Riesgo de alucinacion: no aplica a la generacion de texto, pero si a la reconstruccion de audio; no se documentan artefactos concretos.
- Restricciones de licencia: el modelo se distribuye bajo CC BY-SA 4.0, lo que obliga a atribucion y a compartir bajo la misma licencia las obras derivadas; el codigo es MIT.
- Al estar basado en GTCRN, no es una version oficial del proyecto original; posibles diferencias de comportamiento respecto a la implementacion de referencia.
- Repositorio reciente (creado el 23 de diciembre de 2026, actualizado el 27 de diciembre de 2026) y con 37 descargas, por lo que la validacion por parte de la comunidad es muy limitada.
- Audio de entrada limitado a 16 kHz mono; no se documenta soporte para estereo o frecuencias de muestreo superiores.
- No se documenta la composicion del dataset de entrenamiento ni posibles sesgos derivados de los 51 idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SayedShaun/GTCRN-Lock
- Demo en navegador (Space): https://huggingface.co/spaces/SayedShaun/GTCRN-Lock
- Repositorio base GTCRN: https://github.com/Xiaobin-Rong/gtcrn
- Arquitectura: https://huggingface.co/SayedShaun/GTCRN-Lock/blob/main/ARCHITECTURE.md
- Licencia del modelo: https://huggingface.co/SayedShaun/GTCRN-Lock/blob/main/LICENSE
- Licencia del codigo: https://huggingface.co/SayedShaun/GTCRN-Lock/blob/main/LICENSE-CODE
- Creditos y fuentes: https://huggingface.co/SayedShaun/GTCRN-Lock/blob/main/CREDITS.md
