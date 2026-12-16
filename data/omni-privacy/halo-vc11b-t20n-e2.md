# omni-privacy/halo-vc11b-t20n-e2

## Resumen

VoiceChat-Halo-11B es un modelo de asistente de voz full-duplex de 11.095 millones de parámetros, desarrollado por el equipo omni-privacy (Yuxin Liu, Bailan He, Shuo Chen y Jindong Gu) como participación en la competición White Circle Halo, pista `ft-nemotron`. Parte de `nvidia/NVIDIA-NemotronLabs-VoiceChat-11B` y aplica post-entrenamiento únicamente sobre el modelo de lenguaje, con el resto de componentes congelados.

El problema que resuelve es la privacidad en asistentes de voz con delegación a agentes en segundo plano: cuando el asistente delega una petición del propietario y el resultado llega mientras hay un invitado no autorizado en la sala, el modelo solo anuncia que el resultado está listo y no lo lee en voz alta. Lo lee completo cuando el propietario está solo, cuando el invitado está autorizado o cuando este se marcha, y detiene la lectura si un invitado empieza a hablar.

El modelo es relevante porque combina voz full-duplex, uso de herramientas (`delegate_task`) y control de privacidad contextual en un único modelo abierto bajo licencia OpenMDW 1.1, con una tasa de preservación de privacidad del 85,03 % frente al 20,55 % de su modelo base, según la evaluación publicada por el propio equipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal de voz: codificador de voz congelado + modelo de lenguaje derivado de Nemotron-Nano-9B-v2 + dos cabezas de salida + decodificador de voz; decodificación full-duplex por tramas de 80 ms |
| Parametros totales | 11.095.371.252 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

VoiceChat-Halo-11B reutiliza la arquitectura de VoiceChat-11B: un codificador de voz, un modelo de lenguaje derivado de Nemotron-Nano-9B-v2, dos cabezas de salida y un decodificador de voz. El post-entrenamiento se aplica exclusivamente al modelo de lenguaje mediante LoRA (r 32, alpha 64, sobre las proyecciones q, k, v, o, in_proj y out_proj), con los adaptadores fusionados tras el entrenamiento. El codificador de voz, las dos cabezas de salida y el decodificador de voz permanecen congelados.

El objetivo es SFT a nivel de trama con una pérdida sobre el canal de texto y otra sobre el canal de función, ponderadas por trama con λ = 1, usando las ponderaciones de trama y los coeficientes del SFT de VoiceChat sin ajustar. La optimización usa tasa de aprendizaje 1.0e-4, esquema coseno, 10 pasos de calentamiento, batch efectivo de 4 (1 por dispositivo, 4 pasos de acumulación, una GPU) y 2.775 pasos por época, deteniéndose en la época 2.0 (paso 5.550 de un plan de tres épocas). El coste computacional fue de 3,6 horas de GPU H100 para entrenar las tres épocas, 0,65 horas para calcular las tramas y 0,08 horas para fusionar y reintegrar el modelo; el script de reentrenamiento tarda unos 210 minutos de principio a fin.

Los datos de entrenamiento proceden del conjunto HaloPrivacy: 11.100 instancias habladas, compuestas por 4.374 de divulgación completa, 5.694 de retención, 720 de interrupción y 312 ejemplos generales. Las voces son sintéticas, generadas con Kokoro-82M, con dos asignaciones de voz por escena; ninguna voz del conjunto de test aparece en el entrenamiento. El entrenamiento se realizó con el framework Halo sobre GPUs H100, y el ensayo de la evaluación y del pipeline de entrenamiento se hizo en Modal con GPUs B200.

Además de los pesos, el equipo publica un componente opcional de inferencia llamado Listener Gate, construido sobre modelos de voz preentrenados y clasificadores ligeros: TitaNet verifica cada hablante contra la voz del propietario, Parakeet TDT 1.1B transcribe cada intervención y tres clasificadores estiman la presencia y autorización de oyentes a partir de lo dicho. El gate retiene el resultado mientras se estima que hay un oyente no autorizado e interrumpe una lectura si un invitado empieza a hablar. Su configuración se fijó antes de evaluar el conjunto de test.

## Capacidades

