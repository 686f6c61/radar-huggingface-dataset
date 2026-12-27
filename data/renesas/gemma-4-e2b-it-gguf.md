# Renesas/Gemma-4-E2B-it-GGUF

## Resumen

Gemma-4-E2B-it-GGUF es la distribucion en formato GGUF del modelo Gemma 4 E2B-it de Google, publicada por Renesas para su plataforma R-Car X5H con NPU NPX6. Se trata de un modelo decoder-only de la familia Gemma 4 en su variante "E2B" (parametros elasticos, aproximadamente 2.000 millones de parametros efectivos), ajustado para instrucciones y orientado a generacion de texto y chat. Esta version es exclusivamente de texto: la entrada de imagen, audio y video se anuncia como "proximamente", aunque el repositorio ya incluye artefactos para audio.

El modelo base cuenta con 4.647.450.147 parametros en sus pesos completos segun los metadatos del Hub, frente a los aproximadamente 2.000 millones de parametros efectivos que sugiere la nomenclatura E2B, lo que indica una arquitectura con parametros elasticos que activa solo una parte en cada pasada. El repositorio ocupa 18,0 GB y acumula 1.927 descargas desde su creacion el 16 de septiembre de 2026.

Su relevancia practica radica en que Renesas proporciona un runner nativo (version 0.1.0 para FP16 y 0.3.0 para W4A16) con grafos NPU precompilados, firmware y modulos de kernel, de modo que el modelo puede ejecutarse en hardware empotrado de automocion e industrial sin compilacion en placa. Es la via de despliegue de Gemma 4 en el SoC R-Car X5H con aceleracion NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Gemma 4, variante E2B con parametros elasticos |
| Parametros totales | 4.647.450.147 (pesos completos segun metadatos del Hub); ~2B efectivos por la nomenclatura E2B |
| Parametros activos | No disponible (no se especifica el numero exacto de parametros activos en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (disponible, GGUF de 9,3 GB y 601 tensores); W4A16 (4 bits en pesos, 16 bits en activaciones, disponible en el runner 0.3.0); W8A8 en NPX_Toolkit; int4 e int8 embebidos en los grafos NPU |
| Idiomas soportados | No disponible |
| Licencia | Gemma |
| Formato de pesos | GGUF (FP16), safetensors (torre de audio, ~615 MB, 752 tensores), grafos NPU propietarios con coeficientes int4/int8 (~2,5 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 4 en su variante E2B, que emplea parametros elasticos: el checkpoint completo contiene 4,65 GeV de pesos, aunque el modelo esta disenado para operar con aproximadamente 2.000 millones de parametros efectivos. Esta disenado para ejecutarse sobre la NPU NPX6 del SoC Renesas R-Car X5H, con grafos NPU precompilados que ya incorporan los coeficientes int4 e int8, de modo que los pesos FP16 del GGUF se aprovechan junto a las representaciones cuantificadas internas de la NPU.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada; la model card remite a la model card oficial de Gemma 4 de Google para los detalles del entrenamiento. Como innovaciones tecnicas destacables en esta distribucion, el runner de Renesas separa la torre de texto (GGUF FP16) de la torre de audio (safetensors extraido del checkpoint de 10 GB mediante peticiones HTTP con rangos), soporta entrada de audio en clips de 16 kHz mono de hasta 30 segundos y ofrece un instalador autodescomprimible con firmware NPU (14 ELFs por NPU), modulos de kernel (`multi_cma`: `snps_accel`, `snps_arcsync`, `snps_rproc`) y scripts de arranque de la NPU.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instruct (etiqueta `conversational`, plantilla de chat incluida en `chat_template.jinja`).
- Razonamiento y comprension de lenguaje natural propios de un modelo instruct de la familia Gemma 4.
- Procesamiento de entrada de audio mediante la torre de audio del checkpoint base, con clips de 16 kHz mono de hasta 30 segundos (codificacion de audio medible en 81,6 ms para un clip de 30 segundos en la X5H).
- Capacidad prevista de imagen y video con los futuros proyectores multimodales (mmproj), marcados como "proximamente" en la hoja de ruta.
- Ejecucion acelerada en NPU con cuantizaciones mixtas: FP16, W4A16 y W8A8 segun el artefacto y el runner.
- Compatible con endpoints del Hub (`endpoints_compatible`).
- No disponible en la informacion proporcionada: soporte de tool calling o function calling, capacidades de agentes, codigo y matematicas especificas, y cobertura multiidioma detallada.
- Modo "thinking": no se menciona en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en vehiculo o cabina automotriz: el modelo se ejecuta localmente sobre la NPU de la R-Car X5H con el runner de Renesas, ofreciendo chat de texto en el propio SoC con una latencia de decodificacion de 27,2-29,5 tokens/s en W4A16, adecuada para interacciones de voz a texto en tiempo real.
- Procesamiento de comandos de voz transcritos en sistemas empotrados: con la torre de audio se pueden transcribir o codificar clips de hasta 30 segundos (81,6 ms por clip de 30 s a 30,7 tokens/s equivalentes de audio), habilitando interfaces por voz sin salir del dispositivo.
- Prefill rapido en pipelines de dialogo de contexto largo: con W4A16, el modelo procesa 829 tokens de entrada en 0,708 s en frio (1170 tokens/s) y 0,577 s en caliente (1436 tokens/s), lo que permite ventanas de prefill de unos pocos miles de tokens compatibles con respuestas interactivas.
- Despliegue en sistemas de informacion y entretenimiento de automocion: al ser un artefacto GGUF compatible con `endpoints_compatible`, puede integrarse en servicios locales o remotos expuestos a traves de interfaces estandar de inferencia.
- Evaluacion de modelos en silicona empotrada: investigadores que necesiten medir el rendimiento de Gemma 4 en hardware NPU pueden usar el instalador autodescomprimible (runner 0.3.0) para reproducir las cifras publicadas (11,3 tokens/s en FP16, 27,2-29,5 tokens/s en W4A16) sin compilaciones en la placa.
- Prototipado de asistentes industriales de texto en dispositivos con memoria limitada: el modelo en W4A16 reduce el coste de memoria y aprovecha los grafos NPU de 2,5 GB, lo que permite ejecutar un modelo de la familia Gemma 4 en un SoC dedicado con acceso root y aproximadamente 2 GB de disco libre para el paquete.
- Investigacion de cuantizacion para hardware dedicado: la disponibilidad de las variantes FP16, W4A16 e int8 en los grafos permite estudiar el impacto de la cuantizacion mixta sobre la precision y el throughput en la NPU NPX6.

## Benchmarks y rendimiento

La model card indica explicitamente que la precision (accuracy) esta "por determinar" y no se ha medido o publicado para este repositorio. Los unicos datos publicados son de rendimiento (throughput) en la plataforma Renesas R-Car X5H (xOS-v4.34, NPX_Custom), hardware-in-the-loop, con 1 NPU, 12 nucleos, 1066 MHz y batch size 1:

| Fase | Precision | Dispositivo | Rendimiento | Tipo |
|---|---|---|---|---|
| Decodificacion | FP16 | X5H, 1 NPU, 12 nucleos, 1066 MHz | 11,3 tokens/s | Medido |
| Decodificacion | W4A16 | X5H, 1 NPU, 12 nucleos, 1066 MHz | 27,2 tokens/s (frio), 29,5 tokens/s (caliente) | Medido |
| Prefill (829 tokens de entrada) | W4A16 | X5H, 1 NPU, 12 nucleos, 1066 MHz | 0,708 s a 1170 tokens/s (frio), 0,577 s a 1436 tokens/s (caliente) | Medido |
| Codificacion de audio (clip de 30 s) | W8A8 | X5H, 1 NPU, 12 nucleos, 1066 MHz | 81,6 ms | Medido |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Plataforma de ejecucion oficial: placa Renesas R-Car X5H (revision b001, doble NPX48K) con NPU NPX6 y acceso root, sistema xOS-v4.34.
- Memoria y disco: el repositorio ocupa 18,0 GB, pero para ejecutar en la placa se necesita aproximadamente 2 GB para el paquete instalador y unos 2,5 GB adicionales una vez instalado (grafos NPU con coeficientes int4/int8); el GGUF FP16 de texto pesa 9,3 GB (601 tensores) y la torre de audio opcional unos 615 MB.
- Cuantizacion: FP16 (9,3 GB de pesos de texto) para el runner 0.1.0; W4A16 (4 bits en pesos) y W8A8 con NPX_Toolkit para el runner 0.3.0.
- No hay datos publicados sobre ejecucion en GPU consumer (RTX 4090 y similares), A100, H100 u otras GPUs diferentes a la plataforma Renesas, ni sobre despliegue con vLLM, llama.cpp, Ollama o TGI; el unico runtime documentado es el runner propietario de Renesas.
- Latencia y throughput: ver la tabla de la seccion anterior (11,3 tokens/s en FP16 y 27,2-29,5 tokens/s en W4A16 en decodificacion, con 1 NPU a 1066 MHz y batch 1).
- El instalador es autodescomprimible y no compila nada en la placa; requiere el binario correspondiente a la version de xOS (rcar-x5hv1, xOS-v4.34).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B-it-GGUF (Renesas) | 4.647.450.147 totales (~2B efectivos) | No disponible | 11,3 tokens/s (FP16) y 27,2-29,5 tokens/s (W4A16) en R-Car X5H, 1 NPU, 1066 MHz | Gemma | GGUF FP16 + runner NPU; W4A16 y multimodal en preparacion |
| google/gemma-4-E2B-it | Misma base (E2B) | No disponible | No disponible en la informacion proporcionada | Gemma | Checkpoint original de Google (safetensors de 10 GB), segun referencias de la model card |
| Otros modelos de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base de Google, ya que la informacion proporcionada no incluye datos de otros modelos de tamano o tarea equivalentes.

## Limitaciones y advertencias

- Version solo de texto: la entrada de imagen, audio y video no esta soportada todavia en esta release; audio y video se anuncian como "proximamente" y el proyector de vision (mmproj) aun no esta disponible.
- Precision (accuracy) sin medir ni publicar: la model card marca los benchmarks de calidad como "TBD", de modo que no hay evidencia publicada del rendimiento en tareas de conocimiento, codigo o matematicas para esta distribucion.
- Dependencia total de hardware Renesas R-Car X5H: el runner, el firmware NPU y los modulos de kernel estan compilados para esa placa y version de xOS (v4.34); no se documenta ejecucion en GPU ni en otros SoC.
- La extraccion de la torre de audio requiere descargar 752 tensores (`model.audio_tower.*`, `model.embed_audio.*`) del checkpoint de 10 GB de Google y verificar el hash sha256 del GGUF; el runner espera una estructura de directorios concreta.
- La licencia es Gemma, con las condiciones de uso de Google asociadas; debe revisarse el texto de licencia completo antes de uso comercial.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la documentacion proporcionada sobre sesgos conocidos, idiomas soportados ni evaluaciones de seguridad; aplicar las mismas precauciones que en cualquier modelo de lenguaje de este tamano.
- Ambiguedad de parametros: el Hub reporta 4,65 GeV de pesos completos frente a los ~2B efectivos de la nomenclatura E2B; el consumo de memoria real depende del artefacto y de los grafos NPU precompilados.
- La cuantizacion W4A16 y el soporte multimodal estan en la hoja de ruta como "proximamente" en algunos puntos del documento (la tabla de artefactos contradice la seccion de hoja de ruta, donde W4A16 aparece ya completado); conviene validar la disponibilidad efectiva de cada artefacto en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Renesas/Gemma-4-E2B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Model card oficial de Gemma 4: https://ai.google.dev/gemma/docs/core/model_card_4
- Distribucion GGUF referenciada en la model card: https://huggingface.co/SthRen0125/google_gemma-4-E2B-it/resolve/main/gemma-4-E2B-it_text_model_gguf/gemma-4-E2B-it-F16.gguf
- Repositorio citado en la model card: https://github.com/SthRen0125/google_gemma-4-E2B-it
