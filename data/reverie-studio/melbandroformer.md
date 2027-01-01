# reverie-studio/melbandroformer

## Resumen

Mel-Band RoFormer vocal model es un modelo de separación de fuentes musicales desarrollado por KimberleyJSN (Kimberley Jensen) que divide una canción en dos pistas: voz e instrumental. Este repositorio de `reverie-studio` es un espejo (mirror) sin modificaciones del checkpoint original `KimberleyJSN/melbandroformer` (commit `ac9b0614ab3cd7f77219e18ba494dfd93956c348`), creado para que la aplicación Reverie Studio disponga de una copia estable sin necesidad de cuenta en Hugging Face.

El archivo principal es `MelBandRoformer.ckpt`, idéntico byte a byte al original (mismo tamaño y SHA-256). El pipeline declarado es `audio-to-audio` y el formato de pesos es un checkpoint de PyTorch (`.ckpt`), no safetensors ni GGUF. La arquitectura Mel-Band RoFormer procede de Wang, Lu et al. (ByteDance) y está implementada en el repositorio de código de KimberleyJensen; el paquete `audio-separator` de nomadkaraoke lo reconoce bajo el nombre `vocals_mel_band_roformer.ckpt`.

Su relevancia práctica radica en que es un checkpoint consolidado para separación vocal de dos tallos (voz vs. instrumental), con licencia MIT, integrable en pipelines de audio mediante `audio-separator`. El repositorio ocupa 0,9 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mel-Band RoFormer (modelo de separacion de audio basado en transformer con atencion por bandas mel; segun la model card, arquitectura de Wang, Lu et al./ByteDance) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion como checkpoint `.ckpt` de PyTorch) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | checkpoint `.ckpt` de PyTorch (`MelBandRoformer.ckpt`), tamaño de repo 0,9 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Mel-Band RoFormer, una variante de RoFormer (transformer con codificación posicional rotatoria) diseñada para separación de fuentes musicales mediante atención aplicada sobre bandas mel, según indica la model card. El checkpoint separa una mezcla en dos tallos: voces e instrumental ("the rest").

Esta ficha es un espejo de un checkpoint de terceros: no se han publicado en la información disponible detalles de número de parámetros, tokens de audio de entrenamiento, composición del dataset ni si hubo etapas de RLHF o ajuste fino. El autor del modelo es KimberleyJSN y la arquitectura original de Mel-Band RoFormer corresponde a Wang, Lu et al. (ByteDance). El código asociado se encuentra en el repositorio de GitHub de KimberleyJensen.

## Capacidades

- Separación de fuentes musicales en dos tallos: voz e instrumental (resto de la mezcla).
- Procesamiento de audio a audio (pipeline `audio-to-audio`).
- Compatibilidad con el paquete `audio-separator` de nomadkaraoke, que lo identifica como `vocals_mel_band_roformer.ckpt`.
- Verificación de integridad mediante `SHA256SUMS`: el digest del checkpoint coincide con el publicado por `audio-separator`.
- Soporte de tool calling / function calling: no disponible (no es un modelo de texto).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica; el modelo opera sobre señal de audio y no está condicionado por idioma.

## Casos de uso

- Karaoke y pistas personalizadas: usar el modelo para extraer el instrumental de una canción y mantener la voz separada; es adecuado porque su salida de dos tallos (voz/resto) encaja directamente con aplicaciones de karaoke.
- Preproducción musical y remezclas: aislar la voz principal para procesarla con efectos (reverb, compresión) de forma independiente antes de volver a mezclarla con el instrumental.
- Limpieza de audio para archivado: separar la voz de una grabación de música para conservar una versión vocal limpia o un fondo instrumental reutilizable en montajes.
- Generación de datasets de voz para entrenamiento: extraer voces de catálogos musicales con licencia adecuada para construir corpus de voz cantada destinados a modelos de síntesis o reconocimiento.
- Integración en aplicaciones de escritorio: usar el espejo de Reverie Studio para que la app descargue una copia estable del checkpoint sin requerir cuenta en Hugging Face, parametrizando el pipeline con `audio-separator`.
- Automatización por lotes de catálogos musicales: procesar colecciones de canciones mediante `audio-separator` con `vocals_mel_band_roformer.ckpt`, verificando integridad con `SHA256SUMS` y el checksum publicado, para producir archivos de voz e instrumental de forma reproducible.
- Creación de clips vocales acapela: generar acapelas limpias de temas concretos para remixes, mashups o muestras en producciones audiovisuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo no incluye métricas objetivas (SDR, SI-SNR u otras) ni comparativas medidas; únicamente referencia el checkpoint upstream y su coincidencia exacta por SHA-256.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 0,9 GB, por lo que el checkpoint en disco es ese tamaño, pero el pico de memoria en GPU dependerá de la implementación de `audio-separator`.
- GPU recomendadas: no disponible; al ser un transformer de separación de audio, se espera ejecución en GPU CUDA, pero no hay datos concretos en la información disponible.
- Capacidad en GPU consumer: no disponible; no se especifica si cabe en tarjetas como RTX 4090, RTX 3060 u otras.
- Opciones de despliegue: `audio-separator` (paquete Python de nomadkaraoke, que reconoce el checkpoint como `vocals_mel_band_roformer.ckpt`); compatibilidad con vLLM, llama.cpp, Ollama o TGI no aplica o no está indicada, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa numérica con alternativas de separación vocal (por ejemplo, otros checkpoints de `audio-separator`). Se indica únicamente lo siguiente:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reverie-studio/melbandroformer (espejo de KimberleyJSN/melbandroformer) | no disponible | no disponible | no disponible (sin benchmarks publicados) | MIT | Repo espejo en HF; original en `KimberleyJSN/melbandroformer` |
| Alternativas de separación vocal | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio es un espejo de solo copia: `MelBandRoformer.ckpt` es un duplicado exacto del checkpoint upstream y se actualiza a partir del commit fijado; no se realizan mejoras ni correcciones locales.
- Repositorio sin tracción publicada: 0 descargas y 0 likes en el momento de la consulta, por lo que su mantenimiento futuro depende de Reverie Studio y no del autor original.
- Sin benchmarks publicados en la información disponible; el rendimiento real de separación (calidad de la voz, artefactos en filtros, sangrado entre tallos) no está cuantificado aquí.
- Licencia MIT: permite uso comercial, pero derivado de la licencia declarada en la model card upstream; el repositorio incluye una copia de `LICENSE`.
- La separación se limita a dos tallos (voz e instrumental); no separa batería, bajo u otros instrumentos.
- No está afiliado ni avalado por KimberleyJSN ni por los autores de la arquitectura Mel-Band RoFormer (Wang, Lu et al./ByteDance).
- Riesgo de alucinación no aplica directamente; en su lugar, los artefactos típicos de separación (voz tenue, instrumentación leve en la pista vocal y viceversa) deben evaluarse con muestras propias.
- Idiomas soportados: no aplica; el modelo procesa audio y no tiene un componente lingüístico declarado.
- Verificar la integridad del checkpoint con `SHA256SUMS` antes de usarlo en producción; el digest debe coincidir con el publicado por `audio-separator` para `vocals_mel_band_roformer.ckpt`.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/reverie-studio/melbandroformer
- Modelo original upstream: https://huggingface.co/KimberleyJSN/melbandroformer
- Código del modelo (KimberleyJensen): https://github.com/KimberleyJensen/Mel-Band-Roformer-Vocal-Model
- Paquete `audio-separator`: https://github.com/nomadkaraoke/python-audio-separator
