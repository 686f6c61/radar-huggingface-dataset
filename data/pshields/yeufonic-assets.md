# pshields/yeufonic-assets

## Resumen

`pshields/yeufonic-assets` no es un modelo de lenguaje entrenado, sino un repositorio de activos (assets) de terceros espejados para el proyecto Yeufonic. Su propósito es servir copias verificadas de ficheros externos (SoundFonts y una conversión de Whisper) para que las instalaciones nativas y en Docker de Yeufonic sigan funcionando si un host upstream cambia de ubicación o sufre una caída. Cada fichero se valida contra su checksum SHA-256 original.

El repositorio incluye dos SoundFonts (Jnsgm2 y Arachno SoundFont 1.0) y una conversión a CTranslate2 de OpenAI Whisper Large v3 Turbo. No contiene pesos de un modelo propio ni documentación sobre arquitectura, entrenamiento o benchmarks. Tiene un tamaño de 0,2 GB, 0 descargas y 0 likes en el momento de la consulta.

Su relevancia es operativa: garantiza la reproducibilidad de las dependencias binarias de Yeufonic. No debe evaluarse como un modelo candidato para tareas de inferencia de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de activos, no de un modelo propio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (licencias de los activos upstream: MIT para Whisper; términos propios para cada SoundFont) |
| Formato de pesos | no aplica: SoundFonts `.sf2` y conversión CTranslate2 de Whisper |

## Arquitectura y entrenamiento

No aplica. El repositorio no define una arquitectura de modelo ni contiene información sobre datos de entrenamiento, RLHF, DPO u otras técnicas. Su contenido es una colección de ficheros binarios de terceros:

- `soundfonts/github_Jnsgm2.sf2`: copia sin modificar de Jnsgm2 General MIDI SoundFont, procedente de `https://github.com/wrightflyer/SF2_SoundFonts`.
- `soundfonts/Arachno_SoundFont_Version_1.0.sf2`: copia sin modificar de Arachno SoundFont 1.0 de Maxime Abbey, procedente de `https://archive.org/details/free-soundfonts-sf2-2019-04`.
- `whisper/faster-whisper-large-v3-turbo/`: conversión sin modificar a CTranslate2 de OpenAI Whisper Large v3 Turbo (licencia MIT), publicada originalmente en `https://huggingface.co/dropbox-dash/faster-whisper-large-v3-turbo`.

La única innovación técnica descrita es el mecanismo de espejado con verificación SHA-256 contra el upstream.

## Capacidades

- Distribución de copias verificadas de activos de terceros para el proyecto Yeufonic.
- Suministro de SoundFonts General MIDI para síntesis de audio.
- Suministro de una conversión CTranslate2 de Whisper Large v3 Turbo para transcripción de voz.
- Verificación de integridad mediante SHA-256 frente al upstream.
- No ofrece generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües propias.

## Casos de uso

- Instalación nativa de Yeufonic: el instalador descarga los SoundFonts desde este espejo para evitar dependencias de hosts externos que puedan caerse.
- Despliegue en Docker: la imagen puede copiar los `.sf2` desde el repositorio durante el build, garantizando builds reproducibles.
- Transcripción de audio en Yeufonic: la conversión CTranslate2 de Whisper Large v3 Turbo se usa para tareas de reconocimiento automático del habla dentro del proyecto.
- Síntesis musical con General MIDI: Jnsgm2 y Arachno SoundFont 1.0 permiten reproducir ficheros MIDI con bancos de sonido estándar.
- Auditoría de integridad: los checksums SHA-256 permiten verificar que los activos no han sido alterados respecto al upstream.
- Archivado a largo plazo: el espejo preserva versiones concretas de activos que podrían desaparecer de sus hosts originales.
- Entornos sin acceso a Internet: una vez descargado el repositorio, Yeufonic puede funcionar en redes aisladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el repositorio en conjunto; depende del activo usado.
- Whisper Large v3 Turbo en CTranslate2: requiere GPU con al menos varios GB de VRAM para inferencia cómoda; el dato exacto no está en la información proporcionada.
- SoundFonts: no requieren GPU; el consumo depende del sintetizador MIDI que los cargue.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio se usa como origen de ficheros para Yeufonic; para Whisper, CTranslate2 (faster-whisper) es el runtime previsto.
- Latencia y throughput: no disponible.
- Tamaño total del repositorio: 0,2 GB.

## Comparativa con modelos similares

| Repositorio | Contenido | Licencia | Tamaño | Disponibilidad |
|---|---|---|---|---|
| `pshields/yeufonic-assets` | SoundFonts + Whisper Large v3 Turbo (CTranslate2) | other (MIT para Whisper) | 0,2 GB | Hugging Face |
| `dropbox-dash/faster-whisper-large-v3-turbo` | Solo conversión CTranslate2 de Whisper Large v3 Turbo | MIT | no disponible | Hugging Face |
| `wrightflyer/SF2_SoundFonts` | SoundFonts General MIDI, incluido Jnsgm2 | no disponible | no disponible | GitHub |
| `archive.org/details/free-soundfonts-sf2-2019-04` | Colección de SoundFonts, incluido Arachno 1.0 | términos del autor | no disponible | Internet Archive |

La diferencia principal frente a los upstream es que este repositorio agrupa y espeja los activos con verificación SHA-256, mientras que los originales están dispersos en distintos hosts.

## Limitaciones y advertencias

- No es un modelo entrenado: no debe usarse como sustituto de un LLM ni evaluarse con benchmarks de texto.
- La licencia `other` agrupa licencias heterogéneas: Whisper es MIT, pero Arachno SoundFont 1.0 es gratuita solo para uso personal y no comercial según los términos del autor original. Verificar cada activo antes de uso comercial.
- El uso comercial de los SoundFonts puede requerir permisos adicionales del autor correspondiente.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de validación por la comunidad.
- La fecha de creación indicada es 2026-12-17, posterior a la fecha habitual de consulta; conviene verificar la procedencia y el estado del repositorio.
- No se documentan idiomas soportados ni parámetros del modelo Whisper incluido.
- Depende de que el proyecto Yeufonic mantenga el enlace y los checksums actualizados; si el upstream cambia, el espejo puede quedar desfasado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pshields/yeufonic-assets
- Proyecto Yeufonic: https://github.com/yeufonic/yeufonic
- Upstream de SoundFonts (Jnsgm2): https://github.com/wrightflyer/SF2_SoundFonts
- Upstream de SoundFonts (Arachno 1.0): https://archive.org/details/free-soundfonts-sf2-2019-04
- Upstream de Whisper Large v3 Turbo en CTranslate2: https://huggingface.co/dropbox-dash/faster-whisper-large-v3-turbo
