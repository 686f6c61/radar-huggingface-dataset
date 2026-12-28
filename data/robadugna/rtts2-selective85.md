# robadugna/rtts2-selective85

## Resumen

`robadugna/rtts2-selective85` es un checkpoint de síntesis de voz (text-to-speech) en formato de inferencia para la arquitectura IndexTTS-2, obtenido mediante un ajuste fino multilingüe sobre `IndexTeam/IndexTTS-2` para dar soporte a amárico (`am`), inglés (`en`), oromo (`om`) y tigriña (`ti`). El modelo mantiene el pipeline completo de IndexTTS-2 (codificador semántico MaskGCT, codificador de habla w2v-BERT 2.0, decodificador semántico-a-mel `s2mel` y vocoder BigVGAN v2) e incorpora un tokenizador SentencePiece de 28.000 piezas y un clasificador de emoción Qwen de 0,6B.

El repositorio alberga cuatro checkpoints GPT de 3,6 GB que comparten arquitectura pero difieren en la estrategia de fusión de pesos: el ajuste fino original `gpt_finetune.pth` (actual predeterminado), `gpt_ftsv_d2_sb15.pth` (fusión de profundidad F-TSV con sesgo de token de parada +1,5), `gpt_graded.pth` (fusión TIES graduada por profundidad) y `gpt_selective85.pth` (fusión con máscara de activación que protege el 85 % superior, el que da nombre al repositorio). Este último es un checkpoint anterior conservado para comparación.

Resulta relevante porque documenta un estudio de "accent bleed" (contaminación de acento del audio de referencia) con métricas objetivas (SECS, f0 p50, duración) y una evaluación ciega de 21 brazos, además de ofrecer un paquete autocontenido de aproximadamente 23,6 GB en disco (18,8 GB según la model card) con todas las cachés auxiliares necesarias para la inferencia sin descargas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IndexTTS-2: GPT autorregresivo sobre tokens semánticos (MaskGCT) + decodificador semántico-a-mel (s2mel) + vocoder BigVGAN v2 22 kHz |
| Parametros totales | No disponible de forma desglosada; el checkpoint GPT de inferencia ocupa 3,6 GB (665 tensores, 28.001 filas de tabla de texto). El resto del pipeline incluye w2v-BERT 2.0 (2,32 GB), s2mel (1,2 GB), Qwen 0.6B de emoción (1,2 GB) y BigVGAN (449 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos distribuidos en `pth` de precisión completa; no se documentan versiones cuantizadas) |
| Idiomas soportados | Amárico (`am`), inglés (`en`), oromo (`om`), tigriña (`ti`) |
| Licencia | `indextts2-license` (etiquetada como `other` en Hugging Face; enlace a la licencia upstream de IndexTTS-2) |
| Formato de pesos | `pth` (PyTorch, checkpoints `gpt_*.pth` de 3,6 GB y `s2mel.pth` de 1,2 GB) más `safetensors` para los módulos auxiliares (`w2v-bert-2.0`, codec semántico MaskGCT) |

## Arquitectura y entrenamiento

El repositorio se construye sobre `IndexTeam/IndexTTS-2`, un sistema TTS de dos etapas: un modelo GPT autorregresivo que genera tokens semánticos a partir de texto y un decodificador `s2mel` que transforma esos tokens en mel-espectrogramas, seguido de un vocoder BigVGAN v2 a 22 kHz. El condicionamiento de hablante y emoción se resuelve con w2v-BERT 2.0 (extracción de características), un clasificador de emoción Qwen de 0,6B y matrices `feat1.pt`/`feat2.pt`, lo que permite clonación de voz zero-shot.

El ajuste fino es de autoría comunitaria (`robadugna`) y se centra en los idiomas etíopes: la model card indica que el checkpoint `gpt_finetune.pth` contiene 665 tensores y una tabla de texto ampliada a 28.001 filas (tokenizador SentencePiece de 28.000 piezas, frente a las 12.000 del upstream), sin estado de optimizador ni sesgo de token de parada (`mel_head.bias[8193] = -0.0346`). No se documenta el volumen de horas de audio de entrenamiento ni la composición del dataset.

La innovación técnica destacada son las tres variantes de fusión de pesos con el modelo base original: `gpt_selective85.pth` aplica una máscara de activación que protege el 85 % superior de los pesos, `gpt_graded.pth` emplea una fusión TIES con `k` graduado por profundidad de 0,60 a 0,25 y `gpt_ftsv_d2_sb15.pth` usa una fusión F-TSV de profundidad con sesgo del token de parada de +1,5 para terminar las locuciones sin recorte posterior. El autor documenta el abandono progresivo de las fusiones en favor del ajuste fino bruto por problemas de contaminación de acento.

## Capacidades