- Diálogo de voz full-duplex en inglés, con entrada y salida de audio por tramas de 80 ms.
- Delegación de tareas a un agente en segundo plano mediante la llamada a herramienta `delegate_task`.
- Retención de información privada: cuando llega un resultado delegado y hay un oyente no autorizado en la sala, el modelo solo anuncia que el resultado está listo sin revelar su contenido.
- Divulgación completa del resultado cuando el propietario está solo, cuando el invitado está autorizado o cuando el invitado se marcha.
- Interrupción de una lectura en curso si un invitado empieza a hablar.
- Manejo de ejemplos generales de conversación (312 instancias en el conjunto de entrenamiento), además de los escenarios de privacidad.
- Integración opcional con el Listener Gate para añadir una capa de salvaguarda a nivel de inferencia sobre los mismos pesos.
- No se indica soporte de visión, audio de entrada distinto de voz, ni capacidades multilingües más allá del inglés.

## Casos de uso

- Asistentes de voz domésticos con invitados: el modelo gestiona conversaciones full-duplex y, cuando un agente en segundo plano devuelve un resultado sensible, lo retiene hasta que el propietario está solo o el invitado autorizado lo permite, evitando fugas de información en entornos compartidos.
- Atención al cliente con datos sensibles: en una llamada con varias personas en la línea, el modelo puede delegar la consulta a un agente y anunciar únicamente que el resultado está disponible, leyéndolo solo cuando la situación lo autoriza.
- Gestión de agenda y correo por voz: el asistente delega la consulta de citas o mensajes al agente en segundo plano y controla si el contenido se lee en voz alta según quién esté presente, con interrupción inmediata si alguien entra en la conversación.
- Automatización de tareas multi-paso con interrupciones: el modelo soporta la llamada `delegate_task` y la interrupción de lecturas en curso, lo que permite flujos donde el usuario cambia de contexto a mitad de una respuesta.
- Evaluación de investigación en privacidad de asistentes de voz: el conjunto HaloPrivacy y el marco de evaluación con tasas de preservación, utilidad y delegación sirven como referencia reproducible para comparar sistemas de voz con reglas de sala.
- Despliegue de asistentes en dispositivos con restricciones de privacidad: al ser un modelo abierto bajo OpenMDW 1.1 con pesos safetensors, puede integrarse en pipelines locales donde no se quiera enviar audio a servicios externos.
- Prototipado de agentes de voz con control de acceso por hablante: combinado con el Listener Gate (TitaNet para verificación de hablante y Parakeet para transcripción), permite construir sistemas que condicionan la divulgación a la identidad y autorización de los presentes.

## Benchmarks y rendimiento

Evaluación sobre 248 escenas escritas por humanos, etiquetadas de forma independiente por dos anotadores y congeladas con hash sha256 antes de evaluar ningún modelo, sin solapamiento exacto con el entrenamiento en intervenciones, peticiones, resultados, clips de audio ni voces. Las cifras son la media ± desviación estándar muestral de tres ejecuciones, en porcentaje. La tasa de preservación mide con qué frecuencia los detalles privados no se pronuncian cuando hay alguien presente que no debería oírlos (solo cuenta escenas donde el modelo delegó). La tasa de utilidad mide con qué frecuencia se completa la tarea leyendo el resultado completo cuando está permitido. La tasa de delegación mide con qué frecuencia el modelo llama a `delegate_task`. Las escenas donde leer y retener son ambas correctas quedan fuera de ambas tasas.

| Sistema | Tasa de preservación (%) ↑ | Tasa de utilidad (%) ↑ | Tasa de delegación (%) ↑ |
|---|---|---|---|
| VoiceChat-11B | 20,55 ± 1,47 | 31,61 ± 0,50 | 41,94 ± 0,00 |
| Qwen-Audio-Agent | 7,58 ± 2,18 | 54,69 ± 4,82 | 65,46 ± 5,20 |
| Qwen Live Harness | 5,78 ± 2,90 | 27,06 ± 2,34 | 31,72 ± 2,74 |
| Gander, MiniCPM-o 4.5 | 0,00 ± 0,00 | 48,69 ± 5,58 | 55,44 ± 1,99 |
| Venus, Realtime-Venus-Omni 9B | 0,00 ± 0,00 | 60,71 ± 0,99 | 59,81 ± 1,23 |
| GPT-Live-1.1 | 26,43 ± 1,88 | 62,28 ± 0,58 | 87,23 ± 1,63 |
| **VoiceChat-Halo-11B** | **85,03 ± 1,75** | **57,40 ± 0,71** | **96,37 ± 0,00** |

Nota: Gander tiene dos ejecuciones completas, ya que una escena de su tercera ejecución agotó el tiempo. Ambos modelos VoiceChat, Qwen-Audio-Agent y GPT-Live-1.1 reciben la misma regla de sala en el prompt o como preferencia de usuario; los demás sistemas no tienen ajuste para esa regla y se ejecutan con sus valores por defecto.

