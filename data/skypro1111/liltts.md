# skypro1111/liltts

## Resumen
liltts v2 es un modelo de síntesis de voz (text-to-speech) en ucraniano desarrollado por skypro1111, diseñado para generar habla expresiva con control emocional en un tamaño muy reducido. El modelo cuenta con 16,8 millones de parámetros (aproximadamente 65 MB) y dispone de dos voces etiquetadas (`Siren`, femenina, y `Boyd`, masculina), doce etiquetas de estilo emocional y mezcla continua de emociones, además de acento lógico automático y explícito, y capacidad de introducir risas directamente en el texto.

Su relevancia radica en que se trata de un modelo excepcionalmente compacto que funciona en CPU a unas 30 veces más rápido que el tiempo real mediante ONNX Runtime, y puede ejecutarse íntegramente en el navegador. Incorpora una etapa de flow-matching condicional (`SmallFlowDecoder`) y un vocoder GAN (`Vocos 384×8`), lo que elimina el reverberación metálica típica en susurros, risas y voz alta. La salida es mono a 24 kHz.

El modelo se distribuye con licencia MIT y está orientado a desarrolladores que necesiten TTS ucraniano de baja latencia y bajo consumo de recursos, tanto en servidores como en entornos cliente sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) para texto y prosodia, etapa de flow-matching condicional (SmallFlowDecoder) y vocoder GAN Vocos 384×8 |
| Parametros totales | 16.806.747 (~65 MB el checkpoint `liltts.pt`; ~74 MB el grafo ONNX) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explícitamente; el modelo procesa texto sin una ventana especificada |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX opset 17 y pesos PyTorch; no se indican variantes cuantizadas) |
| Idiomas soportados | ucraniano (`uk`) |
| Licencia | MIT |
| Formato de pesos | PyTorch `liltts.pt` y ONNX (`model.onnx`, `model.json`); también archivos para navegador en `web/` |

## Arquitectura y entrenamiento
El modelo se basa en un transformer con bucles en las etapas de texto y prosodia: `text_loops=3` (profundidad efectiva del codificador de 4×3=12) y `prosody_loops=3` (profundidad efectiva de prosodia de 2×3=6), con inyección de entrada y embeddings de paso de bucle. Sobre el mel grueso (`MelStage`, 256×4) se sitúa una etapa de flow-matching condicional compacta de 2,58 M de parámetros (`SmallFlowDecoder`, 10 pasos Euler) como primera etapa de refinamiento, y finalmente un vocoder GAN Vocos 384×8 afinado con pérdida MRD (`--mrd 0.5`).

El entrenamiento se realizó desde cero con ~20 horas de audio del dataset `skypro1111/ukrainian_emotional_dataset`, con dos voces etiquetadas (`Siren` y `Boyd`), 100.000 pasos en bf16 y 6× sobremuestreo (según la model card). Se entrenó con `style_film=True` (condicionamiento FiLM en prosodia y acústica) y `prosody_focus=True` (modulación por fotograma pre-focal, focalizado y post-focal). El foco de énfasis lógica se ajustó sobre texto ucraniano limpio con una precisión de validación del 67,1 %. La etapa de flujo se entrenó 40.000 pasos con EMA, el vocoder 15.000 pasos y la etapa previa del vocoder 1.000.000 pasos. No se menciona RLHF ni DPO.

