# Tohirju/sl-linnet

## Resumen

Tohirju/sl-linnet es un modelo de síntesis de voz (text-to-speech) publicado en Hugging Face por el usuario Tohirju, construido sobre la librería Chatterbox y orientado específicamente al idioma tayiko (código ISO 639-1 `tg`). El modelo incorpora capacidades de clonación de voz, según indican sus etiquetas, y se distribuye bajo licencia MIT, lo que en principio permite uso comercial y modificación. El repositorio ocupa 3,2 GB y está marcado como de acceso restringido (gated), por lo que es necesario aceptar las condiciones en la plataforma antes de descargarlo.

La relevancia de este modelo radica en su especialización lingüística: el tayiko es un idioma de bajos recursos con escasa representación en sistemas TTS comerciales, de modo que un modelo dedicado cubre un hueco que los sistemas multilingües generalistas suelen resolver con calidad limitada. Al estar basado en Chatterbox, hereda la arquitectura y el pipeline de inferencia de esa familia, aunque no se dispone de documentación pública sobre el proceso de ajuste ni sobre los datos empleados.

El modelo no ha registrado descargas ni interacciones en el momento de redactar esta ficha, y la información publicada es mínima: no hay model card detallada, resultados de benchmarks ni especificaciones técnicas más allá de los metadatos del repositorio. Todo dato no confirmado se marca explícitamente como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Basada en Chatterbox (no se detalla la variante concreta); no disponible el detalle de capas y dimensión |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | tayiko (`tg`) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de 3,2 GB; la librería declarada es `chatterbox`) |

## Arquitectura y entrenamiento

El modelo se declara compatible con la librería Chatterbox, un framework de TTS con clonación de voz de código abierto. Esto implica que la inferencia se realiza a través de ese ecosistema, pero la información pública no especifica si se trata de un ajuste fino (fine-tuning) de un checkpoint Chatterbox preentrenado, de un modelo entrenado desde cero o de una adaptación con vocoder propio. Tampoco se detallan el número de tokens de audio de entrenamiento, la composición del corpus tayiko utilizado, ni si hubo etapas de alineación o preferencia (RLHF/DPO).

No se han publicado innovaciones técnicas específicas atribuibles a este modelo. Las capacidades de clonación de voz y el pipeline text-to-speech provienen del framework subyacente, no de contribuciones documentadas por el autor. Cualquier afirmación sobre arquitectura interna (transformer autorregresivo sobre tokens de audio, difusión, etc.) sería especulativa y no se incluye aquí.

## Capacidades

- Síntesis de voz a partir de texto en tayiko.
- Clonación de voz, según las etiquetas del repositorio (`voice-cloning`).
- Integración con el pipeline `text-to-speech` de Hugging Face y con la librería Chatterbox.
- Generación de audio de forma local una vez descargados los pesos.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni otras capacidades de texto.
- No se documentan capacidades multimodales más allá de la entrada de texto y la salida de audio.
- Cobertura multilingüe: únicamente tayiko según los metadatos; no se confirma transferencia a otros idiomas.

## Casos de uso

- **Locución de contenidos en tayiko para medios digitales**: el modelo permite generar narraciones para podcasts, vídeos o audiolibros en tayiko sin depender de hablantes nativos en cada producción, algo relevante dada la escasez de voces TTS de calidad en este idioma.
- **Accesibilidad para personas con discapacidad visual**: lectura automática de textos en tayiko (noticias, documentos administrativos, material educativo) mediante un pipeline TTS local, sin enviar contenido a servicios en la nube.
- **Preservación y digitalización de patrimonio oral**: con capacidad de clonación de voz, puede emplearse para crear voces sintéticas a partir de muestras de hablantes mayores y generar nuevos materiales didácticos en tayiko.
- **Aprendizaje de idiomas**: generación de audio de pronunciación para aplicaciones de enseñanza del tayiko, aprovechando la licencia MIT para integrarlo en productos educativos.
- **Prototipado de asistentes de voz en tayiko**: desarrolladores que necesiten un componente TTS para un asistente conversacional pueden usar el modelo como base y sustituirlo después por una versión optimizada.
- **Investigación en TTS de bajos recursos**: sirve como punto de partida para experimentos de ajuste fino, evaluación de naturalidad o comparación de técnicas de clonación en idiomas con pocos datos.
- **Generación de avisos automatizados**: sistemas de megafonía o alertas públicas en tayiko que requieran síntesis de voz bajo demanda y sin conexión a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay métricas de naturalidad (MOS), inteligibilidad (WER), similitud de hablante (SECS) ni comparaciones con otros sistemas TTS en tayiko.

## Requisitos de hardware

- **VRAM estimada**: no disponible con precisión; el repositorio ocupa 3,2 GB, por lo que una inferencia en precisión completa requeriría al menos ese orden de magnitud de memoria, pero no se confirma el desglose entre modelo y vocoder.
- **GPU recomendadas**: no disponible. Por el tamaño del repositorio, es plausible que quepa en GPUs de consumo con 8-12 GB de VRAM, pero no hay confirmación oficial.
- **GPU de consumo**: no confirmado; se recomienda probar en RTX 3060/4060 o superiores una vez aceptado el acceso.
- **Opciones de despliegue**: la librería declarada es `chatterbox`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no a TTS).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma principal | Clonación de voz | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tohirju/sl-linnet | Tayiko | Sí (según etiquetas) | MIT | Gated en Hugging Face |
| Chatterbox (base) | Multilingüe (inglés principalmente) | Sí | Según versión del proyecto | Público |
| Coqui TTS / XTTS | Multilingüe | Sí | Según versión (MPL/CPML) | Público |
| Modelos TTS comerciales (p. ej. ElevenLabs) | Multilingüe, tayiko no confirmado | Sí | Propietaria | API de pago |

No se dispone de datos de rendimiento comparativo entre estos sistemas para el idioma tayiko, por lo que la comparación se limita a licencia, disponibilidad y capacidades declaradas.

## Limitaciones y advertencias

- **Información muy escasa**: no hay model card detallada, por lo que se desconocen el corpus de entrenamiento, la calidad real y los sesgos del modelo.
- **Acceso restringido**: el repositorio es gated; es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede retrasar su uso en producción.
- **Cobertura lingüística limitada**: solo se declara tayiko; no se garantiza un comportamiento correcto con texto en otros idiomas o con mezcla de lenguas.
- **Riesgo de alucinación acústica**: como todo sistema TTS, puede generar pronunciaciones incorrectas, artefactos o prosodia antinatural en palabras poco frecuentes.
- **Clonación de voz y uso indebido**: la capacidad de clonar voces exige consentimiento explícito de los hablantes y cumplimiento de la normativa aplicable sobre deepfakes y protección de datos; la licencia MIT no exime de estas obligaciones legales.
- **Sin métricas de calidad**: no hay evaluación objetiva publicada, por lo que no se puede garantizar su idoneidad para producción sin una validación propia.
- **Licencia MIT**: permite uso comercial y modificación, pero conviene revisar las licencias de las dependencias de Chatterbox y de cualquier checkpoint base utilizado.
- **Mantenimiento incierto**: sin descargas ni comunidad registrada, el soporte y las actualizaciones futuras no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/Tohirju/sl-linnet
- Librería Chatterbox (referencia del framework declarado): no se proporciona enlace oficial en la información disponible.
