# tencent/WeMM-Video-35BA3B-GGUF

## Resumen

WeMM-Video-35B-A3B es un modelo multimodal de comprensión audiovisual conjunta desarrollado por Tencent, publicado originalmente en formato nativo (safetensors) y distribuido aquí como bundle cuantizado GGUF Q4_K_M para su uso con el runtime nativo de WeMM. El modelo acepta texto, imágenes, audio y vídeo como entradas y genera respuestas de texto, con un enfoque explícito en el razonamiento sobre vídeo con banda sonora original (audio-visual). Es un modelo bilingüe chino-inglés.

La nomenclatura "35B-A3B" indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 35 mil millones de parámetros totales y unos 3 mil millones de parámetros activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de tamaño equivalente. El bundle GGUF separa el modelo de lenguaje (`language.gguf`, 22,61 GiB), el codificador visual y su proyector (`mmproj.gguf`, 0,84 GiB) y el codificador de audio y su proyector (`audio.gguf`, 1,99 GiB), y requiere mantener las tres piezas en la misma revisión del Hub.

La relevancia actual del modelo radica en su carácter omni-modal abierto: combina comprensión de vídeo, audio, imagen y texto en un único modelo con licencia Apache 2.0, algo poco habitual en la categoría de modelos de vídeo de gran tamaño. No obstante, el despliegue está atado al runtime nativo de Tencent, no a los motores GGUF convencionales como llama.cpp u Ollama, lo que condiciona su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal con codificador visual y codificador de audio; tag `wemm_qwen3_5_moe` |
| Parametros totales | 35B (denominación del modelo); el repositorio safetensors declara 1.070.382.088 parámetros en el fichero inspeccionado |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (tensores de atención y de entrada/salida seleccionados en BF16) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 (componentes de terceros sujetos a sus términos originales) |
| Formato de pesos | GGUF (`language.gguf`, `mmproj.gguf`, `audio.gguf`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) con unos 35B parámetros totales y aproximadamente 3B activos por token, según la denominación "35B-A3B". La entrada multimodal se procesa mediante dos torres separadas: un codificador visual con su proyector (`mmproj.gguf`) y un codificador de audio con su proyector (`audio.gguf`), cuyas representaciones se inyectan en el modelo de lenguaje. El tag `wemm_qwen3_5_moe` sugiere una base derivada de la familia Qwen3.5 en su variante MoE, aunque la model card no detalla la composición exacta.

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card menciona un informe técnico (arXiv:2611.26409) con los detalles, pero no reproduce su contenido. El bundle cuantizado preserva en BF16 tensores seleccionados de atención y de entrada/salida para limitar la degradación de calidad, según el manifiesto y el fichero de alcance de precisión incluidos en el repositorio.

## Capacidades

