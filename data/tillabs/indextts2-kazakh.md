# TilLabs/IndexTTS2-Kazakh

## Resumen

IndexTTS2-Kazakh es un ajuste fino (finetune) del componente GPT de IndexTTS-2, un sistema de síntesis de voz (text-to-speech), entrenado especificamente para el idioma kazajo (codigo `kk`). Lo desarrolla la organizacion TilLabs y parte del modelo base IndexTeam/IndexTTS-2. El problema que resuelve es la generacion de voz en kazajo, un idioma de bajos recursos cuyo soporte en sistemas TTS de proposito general suele ser limitado.

El ajuste emplea un subconjunto de 4,8 GB del dataset InflexionLab/ISSAI-KSC2-Structured y sustituye el tokenizador por uno BPE especifico de kazajo con vocabulario de 2000 tokens. Se entreno durante 3 epocas y 912 pasos en una GPU Google Colab A100 de 40 GB, y se valido en una Tesla V100 de 16 GB con un consumo de aproximadamente 10 GB de VRAM en inferencia.

Es relevante para equipos que necesiten integrar TTS en kazajo en un pipeline existente de IndexTTS-2, ya que el modelo se distribuye como reemplazo directo de tres ficheros (`gpt.pth`, `bpe.model`, `config.yaml`) sobre la base original. Su principal limitacion conocida es que el dataset de entrenamiento contiene un unico hablante, por lo que la clonacion de voz no generaliza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT (componente GPT de IndexTTS-2) con tokenizador BPE SentencePiece |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion (la inferencia de referencia usa fp16) |
| Idiomas soportados | kazajo (`kk`) |
| Licencia | other (bilibili-indextts-license) |
| Formato de pesos | `.pth` (checkpoint PyTorch), `.model` (SentencePiece BPE), `.yaml` (configuracion) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del componente GPT de IndexTTS-2, reemplazado junto con el tokenizador y la configuracion. El tokenizador es un BPE de SentencePiece entrenado sobre texto en kazajo con un vocabulario de 2000 tokens, frente a los 12000 tokens del modelo base. El ajuste reduce el numero de tokens de texto (`number_text_tokens`) a 2000 para alinear la configuracion con el nuevo vocabulario.

El entrenamiento se realizo sobre un subconjunto de 4,8 GB del dataset InflexionLab/ISSAI-KSC2-Structured, durante 3 epocas y 912 pasos en una A100 de 40 GB. No se indica en la informacion disponible si se aplicaron tecnicas de RLHF, DPO ni otras tecnicas de alineacion. Tampoco se detalla el numero total de tokens de audio de entrenamiento. La validacion se hizo en una V100 de 16 GB.

## Capacidades

- Sintesis de voz (text-to-speech) en idioma kazajo a partir de texto.
- Sustitucion modular del componente GPT de IndexTTS-2 mediante tres ficheros (`gpt.pth`, `bpe.model`, `config.yaml`).
- Inferencia ejecutable con el entorno web de IndexTTS-2 (`webui.py`) en modo fp16.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio distinto de TTS en la informacion disponible.

## Casos de uso

