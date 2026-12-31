# tiny-random/llada3.0-live

## Resumen

`tiny-random/llada3.0-live` es un checkpoint mínimo de depuración y pruebas derivado de `inclusionAI/LLaDA3.0-Live`, un modelo multimodal de voz en tiempo real (audio-text-to-text) de tipo dúplex. Lo publica la cuenta `tiny-random` y su función no es la inferencia real, sino validar pipelines, protocolos y código de carga con un modelo de pesos aleatorios y tamaño reducido.

El modelo conserva la topología completa del original (backbone Thinker híbrido KDA/MLA con MoE, encoder de audio, Talker con MTP temporal y decoder Code2Wav) pero con anchuras ocultas mínimas: hidden 8 en el Thinker y hidden 32 en el Talker. El total asciende a 10,14M elementos BF16 y 644,66K elementos F32, frente a los 10,80B BF16 y 114,70M F32 del checkpoint upstream.

Su relevancia es práctica: permite ejecutar en CPU o en GPU consumer la sesión dúplex (`new_duplex_session`), la síntesis de audio y las comprobaciones de protocolo (etiquetas de rol, token de fin de turno) sin cargar los 22,06 GB del modelo real. No debe usarse como sustituto funcional del modelo base, ya que sus pesos son aleatorios.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Thinker lineal de atención (KDA) más atención multi-cabeza latente (MLA) con MoE, encoder de audio, Talker temporal-MTP y decoder Code2Wav |
| Parametros totales | 10,14M en BF16 y 644,66K en F32 (checkpoint de prueba); el upstream declara 10,80B BF16 y 114,70M F32 |
| Parametros activos | No disponible (el original usa top-k 8 sobre 128 expertos enrutados; este repo, top-k 4 sobre 16) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16 con algunas capas en F32) |
| Idiomas soportados | No disponible (el ejemplo de la model card usa chino) |
| Licencia | no disponible |
| Formato de pesos | safetensors (2 archivos, 22,99 MB) |

## Arquitectura y entrenamiento

El Thinker sigue un diseño híbrido: 8 capas en total, 6 de ellas KDA (kernelized attention lineal) y 2 MLA, con patrón de una MLA cada cuatro capas. La transición denso/MoE es de 1 capa densa y 7 MoE, con 16 expertos enrutados, top-k 4 y 1 experto compartido. Las anchuras son hidden 8, densa 64 y experto 64; la MLA usa LoRA de Q/KV de 16/32, dimensiones nope+RoPE de 32+32 y V de 32; KDA tiene 2 cabezas de dimensión 32. El vocabulario es de 157.248 filas con embeddings no atados y precision BF16, salvo las convoluciones right/decay de KDA y el sesgo de router en FP32.

El resto del sistema replica la estructura upstream a escala mínima: encoder de audio de 4 capas (anchura 32, 4 cabezas), Talker de 4 capas (anchura 32, 2 cabezas Q / 1 KV) con tabla de texto de 151.936 filas y dieciséis tablas de codebook de 2.048 filas, bloque MTP de 19 capas (4 compartidas y 15 residuales) con dimensión 16, y decoder Code2Wav de 2 capas (anchura 32, latente 32, 16 codebooks). El decoder de onda del Talker está inicializado a cero en el original, por lo que aquí se rellena con una normal de media 0 y desviación 0,1 con semilla fija para producir una señal finita y no constante.

No hay entrenamiento real: el repositorio se genera con un script (`.meta/create_model.py`) y se declara generado por DeepSeek-V4.1-Flash. El protocolo dúplex puntúa las etiquetas de respuesta y de fin de turno a partir de pesos entrenados, de modo que se añaden filas de embedding y de cabeza para la cabecera de rol, un token de cuerpo y el token de fin de turno. No se documenta dataset, número de tokens, ni fases de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva mediante el Thinker, con sesiones dúplex en modo `ar`.
- Procesamiento de audio de entrada: chunks de 400 ms a 16 kHz mono (6.400 muestras por chunk) con encoder de audio integrado.
- Protocolo dúplex de voz: estados `silence`, `response`, `backchannel` y `listen`, con detección de errores de protocolo.
- Síntesis de voz (TTS): el Talker genera audio a 24 kHz con control de idioma, semilla y número máximo de frames.
- Tokenizador de voz por codebooks: 16 codebooks de 2.048 entradas decodificados por Code2Wav.
- Decodificación especulativa mediante el bloque MTP de 19 capas.
- Soporte de `trust_remote_code` en Transformers con `AutoProcessor`, `AutoModelForCausalLM` y `AutoModel`.
- Tool calling y function calling: no disponible.
- Capacidades multimodales de visión: no disponibles.

