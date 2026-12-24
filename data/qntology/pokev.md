# Qntology/pokev

## Resumen

pokev es un conjunto de cabezales y modelos alumnos (students) de destilación publicados por Qntology, pensados para un agente escrito en Rust con Candle que juega a Pokémon Emerald a partir de fotogramas GBA de 240x160. No es un modelo generativo completo: son nueve cabezales en F32 (entre 62.000 y 6,5 millones de parámetros cada uno) más un banco de 32 prototipos de 768 dimensiones, que leen la pantalla, identifican menús, puntúan opciones de decisión y sugieren pasos dentro de gimnasios.

El modelo base declarado es KRAFTON/Raon-1-nano, junto con google/embeddinggemma-2 como profesor de visión y de espacio de prototipos. Los ficheros se distribuyen como safetensors en F32, con licencia Apache 2.0, y el repositorio ocupa solo 0,1 GB, lo que los hace ligeros para inferencia local en GPU de consumo.

Su relevancia ahora es acotada pero informativa como caso de estudio: muestra un pipeline de destilación multi-profesor para agentes de videojuego, con métricas de validación publicadas por el propio autor y limitaciones reconocidas de generalización a pantallas y mapas no vistos. Creado el 21 de diciembre de 2026 y actualizado el 23 de diciembre de 2026, no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conjunto de cabezales densos y estudiantes destilados sobre modelos base (no disponible el detalle arquitectónico de cada cabezal) |
| Parámetros totales | Suma de nueve cabezales: 21.506.487 parámetros en F32 (874.168 + 5.913.602 + 6.511.626 + 1.838.080 + 2.364.672 + 1.836.545 + 1.180.673 + 865.159 + 61.962); los conteos incluyen umbrales y límites almacenados |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Ninguna publicada; los tensores se distribuyen en F32 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (Copyright 2026 Qntology) |
| Formato de pesos | safetensors en F32; banco de prototipos en `poke_bank.gdt1` con metadatos en `poke_bank_meta.json`; manifiesto con tamaños y SHA-256 en `manifest.json` |

## Arquitectura y entrenamiento

pokev no es una red única, sino una colección de piezas de un agente de juego. La tabla del autor distingue un estudiante de visión (`poke_vision_student`, que convierte parches de pantalla en características de 768 dimensiones), un cabezal de interfaz (`gemma_dense_poke_ui_head`, que identifica qué pantalla o menú está abierto), un cabezal métrico (`raon_gemma_metric_head`, que lleva el estado textual al espacio de prototipos), un estudiante de texto (`raon_text_tap_student`, que sustituye los estados ocultos de Raon-1-nano en tiempo de ejecución), un puente visión-texto (`raon_vision_bridge`), un cabezal de valoración de opciones (`raon_jev_head`) con su estudiante hasheado (`raon_jev_student`), una política para interiores (`raon_indoor_policy`) y un clasificador de teselas de mapa 15x9 en 10 clases (`poke_tile_vision`).

Los profesores son EmbeddingGemma 2 (objetivos de visión y prototipos de interfaz) y Raon-1-nano (estados ocultos y escenarios etiquetados). Los datos de entrenamiento combinan pantallas sintéticas, prompts sintéticos, fotogramas capturados de emulador y escenarios construidos a partir de datos del juego; el autor no publica el dataset porque contiene imágenes del juego. No se incluyen ROM, estados de guardado ni pesos de los profesores. No hay informe de RLHF o DPO: la destilación se plantea como ajuste supervisado contra los profesores y contra etiquetas de escenarios y rutas exitosas grabadas.

## Capacidades

- Reconocimiento de parches de pantalla: el estudiante de visión proyecta parches de fotogramas de 240x160 a un espacio de 768 dimensiones alineado con EmbeddingGemma 2.
- Clasificación de pantalla y menú: identifica qué pantalla o menú está abierto (escena y recorte) mediante un cabezal denso sobre 32 prototipos.
- Mapeo de estado textual a espacio de prototipos: el cabezal métrico convierte prompts de estado en el mismo espacio de 32 prototipos.
- Mezcla de modalidades: el puente de visión añade características de pantalla al estado textual de Raon-1-nano.
- Puntuación de decisiones (JEV): ordena las opciones de una decisión en función de escenarios etiquetados; el estudiante hace lo mismo a partir de texto hasheado.
- Política de navegación en interiores: propone el siguiente paso dentro de gimnasios y de la liga, o se abstiene si no reconoce el mapa.
- Clasificación de teselas de mapa: 15x9 teselas a 10 clases (cargado pero no usado para navegación en el agente actual).
- Soporte de tool calling y agentes: no disponible como capacidad del modelo; el agente completo integra estas piezas con estado del juego y reglas escritas a mano.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento o etiquetas think: no documentado en la model card.

## Casos de uso

- Estudio de destilación multi-profesor: replica o analiza el pipeline de dos profesores (EmbeddingGemma 2 y Raon-1-nano) sobre un dominio visual estrecho, usando los informes de `reports/` como referencia de validación.
- Control de interfaz en emuladores: usar `gemma_dense_poke_ui_head` para detectar el estado de menús y diálogos en fotogramas de 240x160 y decidir transiciones con reglas propias.
- Investigación en agentes de videojuego con estado y reglas: combinar la puntuación de opciones de JEV con el estado interno del juego para construir un agente híbrido aprendizaje-reglas en Rust/Candle.
- Aprendizaje de representaciones visuales eficientes: aprovechar `poke_vision_student` (874.168 parámetros) como extractor ligero de características de parches para tareas de clasificación de pantallas o prototipado rápido en CPU/GPU de consumo.
- Navegación en rutas conocidas: emplear `raon_indoor_policy` (865.159 parámetros) para reproducir rutas grabadas en los 17 mapas de entrenamiento, con abstención explícita ante mapas fuera de distribución.
- Prototipado de asignación prototípica: reutilizar `poke_bank.gdt1` y el cabezal métrico para clasificar estados textuales en 32 prototipos, útil en tareas de enrutado o categorización de prompts.
- Pruebas de infraestructura de inferencia: validar cargas de safetensors en Rust/Candle (`pp-model`, `candle_gpu.rs`) con pesos F32 pequeños y sin dependencia de `transformers`.

