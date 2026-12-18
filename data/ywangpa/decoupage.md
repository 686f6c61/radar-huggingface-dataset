# ywangpa/Decoupage

## Resumen

Découpage es un conjunto de dos adaptadores LoRA de rango 32 que ajustan el modelo base LTX-2.3 22B dev (Lightricks) para generar vídeo y audio multi-plano guiados por un guion. A diferencia de los modelos texto-a-vídeo convencionales, permite escribir transiciones de plano y turnos de habla en líneas temporales separadas, de modo que la cámara puede permanecer sobre un personaje que escucha mientras otro habla fuera de plano. Los adaptadores se distribuyen en dos variantes según la duración objetivo: 15 segundos (241 fotogramas a 16 fps, paso de entrenamiento 6.000) y 60 segundos (961 fotogramas a 16 fps, paso de entrenamiento 3.100).

El modelo resuelve el problema de la continuidad y la sincronización audiovisual en generaciones largas con múltiples cortes, un escenario donde los modelos de vídeo habituales suelen perder identidad de personaje o desincronizar el diálogo. Su relevancia radica en que introduce control directoral explícito (quién habla, cuándo y desde qué plano) sobre un modelo de 22.000 millones de parámetros, algo poco común en la generación texto-a-vídeo de código abierto. Ambos checkpoints se publican en BF16 y se cargan mediante los pipelines específicos de Découpage, no mediante cargadores LoRA genéricos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32) sobre LTX-2.3 22B dev (modelo base de difusión vídeo-audio) |
| Parámetros totales | No disponible (el modelo base tiene 22B; el adaptador es de rango 32) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana temporal de 15 s / 241 fotogramas y 60 s / 961 fotogramas a 16 fps) |
| Tipos de cuantización | BF16 (ambos checkpoints) |
| Idiomas soportados | No disponible |
| Licencia | LTX-2 Community License Agreement |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Découpage no es un modelo completo sino dos adaptadores LoRA de rango 32 entrenados sobre LTX-2.3 22B dev, un modelo de difusión para generación conjunta de vídeo y audio. El adaptador de 60 segundos incluye además parámetros de condicionamiento de hablante y de proyección, por lo que requiere los pipelines oficiales de Découpage para cargar el checkpoint completo; los cargadores LoRA genéricos pueden omitir esos parámetros. El modelo base, el codificador de texto (Gemma 3 12B en la configuración de ejemplo) y los datasets de entrenamiento se distribuyen por separado.

El entrenamiento se realizó en dos configuraciones temporales: la variante de 15 segundos alcanzó el paso 6.000 y la de 60 segundos el paso 3.100. La innovación técnica principal es la separación de líneas temporales para transiciones de plano y turnos de habla, lo que permite control directoral explícito sobre la puesta en escena audiovisual. No se dispone de información sobre el número de tokens o clips del dataset, la composición de los datos ni si se aplicaron técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de vídeo con audio sincronizado a partir de texto o guion.
- Generación multi-plano con transiciones de cámara definidas por el usuario.
- Control de turnos de habla en líneas temporales independientes (un personaje puede hablar fuera de plano mientras la cámara enfoca a otro).
- Condicionamiento de hablante en la variante de 60 segundos.
- Generación de planos de reacción y continuidad entre cortes.
- Duraciones objetivo de 15 s (241 fotogramas) y 60 s (961 fotogramas) a 16 fps.
- Resolución por defecto de 832 × 480 con 30 pasos de denoising y semilla 42.
- No se documenta soporte de tool calling, agentes ni capacidades multilingües explícitas.

## Casos de uso