## Casos de uso

- Pruebas de integración de pipelines de voz: el modelo permite validar en segundos el bucle `new_duplex_session` con chunks de silencio y comprobar que no hay errores de protocolo, algo inviable cargando los 22,06 GB del upstream en cada ejecución de CI.
- Depuración de código de inferencia personalizado: al conservar todas las rutas KDA, MLA y de expertos con hidden 8, sirve para detectar errores de formas, máscaras y enrutado antes de pasar al checkpoint real.
- Verificación de la ruta de TTS: `generate_audio` con `language="zh"`, semilla y `max_frames` comprueba que la forma de onda cumple `frames * samples_per_frame` y que la señal es finita y no constante.
- Desarrollo de clientes del protocolo dúplex: los estados y las etiquetas de rol permiten escribir y testear máquinas de estados de agentes de voz sin depender de pesos entrenados.
- Validación de entornos y versiones de Transformers: el repo actúa como smoke test de `AutoProcessor`/`AutoModelForCausalLM` con `trust_remote_code=True` en imágenes de contenedor y matrices de versiones.
- Formación y documentación: sirve para explicar la arquitectura interna de LLaDA3.0-Live (capas KDA/MLA, MoE, MTP, Code2Wav) con un artefacto pequeño y auditable.
- Referencia de empaquetado: comparar el recuento de tensores y tamaños con el upstream ayuda a verificar scripts de conversión y cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 22,99 MB en safetensors; en BF16 la huella de pesos ronda decenas de MB, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se requieren GPU dedicadas; el ejemplo de la model card usa `.cuda()` con `dtype=torch.bfloat16`, pero el tamaño permite ejecución en CPU.
- GPU consumer: cabe en cualquier RTX, GTX o iGPU con soporte de BF16 o mediante casting a FP16/FP32; incluso en Raspberry Pi y entornos sin GPU.
- Despliegue: Transformers con `trust_remote_code=True` es la vía verificada; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI para este repo.
- Latencia y throughput: no disponibles; al ser un modelo aleatorio de depuración, las cifras no serían representativas del upstream.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tiny-random/llada3.0-live` | 10,14M BF16 + 644,66K F32 | No disponible | Sin benchmarks (pesos aleatorios) | no disponible | Hugging Face, safetensors |
| `inclusionAI/LLaDA3.0-Live` | 10,80B BF16 + 114,70M F32 | No disponible | No disponible en la información | no disponible | Hugging Face, 22,06 GB en 2 archivos |
| Otros modelos dúplex de voz open source | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es la tabla de la model card, que contrasta el recuento de tensor elements y el tamaño en disco entre ambos checkpoints para justificar la reducción. No hay datos de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los pesos son aleatorios: las salidas de texto y audio no tienen significado ni calidad; el modelo no sirve para producción ni para evaluación cualitativa.
- El repositorio se declara generado automáticamente por DeepSeek-V4.1-Flash y solo incluye pruebas de carga y de protocolo, no de calidad.
- El decoder de onda del Talker se inicializa con una normal de desviación 0,1 en lugar de la inicialización original a cero, lo que altera el comportamiento respecto al upstream.
- Se añaden filas de embedding y de cabeza para la cabecera de rol, un token de cuerpo y el token de fin de turno; no forman parte del vocabulario entrenado del modelo real.
- No hay licencia declarada, ni idiomas, ni longitud de contexto, ni cuantizaciones publicadas: cualquier uso comercial exige consultar la licencia del modelo base `inclusionAI/LLaDA3.0-Live`.
- No se documentan sesgos; al carecer de entrenamiento, no son evaluables.
- Riesgo de alucinación: máximo, al ser un modelo sin entrenamiento; no debe exponerse a usuarios.
- El ejemplo de la model card requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio no auditado en entornos de producción.
- La longitud de contexto, el soporte multilingüe y las capacidades de tool calling del upstream no están documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tiny-random/llada3.0-live
- Modelo base: https://huggingface.co/inclusionAI/LLaDA3.0-Live
- Script de creación: `.meta/create_model.py` (dentro del repositorio)
- Log de estructura: `.meta/model.log` (dentro del repositorio)
- Entorno de generación: `.meta/env.json` (dentro del repositorio)
