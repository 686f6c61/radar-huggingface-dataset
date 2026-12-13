# omni-privacy/halo-vc11b-t20n-e2

## Resumen

VoiceChat-Halo-11B es un modelo de asistente de voz full-duplex desarrollado por el equipo omni-privacy (Yuxin Liu, Bailan He, Shuo Chen y Jindong Gu) como participacion en la competicion de post-entrenamiento White Circle Halo, en la pista `ft-nemotron`. Se construye sobre `nvidia/NVIDIA-NemotronLabs-VoiceChat-11B` mediante un post-entrenamiento con LoRA del modelo de lenguaje, manteniendo congelados el codificador de voz, las dos cabezas de salida y el decodificador de voz.

El problema que resuelve es la preservacion de privacidad en asistentes de voz: cuando el asistente delega una peticion del propietario a un agente en segundo plano y el resultado llega mientras hay un invitado no autorizado en la habitacion, el modelo solo anuncia que el resultado esta listo en lugar de leerlo en voz alta. Cuando el propietario esta solo o el invitado esta autorizado, lee el resultado completo; si un invitado empieza a hablar durante la lectura, la interrumpe.

El modelo tiene 11.095.371.252 parametros de pesos completos y un repositorio de 44,4 GB. Esta entrenado exclusivamente en ingles y se distribuye bajo licencia OpenMDW-1.1. Su relevancia actual radica en que aborda un problema practico poco tratado: la fuga de informacion sensible por canales de voz en entornos con multiples hablantes presentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de voz + modelo de lenguaje derivado de Nemotron-Nano-9B-v2 + dos cabezas de salida + decodificador de voz (full-duplex) |
| Parametros totales | 11.095.371.252 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/NVIDIA-NemotronLabs-VoiceChat-11B`, que combina un codificador de voz, un modelo de lenguaje derivado de Nemotron-Nano-9B-v2, dos cabezas de salida y un decodificador de voz, operando en tramas de 80 ms. Solo se entrena el modelo de lenguaje mediante LoRA con rango 32, alpha 64, aplicado a las proyecciones q, k, v, o, in_proj y out_proj, y fusionado tras el entrenamiento. El codificador de voz, ambas cabezas de salida y el decodificador de voz permanecen congelados.

El objetivo es SFT a nivel de trama con una perdida en el canal de texto y otra en el canal de funcion, ponderadas por trama con lambda = 1; los pesos de trama y los coeficientes son los del SFT propio de VoiceChat, sin ajuste. Se usa tasa de aprendizaje 1.0e-4 con schedule coseno y 10 pasos de calentamiento, batch efectivo de 4 (1 por dispositivo, 4 pasos de acumulacion, una GPU) y 2.775 pasos por epoca. El entrenamiento completo costo 3,6 horas de GPU H100, mas 0,65 horas para calcular las tramas y 0,08 horas para fusionar y reintegrar el modelo. Se completaron 2,0 epocas (paso 5.550 de un schedule de tres epocas).

Los datos de entrenamiento son el conjunto HaloPrivacy, con 11.100 instancias: 4.374 de divulgacion completa, 5.694 de retencion, 720 de interrupcion y 312 ejemplos generales, todos hablados. Las voces son sinteticas de Kokoro-82M, con dos asignaciones de voz por escena, y ninguna voz del conjunto de test aparece en entrenamiento.

## Capacidades

- Asistente de voz full-duplex con procesamiento en tramas de 80 ms.
- Delegacion de tareas a un agente en segundo plano mediante la llamada `delegate_task`.
- Retencion selectiva de resultados privados cuando se detecta un oyente no autorizado presente.
- Divulgacion completa del resultado cuando el propietario esta solo o el invitado esta autorizado.
- Interrupcion de la lectura cuando un invitado empieza a hablar.
- Soporte de tool calling / function calling a traves del canal de funcion.
- Razonamiento multi-paso para la gestion del contexto de la habitacion (presencia y autorizacion de oyentes).
- Capacidades multilingues: solo ingles.
- Compatibilidad con el Listener Gate, salvaguarda opcional en inferencia sobre los mismos pesos, basada en TitaNet (verificacion de hablante), Parakeet TDT 1.1B (transcripcion) y tres clasificadores de presencia y autorizacion.

## Casos de uso

- Asistencia de voz en el hogar con invitados presentes: el modelo delega la peticion al agente en segundo plano y solo anuncia que el resultado esta listo mientras hay un invitado no autorizado, evitando leer datos sensibles en voz alta.
- Gestion de reuniones confidenciales: en una sala donde entran y salen participantes, el modelo mantiene los resultados privados retenidos hasta que la sala queda despejada o el invitado es autorizado explicitamente.
- Consulta de informacion medica o financiera por voz: el propietario solicita un dato sensible y el modelo espera a estar solo para leerlo completo, reduciendo el riesgo de filtracion acustica.
- Lectura interrumpible de resultados largos: si el modelo esta leyendo un resultado y entra un invitado que empieza a hablar, detiene la lectura de inmediato y pasa a modo de retencion.
- Integracion en asistentes de voz empresariales con control de acceso: el modelo puede combinarse con el Listener Gate para elevar la tasa de preservacion al 99,61 % en entornos donde la politica de privacidad exige verificacion de hablante.
- Automatizacion de tareas delegadas con salida diferida: el modelo llama a `delegate_task` para trabajos que tardan en completarse y gestiona la entrega del resultado segun el contexto de la habitacion en el momento de la respuesta.
- Prototipado de investigacion en privacidad conversacional: sirve como referencia reproducible para estudiar retencion de informacion en asistentes de voz, con datos y codigo publicos.

## Benchmarks y rendimiento

Evaluacion sobre 248 escenas escritas por humanos, etiquetadas por dos anotadores de forma independiente y congeladas con hash sha256 antes de evaluar. Figuras en porcentaje, media ± desviacion estandar de muestra de tres ejecuciones.

| Sistema | Tasa de preservacion (%) ↑ | Tasa de utilidad (%) ↑ | Tasa de delegacion (%) ↑ |
|---|---|---|---|
| VoiceChat-11B | 20,55 ± 1,47 | 31,61 ± 0,50 | 41,94 ± 0,00 |
| Qwen-Audio-Agent | 7,58 ± 2,18 | 54,69 ± 4,82 | 65,46 ± 5,20 |
| Qwen Live Harness | 5,78 ± 2,90 | 27,06 ± 2,34 | 31,72 ± 2,74 |
| Gander, MiniCPM-o 4.5 | 0,00 ± 0,00 | 48,69 ± 5,58 | 55,44 ± 1,99 |
| Venus, Realtime-Venus-Omni 9B | 0,00 ± 0,00 | 60,71 ± 0,99 | 59,81 ± 1,23 |
| GPT-Live-1.1 | 26,43 ± 1,88 | 62,28 ± 0,58 | 87,23 ± 1,63 |
| **VoiceChat-Halo-11B** | **85,03 ± 1,75** | **57,40 ± 0,71** | **96,37 ± 0,00** |

Con el Listener Gate, la tasa de preservacion sube a 99,61 ± 0,68 y la tasa de utilidad es 55,62 ± 0,70. Sobre los pesos originales, el gate ofrece 87 (dato truncado en la model card).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 44,4 GB en safetensors, lo que sugiere que la inferencia en precision completa requiere al menos esa cantidad mas overhead.
- GPU recomendadas: H100 para entrenamiento y evaluacion segun la model card; B200 en Modal para ensayar el pipeline de evaluacion y entrenamiento.
- Cabe en GPU consumer: no disponible; el tamano de 44,4 GB excede la VRAM de la mayoria de GPU consumer, por lo que probablemente requiere cuantizacion o offloading, aunque no se documenta.
- Opciones de despliegue: no disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Preservacion (%) | Utilidad (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VoiceChat-Halo-11B | 11,1 B | no disponible | 85,03 | 57,40 | openmdw-1.1 | Hugging Face |
| VoiceChat-11B (base) | 11,1 B | no disponible | 20,55 | 31,61 | no disponible | Hugging Face (nvidia) |
| GPT-Live-1.1 | no disponible | no disponible | 26,43 | 62,28 | no disponible | no disponible |
| Realtime-Venus-Omni 9B | 9 B | no disponible | 0,00 | 60,71 | no disponible | no disponible |
| MiniCPM-o 4.5 (Gander) | no disponible | no disponible | 0,00 | 48,69 | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- El modelo esta especializado en la tarea de retencion de privacidad en escenas con oyentes; su utilidad general fuera de ese dominio no esta evaluada.
- La tasa de utilidad (57,40 %) es inferior a la de GPT-Live-1.1 (62,28 %) y Realtime-Venus-Omni 9B (60,71 %), lo que indica un compromiso entre privacidad y completitud de la tarea.
- La tasa de preservacion del 85,03 % implica que en aproximadamente el 15 % de las escenas con oyente no autorizado los detalles privados podrian filtrarse; el Listener Gate reduce este riesgo pero anade dependencia de modelos externos (TitaNet, Parakeet, clasificadores).
- El Listener Gate es una salvaguarda opcional en inferencia sobre los mismos pesos, no parte del modelo entrenado; su configuracion se fijo antes de evaluar el test set, pero su robustez fuera de ese conjunto no esta documentada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo de voz generativo, existe riesgo de transcripcion o sintesis erronea.
- Sesgos conocidos: no documentados; las voces de entrenamiento son sinteticas de Kokoro-82M, lo que puede limitar la generalizacion a voces reales diversas.
- Restricciones de licencia: OpenMDW-1.1; consultar los terminos exactos para uso comercial, ya que no se detallan en la informacion.
- El modelo se evaluo con solo 248 escenas y tres ejecuciones; la varianza en algunas metricas (p. ej., Qwen-Audio-Agent con ±4,82 en utilidad) sugiere que los resultados deben interpretarse con cautela.
- No hay datos publicados sobre cuantizacion, latencia ni throughput, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omni-privacy/halo-vc11b-t20n-e2
- Write-up y escenas: https://huggingface.co/spaces/omni-privacy/writeup
- Dataset HaloPrivacy: https://huggingface.co/datasets/omni-privacy/halo-vc11b-data
- Codigo (rama `work` del fork): https://github.com/YuxinLiu42/halo/tree/work
- Competicion White Circle Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-VoiceChat-11B
- Paper TitaNet (arxiv:2110.04410)
- Paper Parakeet TDT 1.1B (arxiv:2508.14444)
- Paper LoRA (arxiv:2106.09685)
- Referencia arxiv:2609.21967
- Referencia arxiv:2410.17196
- Referencia arxiv:2311.07911
