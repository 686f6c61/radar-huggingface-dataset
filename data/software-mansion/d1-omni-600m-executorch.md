# software-mansion/d1-omni-600M-ExecuTorch

## Resumen

d1-omni-600M-ExecuTorch es la exportación a ExecuTorch del modelo multimodal LiquidAI/d1-omni-600M, realizada por Software Mansion para su uso dentro de la librería React Native ExecuTorch. El modelo original es un "decision backbone" de 600 millones de parámetros de Liquid AI, pensado para clasificación zero-shot: puntúa una opción, una pregunta de sí o no o una escala ordenada sobre texto, imagen o audio. Esta exportación elimina la dependencia de servidores y permite ejecutar la inferencia completamente en dispositivo (Android e iOS).

La relevancia de esta ficha reside en que convierte un modelo de decisión multimodal en un artefacto desplegable en móvil con dos backends distintos: XNNPACK (8da8w, multiplataforma) y MLX (int8, exclusivo de iOS 18 o superior con Core ML para visión). Al tratarse de una conversión y cuantización de un checkpoint ajeno, la licencia aplicable es la LFM Open License v1.0 del modelo original, con las condiciones de uso comercial de su sección 5.

El repositorio ocupa 2,0 GB e incluye los programas `.pte`, los ficheros `config.json` de cada backend y un `tokenizer.json` compartido de 4,73 MB. No se publican datos de idiomas soportados ni resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/d1-omni-600M; "decision backbone" multimodal) |
| Parametros totales | 600M (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (variante MLX/Core ML) y 8da8w (variante XNNPACK) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0), con condiciones de uso comercial en la sección 5 |
| Formato de pesos | ExecuTorch `.pte` (programas precompilados) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base LiquidAI/d1-omni-600M en la información proporcionada. La model card de esta exportación describe únicamente el proceso de conversión: Software Mansion transformó el checkpoint original de Liquid AI (commit `02b55d7076f15129e59ab3f94783f32c4b088674`) a ExecuTorch y cuantizó los pesos para cada backend, manteniendo el tokenizador sin cambios.

La innovación técnica destacable de esta exportación es la división por backends según la plataforma: la variante XNNPACK (8da8w) se ejecuta en Android e iOS, mientras que la variante MLX (int8) requiere un dispositivo iOS físico con iOS 18 o superior y combina tres motores distintos: MLX para el backbone de decisión, Core ML para visión y XNNPACK para audio. Para peticiones repetidas de longitud variable se recomienda un runtime MLX con caché de búfer acotada; se probó la configuración de 256 MiB en un iPhone SE (3.ª generación).

## Capacidades

- Clasificación zero-shot: puntúa una opción, una pregunta de sí o no o una escala ordenada.
- Entradas multimodales: texto, imagen y audio mono de 16 kHz de hasta 30 segundos.
- Ejecución en dispositivo mediante el runtime ExecuTorch v1.6.0.
- Integración con React Native ExecuTorch mediante las constantes del registro de modelos de la librería.
- Soporte de dos backends con precisión distinta (XNNPACK 8da8w y MLX int8).
- No se documentan capacidades de generación de texto libre, tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Clasificación de contenido en móvil sin conexión: el modelo puntúa una etiqueta o una pregunta de sí o no sobre texto directamente en el dispositivo, lo que permite filtrar o moderar contenido sin enviar datos a un servidor.
- Verificación visual en aplicaciones de cámara: con la variante MLX (Core ML para visión) se puede evaluar una imagen frente a una pregunta binaria o una escala ordenada, por ejemplo para comprobar si una foto cumple un criterio de calidad.
- Análisis de audio corto en el dispositivo: la entrada de audio mono de 16 kHz de hasta 30 segundos permite clasificar fragmentos de voz o sonido (detección de eventos, verificación de consignas) localmente.
- Enrutado de decisiones en asistentes móviles: el modelo actúa como "decision backbone" para elegir entre opciones discretas antes de invocar otras herramientas o flujos de la aplicación.
- Encuestas y escalas de valoración: la puntuación de una escala ordenada sirve para convertir respuestas de usuario o comentarios en una valoración numérica dentro de una app React Native.
- Evaluación de calidad en pipelines de datos: en un entorno de escritorio con ExecuTorch se puede usar el mismo artefacto para etiquetar lotes de texto o imagen con criterios predefinidos de forma reproducible.
- Prototipado multiplataforma: la variante XNNPACK permite compartir un único artefacto entre Android e iOS, útil para validar un caso de uso antes de decidir el backend definitivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el programa XNNPACK ocupa 1,2 GB y el programa MLX 829 MB en disco; el consumo en ejecución no se detalla en la información disponible.
- GPU recomendadas: no aplica en el sentido habitual; el despliegue es en dispositivo móvil. La variante MLX requiere un dispositivo iOS físico con iOS 18 o superior y usa Core ML para visión.
- Compatibilidad con GPU de consumo: no procede; los artefactos están orientados a Android e iOS.
- Opciones de despliegue: runtime ExecuTorch v1.6.0 y la librería React Native ExecuTorch (`react-native-executorch` en npm). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo indica que se probó una caché de búfer MLX de 256 MiB en un iPhone SE (3.ª generación) para peticiones repetidas de longitud variable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Despliegue en dispositivo |
|---|---|---|---|---|---|
| d1-omni-600M-ExecuTorch (esta ficha) | 600M | no disponible | texto, imagen, audio (30 s) | LFM Open License v1.0 | ExecuTorch, Android e iOS |
| LiquidAI/d1-omni-600M (modelo base) | 600M | no disponible | texto, imagen, audio | LFM Open License v1.0 | no disponible en la información |
| Alternativas de clasificación zero-shot en móvil | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base del que deriva esta exportación.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser una conversión del modelo base, hereda los sesgos de LiquidAI/d1-omni-600M.
- Riesgo de alucinación: el modelo es un clasificador de decisión, no un generador; el riesgo se traslada a puntuaciones mal calibradas en entradas fuera de distribución.
- Limitaciones de contexto e idioma: no se publican ni la longitud de contexto ni los idiomas soportados. El audio está limitado a 30 segundos mono a 16 kHz.
- Restricciones de licencia: se aplica la LFM Open License v1.0, incluida la sección 5 sobre condiciones de uso comercial; es necesario revisar el fichero `LICENSE` antes de un despliegue comercial.
- Compatibilidad de runtime: los ficheros están publicados para ExecuTorch v1.6.0 y no hay garantía de compatibilidad hacia delante; un runtime anterior puede fallar al cargarlos.
- Backend MLX: requiere dispositivo iOS físico con iOS 18 o superior y un runtime MLX con caché de búfer acotada para peticiones repetidas de longitud variable.
- Aviso de modificación: Software Mansion convirtió y cuantizó los pesos del checkpoint original; el tokenizador no se modificó.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica un artefacto recién publicado y sin validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/software-mansion/d1-omni-600M-ExecuTorch
- Modelo base: https://huggingface.co/LiquidAI/d1-omni-600M
- Checkpoint original (commit): https://huggingface.co/LiquidAI/d1-omni-600M/tree/02b55d7076f15129e59ab3f94783f32c4b088674
- Librería React Native ExecuTorch en npm: https://www.npmjs.com/package/react-native-executorch
- Documentación de descarga de modelos: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
- Pull request sobre la caché de 256 MiB en MLX: https://github.com/software-mansion/react-native-executorch/pull/1718
