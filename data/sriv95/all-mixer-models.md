# sriv95/all-mixer-models

## Resumen

`all-mixer-models` es un repositorio de pesos en formato ONNX publicado por el usuario sriv95 que actúa como backend de descarga para la extensión de Chrome "All Mixer!". No se trata de un modelo de lenguaje generativo, sino de un conjunto de modelos de separación de fuentes de audio (source separation) basados en arquitecturas RoFormer (Mel-Band y Band-Split) y MDX-Net, empaquetados para su ejecución en el navegador o en extensiones de escritorio.

El repositorio incluye cinco variantes de separación de pistas: un modelo de alta calidad derivado de Mel-Band RoFormer (fine-tune de unwa sobre el trabajo de Kimberley Jensen), un modelo vocal de becruily, un separador de guitarra del mismo autor, un modelo de seis pistas (BS-RoFormer SW) y un par de modelos de compatibilidad para GPUs sin soporte fp16. El tamaño total del repositorio es de 4,3 GB, con pesos en fp16 y entradas/salidas en fp32 para los modelos RoFormer.

La relevancia de este repositorio es acotada: no es un modelo de propósito general ni una release investigable de forma independiente, sino un artefacto de distribución de una aplicación concreta. La model card es explícita al indicar que los archivos "no están pensados para otros usos" distintos de la extensión All Mixer!. La información técnica disponible sobre parámetros, contexto o datos de entrenamiento es prácticamente nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoFormer (Mel-Band y Band-Split) y MDX-Net; los RoFormer contienen únicamente el stack transformer, con STFT, mel-band gather, mask scatter e iSTFT ejecutados en la extensión |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto); acepta cualquier número de frames STFT, la extensión elige la longitud de chunk en tiempo de ejecución |
| Tipos de cuantizacion | fp16 (pesos) con entrada/salida fp32 en los modelos RoFormer; fp32 en los modelos de compatibilidad |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | mixta y parcialmente ausente: `deux` es CC BY-NC 4.0; `compat` es MIT; `roformer`, `guitar` y `sw` no declaran licencia ("none stated") |
| Formato de pesos | ONNX (`.onnx`), con metadatos auxiliares en JSON (`manifest.json`, `<model>-meta.json`) |

## Arquitectura y entrenamiento

Los modelos principales son variantes de RoFormer aplicadas a separación de fuentes musicales. El modelo `roformer` es un Mel-Band RoFormer fine-tuneado por unwa a partir del trabajo original de Kimberley Jensen (upstream `pcunwa/Kim-Mel-Band-Roformer-FT`). El modelo `deux` es el `mel-band-roformer-deux` de becruily, limitado a la pista vocal. El modelo `guitar` es el `mel-band-roformer-guitar` del mismo autor, limitado a guitarra. El modelo `sw` es BS-RoFormer SW, con seis stems (bajo, batería, otros, voces, guitarra, piano), 62 bandas, profundidad 12 y hop STFT de 512, publicado como `BS-ROFO-SW-Fixed` por jarredou a partir de un checkpoint cuyo entrenador no se nombra.

Los modelos de compatibilidad (`compat`) combinan UVR MDX-Net 9482 (con eje temporal dinamizado) y el modelo de voces de 2 stems de Spleeter, ambos con licencia MIT. Todos los archivos se convierten mediante `scripts/export-roformer.py` del repositorio de la extensión. No se dispone de información sobre número de tokens, composición del dataset de entrenamiento, ni sobre si hubo RLHF/DPO (no aplica en este dominio). La innovación técnica destacable es el troceado dinámico del eje temporal y la separación entre el stack transformer (en ONNX) y el procesamiento STFT/iSTFT (en JavaScript), lo que permite ejecutar la inferencia con chunks de longitud arbitraria.

## Capacidades

