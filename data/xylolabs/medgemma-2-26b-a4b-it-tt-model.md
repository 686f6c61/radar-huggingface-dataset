# Xylolabs/medgemma-2-26B-A4B-it-tt-model

## Resumen

`medgemma-2-26B-A4B-it-tt-model` es un paquete de despliegue publicado por Xylolabs que sirve el modelo médico `google/medgemma-2-26B-A4B-it` sobre hardware Tenstorrent Blackhole. No es un modelo entrenado desde cero, sino una cuantización a bfp4 (`bfp4-packed`) empaquetada junto con scripts de instalación, servidor HTTP compatible con OpenAI y kernels TT-NN, todo gestionado mediante `tt-model-manager`. El objetivo es ejecutar un MoE médico de 26.000 millones de parámetros con 4.000 millones activos en una sola tarjeta Blackhole P150 de 32 GB GDDR6.

La relevancia es doble: por un lado, permite inferencia local de un modelo de dominio médico sin depender de GPU NVIDIA; por otro, demuestra el estado del soporte de modelos grandes en la pila de software de Tenstorrent (`ttnn==0.83.0`, `tensix-runner`, `tensix-kernels`). Con 234 descargas y actualización el 28 de diciembre de 2026, el proyecto está en fase temprana pero activamente mantenido.

El alcance es estrictamente de texto: entrada texto, salida texto. La licencia heredada de Google (Health AI Developer Foundations) impone restricciones de uso adicionales a las de un modelo abierto convencional, con especial atención a la política de usos prohibidos en contextos clínicos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basado en transformer (arquitectura Gemma 4, según etiquetas `gemma4` y `moe`); detalles de capas no disponibles |
| Parametros totales | 26B |
| Parametros activos | 4B (A4B) |
| Longitud de contexto | 4.352 tokens por defecto en el servidor incluido |
| Tipos de cuantizacion | bfp4-packed (Block Floating Point de 4 bits, `bfp4`); no disponibles tasas adicionales |
| Idiomas soportados | no disponibles en la ficha; el modelo base es multilingüe pero no se documenta el conjunto exacto |
| Licencia | Health AI Developer Foundations Terms of Use (Google), con restricciones adicionales de la sección 3.2 y Prohibited Use Policy; scripts y servidor Apache-2.0 |
| Formato de pesos | bfp4-packed (carpeta `bfp4-packed/`), repositorio complementario `Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix` |

## Arquitectura y entrenamiento

El modelo subyacente es `google/medgemma-2-26B-A4B-it`, un Mixture of Experts de arquitectura Gemma 4 especializado en dominio médico, con 26B parámetros totales y 4B activos por token. La variante publicada por Xylolabs es una cuantización post-entrenamiento a **bfp4** (block floating point de 4 bits), generada presumiblemente con el pipeline `tensix-bfp-gptq` del repositorio `XylolabsInc/tensix-bfp-gptq`. Los pesos se empaquetan en el formato `bfp4-packed` y se cargan desde el repositorio `Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix` (commit `1ac58625eae2`).

La inferencia se ejecuta sobre la pila de Tenstorrent Blackhole mediante `tensix-runner` y `tensix-kernels` con `ttnn==0.83.0`, exponiendo un servidor HTTP con API compatible con OpenAI. El modo de decodificación medido es **plain traced decode sin MTP** (sin multi-token prediction) en batch 1, por lo que no se aprovechan técnicas de decodificación especulativa en los números publicados. El primer arranque empaqueta las cachés del MoE y compila los kernels TT-NN por longitud de prompt. No se han publicado detalles sobre el dataset de entrenamiento, fase de RLHF/DPO o procedimiento de cuantización (calibración, grupos, etc.) en la información disponible.

## Capacidades

