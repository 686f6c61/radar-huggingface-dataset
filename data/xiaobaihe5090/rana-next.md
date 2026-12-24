# Xiaobaihe5090/rana-next

## Resumen

Rana-Next Preview 2 es un modelo neuronal de deteccion de ataques (onset detection) orientado a la generacion automatica de cartas de juegos de ritmo como osu!mania, Project Sekai (PJSK) y Bandori. Lo desarrolla el usuario Xiaobaihe5090 y se distribuye en Hugging Face bajo licencia Apache 2.0. El modelo recibe caracteristicas acusticas precalculadas de una cancion (mezcla, bateria, bajo, guitarra, voces, piano, sintetizadores) junto con un mapa de tempo y un parametro de dificultad normalizado, y predice en que posicion de una rejilla de 48 ticks por negra debe colocarse cada nota.

La version Preview 2 (checkpoint R31, paso 3.000) sustituye al checkpoint R20 de Preview 1 e incorpora un modulo que construye resumenes rítmicos de 56 dimensiones a partir de las caracteristicas rapidas y del mapa de tempo, permitiendo razonar sobre cambios de seccion y patrones repetidos de la cancion completa. El modelo tiene aproximadamente 42,9 millones de parametros, un tamano de repositorio de 3,4 GB y pesos en safetensors FP32.

Su relevancia radica en la mejora medida frente a modelos previos en deteccion de notas en generos con subdivisiones complejas: en su conjunto de evaluacion propio de 40 canciones, la Exact F1 media sube de 51,20% (v2 D0 75K) a 83,80% (Preview 1) y a 84,72% (Preview 2), con mejoras especialmente marcadas en osu!mania y en subdivisiones de 12, 16, 24 y 32 notas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal en PyTorch con encoder y decoder; Preview 2 anade un modulo de resumen rítmico de 56 dimensiones. El detalle arquitectonico interno no esta disponible |
| Parametros totales | 42.905.403 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | No aplicable en el sentido de ventana de texto; procesa ventanas de hasta 1378 frames a 44100/512 Hz (caracteristicas `slow`) y 2T frames a 44100/256 Hz (caracteristicas `fast`), con 2-97 fronteras de beat en segundos |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | Apache 2.0 para codigo, configuracion y pesos R20/R31; componentes de terceros con sus propias condiciones (SW6 y Mega53 pendientes de verificar, FFmpeg con requisitos GPL) |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

La model card indica que el modelo consta de un encoder y un decoder en PyTorch, referenciados a la revision de codigo `d80a2e2c181105edbd07086ad0f1387519e6fc20`, con unos 42,9 millones de parametros. La entrada se organiza en dos vistas de caracteristicas acusticas: `slow` (forma [T, 9, 258] a 44,1 kHz/512 Hz, con hasta 1378 frames) y `fast` (forma [2T, 9, 48] a 44,1 kHz/256 Hz). Los 9 canales corresponden a mezcla, bateria, bajo, otros, voces, guitarra, piano SW, teclas Mega y sintetizador Mega. Ademas se alimenta un vector `present` de nueve booleanos que indica que vistas estan disponibles, un vector `beats` con entre 2 y 97 fronteras de beat, y un escalar `difficulty` normalizado de 0 a 1 que representa strain ritmico. La salida son tiempos de onset con probabilidad, evaluados sobre una rejilla de 48 ticks por negra (12 posiciones candidatas por beat) con umbral por defecto de 0,5.

Preview 2 (R31, paso 3.000) anade un modulo que construye resumenes de beat de 56 dimensiones combinando las caracteristicas rapidas y el mapa de tempo, con el objetivo de usar cambios de seccion y repeticiones a lo largo de toda la cancion. El checkpoint R31 realiza multiples rondas de correccion de onsets y es mas lento en inferencia que R20. No se dispone de informacion sobre el numero de tokens, composicion del dataset de entrenamiento, ni procesos de RLHF o DPO; se trata de un modelo de audio y no de un modelo de lenguaje.

## Capacidades