- Locucion de contenido en kazajo: el modelo sintetiza texto en kazajo con un tokenizador BPE adaptado a la ortografia del idioma, adecuado para narraciones y contenidos divulgativos.
- Integracion en aplicaciones existentes de IndexTTS-2: al distribuirse como reemplazo de tres ficheros sobre el modelo base, permite habilitar kazajo en instalaciones ya operativas sin redisenar el pipeline.
- Prototipado de interfaces de voz en kazajo: con cerca de 10 GB de VRAM en una V100 de 16 GB, se puede desplegar en infraestructura modesta de investigacion para pruebas de concepto.
- Investigacion en TTS de bajos recursos: sirve como punto de partida reproducible (3 epocas, 912 pasos) para construir futuros ajustes con datasets multihablante.
- Generacion de audios de prueba para validacion linguistica: permite a linguistas y revisores escuchar la pronunciacion del modelo sobre textos kazajos reales.
- Base para iteraciones comunitarias: el autor invita explicitamente a contribuir con experimentos y datasets multihablante, por lo que es util como referencia de comparacion en trabajos posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM aproximada en inferencia: unos 10 GB (dato indicado por el autor, en fp16).
- GPU validadas: Tesla V100 de 16 GB (validacion indicada); entrenamiento realizado en Google Colab A100 de 40 GB.
- Cabe en GPU de consumo: no disponible como dato explicito; con ~10 GB de VRAM encaja en tarjetas con 12 GB o mas, aunque no se indica en la informacion proporcionada.
- Opciones de despliegue: entorno web oficial de IndexTTS-2 (`webui.py`), rama `training_v2` de JarodMica/index-tts; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Instalacion: descargar IndexTeam/IndexTTS-2 en `checkpoints`, copiar `gpt.pth`, `bpe.model` y `config.yaml` desde este repositorio y ejecutar `uv run webui.py --model_dir checkpoints --fp16`.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Notas |
|---|---|---|---|---|
| IndexTTS2-Kazakh (TilLabs) | TTS (finetune de IndexTTS-2) | kk | bilibili-indextts-license | Unico hablante en entrenamiento; ~10 GB VRAM |
| IndexTeam/IndexTTS-2 (base) | TTS | Multilingue (segun modelo base) | bilibili-indextts-license | Modelo base sin ajuste a kazajo |
| Pocket TTS KZ (TilLabs) | TTS | kk | no disponible | Voces masculina y femenina, seis emociones; mas rapido que tiempo real en CPU (segun autor) |
| Kokoro TTS Kazakh (TilLabs) | TTS | kk | no disponible | Modelo ligero de una sola voz, ejecutable en CPU (segun autor) |

Los dos modelos de TilLabs citados en la model card no presentan en la informacion disponible datos de parametros, contexto ni benchmarks que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Un solo hablante en los 4,8 GB de datos de entrenamiento: la clonacion de voz no generaliza y el modelo tiende a reproducir la voz del hablante de entrenamiento aunque se le proporcione otro audio de referencia.
- Licencia `bilibili-indextts-license` (licencia "other"): conviene revisar el enlace de licencia de IndexTTS-2 antes de cualquier uso comercial, ya que las condiciones no se detallan en la informacion proporcionada.
- Requiere descargar el modelo base IndexTeam/IndexTTS-2; este repositorio no contiene `s2mel.pth`, `feat1.pt`, `feat2.pt` ni `qwen0.6bemo4-merge`.
- Tamano del repositorio de 17,8 GB, lo que exige espacio en disco y ancho de banda considerables.
- No se dispone de benchmarks objetivos de calidad (por ejemplo MOS) en la informacion disponible.
- Riesgo de alucinacion o pronunciacion incorrecta no documentado en la model card; no hay datos sobre sesgos.
- Uso limitado al idioma kazajo; no se indica soporte multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/TilLabs/IndexTTS2-Kazakh
- Modelo base: https://huggingface.co/IndexTeam/IndexTTS-2
- Licencia: https://huggingface.co/IndexTeam/IndexTTS-2/blob/main/INDEX_MODEL_LICENSE
- Repositorio IndexTTS: https://github.com/index-tts/index-tts
- Rama de entrenamiento: https://github.com/JarodMica/index-tts (rama `training_v2`)
- Dataset: https://huggingface.co/datasets/InflexionLab/ISSAI-KSC2-Structured
- Muestra de audio: https://huggingface.co/TilLabs/IndexTTS2-Kazakh/resolve/main/preview/sample.mp3
- Modelo relacionado (Pocket TTS KZ): https://huggingface.co/TilLabs/pocket-tts-kz
- Modelo relacionado (Kokoro TTS Kazakh): https://huggingface.co/TilLabs/kokoro-tts-kazakh