- Prototipado de escenas dialogadas: el adaptador permite generar una conversación de 15 o 60 segundos con cambios de plano y turnos de habla sincronizados, útil para previsualizar guiones antes de rodar.
- Investigación en sincronización audiovisual: la separación de líneas temporales de habla y cámara facilita estudiar el alineamiento entre diálogo y movimiento labial en modelos de difusión.
- Generación de planos de reacción: el control directoral permite mantener la cámara sobre un personaje que escucha mientras otro habla, un recurso narrativo difícil de obtener con modelos texto-a-vídeo estándar.
- Continuidad multi-plano en piezas cortas: para cortometrajes experimentales o contenido de redes sociales de hasta 60 segundos, el adaptador de 60 s mantiene la coherencia entre cortes con condicionamiento de hablante.
- Evaluación comparativa de modelos de vídeo: el repositorio incluye comparaciones de vídeo que permiten usar Découpage como referencia en estudios de generación multi-plano.
- Docencia y demostraciones: los ejemplos CSV incluidos (`demo_15s.csv`, `demo_60s.csv`) sirven para ilustrar control directoral en cursos de generación audiovisual.
- Investigación sobre timing de diálogo: el adaptador está orientado explícitamente a estudiar pausas y solapamientos de habla, según la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador de 15 s y el de 60 s se distribuyen en BF16; el repositorio completo ocupa 1,2 GB, pero la inferencia requiere cargar el modelo base LTX-2.3 22B dev y el codificador Gemma 3 12B, que dominan el consumo de VRAM.
- No se proporciona una estimación de VRAM para inferencia en la información disponible.
- No se indican GPU recomendadas específicas (A100, H100, RTX 4090, etc.).
- No se confirma si el modelo cabe en GPU de consumo; por el tamaño del base (22B en BF16) y el codificador (12B), es previsible que requiera GPU de centro de datos o cuantización adicional, pero este dato no está documentado.
- Despliegue: los pipelines oficiales de Découpage (`packages/ltx-pipelines`) con scripts `run_15s.sh` y `run_60s.sh`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La configuración por defecto usa 30 pasos de denoising y semilla 42 a 832 × 480.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Découpage (adaptadores sobre LTX-2.3) | LoRA multi-plano vídeo+audio | Base 22B, adaptador rango 32 | 15 s / 60 s a 16 fps | LTX-2 Community License | Hugging Face (ywangpa/Decoupage) |
| LTX-2.3 22B dev (base) | Difusión texto-a-vídeo | 22B | No disponible en esta ficha | LTX-2 Community License | Hugging Face (Lightricks/LTX-2.3) |
| Alternativas de vídeo multi-plano | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- El modelo puede mover la boca de un personaje que escucha, omitir pausas o cambiar la apariencia de un personaje entre cortes; se recomienda revisar vídeo y banda sonora conjuntamente.
- Los ejemplos están calibrados para las configuraciones de 15 y 60 segundos; otras duraciones e interfaces de inferencia genéricas no han sido validadas.
- Los cargadores LoRA genéricos pueden omitir los parámetros de condicionamiento de hablante y proyección del checkpoint de 60 s; es necesario usar los pipelines de Découpage.
- La licencia LTX-2 Community License Agreement impone restricciones de uso y políticas de uso aceptable (sección 4 y anexo A); debe revisarse antes de uso comercial o redistribución.
- Gemma, usado como codificador de texto, está sujeto a los términos separados de Google.
- No se documentan sesgos conocidos ni cobertura de idiomas.
- Riesgo de alucinación visual y de incoherencias narrativas en generaciones largas no cuantificado en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/ywangpa/Decoupage
- Paper: https://arxiv.org/abs/2611.18866
- Código e instalación: https://github.com/wyf0824/Decoupage
- Página del proyecto: https://wyf0824.github.io/decoupage/
- Comparaciones de vídeo: https://wyf0824.github.io/decoupage/supplementary/#comparison
- Pipelines: https://github.com/wyf0824/Decoupage/tree/main/packages/ltx-pipelines
- Checksums SHA-256: https://github.com/wyf0824/Decoupage/blob/40ad3a23860ac5cd210cdd71f3038f927afc0a54/docs/CHECKPOINTS.md
- Guía de entrenamiento: https://github.com/wyf0824/Decoupage/blob/main/docs/TRAINING.md
- Modelo base LTX-2.3: https://huggingface.co/Lightricks/LTX-2.3
- Codificador Gemma 3: https://huggingface.co/google/gemma-3-12b-it-qat-q4_0-unquantized