- Separación de fuentes de audio musical en pistas (voces, batería, bajo, guitarra, piano, otros).
- Modelo `roformer`: separación de alta calidad con Mel-Band RoFormer.
- Modelo `deux`: extracción de la pista vocal, requiere GPU con soporte fp16.
- Modelo `guitar`: extracción de la pista de guitarra.
- Modelo `sw`: separación en seis stems en una sola pasada (voces, batería, bajo, guitarra, piano y resto), requiere GPU con soporte fp16.
- Modelos `compat`: separación de dos stems (MDX-Net + Spleeter) para GPUs sin fp16.
- Procesamiento con longitud de chunk configurable en tiempo de ejecución.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Karaoke y eliminación de voces: el modelo `deux` aísla la pista vocal para generar versiones instrumentales de canciones, aprovechando su especialización en un único stem.
- Remezcla y producción musical: el modelo `sw` separa una mezcla en seis stems (bajo, batería, otros, voces, guitarra, piano) en una sola pasada, lo que permite reequilibrar niveles o sustituir instrumentos sin volver a grabar.
- Extracción de guitarra para transcripción: el modelo `guitar` aísla la pista de guitarra para alimentar herramientas de transcripción automática de tablaturas o análisis armónico.
- Limpieza de grabaciones de campo: los modelos de compatibilidad (`compat`) permiten separar voces de fondo en GPUs sin fp16, útil en equipos antiguos o entornos sin aceleración moderna.
- Creación de datasets de audio etiquetados: la separación en stems facilita generar corpus con pistas aisladas para entrenar otros modelos de música o de reconocimiento de instrumentos.
- Previsualización en navegador: al ejecutarse sobre ONNX con STFT en JavaScript, permite ofrecer separación de fuentes directamente en una extensión de Chrome sin infraestructura de servidor.
- Restauración de archivos históricos: la separación de voces e instrumentos ayuda a limpiar grabaciones antiguas antes de su remasterización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio pesa 4,3 GB en total, pero el consumo por modelo no se detalla.
- GPU recomendadas: los modelos `deux` y `sw` requieren "una buena GPU" con soporte fp16 según la model card; los modelos `compat` están pensados para GPUs sin fp16.
- Compatibilidad con GPU de consumo: no confirmada; la model card solo indica que `deux` y `sw` "necesitan una buena GPU".
- Opciones de despliegue: ejecución vía ONNX Runtime dentro de la extensión de Chrome All Mixer!; no se documentan otros runners (vLLM, llama.cpp, Ollama o TGI no aplican a este dominio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Stems | Licencia | Disponibilidad |
|---|---|---|---|---|
| `roformer` (este repo) | Mel-Band RoFormer | 1 (alta calidad) | sin declarar | ONNX en este repo |
| `deux` (este repo) | Mel-Band RoFormer | 1 (vocal) | CC BY-NC 4.0 | ONNX en este repo |
| `sw` (este repo) | BS-RoFormer SW | 6 | sin declarar | ONNX en este repo |
| Demucs (Meta) | Híbrido transformer/convolucional | 4 | MIT | Código y pesos públicos |
| Spleeter (Deezer) | U-Net | 2 o 4 | MIT | Código y pesos públicos |
| Open-Unmix | BiLSTM | 4 | MIT | Código y pesos públicos |

Los modelos de referencia (Demucs, Spleeter, Open-Unmix) tienen licencias permisivas claras y documentación técnica pública, a diferencia de la mayoría de los pesos de este repositorio, que carecen de licencia declarada.

## Limitaciones y advertencias

- La model card indica explícitamente que los archivos "no están pensados para otros usos" distintos de la extensión All Mixer!.
- Licencias ausentes o ambiguas en `roformer`, `guitar` y `sw`: no se declara licencia, por lo que el uso comercial es jurídicamente incierto; los derechos quedan en manos de sus titulares.
- `deux` es CC BY-NC 4.0: prohibido el uso comercial y obligatoria la atribución a becruily.
- `guitar` solo es libre para uso no comercial según su autor (ver discusión enlazada en la model card).
- `sw` procede de un checkpoint cuyo entrenador no se nombra; los mirrors etiquetan su propio código de exportación como MIT, no los pesos.
- No se dispone de información sobre sesgos, alucinación (no aplica) ni evaluación objetiva de calidad de separación (SDR, SI-SDR).
- El formato ONNX está acoplado a la extensión: el stack transformer no incluye STFT/iSTFT, por lo que no es directamente reutilizable fuera de All Mixer!.
- La fecha de creación del repositorio (2026-10-18) es posterior a la fecha actual, lo que sugiere metadatos inconsistentes o un error de registro.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sriv95/all-mixer-models
- Repositorio de la extensión: https://github.com/sriv95/All-Mixer
- Modelo `deux` original: https://huggingface.co/becruily/mel-band-roformer-deux
- Modelo `guitar` original: https://huggingface.co/becruily/mel-band-roformer-guitar
- Discusión sobre licencia de `guitar`: https://huggingface.co/becruily/mel-band-roformer-guitar/discussions/9
- Upstream de `roformer`: https://huggingface.co/pcunwa/Kim-Mel-Band-Roformer-FT
- Mirror de `sw`: https://huggingface.co/FractalSurfer/BS-RoFormer-SW-6stem
- UVR MDX-Net (model_repo): https://github.com/TRvlvr/model_repo
- Spleeter vía sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/releases/tag/source-separation-models
