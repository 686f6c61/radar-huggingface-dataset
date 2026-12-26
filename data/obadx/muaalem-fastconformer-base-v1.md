# obadx/muaalem-fastconformer-base-v1

## Resumen

muaalem-fastconformer-base-v1 es un modelo de reconocimiento automático del habla (ASR) especializado en recitación coránica en árabe, desarrollado por el usuario obadx y publicado en Hugging Face. Se trata de un fine-tuning de una arquitectura FastConformer con atención cache-aware, orientada a inferencia en streaming, con aproximadamente 110 millones de parámetros en pesos safetensors y un repositorio de 1,0 GB que incluye también exportaciones a TFLite y LiteRT.

El modelo no es un generador de texto generalista, sino un sistema de transcripción y evaluación fonética diseñado para detectar y puntuar reglas de recitación (tajwid), como ghonna, qalqla, safeer, tafkheem o tikraar. Su relevancia actual radica en que permite ejecutar la evaluación de recitación íntegramente en el navegador o en dispositivo, sin enviar audio a servidores, gracias a las exportaciones int8 en LiteRT que acompañan al modelo.

La licencia es QML-1.0 (licencia propia del autor, etiquetada como "other" en el Hub), y el modelo está etiquetado para árabe y para el dominio del Corán. La model card está generada automáticamente por el Trainer y contiene secciones sin completar ("More information needed"), por lo que buena parte de los detalles de entrenamiento y uso previsto no están documentados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer cache-aware (encoder tipo Conformer con atención cache-aware para streaming) |
| Parámetros totales | 110.179.670 (según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (exportación LiteRT/TFLite para streaming); safetensors en precisión original |
| Idiomas soportados | árabe (etiqueta "arabic"); no se detallan más idiomas |
| Licencia | QML-1.0 (license_name: qml-1.0, license: other) |
| Formato de pesos | safetensors, TFLite/LiteRT |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura FastConformer con atención cache-aware, una variante de Conformer optimizada para inferencia en streaming: la atención cache-aware permite procesar audio por fragmentos manteniendo una caché de estados, de modo que la latencia no crece con la duración total del audio. El modelo está etiquetado con "streaming" y "litert", lo que confirma que el autor ha preparado exportaciones específicas para ejecución en dispositivo.

El fine-tuning se realizó con el Trainer de Hugging Face durante 15 épocas, con learning rate 1e-4, batch de entrenamiento de 4, batch de evaluación de 32, semilla 10, optimizador AdamW (betas 0,9 y 0,999, epsilon 1e-8) y scheduler coseno. La model card no especifica el dataset de entrenamiento (aparece como "None dataset") ni el número de tokens o horas de audio utilizadas. El modelo base sobre el que se hizo el fine-tuning tampoco está identificado en la información disponible.

## Capacidades

- Reconocimiento automático del habla en árabe, orientado específicamente a recitación coránica.
- Evaluación de reglas de tajwid: ghonna, hams o jahr, istitala, itbaq, qalqla, safeer, shidda o rakhawa, tafashie, tafkheem o taqeeq y tikraar.
- Detección de silencios (métrica Silence Per).
- Inferencia en streaming mediante atención cache-aware.
- Exportación a LiteRT/TFLite con cuantización int8 para ejecución en navegador y en dispositivo.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes; el modelo es exclusivamente de transcripción y análisis fonético.

## Casos de uso

- Evaluación de recitación coránica en aplicaciones educativas: el modelo transcribe la recitación y calcula métricas por regla de tajwid (por ejemplo, Per Qalqla o Per Ghonna), permitiendo feedback automático al estudiante sobre qué reglas aplica correctamente y cuáles no.
- Corrección de recitación en tiempo real: gracias a la atención cache-aware y al streaming, puede procesarse el audio por fragmentos y ofrecer retroalimentación mientras el usuario recita, sin esperar a que termine la grabación.
- Aplicaciones web sin servidor: la demo oficial ejecuta el modelo int8 en LiteRT íntegramente en el navegador con quran-transcript 0.12.0, de modo que el audio nunca se sube a un servidor; es adecuado para apps de privacidad estricta.
- Aplicaciones móviles o embebidas: la exportación LiteRT int8 permite desplegar la evaluación en dispositivos con recursos limitados, sin GPU dedicada ni conexión a internet.
- Investigación en fonética árabe: las métricas por regla (con valores de PER por categoría) permiten analizar errores sistemáticos de recitadores o de modelos en cada fenómeno fonético.
- Control de calidad en plataformas de contenido coránico: puede usarse para verificar automáticamente grabaciones antes de publicarlas, detectando silencios anómalos (Silence Per) o reglas mal aplicadas.
- Transcripción de audio coránico en pipelines de datos: al ser un modelo de transcripción en árabe, puede alimentar procesos de indexación o alineación de recitaciones con el texto.

## Benchmarks y rendimiento

La model card declara resultados en el conjunto de evaluación (no hay entradas en model-index más allá de la lista vacía de resultados). Los valores finales reportados son:

| Métrica | Valor |
|---|---|
| Average Per | 0,8430 |
| Loss | 0,3115 |
| Per Ghonna | 0,8932 |
| Per Hams Or Jahr | 0,9602 |
| Per Istitala | 0,8115 |
| Per Itbaq | 1,0 |
| Per Phonemes | 0,0693 |
| Per Qalqla | 0,9862 |
| Per Safeer | 0,9972 |
| Per Shidda Or Rakhawa | 0,9966 |
| Per Tafashie | 0,6659 |
| Per Tafkheem Or Taqeeq | 0,9323 |
| Per Tikraar | 0,9607 |
| Silence Per | 0,0004 |

En la tabla de evolución del entrenamiento, la Average Per oscila entre 0,8531 y 0,8929 a lo largo de las 15 épocas, con el mejor valor intermedio en la época 2,0 (0,8929) y el valor final de 0,8430. La pérdida de validación desciende hasta 0,3115. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 110 millones de parámetros, la inferencia en fp32 ronda los 0,5 GB de pesos, y en int8 aproximadamente 0,15 GB, a lo que hay que sumar el estado de la caché de streaming.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en dispositivo (LiteRT) más que para GPU de datacenter. Para inferencia con Transformers en GPU, cualquier GPU con al menos 1-2 GB de VRAM sería suficiente por el tamaño del modelo.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño de 110 millones de parámetros.
- Opciones de despliegue: Transformers (librería declarada), LiteRT/TFLite para navegador y dispositivo, y streaming mediante la atención cache-aware. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el modelo pertenece a la familia de ASR basados en FastConformer (como los modelos NeMo de NVIDIA), pero no hay cifras en la información proporcionada para establecer una comparación rigurosa de parámetros, contexto, rendimiento o licencia frente a alternativas concretas.

## Limitaciones y advertencias

- La model card está generada automáticamente y contiene secciones sin completar ("More information needed") en descripción, usos previstos, limitaciones y datos de entrenamiento; esto dificulta evaluar su comportamiento fuera del dominio coránico.
- El modelo está especializado en recitación coránica en árabe; su rendimiento en árabe conversacional o en otros idiomas no está documentado y previsiblemente será peor.
- La métrica Per Phonemes es muy baja (0,0693), lo que sugiere que la evaluación fonética a nivel de fonema es la parte más débil del sistema; conviene no confiar en esa dimensión sin validación propia.
- La licencia QML-1.0 es una licencia propia del autor ("other" en el Hub); no se detallan en la información disponible las restricciones para uso comercial, por lo que debe revisarse el archivo LICENSE antes de desplegar en producción.
- No se documenta el dataset de entrenamiento ni el modelo base, lo que limita la trazabilidad y la reproducibilidad.
- Al ser un modelo de transcripción, no genera texto libre ni razona; no debe usarse para tareas de generación o agentes.
- No hay datos publicados de sesgos, tasas de alucinación ni comportamiento con audio ruidoso o de baja calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/obadx/muaalem-fastconformer-base-v1
- Demo LiteRT en Hugging Face Spaces: https://huggingface.co/spaces/obadx/muaalem-fastconformer-base-v1-demo
- App directa del Space: https://obadx-muaalem-fastconformer-base-v1-demo.static.hf.space
- Demo en GitHub Pages: https://obadx.github.io/quran-muaalem/
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/obadx/muaalem-fastconformer-base-v1/blob/main/LICENSE