- Síntesis de voz en amárico, inglés, oromo y tigriña (vocabulario; la calidad principal documentada es amárico e inglés).
- Clonación de voz zero-shot a partir de un audio de referencia (speaker preset) con condicionamiento por w2v-BERT 2.0.
- Control de emoción mediante el clasificador Qwen 0.6B y las matrices `feat1.pt`/`feat2.pt` (el estudio reporta dispersión de arousal SER de 0,293 para este checkpoint).
- Generación de habla a 22 kHz mediante BigVGAN v2 (`nvidia/bigvgan_v2_22khz_80band_256x`).
- Gestión del final de las locuciones: el checkpoint bruto requiere recorte (`trim_silence`) del servidor; la variante `gpt_ftsv_d2_sb15.pth` cierra sola gracias al sesgo de token de parada.
- Sin soporte documentado de tool calling, function calling ni uso como agente conversacional: es un modelo puramente TTS.

## Casos de uso

- Lectura de noticias y locución de radio en amárico: el checkpoint `gpt_finetune.pth` está validado por el autor para pronunciación correcta en pruebas de habla amárica; para locución larga conviene aplicar `trim_silence` del servidor o usar `gpt_ftsv_d2_sb15.pth` para evitar colas al final de cada segmento.
- Audiolibros y narración multilingüe: con una sola pila IndexTTS-2 se dispone de amárico, inglés, oromo y tigriña, útil para editoriales que publiquen contenido en varios idiomas de Etiopía con una única infraestructura.
- Clonación de la voz de un locutor para vídeo o podcast: el condicionamiento zero-shot con w2v-BERT 2.0 evita entrenar un modelo por hablante, basta un audio de referencia. La model card alerta de que las variantes fusionadas pueden contaminar el acento del audio de referencia, por lo que el ajuste bruto es la opción más segura.
- Accesibilidad y lectura de textos para personas con discapacidad visual: el modelo convierte texto amárico o inglés en habla natural a 22 kHz; su integración en servidores TTS con cola de peticiones es directa al seguir el formato `config.yaml` del repositorio.
- Doblaje y localización de contenido educativo: el control de emoción (Qwen 0.6B + `feat1.pt`/`feat2.pt`) permite ajustar la prosodia de las locuciones sin reentrenar; útil para materiales didácticos en escuelas etíopes.
- Prototipado de asistentes de voz para lenguas de Etiopía: al ser uno de los pocos checkpoints públicos que cubren amárico, oromo y tigriña en un único pipeline con clonación de voz, sirve para validar experiencias de voz antes de invertir en entrenamiento dedicado.
- Evaluación comparativa de fusiones de modelos: el repositorio incluye cuatro checkpoints con estrategias de fusión documentadas y métricas SECS/f0 que permiten reproducir experimentos de *model merging* sobre una tarea generativa de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card sí incluye métricas propias de evaluación (SECS frente a la referencia, f0 p50 y duración) para una sonda amárica con referencia femenina y semilla 43:

| Checkpoint | Duración | f0 p50 | SECS vs referencia | Valoración del autor |
|---|---|---|---|---|
| `gpt_finetune.pth` (bruto) | 7,34 s | 302,6 Hz | 0,714 | sin contaminación de acento, pronunciación correcta, cola final |
| `gpt_finetune.pth` + recorte del servidor | 5,20 s | no disponible | no disponible | final limpio |
| `gpt_ftsv_d2_sb15.pth` | 4,91 s | 224,8 Hz | 0,843 | contaminación de acento y peor pronunciación en esa línea |
| `gpt_graded.pth` | 7,08 s | 266,1 Hz | 0,690 | contaminación de acento |
| `gpt_selective85.pth` | 5,13 s | 163,2 Hz | 0,889 | intermedio |

Además, la model card aporta una comparativa entre `gpt_graded.pth` y `gpt_selective85.pth`: SECS amárico 0,851 frente a 0,843; SECS inglés 0,837 frente a 0,785; dispersión de arousal SER 0,294 frente a 0,293. Para amárico, el autor describe la lectura de `gpt_graded.pth` como natural y la de `gpt_selective85.pth` como arrastrada o incorrecta en algunas líneas. También se menciona una evaluación ciega de 21 brazos (4 escenarios × 5 checkpoints + sin sesgo) con recorte del servidor aplicado, cuyos resultados completos no se recogen en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Los pesos del pipeline suman en torno a 7-8 GB en precisión completa (checkpoint GPT de 3,6 GB + `s2mel` de 1,2 GB + w2v-BERT 2.0 de 2,32 GB + BigVGAN de 449 MB + Qwen 0.6B de 1,2 GB), por lo que se puede inferir un requisito mínimo en torno a 8-12 GB de VRAM en precisión nativa; es una estimación, no un dato publicado.
- GPU recomendadas: no especificadas por el autor. Por el cómputo autorregresivo del GPT más los módulos de extracción de características, son razonables GPUs de 16 GB o más (RTX 4090, A100, H100), si bien no hay confirmación en la documentación.
- ¿Cabe en GPU de consumo? El repositorio requiere el pipeline completo con w2v-BERT 2.0 y el clasificador Qwen, por lo que las GPUs de 8 GB probablemente no sean suficientes en precisión nativa; no consta que existan pesos cuantizados del checkpoint GPT.
- Opciones de despliegue: el repositorio está pensado para el árbol de código y el servidor de IndexTTS-2, con un `config.yaml` drop-in (`gpt_checkpoint`, `number_text_tokens: 28000`, `dataset.bpe_model: bpe_28000.model`) y cachés auxiliares en `hf_cache/` con la estructura que espera el cargador (`w2v-bert-2.0`, `bigvgan`, `semantic_codec`, `campplus_cn_common.bin`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de este tipo).
- Latencia y throughput: no disponibles. La única medida temporal indirecta es la duración de las muestras de la sonda (4,91 s a 7,34 s de audio por petición).
- Espacio en disco: 23,6 GB según el repositorio en Hugging Face (18,8 GB según la model card); solo es necesario descargar uno de los cuatro checkpoints GPT de 3,6 GB.