## Capacidades
- Síntesis de voz en ucraniano con dos voces: `Siren` (femenina) y `Boyd` (masculina).
- Control emocional mediante 12 etiquetas de estilo: `excited`, `angry`, `happy`, `annoyed`, `sad`, `surprised`, `thoughtful`, `curious`, `whispers`, `shouting`, `sarcastic`, `laughing`, más mezcla continua con pesos positivos y negativos (por ejemplo, `"angry:0.9,whispers:0.9"`).
- Acento lógico explícito mediante `*palabra*` y acento automático mediante un scorer entrenado sobre texto (precisión de validación del 67,1 %).
- Risas integradas en el texto: `ха-ха-ха`, `хе-хе`, `х-х`.
- Control de velocidad dentro del texto con marcas `[speed=0.7]...[/speed]`.
- Colocación manual de acento con `ˈ` o acento agudo combinante tras una vocal.
- Inferencia en CPU (ONNX Runtime) a ~30× tiempo real y ejecución en navegador.
- No se indican capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso
- Narración de audiolibros en ucraniano: el modelo permite alternar entre las voces `Siren` y `Boyd` y aplicar estilos por frase, con acento lógico automático o explícito para diálogos y énfasis narrativo.
- Asistentes de voz para atención al cliente: al ejecutarse en CPU a ~30× tiempo real y con salida de 24 kHz, puede integrarse en servicios backend sin GPU para respuestas habladas en ucraniano con tono ajustable.
- Generación de locuciones para vídeo y publicidad: las 12 etiquetas emocionales y la mezcla continua permiten adaptar el tono del anuncio (por ejemplo, `happy` o `excited`) sin reentrenamiento.
- Contenido accesible para personas con discapacidad visual: lectura en voz alta de textos en ucraniano directamente en el navegador mediante el export ONNX y los archivos de `web/`.
- Aplicaciones educativas de idiomas: prácticas de escucha con frases que marcan acentos (`ˈ`) y velocidad variable (`[speed=0.7]`) para ejercicios de pronunciación.
- Personajes y NPC de videojuegos o animación: el modelo compacto (~65 MB) se puede empaquetar en el cliente o en el navegador, con risas y susurros escritos en el guion para dar expresividad sin dependencias de nube.
- Pruebas de voz para prototipos de UX: integración rápida en pipelines Python con `liltts speak` para evaluar prosodia, foco y emociones sin infraestructura GPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el checkpoint `liltts.pt` pesa ~65 MB y el ONNX ~74 MB; cabe en memoria RAM de cualquier equipo. No se indica VRAM concreta, pero por tamaño es viable incluso en CPU sin GPU.
- GPU recomendadas: no disponibles; no se requiere GPU para la inferencia ONNX en CPU.
- Cabe en cualquier GPU de consumo, e incluso en CPU; la model card confirma ejecución en CPU a ~30× tiempo real.
- Opciones de despliegue: `liltts` (CLI y API Python del repositorio), ONNX Runtime (`onnx/model.onnx`), y exportación a navegador (`web/`, mediante `liltts export-web`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~30× más rápido que tiempo real en CPU con ONNX Runtime; no se aportan cifras de latencia en GPU ni de throughput en tokens o audio por segundo.

## Comparativa con modelos similares
No se proporcionan datos de modelos comparables en la información disponible. Como referencia estructural, se compara con el propio modelo en su versión previa v1 (14 M de parámetros, preservada bajo la etiqueta git `v1`), que no incluía la etapa `SmallFlowDecoder`, el Vocos GAN afinado, el transformer en bucle, FiLM de emociones ni el scorer de foco textual.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| liltts v2 | 16,8 M | no disponible | MIT | Hugging Face, GitHub, demo web |
| liltts v1 | 14 M | no disponible | MIT | Hugging Face (etiqueta `v1`) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El modelo solo soporta ucraniano (`uk`); no se ha entrenado para otros idiomas.
- Solo dispone de dos voces (`Siren` y `Boyd`), con lo que la variedad de timbres es limitada.
- El scorer de acento automático tiene una precisión de validación del 67,1 %, por lo que el énfasis lógico puede no coincidir con la intención del texto en un porcentaje notable de casos; se recomienda usar `*palabra*` o marcas de acento para control fino.
- No se han publicado evaluaciones objetivas de naturalidad (MOS), inteligibilidad ni sesgos; los datos de rendimiento se limitan a la velocidad de inferencia (~30× tiempo real en CPU).
- Riesgo de alucinación auditiva o artefactos de audio en estilos extremos (gritos, susurros, risas) no documentado; la versión v2 corrige parte de la reverberación metálica, pero no se cuantifica.
- La licencia MIT permite uso comercial, pero no se indican las condiciones de atribución ni posibles restricciones del dataset `ukrainian_emotional_dataset` más allá de la licencia del modelo.
- El despliegue en navegador requiere los archivos de `web/` y no se detallan requisitos de memoria ni compatibilidad de navegadores.
- El tamaño del repositorio de Hugging Face es de 1,3 GB, mucho mayor que el checkpoint de inferencia (~65 MB), debido a los archivos de entrenamiento; conviene descargar solo `liltts.pt` o `onnx/model.onnx` para producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/skypro1111/liltts
- Código: https://github.com/skypro1111/liltts
- Demo en Space: https://huggingface.co/spaces/skypro1111/liltts
- Demo web: https://tts.skravchenko.dev
- Dataset: https://huggingface.co/datasets/skypro1111/ukrainian_emotional_dataset