## Benchmarks y rendimiento

Resultados de validación publicados por el autor en los informes de entrenamiento. Son mediciones propias y deben leerse con las limitaciones indicadas en la model card.

| Modelo | Puntuación | Contexto de la medición |
|---|---|---|
| UI head | escena 0.995; recorte 0.994 | Validación con fuentes vistas en entrenamiento |
| Vision student | coseno de parche 0.747; coseno de gram 0.951 | Coincidencia a nivel de parche moderada |
| Metric head | top-1 1.000 | 96 prompts sintéticos de validación |
| Text tap student | coseno 0.9986; top-1 extremo a extremo 0.973 | Prompts sintéticos |
| Vision bridge | texto 0.965; con visión 0.958 | Añadir visión no mejoró la puntuación |
| JEV head / student | top-1 0.947 / 0.976 | 208 casos de validación; casos de recuperación 0.786 |
| Indoor policy | top-1 0.881 en mapas vistos; abstención en el 100 % de 283 muestras de mapas desconocidos | Política dependiente del mapa |
| Tile vision | top-1 0.973 | Los mismos mapas aparecen en entrenamiento y validación |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: con 21.506.487 parámetros totales en F32, los pesos ocupan aproximadamente 86 MB, más el banco de 32 prototipos de 768 dimensiones y los buffers de activación; cabe holgadamente en cualquier GPU con 1 GB o más de VRAM.
- Además de los cabezales, el tiempo de ejecución completo del agente requiere cargar Raon-1-nano como modelo de texto base; el coste dominante será el de ese modelo, no el de los cabezales.
- GPU recomendadas: cualquiera de consumo reciente (RTX 3090, RTX 4090) o profesionales (A100, H100); los cabezales en sí funcionan también en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU con 1-2 GB de VRAM, asumiendo que Raon-1-nano se ejecute aparte o en el mismo dispositivo.
- Opciones de despliegue: no hay clase de `transformers`; los cargadores están en la crate Rust `pp-model` (`candle_gpu.rs`) usando Candle. Alternativamente pueden cargarse los safetensors con `safetensors.numpy` desde Python. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qntology/pokev | Cabezales de destilación para agente de Pokémon Emerald | 21,5 M en total (nueve cabezales) | No disponible | Métricas de validación propias (ver tabla anterior) | Apache 2.0 | Hugging Face, uso con Candle |
| KRAFTON/Raon-1-nano (modelo base) | Modelo de texto pequeño usado como profesor | No disponible en la información | No disponible | No disponible | Apache 2.0 (según la model card) | Hugging Face |
| google/embeddinggemma-2 (modelo base) | Modelo de embeddings usado como profesor | No disponible en la información | No disponible | No disponible | Apache 2.0 (según la model card) | Hugging Face |

No se dispone de otros modelos comparables en la información proporcionada. La comparativa directa con agentes completos de videojuego no está disponible porque pokev no es un agente autónomo, sino un conjunto de componentes.

## Limitaciones y advertencias

- El cabezal de interfaz no generaliza a pantallas nuevas: un candidato reentrenado con imágenes fuente retenidas obtuvo 0.693 y valores cercanos a 0 en pantallas de confirmar, cancelar y tienda. La puntuación de 0.995 del cabezal publicado no mide su comportamiento en pantallas nuevas.
- La política de interiores falla fuera de mapa: candidatos reentrenados con mapas retenidos puntuaron entre 0.06 y 0.32. Solo cabe esperar funcionamiento en los 17 mapas de entrenamiento.
- JEV también degrada en mapas nuevos: un candidato reentrenado con mapas retenidos obtuvo 0.795 (estudiante 0.718).
- La comprobación en vivo no se superó: en 5 puntos de control en vivo, el estudiante de texto y Raon-1-nano eligieron el mismo prototipo en 3 de ellos. Las comprobaciones de publicación del proyecto (las siete secciones del juego, la puerta diagnóstica y esta comprobación en vivo) no se cumplen todas.
- La visión de teselas está cargada pero no se utiliza para la navegación en el agente actual.
- No existe un modelo para Pokémon Red: los pesos se entrenaron con fotogramas de Emerald de 240x160 y no son válidos en fotogramas de Red de 160x144.
- El proyecto es no oficial y no está afiliado a los propietarios de Pokémon; Pokémon es una marca registrada de sus titulares.
- Los datos de entrenamiento no se publican porque contienen imágenes del juego, lo que dificulta la reproducción completa.
- Repositorio sin descargas ni likes en el momento de la consulta; documentación y validación limitadas a los informes del autor.
- Riesgo de alucinación: no aplica como modelo generativo porque no genera texto libre; el riesgo se desplaza a errores de clasificación y a abortos o pasos inválidos en la política.

## Enlaces

- Hugging Face: https://huggingface.co/Qntology/pokev
- Modelo base KRAFTON/Raon-1-nano: https://huggingface.co/KRAFTON/Raon-1-nano
- Modelo base google/embeddinggemma-2: https://huggingface.co/google/embeddinggemma-2
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