- Generación de texto en dominio médico (informes, resúmenes, respuestas a preguntas clínicas), limitada a texto de entrada y texto de salida.
- Razonamiento y comprensión de lenguaje natural sobre contenido médico.
- Soporte de tool calling: el bundle incluye la comprobación `tt-model check --tools`, y en el changelog del 27 de diciembre de 2026 se documenta la gestión de resultados de herramientas en el formato propio del modelo, con errores claros y preservación de las etiquetas de herramienta en las respuestas.
- Capacidad de agentes limitada al patrón prompt → tool call → respuesta con el servidor incluido; no se documentan flujos multi-paso autónomos más allá de eso.
- Capacidades multilingües potenciales heredadas del modelo base, aunque no se especifica qué idiomas están soportados ni su calidad.
- Sin capacidades de visión, audio ni generación multimodal en este paquete.
- Funcionamiento exclusivamente en modo texto vía API compatible con OpenAI; el repositorio del modelo base puede ofrecer más capacidades, pero aquí se sirve únicamente la parte de texto.

## Casos de uso

- **Asistencia documental clínica en entornos con hardware Tenstorrent**: un hospital o laboratorio con un Blackhole P150 puede desplegar el modelo en local para resumir y estructurar notas clínicas sin salida de datos a la nube, cumpliendo el principio de minimización de exposición de datos sensibles.
- **Triaje y enrutado de consultas en portales sanitarios**: con contexto de 4.352 tokens y tool calling, el modelo puede clasificar consultas de pacientes y delegar en servicios específicos (agendamiento, dudas de medicación, derivación) mediante llamadas a herramientas.
- **Generación de código auxiliar en pipelines de ciencia de datos biomédica**: aunque el dominio es médico, el modelo base puede ayudar a redactar transformaciones de datos o consultas SQL sobre registros clínicos anonimizados dentro de un flujo controlado con function calling.
- **Prototipado de asistentes médicos en investigación**: investigadores que trabajan con modelos Gemma pueden probar la cuantización bfp4 y comparar el comportamiento del MoE frente a la versión en BF16/bf16 para estudiar el impacto de la cuantización en calidad clínica.
- **Portabilidad y evaluación de soberanía tecnológica**: equipos que necesitan evaluar alternativas no-NVIDIA pueden usar este bundle como referencia reproducible en hardware Blackhole, midiendo TTFT y throughput con el benchmark incluido.
- **Análisis de textos médicos de longitud moderada**: informes de laboratorio, notas de evolución o resúmenes de historia clínica que encajen dentro de los 4.352 tokens de contexto por defecto, servidos desde un único proceso con un solo usuario concurrente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, MedQA, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento publicados son de inferencia sobre Blackhole:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Vatios | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 205,5 | 2.491 | 83,82 | 55,4 | 0,642 | 1 chip, bfp4-packed (d4096: 76,93) |
| p300 | 512 | 128 | 1 | 156,6 | 3.269 | 112,92 | 113,9 | 0,903 | 2 chips TP2, bfp4-packed (d4096: 105,30) |

Mediciones realizadas sobre Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación trazada sin MTP, ttnn 0.83.0, telemetría hwmon a 4 Hz). El primer perfil (p150) es el modo de un solo chip que corresponde al uso habitual del bundle; el p300 muestra el escalado con dos chips en tensor parallel 2.

## Requisitos de hardware