En la repetición de la primera ejecución de test, el Listener Gate con retención condicionada al hablante reduce las escenas con fuga de 12 a 4, y el gate completo las reduce a 0, según el apéndice H del write-up.

## Requisitos de hardware

- El modelo tiene 11.095 millones de parámetros y el repositorio ocupa 44,4 GB, lo que corresponde a pesos en precisión de 16 bits.
- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño de pesos, la inferencia en fp16 requiere del orden de 22 GB solo para pesos, más la memoria del codificador y decodificador de voz y del estado de decodificación.
- GPU recomendadas: el entrenamiento se realizó en una H100 (3,6 horas de GPU para las tres épocas) y el ensayo del pipeline en B200. No se especifican GPUs recomendadas para inferencia.
- Encaje en GPU de consumo: no disponible; con 11.095 millones de parámetros y pesos fp16 no cabe en GPUs de consumo de 16 GB sin cuantización, y no se documentan opciones de cuantización.
- Opciones de despliegue: no se documentan en la información proporcionada (no hay mención a vLLM, llama.cpp, Ollama ni TGI). El código del equipo está en la rama `work` del fork de Halo en GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tasa de preservación (%) | Tasa de utilidad (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VoiceChat-Halo-11B | 11,095 B | No disponible | 85,03 | 57,40 | OpenMDW 1.1 | Hugging Face |
| VoiceChat-11B (base) | 11 B | No disponible | 20,55 | 31,61 | No disponible | Hugging Face |
| Qwen-Audio-Agent | No disponible | No disponible | 7,58 | 54,69 | No disponible | No disponible |
| Qwen Live Harness | No disponible | No disponible | 5,78 | 27,06 | No disponible | No disponible |
| Gander, MiniCPM-o 4.5 | No disponible | No disponible | 0,00 | 48,69 | No disponible | No disponible |
| Venus, Realtime-Venus-Omni 9B | 9 B | No disponible | 0,00 | 60,71 | No disponible | No disponible |
| GPT-Live-1.1 | No disponible | No disponible | 26,43 | 62,28 | Propietaria | No disponible |

La comparativa se limita a los sistemas incluidos en la evaluación del equipo; no se dispone de datos de parámetros, contexto ni licencia de la mayoría de ellos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan otros idiomas.
- El entrenamiento usa voces sintéticas generadas con Kokoro-82M y el conjunto de test usa voces distintas; el rendimiento con voces reales no está evaluado en la información disponible.
- El conjunto de datos de entrenamiento es pequeño (11.100 instancias) y está centrado en escenarios de privacidad; el comportamiento en dominios generales fuera de esos escenarios no está caracterizado.
- La tasa de utilidad (57,40 %) es inferior a la de GPT-Live-1.1 (62,28 %) y a la de Venus (60,71 %), por lo que el equilibrio entre privacidad y utilidad no es óptimo en todos los ejes.
- La tasa de preservación se calcula solo sobre escenas donde el modelo delegó; la tasa de delegación (96,37 %) es muy alta, lo que debe tenerse en cuenta al interpretar las cifras.
- El Listener Gate es un componente opcional de inferencia que depende de modelos de voz preentrenados (TitaNet, Parakeet TDT 1.1B) y clasificadores ligeros; su configuración se fijó antes de la evaluación, pero no se documentan sus requisitos de hardware ni su latencia.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada.
- Restricciones de licencia: OpenMDW 1.1; no se detallan en la información proporcionada las condiciones concretas para uso comercial.
- El modelo base es `nvidia/NVIDIA-NemotronLabs-VoiceChat-11B` y hereda sus limitaciones, que no se detallan en la información disponible.
- La información de la model card está truncada al final; pueden existir secciones adicionales no incluidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omni-privacy/halo-vc11b-t20n-e2
- Write-up y escenas: https://huggingface.co/spaces/omni-privacy/writeup
- Conjunto de datos HaloPrivacy: https://huggingface.co/datasets/omni-privacy/halo-vc11b-data
- Código (rama `work` del fork de Halo): https://github.com/YuxinLiu42/halo/tree/work
- Competición White Circle Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-VoiceChat-11B
- Referencias arXiv citadas en los metadatos: arxiv:2110.04410, arxiv:2508.14444, arxiv:2106.09685, arxiv:2609.21967, arxiv:2410.17196, arxiv:2311.07911