- Deteccion de onsets musicales sobre audio preprocesado y alineado a una rejilla de beat.
- Generacion de mapa de notas (notemap) en formato MIDI y JSON, exportable a cartas de osu!mania, PJSK y Bandori.
- Razonamiento sobre estructura global de la cancion en Preview 2 (cambios de seccion y patrones repetidos) mediante resumenes de 56 dimensiones.
- Control de densidad mediante un parametro de dificultad normalizado 0-1 que ajusta el strain rítmico.
- Manejo de subdivisiones finas: 12, 16, 24 y 32 notas por negra.
- Analisis de multiples pistas separadas (drums, bass, vocals, guitar, piano, synth y mezcla).
- Compatibilidad con mapas de tempo precalculados y reutilizacion de caches automaticos de BPM y separacion de pistas.
- Interfaz de escritorio (Windows, macOS Apple Silicon y Linux) mediante integracion con `app.py` y `rana_core`.
- API en Python para inferencia sobre ventanas de caracteristicas precalculadas (`inference.Preview`).
- No soporta generacion de texto, codigo, matematicas ni tool calling; no es un modelo conversacional.

## Casos de uso

- Generacion automatica de cartas para osu!mania: con un archivo npz de caracteristicas alineadas a tempo, el modelo predice los tiempos de las notas y los exporta a JSON/MIDI; la Exact F1 de 85,33% en osu!mania indica una calidad util como borrador inicial.
- Creacion de beatmaps para Project Sekai (PJSK): la model card reporta Exact F1 de 82,79% en cartas oficiales y 80,53% en cartas de la comunidad, adecuado para prototipado rapido antes de ajuste manual de teclas y long notes.
- Generacion de cartas para Bandori: Exact F1 de 90,23% en la evaluacion interna, lo que permite producir borradores de calidad alta para edicion posterior.
- Herramienta de escritorio para creadores de contenido: la integracion con la aplicacion Rana (arrastrar y soltar una cancion, generar con dificultad 50 y exportar a `outputs`) esta pensada para usuarios sin conocimientos tecnicos que quieran obtener un mapa inicial.
- Investigacion en deteccion de onsets: la API Python acepta ventanas de caracteristicas [T, 9, 258] y [2T, 9, 48] y devuelve probabilidades por posicion en una rejilla de 48 ticks por negra, lo que permite evaluar y comparar modelos con metricas Exact F1 en dataset propios.
- Reprocesado iterativo de una misma cancion: con la cache de BPM y separacion de pistas, cambiar la dificultad requiere entre 1,9 y 2,2 segundos en RTX 5050 8 GB, lo que permite explorar rapidamente varios niveles de densidad.
- Sistemas de analisis musical por secciones: el modulo de resumen de beat de 56 dimensiones de Preview 2 puede reutilizarse para detectar cambios de estructura o repeticiones en clasificacion musical auxiliar.

## Benchmarks y rendimiento

La model card aporta resultados de Exact F1 sobre el conjunto de regresion Current40 (40 canciones, evaluacion Eval_v2.3) con rejilla prealineada.

| Mapa de referencia | Canciones | v2 D0 75K | Preview 1 · R20 | Preview 2 · R31 |
|---|---:|---:|---:|---:|
| Bandori oficial | 8 | 88,28% | 89,49% | 90,23% |
| PJSK oficial | 8 | 78,85% | 81,86% | 82,79% |
| PJSK comunidad | 8 | 32,59% | 80,52% | 80,53% |
| osu!mania | 16 | 5,08% | 83,33% | 85,33% |
| Media equitativa de las cuatro categorias | 40 | 51,20% | 83,80% | 84,72% |

Subdivisiones combinadas (12, 16, 24 y 32 notas por negra): F1 de 18,06% en v2 D0 75K, 59,96% en Preview 1 y 63,77% en Preview 2.

Metodologia: umbral 0,5, mapeo de dificultad generic_v26 en R20/R31 y umbral 0,06 en D0 75K. La model card advierte explicitamente que estas metricas miden unicamente la posicion de los onsets y no la precision del BPM automatico ni la comodidad de teclado.

Rendimiento de inferencia reportado en Preview 1 (R20) sobre RTX 5050 8 GB: 44,9 segundos con cache vacia en una cancion de 104 segundos, 42,9 segundos en una de 118 segundos y 1,9-2,2 segundos al cambiar la dificultad reutilizando cache. No se publican datos de benchmarks para Preview 2 aparte de los anteriores.

## Requisitos de hardware

