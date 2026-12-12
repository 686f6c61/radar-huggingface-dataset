# pymss-project/BS-Roformer-HyperACE-Chinese-FolkOpera

## Resumen

BS-Roformer-HyperACE-Chinese-FolkOpera es un modelo de separación de fuentes musicales (voz y acompañamiento) desarrollado por el proyecto pymss-project. Está especializado en música tradicional china e instrumentos de cuerda frotada de registro agudo (erhu, banhu, gaohu, pipa, dizi) y en el canto de ópera tradicional china (jingju, qinqiang, xiju, yueju). Se distribuye bajo licencia MIT en Hugging Face con un tamaño de repositorio de 0,6 GB y el pipeline declarado es audio-to-audio.

El modelo parte de la arquitectura BS-RoFormer (Band-Split RoFormer), un transformer con atención sobre representaciones espectrales divididas por bandas de frecuencia, e incorpora un componente denominado HyperACE (Hypergraph Adaptive Context Enhancement). Su propósito es resolver un problema concreto: en grabaciones de música tradicional china, los armónicos agudos de los instrumentos de arco se solapan con la tesitura del cantante, lo que degrada los separadores genéricos entrenados con música pop occidental.

Según la model card, el autor reporta una mejora de +2,91 dB de SDR (+3,99 dB de SI-SDR) sobre un conjunto de test de grabaciones antiguas y degradadas de ópera de Pekín, manteniendo además el rendimiento en música pop convencional (+0,05 dB de SDR). El modelo se publicó en noviembre de 2026 y, en el momento de redactar esta ficha, cuenta con 5 likes y 0 descargas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BS-RoFormer (Band-Split RoFormer) con HyperACE (Hypergraph Adaptive Context Enhancement) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | zh, en (según metadatos); el modelo opera sobre audio, no sobre texto |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de 0,6 GB; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura base es BS-RoFormer, un transformer que divide el espectrograma en bandas de frecuencia y aplica atención sobre cada banda antes de recombinarlas, lo que permite modelar dependencias armónicas de forma más eficiente que un transformer sobre el espectrograma completo. Sobre esta base, el autor añade HyperACE, un mecanismo de enriquecimiento de contexto adaptativo basado en hipergrafos, pensado para capturar relaciones de orden superior entre componentes espectrales y mejorar la discriminación entre voz y fuentes instrumentales cuando sus rangos de frecuencia se solapan.

El entrenamiento se ha orientado explícitamente a dos dominios: instrumentos tradicionales chinos de arco y cuerda pulsada, y canto de ópera tradicional china (jingju, qinqiang, xiju, yueju). La model card indica que se ha prestado atención especial a los armónicos agudos de instrumentos como gaohu, jinghu, banhu y erhu, que se solapan con la voz cantada. No se especifican en la información disponible el número de tokens o horas de audio de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de ajuste fino supervisado, RLHF o DPO (estas últimas no aplican habitualmente a tareas de separación de fuentes).

## Capacidades

- Separación de voz y acompañamiento (vocal separation) en pistas de audio musical.
- Separación de fuentes orientada a música tradicional china: erhu, banhu, gaohu, pipa, dizi y otros instrumentos.
- Separación de voz cantada en ópera tradicional china (jingju, qinqiang, xiju, yueju), incluyendo grabaciones antiguas o degradadas.
- Procesamiento de audio a audio (pipeline `audio-to-audio`), sin componente de generación de texto.
- Mantenimiento del rendimiento en música pop convencional, según los datos del autor.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible (no aplica).
- Capacidades multilingües de texto: no aplica; los metadatos declaran zh y en, pero la tarea es puramente acústica.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio generativo; la única capacidad es la separación de fuentes.

## Casos de uso