## Comparativa con modelos similares

| Modelo | Tamaño / checkpoint GPT | Idiomas | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `robadugna/rtts2-selective85` | 4 checkpoints de 3,6 GB (665 tensores, vocabulario 28k) | am, en, om, ti | no disponible | SECS amárico 0,843-0,851; SECS inglés 0,785-0,837 en fusiones | `indextts2-license` | 128 descargas, 0 likes; repo público en Hugging Face |
| `IndexTeam/IndexTTS-2` (modelo base) | No disponible | no disponible en la información proporcionada | no disponible | no disponible | `indextts2-license` | Repositorio público de IndexTeam |
| `gpt_graded.pth` (variante del mismo repo) | 3,6 GB | am, en, om, ti | no disponible | SECS amárico 0,851; SECS inglés 0,837; SER 0,294 | `indextts2-license` | Incluido en el mismo repositorio |
| `gpt_ftsv_d2_sb15.pth` (variante del mismo repo) | 3,6 GB | am, en, om, ti | no disponible | SECS 0,843 en la sonda; sin necesidad de recorte | `indextts2-license` | Incluido en el mismo repositorio |

No se dispone en la información proporcionada de otros modelos comparables de TTS con soporte de amárico, oromo o tigriña. La comparación más directa es con el propio modelo base `IndexTeam/IndexTTS-2`, cuya evaluación no se detalla.

## Limitaciones y advertencias

- El checkpoint al que da nombre el repositorio, `gpt_selective85.pth`, no es el recomendado: el autor describe su lectura en amárico como arrastrada o incorrecta en algunas líneas y lo conserva únicamente para comparación. Usar `gpt_finetune.pth` por defecto.
- El ajuste fino bruto presenta colas al final de las locuciones: es necesario aplicar `trim_silence` del servidor (pasa de 7,34 s a 5,20 s en la sonda) o usar `gpt_ftsv_d2_sb15.pth`.
- Los checkpoints fusionados (`gpt_selective85.pth`, `gpt_graded.pth`, `gpt_ftsv_d2_sb15.pth`) muestran contaminación del acento del audio de referencia y degradación de pronunciación en amárico.
- El repositorio fija el tokenizador positivo en 28.000 piezas; mezclarlo con un tokenizador de 24k o con el `bpe.model` de 12.000 del upstream rompe la correspondencia de la tabla de texto.
- Licencia `indextts2-license` (`other`): hay que revisar el texto en `https://huggingface.co/IndexTeam/IndexTTS-2/blob/main/LICENSE.txt` antes de uso comercial; no se detallan en la model card las restricciones concretas.
- Riesgo de alucinación en el sentido de pronunciación errónea o prosodia inadecuada en texto fuera de dominio: la evaluación documentada se limita a una sonda amárica y a la evaluación ciega parcial de 21 brazos.
- El volumen del dataset de entrenamiento, las horas de audio y la composición por idioma no se publican, lo que impide estimar cobertura real de oromo y tigriña más allá del vocabulario compartido.
- Uso de clonación de voz: aunque el modelo permite zero-shot, no se exponen garantías sobre consentimiento del hablante ni sobre la detección de voces sintéticas.
- Los sesgos conocidos (hablante, dialecto, género) no están documentados; la referencia de la sonda es femenina y con semilla fija, sin estudio sistemático de variación de hablante.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/robadugna/rtts2-selective85
- Modelo base: https://huggingface.co/IndexTeam/IndexTTS-2
- Licencia upstream: https://huggingface.co/IndexTeam/IndexTTS-2/blob/main/LICENSE.txt
- Módulo de características de habla: https://huggingface.co/facebook/w2v-bert-2.0
- Vocoder: https://huggingface.co/nvidia/bigvgan_v2_22khz_80band_256x
- Codec semántico: https://huggingface.co/amphion/MaskGCT
- Modelo de hablante (CAM++): https://huggingface.co/funasr/campplus