- Pesos FP32 de 42,9 millones de parametros; el repositorio completo ocupa 3,4 GB por incluir instaladores y paquetes de las tres plataformas.
- GPU probada: NVIDIA RTX 5050 8 GB con CUDA (Windows). La model card indica que NVIDIA, Linux y AMD ROCm en la instalacion inicial siguen pendientes de verificacion directa en hardware.
- Apple Silicon: la actualizacion Preview 2 se ha verificado en esta plataforma; el flujo de arranque en Windows y Linux de la nueva version no se ha probado en maquina.
- Inferencia en CPU: el ejemplo Python (`Preview(device="cpu")`) funciona, pero no se han publicado cifras de latencia en CPU.
- No hay datos publicados de VRAM pico ni de consumo para versiones cuantizadas; las opciones habituales (llama.cpp, vLLM, TGI, Ollama) no estan disponibles segun la model card, que solo documenta inferencia en PyTorch via `inference.Preview`.
- No se reportan mediciones de throughput ni de latencia especificas para Preview 2; solo se indica cualitativamente que R31 es mas lento que R20 por aplicar rondas iterativas de correccion.
- El paquete de escritorio requiere Python y FFmpeg instalados en Linux (no incluidos en el ZIP).

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Metricas reportadas | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Rana-Next Preview 2 (R31) | 42,9 M | Deteccion de onsets de audio | Exact F1 84,72% (Current40) | Apache 2.0 | Hugging Face |
| Rana-Next Preview 1 (R20) | 42,9 M | Deteccion de onsets de audio | Exact F1 83,80% (Current40) | Apache 2.0 | Hugging Face |
| v2 D0 75K (Rana-Next v2) | no disponible | Deteccion de onsets de audio | Exact F1 51,20% (Current40) | no disponible | no disponible |
| Alternativas publicas de generacion de cartas | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de las variantes del propio proyecto para comparar. No se han encontrado en la model card ni en los metadatos referencias a modelos externos comparables con metricas reportadas en el mismo conjunto.

## Limitaciones y advertencias

- Las metricas de Exact F1 se han calculado sobre una rejilla prealineada y no evalúan la precision del BPM automatico, que puede duplicarse o reducirse a la mitad en algunos temas.
- La salida es un esqueleto de onsets; el posicionamiento de teclas, long notes y sensacion de juego requieren ajuste manual posterior.
- La version Preview 2 (R31) es mas lenta que Preview 1 por las rondas iterativas de correccion; no se han publicado cifras exactas de latencia para R31.
- La licencia Apache 2.0 cubre el codigo propio, la configuracion y los pesos R20 y R31, pero la redistribucion de los pesos SW6 y Mega53 no esta verificada y FFmpeg tiene requisitos adicionales de GPL; los componentes de terceros deben revisarse en `THIRD_PARTY_NOTICES.md` antes de uso comercial.
- Los instaladores de Preview 1 para Windows y Linux incluyen codigo y modelos que no han sido probados en maquina en todos los casos: en la model card se indica que Linux, ROCm y el instalador inicial de Windows siguen pendientes de verificacion.
- No se proporcionan datos sobre sesgos del modelo, limitaciones multilingues (no aplica) ni evaluaciones independientes fuera del propio conjunto Current40.
- El modelo no acepta directamente caches W035; es necesario transformar las caracteristicas al formato de entrada documentado (`slow`, `fast`, `present`, `beats`, `difficulty`) y usar `first_bar_index` cuando corresponda.
- El repositorio no incluye datos de canciones; el ejemplo raiz solo acepta ventanas de caracteristicas precalculadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xiaobaihe5090/rana-next
- Directorio de descargas y checksums: https://huggingface.co/Xiaobaihe5090/rana-next/tree/main/downloads
- Paquete de actualizacion Preview 2 (ZIP): https://huggingface.co/Xiaobaihe5090/rana-next/resolve/main/downloads/rana-next-preview_2-addon.zip?download=true
- Checksum SHA-256 del paquete Preview 2: https://huggingface.co/Xiaobaihe5090/rana-next/resolve/main/downloads/rana-next-preview_2-addon.zip.sha256
- Paquete base Preview 1 Windows x64: https://huggingface.co/Xiaobaihe5090/rana-next/resolve/main/downloads/rana-next-preview_1-windows-x64.zip?download=true
- Paquete base Preview 1 macOS Apple Silicon: https://huggingface.co/Xiaobaihe5090/rana-next/resolve/main/downloads/rana-next-preview_1-macos-arm64.zip?download=true
- Paquete base Preview 1 Linux: https://huggingface.co/Xiaobaihe5090/rana-next/resolve/main/downloads/rana-next-preview_1-linux-source.zip?download=true
- Foro de discusiones: https://huggingface.co/Xiaobaihe5090/rana-next/discussions
