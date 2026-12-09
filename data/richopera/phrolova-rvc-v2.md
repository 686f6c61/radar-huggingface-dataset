# Richopera/phrolova-rvc-v2

## Resumen

Phrolova RVC v2 es un modelo de conversión de voz (voice conversion) entrenado con la arquitectura RVC v2 (Retrieval-based Voice Conversion) a 40 kHz, que transforma una grabación vocal existente en el timbre del personaje Phrolova (弗洛洛) del videojuego *Wuthering Waves*, en su doblaje chino (voz de 张琦). No es un modelo de texto a voz: recibe audio de entrada y devuelve audio con la identidad vocal del personaje, manteniendo la interpretación original. Está desarrollado por el usuario Richopera y afinado sobre los pesos preentrenados oficiales de RVC v2 mediante la herramienta Applio.

El modelo se publica como un conjunto de 20 checkpoints (`.pth`, uno cada 10 épocas, de 10e a 200e) más un índice de recuperación de características (`.index`) de 473 MB con 149.767 frames, compartido por todos los checkpoints. El entrenamiento se realizó sobre 564 archivos fuente (55,8 minutos de audio seco) que dieron lugar a 1.581 segmentos tras el troceado automático, durante 200 épocas y 39.200 pasos con batch size 8.

Su relevancia es acotada y muy específica: cubre el caso de uso de *song covers* y doblaje amateur con la voz de un personaje concreto, con un flujo de trabajo bien documentado en la model card (extracción de pitch con RMVPE, características de contenido con ContentVec, ratio de búsqueda recomendado de 0,75). El repositorio ocupa 1,6 GB y acumula 40 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 (Retrieval-based Voice Conversion) con vocoder HiFi-GAN, 40 kHz |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo audio-audio, no secuencial de texto) |
| Tipos de cuantizacion | no disponible (checkpoints `.pth` en precisión de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | chino (zh) |
| Licencia | richopera-voice-model-license-v2.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.pth` (20 checkpoints) + `.index` (índice de recuperación de características) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RVC v2, un esquema de conversión de voz que desacopla el contenido lingüístico del timbre. Las características de contenido se extraen con ContentVec, el pitch se estima con RMVPE y la síntesis final la realiza un vocoder HiFi-GAN a 40 kHz. Sobre los pesos preentrenados oficiales de RVC v2 se aplicó un fine-tuning con la herramienta Applio, dando lugar a 20 checkpoints intermedios (de 10e a 200e) que comparten un único índice de recuperación con 149.767 frames. El índice permite al modelo recuperar características del timbre objetivo durante la inferencia, lo que en la práctica condiciona la fidelidad del resultado.

El entrenamiento se ejecutó el 18 de septiembre de 2026 durante aproximadamente 3 horas y 46 minutos en una NVIDIA RTX 4090 (24 GB) sobre UCloud (AMD EPYC de 16 vCPUs, 62 GB de RAM), con 200 épocas, 39.200 pasos y batch size 8, alcanzando un `loss_gen` final de 29,838. El dataset se compuso de voces secas de alta calidad recopiladas por jugadores y material de Wuthering Waves Pioneer Radio, cubriendo diálogo de historia, líneas de combate y líneas de perfil del personaje: 564 archivos fuente, 55,8 minutos y 1.581 segmentos tras el troceado automático. Antes del entrenamiento solo se aplicó una comprobación rutinaria de reverberación, sin un pipeline de limpieza más agresivo.

## Capacidades

- Conversión de voz cantada (*singing voice conversion*): transforma una pista vocal aislada en el timbre de Phrolova manteniendo melodía, ritmo y expresividad de la interpretación original.
- Conversión de voz hablada: aplica el mismo timbre a diálogo y narración, no solo a canto.
- Extracción de pitch robusta mediante RMVPE, adecuada para voces con vibrato y rangos amplios.
- Recuperación de características por índice (`.index`) para reforzar la similitud tímbrica con el personaje.
- Control de tono por semitonos (de −7 a +7 en los ejemplos documentados), lo que permite adaptar voces masculinas y femeninas al registro objetivo.
- Ajuste fino del *Search Feature Ratio* (0,50–0,75) para equilibrar fidelidad y naturalidad.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente audio-a-audio.
- No soporta texto como entrada ni genera habla a partir de texto (para eso el autor publica un modelo GPT-SoVITS aparte).
- Capacidad multilingüe: no disponible; el modelo está etiquetado únicamente para chino y el timbre está ligado al doblaje chino del personaje.

## Casos de uso

- **Song covers con voz de personaje**: se extrae la pista vocal aislada con UVR o MSST, se ajusta el pitch en semitonos según el registro del intérprete original y se ejecuta la conversión con el checkpoint 200e o 150e. Es el caso de uso principal documentado por el autor y el que mejores resultados produce.
- **Doblaje amateur de fan projects**: para mods, vídeos o cortometrajes de *Wuthering Waves*, se convierte el diálogo de un actor de voz a la voz de Phrolova manteniendo la sincronización y la interpretación original, sin necesidad de regrabar.
- **Producción de contenido para redes**: creadores que publican clips o parodias con la voz del personaje pueden procesar voces propias o libres de derechos y publicar el resultado, siempre que la licencia lo permita.
- **Prototipado rápido de personajes**: estudios pequeños o equipos de modding pueden evaluar cómo suena un personaje concreto antes de contratar una grabación real, usando el modelo como referencia de timbre.
- **Investigación en conversión de voz**: el conjunto de 20 checkpoints intermedios con un índice compartido permite estudiar el efecto de la época de entrenamiento en la calidad tímbrica y en la estabilidad del pitch, comparando 100e, 120e, 150e y 200e sobre la misma entrada.
- **Restauración estilística de grabaciones**: aplicar el timbre del personaje a grabaciones habladas antiguas o de baja calidad una vez aislada la voz, útil en proyectos de archivo o divulgación con fines creativos.
- **Generación de datasets sintéticos de voz**: producir variantes de una misma interpretación con distintos timbres para aumentar la diversidad de corpus de entrenamiento en tareas de reconocimiento o separación de fuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas (MOS, similitud de hablante, F0 RMSE) ni comparaciones numéricas con otros modelos; solo referencias cualitativas y ejemplos de audio con ajustes de pitch probados a oído.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita. Los checkpoints pesan unos 55 MB cada uno y el índice 473 MB, por lo que el modelo completo cabe holgadamente en GPUs de consumo; el cuello de botella real es el pipeline de Applio (ContentVec, RMVPE y HiFi-GAN), no el checkpoint en sí.
- **GPU recomendadas**: el autor entrenó en una RTX 4090 (24 GB); para inferencia basta con GPUs consumer de gama media-alta (RTX 3060 12 GB, RTX 4060, RTX 4070) y es viable incluso en CPU con tiempos mayores.
- **Cabe en GPU de consumo**: sí, con margen amplio; no se documentan requisitos mínimos oficiales.
- **Opciones de despliegue**: Applio (WebUI oficial recomendada por el autor, con carpeta `logs/Phrolova/`), y en general el ecosistema RVC (scripts de inferencia por línea de comandos). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- **Latencia y throughput**: no disponibles. La conversión de una canción completa requiere extracción previa del stem vocal y procesado por tramos con *Split Audio* activado; el entrenamiento completo llevó 3 h 46 min en RTX 4090, dato que no equivale a latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Arquitectura | Contexto / muestreo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Richopera/phrolova-rvc-v2 | Conversión de voz (audio-a-audio) | RVC v2 + HiFi-GAN, 40 kHz | No aplica; 20 checkpoints + índice de 149.767 frames | richopera-voice-model-license-v2.0 | Hugging Face, 40 descargas |
| Richopera/Phrolova-zh-gpt-sovits-v2proplus | Texto a voz (TTS) | GPT-SoVITS v2 Pro Plus | No disponible | No disponible | Hugging Face (mismo autor) |
| IAHispano/Applio (modelo base) | Framework / pesos preentrenados RVC | RVC v2 | No aplica | No disponible | Hugging Face / GitHub |
| RVC v2 preentrenado oficial | Conversión de voz genérica | RVC v2 + HiFi-GAN | No aplica | No disponible | Repositorios del proyecto RVC |

La comparación directa con otros modelos de conversión de voz de personaje no está disponible en la información proporcionada; las alternativas más cercanas son el modelo TTS del mismo autor (que resuelve una tarea distinta, texto a voz) y los pesos preentrenados sobre los que se afinó.

## Limitaciones y advertencias

- **Requiere voces secas y aisladas**: la presencia de acompañamiento o reverberación introduce ruido evidente y distorsiona el timbre objetivo; es imprescindible separar el stem vocal antes de la conversión.
- **El checkpoint final no es necesariamente el mejor**: el autor recomienda comparar 200e con 150e y, si ninguno convence, probar 100e o 120e; el resultado depende de la canción y del registro.
- **Sensibilidad al pitch**: un desplazamiento inadecuado en semitonos produce notas graves apagadas o agudas tensas; los valores de la tabla del autor son puntos de partida, no presets.
- **Riesgo de artefactos y alucinación tímbrica**: al ser un modelo de conversión, puede generar inestabilidad en voces muy alejadas del dominio de entrenamiento (55,8 minutos de audio del personaje), con pérdida de naturalidad o "voz creaky" en registros extremos.
- **Idioma limitado**: etiquetado solo para chino; no hay evidencia de buen comportamiento en otros idiomas ni en acentos no nativos.
- **Licencia restrictiva y no estándar**: `richopera-voice-model-license-v2.0` (etiquetada como `other`), con términos que deben revisarse en `LICENSE.md` antes de cualquier uso comercial; no es una licencia open source reconocida.
- **Derechos sobre el personaje y la voz**: el timbre deriva de un personaje de *Wuthering Waves* (Kuro Games) y de la actuación de una actriz de voz real; el uso comercial o la distribución pública pueden infringir derechos de propiedad intelectual o de imagen, con independencia de la licencia del modelo.
- **Trazabilidad limitada**: el repositorio tiene 40 descargas y 0 likes, sin métricas objetivas publicadas; la calidad se documenta solo mediante ejemplos de audio subjetivos.
- **Fecha de creación inusual**: la model card indica entrenamiento en septiembre de 2026 y el repositorio figura creado en noviembre de 2026; conviene verificar la vigencia y el estado del proyecto antes de integrarlo en producción.
- **Sin soporte para texto**: no sustituye a un TTS; para generar habla desde texto hay que usar el modelo GPT-SoVITS del mismo autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Richopera/phrolova-rvc-v2
- Modelo TTS del mismo autor (GPT-SoVITS): https://huggingface.co/Richopera/Phrolova-zh-gpt-sovits-v2proplus
- Modelo base (Applio): https://huggingface.co/IAHispano/Applio
- Repositorio de Applio: https://github.com/IAHispano/Applio
- Dataset de voz: https://huggingface.co/datasets/Richopera/Phrolova-zh-voice
- Wuthering Waves (Kuro Games): https://wutheringwaves.kurogames.com/en/main/
- Ejemplo de audio con acompañamiento (Tsai Chin, pitch 0): https://img.imgbed.dev/file/1795238404857_CaiQin_GeiDianYingRenDeQingShu_Phrolova_0_automix.m4a
- Ejemplo de audio con acompañamiento (Mao Buyi, pitch +7): https://img.imgbed.dev/file/1795238404031_MaoBuyi_YiHunYiSu_Phrolova__7.m4a
- Ejemplo de vocal aislada (City of Stars, pitch −1): https://img.imgbed.dev/file/1795238344149_CityOfStars_Humming_-1_1m22-1m47.m4a
- Ejemplo de vocal aislada (Vae Xu, pitch +1): https://img.imgbed.dev/file/1795238359647_XuSong_QianchengSijin__1_200e_0m21-1m30.m4a
- Ejemplo de vocal aislada (Khalil Fong, pitch +6): https://img.imgbed.dev/file/1795238351113_FangDatong__6_0m30-1m09.m4a