- Remasterización de archivos de ópera tradicional china: el modelo permite aislar la pista vocal de grabaciones históricas degradadas para aplicar limpieza, reducción de ruido o restauración sin arrastrar la instrumentación; la mejora reportada de +2,91 dB de SDR en este tipo de material es el argumento principal para este escenario.
- Producción de karaokes de música tradicional: al separar la voz del acompañamiento se pueden generar versiones instrumentales de temas de ópera y folk sin necesidad de volver a grabar la orquesta.
- Archivística y etnomusicología: investigadores pueden separar capas vocales e instrumentales para analizar ornamentación, tesitura o técnicas de arco en grabaciones de campo, algo difícil con separadores entrenados en pop occidental.
- Edición y mezcla en estudios de música tradicional: permite reequilibrar la mezcla de una grabación existente subiendo o bajando la voz frente a instrumentos de registro agudo que enmascaran al cantante.
- Creación de datasets de canto tradicional: la separación vocal facilita la construcción de corpus de voz cantada para entrenamiento de modelos de síntesis o de reconocimiento de canto en dominios poco representados.
- Muestreo y producción musical: productores que trabajan con fusión de música tradicional china y electrónica pueden extraer stems limpios de instrumentos o voces para reutilizarlos en nuevas composiciones.
- Evaluación comparativa de separadores: sirve como referencia especializada para medir la degradación de modelos genéricos (Demucs, MDX, BS-RoFormer estándar) en dominios no occidentales.

## Benchmarks y rendimiento

La model card reporta únicamente dos comparaciones relativas, sin tabla completa de métricas por conjunto:

| Conjunto de evaluación | Métrica | Diferencia reportada frente a la base |
|---|---|---|
| Ópera de Pekín degradada (grabaciones antiguas) | SDR | +2,91 dB |
| Ópera de Pekín degradada (grabaciones antiguas) | SI-SDR | +3,99 dB |
| Música pop convencional | SDR | +0,05 dB |

No se han publicado resultados absolutos de SDR, SI-SDR, MMLU, HumanEval ni GSM8K en la información disponible (los tres últimos no aplican a un modelo de separación de audio).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,6 GB, lo que sugiere que el modelo puede cargarse en GPUs de consumo, pero no se confirma el pico de memoria durante la inferencia.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, es plausible su ejecución en RTX 3060/4060 o superiores, pero el autor no lo especifica.
- ¿Cabe en GPU de consumo? Muy probablemente sí, dado el tamaño del checkpoint (0,6 GB), aunque no hay confirmación oficial.
- Opciones de despliegue: no se documentan en la model card. Al ser un modelo de audio, requeriría un entorno de inferencia compatible con PyTorch y el código del proyecto pymss; no se mencionan vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoría | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|
| BS-Roformer-HyperACE-Chinese-FolkOpera | Separación vocal BS-RoFormer | Música tradicional china y ópera | MIT | Hugging Face (pymss-project) |
| BS-RoFormer estándar | Separación vocal BS-RoFormer | Música pop occidental | Varía según checkpoint | Hugging Face / GitHub |
| Demucs (Meta) | Separación de fuentes (htdemucs) | Música pop, 4 stems | MIT | GitHub / PyTorch Hub |
| MDX-Net | Separación vocal (CNN/U-Net) | Música pop | Varía | Repositorios comunitarios |

No se dispone de datos de parámetros, contexto ni benchmarks comparativos directos entre estos modelos en la información proporcionada; la comparación se limita a la categoría y la especialización declarada.

## Limitaciones y advertencias

- Sesgos de dominio: el modelo está entrenado específicamente para música tradicional china y ópera; su comportamiento en otros géneros no occidentales (música andina, flamenco, raga) no está documentado y podría degradarse.
- Riesgo de artefactos: en separación de fuentes es habitual la aparición de bleed instrumental en la pista vocal y de restos vocales en el acompañamiento; el autor no publica métricas de estos artefactos.
- Alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de "invención" espectral, es decir, de reconstruir componentes que no estaban en la mezcla original.
- Limitaciones de idioma: los metadatos declaran zh y en, pero al ser un modelo acústico el concepto de idioma se refiere al material cantado; no hay información sobre su rendimiento en canto en otras lenguas.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación con atribución y sin garantías; conviene revisar si el checkpoint incorpora pesos derivados de otros modelos con licencias distintas.
- Caveats para producción: no se documentan requisitos de formato de audio (frecuencia de muestreo, canales, duración máxima), ni el código de inferencia, ni el formato de pesos; antes de desplegarlo es necesario localizar el repositorio de código del proyecto pymss.
- Madurez: 0 descargas y 5 likes en el momento de la ficha; no hay evidencia de validación independiente de las mejoras reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pymss-project/BS-Roformer-HyperACE-Chinese-FolkOpera
- Repositorio del proyecto pymss: no disponible en la información proporcionada
- Paper de BS-RoFormer: no disponible en la información proporcionada
- Paper o documentación de HyperACE: no disponible en la información proporcionada
- Demos o espacios: no disponibles en la información proporcionada
