# zenlm/zen3-tts-custom-voice

## Resumen

Zen3 TTS Custom Voice (`zenlm/zen3-tts-custom-voice`) es un modelo de síntesis de voz a partir de texto (text-to-speech) con adaptación a voces personalizadas, publicado como pesos abiertos por Zen LM, proyecto co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation. El pipeline declarado en el Hub es `text-to-speech`, la librería de referencia es `transformers` y el checkpoint se empaqueta con la arquitectura `qwen3_tts`, según los metadatos del repositorio.

El modelo suma 1.916.676.352 parámetros de pesos completos (aproximadamente 1,92 mil millones) y un repositorio de 4,5 GB en formato safetensors. Soporta inglés y chino (`en`, `zh`) y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones de atribución más allá de las obligatorias de dicha licencia. La model card lo etiqueta con las capacidades de clonación de voz y síntesis zero-shot, y menciona una frecuencia de muestreo de 12 kHz en las etiquetas del repositorio.

Es relevante porque los modelos TTS open-weight con clonación zero-shot y 1,9B de parámetros son todavía escasos en el ecosistema Apache-2.0: permiten desplegar síntesis de voz personalizada en infraestructura propia sin depender de APIs propietarias. Ahora bien, la propia model card lo clasifica como checkpoint "legacy / archival o utility" dentro del catálogo Zen LM y advierte de que no está certificado por `hanzo-gate` como flagship de generación de texto; para texto y coding recomienda `zenlm/zen7-35b-a3b` y `zenlm/zen6-nano`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_tts` (pipeline text-to-speech, libreria `transformers`) |
| Parametros totales | 1.916.676.352 (~1,92 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 4,5 GB) |

## Arquitectura y entrenamiento

La model card es muy escueta en este apartado. Lo único que se puede afirmar con certeza es que el checkpoint declara la arquitectura `qwen3_tts` en los metadatos del Hub, que se carga mediante `transformers` y que pertenece a la "Zen LM audio suite". No se detalla la configuración interna (número de capas, dimensión de los estados ocultos, tipo de tokenizador acústico o codec de audio), ni el número de tokens de entrenamiento, ni la composición del dataset, ni si se aplicó RLHF, DPO o algún tipo de ajuste por preferencias.

Tampoco hay información sobre innovaciones técnicas concretas más allá de las etiquetas del repositorio: síntesis zero-shot, clonación de voz y una etiqueta `12hz`. Esta última es consistente con un codec acústico o un frame rate de 12 Hz, pero el autor no lo documenta explícitamente, por lo que no se puede confirmar su significado exacto. No hay datos sobre soporte de decodificación especulativa, atención lineal ni mecanismos híbridos. Todo lo relativo a entrenamiento debe considerarse **no disponible**.

## Capacidades

- Síntesis de voz a partir de texto (text-to-speech) en inglés y chino.
- Clonación de voz zero-shot: la etiqueta `zero-shot` y `voice-cloning` indican adaptación a una voz nueva sin reentrenamiento, aunque la model card no describe el procedimiento ni los requisitos de audio de referencia.
- Adaptación a voz personalizada (custom voice), según el nombre del checkpoint y el pipeline declarado.
- Etiqueta `12hz` asociada al componente de audio (frecuencia de muestreo o frame rate del codec; no confirmado).
- Compatibilidad con endpoints del Hub (`endpoints_compatible` en los tags).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio de entrada ni agentes. El modelo no es un generador de texto general pese a aparecer etiquetado con `text-generation` en los tags del Hub.

## Casos de uso

- **Locución de contenido en inglés y chino**: generación de narraciones para vídeo, pódcast o audiolibros con una voz propia clonada a partir de una muestra de referencia, usando el modo zero-shot que declara el checkpoint.
- **Atención al cliente con voz de marca**: síntesis de respuestas de un asistente en inglés o chino con la voz corporativa; el modelo (1,92B parámetros) cabe en una GPU de consumo en cuantización de 16 bits, lo que permite desplegarlo on-premise sin enviar audio a terceros.
- **Doblaje y localización**: producción de pistas de voz en chino o inglés manteniendo timbre consistente entre episodios o secciones mediante la adaptación a voz personalizada.
- **Accesibilidad**: lectura de contenidos escritos (documentación, artículos, notificaciones) a audio para usuarios con discapacidad visual o para consumo en movilidad, con licencia Apache-2.0 que facilita su integración en producto.
- **Generación de datasets sintéticos de audio**: creación de corpus de voz en inglés y chino para entrenar sistemas ASR o para pruebas de integración de pipelines de voz, sin restricciones comerciales derivadas de la licencia.
- **Prototipado de interfaces de voz**: validación temprana de UX conversacional en inglés y chino antes de contratar un proveedor TTS propietario, dado que el peso de 4,5 GB permite descarga e instalación rápidas.
- **Síntesis personalizada para creadores**: un creador puede clonar su propia voz para generar variantes de un guion con `snapshot_download` y `transformers`, sin cuota por carácter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas de calidad de audio (MOS, WER del ASR back-transcription, similitud de hablante) ni comparativas numéricas con otros sistemas TTS.

## Requisitos de hardware

- **VRAM estimada en fp16/bf16**: alrededor de 4 GB solo para los pesos (1,92B × 2 bytes), más overhead de activaciones y del codec de audio; se estima un rango de 5 a 7 GB en inferencia.
- **VRAM en cuantización de 8 bits**: aproximadamente 2 a 3 GB para los pesos, más overhead.
- **Cabe en GPU de consumo**: sí, en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti/3070, RTX 4060 Ti 16 GB, RTX 4090). En 6 GB puede requerir cuantización.
- **GPU recomendadas para producción**: L4, A10G, A100 40 GB o H100 para servir múltiples peticiones concurrentes; L40S para cargas de voz con latencia baja.
- **Opciones de despliegue**: `transformers` (vía de referencia documentada en la model card), Hub Inference Endpoints (`endpoints_compatible`); vLLM, llama.cpp, Ollama y TGI no están confirmados para este checkpoint TTS.
- **Latencia y throughput**: no disponibles. No se publican mediciones de tiempo real ni de RTF (real-time factor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Zen3 TTS Custom Voice (`zenlm/zen3-tts-custom-voice`) | 1,92 B | no disponible | en, zh | Apache-2.0 | Clonación zero-shot, checkpoint legacy según su propia model card |
| XTTS v2 (Coqui) | ~0,8 B | no disponible | multilingüe (17 idiomas) | Coqui Public Model License | Clonación zero-shot; licencia no tan permisiva como Apache-2.0 |
| Bark (Suno) | ~1,6 B | no disponible | multilingüe | MIT | TTS generativo con efectos de audio; sin clonación de voz formal |
| Qwen3-TTS (familia base) | no disponible | no disponible | zh, en | no disponible | Zen3 TTS declara arquitectura `qwen3_tts`; datos exactos no disponibles |

Los datos de los modelos alternativos reflejan únicamente información ampliamente conocida; no hay cifras de rendimiento comparativas publicadas para Zen3 TTS Custom Voice en la información disponible.

## Limitaciones y advertencias

- **Modelo legacy**: la model card lo describe como "legacy / archival o utility checkpoint" y explícitamente no certificado por `hanzo-gate`; el propio autor redirige a `zenlm/zen7-35b-a3b` y `zenlm/zen6-nano` para texto y agentes.
- **Cobertura de idiomas limitada**: solo inglés y chino; no hay soporte documentado de castellano ni de otros idiomas.
- **Documentación insuficiente**: no se publican datos de entrenamiento, contexto, cuantizaciones, benchmarks ni requisitos de audio de referencia para la clonación, lo que dificulta la evaluación técnica previa.
- **Riesgo de alucinación y artefactos en audio**: los sistemas TTS generativos pueden introducir pronunciaciones incorrectas, entonación anómala o artefactos en segmentos largos; no hay métricas de calidad publicadas que cuantifiquen este riesgo.
- **Sesgos**: no se documenta la composición del dataset ni la distribución de voces; cabe esperar sesgos de acento, género y timbre propios del corpus de entrenamiento.
- **Riesgo legal de clonación de voz**: la licencia Apache-2.0 cubre el uso del software, pero la clonación de voces de terceros sin consentimiento puede infringir derechos de imagen o normas de deepfake en numerosas jurisdicciones; no se especifican salvaguardas técnicas en la model card.
- **Uso comercial**: permitido por Apache-2.0; conviene revisar los ficheros `LICENSE` y `NOTICE` del repositorio por si añaden atribuciones adicionales.
- **Popularidad y mantenimiento**: 55 descargas y 1 like; el checkpoint se actualizó el 2026-12-25 con creación el 2026-05-30. No hay garantía de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen3-tts-custom-voice
- Zen LM: https://zenlm.org
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Checkpoint flagship recomendado (texto/coding): https://huggingface.co/zenlm/zen7-35b-a3b
- Checkpoint flagship recomendado (nano): https://huggingface.co/zenlm/zen6-nano
- Perfil profesional del CEO (referencia en la model card): https://www.linkedin.com/in/antje-worring/
- Perfil profesional del CTO fundador (referencia en la model card): https://www.linkedin.com/in/zeekay/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