- Comprensión de vídeo: procesa fotogramas de vídeo (parámetro `--video`, con control de `--max-frames`) para describir escenas y eventos.
- Comprensión audio-visual conjunta: procesa fotogramas y la banda sonora original de forma simultánea (`--video-audio`) para describir la escena y resumir o transcribir el habla.
- Comprensión de audio: transcripción y análisis de grabaciones de voz (`--audio`).
- Comprensión de imágenes: descripción y análisis de contenido visual (`--image`).
- Procesamiento de texto: peticiones solo de texto, incluyendo razonamiento aritmético simple y tareas generales.
- Modo "thinking": la model card distingue modos Thinking e Instruct, con parámetros de muestreo recomendados distintos por modalidad.
- Bilingüe chino-inglés.
- No se documenta en la información disponible soporte de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Análisis de reuniones y actas: dado un vídeo con audio, el modelo puede describir la escena y resumir el habla de la grabación, lo que permite generar resúmenes de reuniones a partir de la fuente audiovisual completa.
- Accesibilidad y subtitulado enriquecido: combinando `--video-audio` con la transcripción del habla y la descripción de lo que ocurre en pantalla, se pueden producir descripciones audiovisuales para contenido en inglés o chino.
- Moderación y revisión de contenido en vídeo: el modelo puede describir qué sucede en fotogramas muestreados (`--max-frames`) y resumir el audio asociado, útil para triaje previo de material audiovisual a gran escala.
- Transcripción y análisis de notas de voz o grabaciones: el modo `--audio` permite transcribir discursos en inglés o chino y responder preguntas sobre el contenido, por ejemplo en atención al cliente telefónica.
- Descripción de imágenes para catalogación: con `--image`, el modelo genera descripciones de contenido visual, aplicable a etiquetado de archivos fotográficos o generación de metadatos.
- Razonamiento sobre contenido multimedia en investigación: el modo Thinking con parámetros de muestreo específicos permite plantear preguntas de razonamiento (por ejemplo, cálculos temporales) sobre texto, imagen o vídeo, adecuado para prototipos de análisis documental.
- Procesamiento local en CPU: el runtime nativo de WeMM incluye una instalación para CPU (`native/install-cpu`), lo que permite desplegar el bundle en entornos sin GPU para pruebas o volúmenes bajos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la sección de evaluación del modelo base (`tencent/WeMM-Video-35BA3B`) y al informe técnico (arXiv:2611.26409), pero no reproduce cifras en este repositorio.

## Requisitos de hardware

- Tamaño del bundle: 27,3 GB en total (22,61 GiB de modelo de lenguaje + 0,84 GiB de codificador visual + 1,99 GiB de codificador de audio).
- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, el conjunto de pesos Q4_K_M ronda los 25,4 GiB, por lo que se requiere al menos una GPU con 24 GB de VRAM para cargar todo en memoria, y más margen para contexto y caché KV.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, encajan A100 (40/80 GB), H100 y, en el límite, RTX 4090 (24 GB) con riesgo de desbordamiento a memoria del sistema.
- El runtime nativo documenta soporte de descarga a CUDA (`CUDA offload`) y una instalación solo CPU.
- Opciones de despliegue: exclusivamente el runtime nativo de WeMM (`native/run_hf.py`). No se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Video-35B-A3B (este) | 35B totales / ~3B activos | No disponible | Texto, imagen, audio, vídeo | Apache 2.0 | GGUF para runtime nativo |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos verificables sobre modelos comparables de la misma categoría (vídeo omni-modal de gran tamaño) para establecer una comparación rigurosa de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se documenta soporte de castellano ni de otras lenguas.
- Riesgo de alucinación inherente a modelos generativos multimodales; la model card no cuantifica tasas de error.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- El despliegue está atado al runtime nativo de WeMM; no hay soporte documentado para motores GGUF estándar, lo que limita la portabilidad y las herramientas de producción habituales.
- El repositorio safetensors declara 1.070.382.088 parámetros en el fichero inspeccionado, cifra muy inferior a los 35B de la denominación; conviene verificar la integridad y correspondencia del bundle antes de usarlo en producción.
- La licencia Apache 2.0 cubre el modelo, pero los componentes de terceros mantienen sus términos originales; revisar la atribución en el repositorio GitHub antes de uso comercial.
- Los parámetros de muestreo recomendados requieren un runtime que exponga controles de muestreo; el runner rápido usa la decodificación integrada, lo que puede alterar la calidad respecto a la configuración recomendada.
- Es necesario mantener las tres piezas GGUF (`language`, `mmproj`, `audio`) en la misma revisión del Hub; mezclar revisiones puede romper la inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tencent/WeMM-Video-35BA3B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Video-35BA3B
- Colección WeMM-Video en Hugging Face: https://huggingface.co/collections/tencent/wemm-video
- Informe técnico (arXiv): https://arxiv.org/abs/2611.26409
- Página del paper en Hugging Face: https://huggingface.co/papers/2611.26409
- Repositorio GitHub: https://github.com/Tencent/WeMM-Video
- Guía del runtime nativo: https://github.com/Tencent/WeMM-Video/blob/main/native/README.md
- Colección en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Video