- **Hardware específico obligatorio**: Linux x86_64, una tarjeta Tenstorrent Blackhole P150 (32 GB GDDR6) como mínimo, y el driver TT-KMD >= 2.11. No es ejecutable en GPU NVIDIA, AMD ni Apple.
- **Variante multi-chip**: Blackhole p300c (TT-QuietBox 2) con dos chips en TP2 para los números de la tabla del perfil p300.
- **Cuantización**: bfp4-packed; la versión de pesos ocupa según el repositorio complementario `Tenstorrent-Tensix`. No se ofrecen versiones GGUF ni safetensors completas en este bundle; para otras cuantizaciones hay que acudir al repositorio del modelo base.
- **GPU de consumo**: no aplica. El bundle está diseñado únicamente para aceleradores Tenstorrent Blackhole.
- **Despliegue**: `tt-model-manager` (`tt-model pull --with-weights`, `tt-model serve`, `tt-model check`, `tt-model stop`); el servidor expone API compatible con OpenAI. También se menciona la etiqueta `vllm`, si bien el modelo card describe únicamente el servidor de Tenstorrent.
- **Latencia y throughput**: consultar la tabla de benchmarks; en P150, TTFT de 205,5 ms con ISL 512 y OSL 128, y 83,82 tok/s de generación.
- **Requisitos de software**: SFPI 7.96.0 (instalado automáticamente por `install.sh` en el venv del bundle si es necesario) y `ttnn==0.83.0`.
- **Concurrencia**: el servidor está configurado para `max_num_seqs: 1`, es decir, un usuario concurrente; el primer arranque compila kernels por longitud de prompt, lo que añade latencia inicial.

## Comparativa con modelos similares

| Modelo | Params totales / activos | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/medgemma-2-26B-A4B-it-tt-model` | 26B / 4B (MoE, bfp4) | 4.352 tokens en el servidor incluido | Blackhole P150 | Health AI Developer Foundations | Hugging Face, 234 descargas |
| `google/medgemma-2-26B-A4B-it` | 26B / 4B (MoE) | No disponible en la información proporcionada | GPU convencional (BF16) | Health AI Developer Foundations | Hugging Face, modelo base oficial |
| `Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix` | 26B / 4B (bfp4-packed) | No disponible | Tenstorrent Blackhole | No especificada; presumiblemente heredada | Repositorio de pesos del bundle |
| Modelos médicos comparables en BF16 sobre GPU | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa directa disponible es con el modelo base de Google y con el repositorio de pesos del propio bundle; la información proporcionada no incluye referencias a otros modelos médicos de tamaño equivalente.

## Limitaciones y advertencias

- **Licencia restrictiva**: los pesos se rigen por los Health AI Developer Foundations Terms of Use de Google, con restricciones de la sección 3.2 y una Prohibited Use Policy específica. No es una licencia abierta estándar y limita usos, incluido el uso clínico directo y determinados casos de comercialización. Solo los scripts y el servidor del bundle son Apache-2.0 con copyright de 2026 de Jiyong Youn (hletrd) y Xylolabs Inc.
- **Ámbito exclusivamente de texto**: aunque el modelo base puede tener capacidades adicionales, este bundle sirve únicamente la parte de texto (text in, text out). No esperar multimodalidad.
- **Contexto reducido en el servidor**: 4.352 tokens por defecto, muy inferior al contexto que suele documentarse para la familia Gemma. Los documentos largos deben trocearse.
- **Hardware propietario y un solo usuario**: requiere Blackhole P150 o equivalente; no hay plan B en GPU. El servidor está pensado para `max_num_seqs: 1` y la compilación inicial de kernels por longitud de prompt añade latencia de arranque.
- **Cuantización agresiva**: bfp4 (4 bits) introduce degradación de calidad respecto al modelo base; no hay benchmarks publicados que cuantifiquen esa pérdida, lo que es un riesgo significativo en un dominio sensible como el médico.
- **Riesgo de alucinación**: como todo LLM, puede producir afirmaciones clínicas incorrectas. No debe usarse como dispositivo médico ni como sustituto de juicio profesional sin validación externa.
- **Proyecto comunitario**: es una iniciativa independiente no afiliada a Tenstorrent Inc.; la licencia no avala su uso en producción clínica.
- **Sesgos**: no se documentan análisis de sesgo ni evaluación por subgrupos demográficos en la información disponible.
- **Estado temprano**: 234 descargas y 1 like; el changelog del 27 de diciembre sugiere que la gestión de tool results y errores se ha corregido recientemente, por lo que conviene fijar versión del bundle antes de desplegar.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-tt-model
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Repositorio de pesos Tenstorrent-Tensix: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/medgemma-2-26b-a4b-it-tt-model/
- Tenstorrent tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Términos de Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
