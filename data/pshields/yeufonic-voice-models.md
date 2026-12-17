# pshields/yeufonic-voice-models

## Resumen

`pshields/yeufonic-voice-models` no es un modelo generativo de lenguaje, sino un repositorio espejo de checkpoints de audio utilizados por la aplicacion Yeufonic para su servicio de voces grabadas. Reune pesos de tres familias tecnicas distintas: modelos de conversion de voz RVC v2 (Applio/IAHispano), modelos extractores de pitch (FCPE, RMVPE) y separadores de fuentes musicales basados en RoFormer (BS-RoFormer y Mel-Band RoFormer Karaoke).

El proposito del repositorio es servir como mirror fiable para los instaladores de Yeufonic, que descargan primero desde aqui y solo recurren a los repositorios originales si falla la descarga. Cada fichero se valida contra su tamano exacto en bytes y su hash SHA-256, lo que garantiza integridad bit a bit respecto a los pesos upstream.

Su relevancia es practica: agrupa en un unico lugar (3,1 GB) todos los artefactos necesarios para un pipeline completo de conversion de voz y separacion de stems, con licencia MIT y trazabilidad de procedencia. No aporta arquitecturas nuevas ni pesos entrenados por el autor; el credito corresponde integramente a los proyectos upstream (Applio/IAHispano, ContentVec, FCPE, RMVPE, Spin-v2, BS-RoFormer y Mel-Band RoFormer Karaoke).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo: RVC v2 (conversion de voz), ContentVec y Spin-v2 (embedders), FCPE y RMVPE (estimacion de pitch), BS-RoFormer y Mel-Band RoFormer Karaoke (separacion de fuentes) |
| Parametros totales | No disponible (pesos distribuidos en 13 ficheros; el mayor es un checkpoint RoFormer de 913 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelos de audio, no de texto) |
| Tipos de cuantizacion | No disponible (checkpoints en precision nativa: `.pth`, `.pt`, `.bin`, `.ckpt`) |
| Idiomas soportados | No disponible (el repositorio no declara idiomas; el soporte linguistico depende de los modelos RVC concretos que se entrenen o carguen aparte) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth`, `.pt`, `.bin`, `.ckpt`) y configuraciones `.json` / `.yaml` |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo propio: es un espejo de checkpoints upstream. Los componentes principales son:

- **Embedders de voz**: `contentvec` y `spin-v2` (cada uno con `config.json` y `pytorch_model.bin` de ~378 MB), usados como extractores de representaciones para la conversion de voz RVC.
- **Predictores de pitch**: `fcpe.pt` (43 MB) y `rmvpe.pt` (181 MB), estimadores de frecuencia fundamental (F0) que alimentan el pipeline de RVC.
- **Pesos preentrenados RVC v2**: `f0G48k.pth` (75 MB) y `f0D48k.pth` (143 MB) en `pretrained_v2/`, y `f0G32k.pth` (141 MB) y `f0D32k.pth` (188 MB) en `refinegan/`, correspondientes a generadores y discriminadores a 48 kHz y 32 kHz.
- **Separadores de fuentes**: `model_bs_roformer_ep_317_sdr_12.9755.ckpt` (639 MB) con su YAML de configuracion, y `mel_band_roformer_karaoke_aufr33_viperx_sdr_10.1956.ckpt` (913 MB), ambos basados en arquitecturas RoFormer para separacion de voz/instrumental y karaoke.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la informacion proporcionada. Al tratarse de copias sin modificar de los pesos upstream, cualquier detalle de entrenamiento debe consultarse en las fuentes originales (Applio/IAHispano, TRvlvr/model_repo, baicai1145/pymss).

## Capacidades

- Conversion de voz (voice conversion) mediante RVC v2, con modelos preentrenados a 32 kHz y 48 kHz.
- Extraccion de embeddings de voz con ContentVec y Spin-v2 para alimentar el pipeline de RVC.
- Estimacion de pitch (F0) con FCPE y RMVPE.
- Separacion de fuentes musicales (voz vs. instrumental) con BS-RoFormer.
- Separacion de pistas de karaoke (voz principal vs. coros/instrumental) con Mel-Band RoFormer Karaoke.
- Verificacion de integridad de cada fichero mediante tamano en bytes y SHA-256.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: es un repositorio de modelos de audio.

## Casos de uso

- **Pipeline de conversion de voz en produccion**: usar los pesos RVC v2 (`f0G48k.pth`, `f0D48k.pth`) junto con los embedders `contentvec` o `spin-v2` y un predictor de pitch (`rmvpe.pt` o `fcpe.pt`) para transformar la voz de un cantante o hablante en otra timbrica manteniendo prosodia y afinacion.
- **Separacion de voz e instrumental para remezclas**: emplear `model_bs_roformer_ep_317_sdr_12.9755.ckpt` para aislar la pista vocal de una mezcla musical antes de aplicar conversion de voz, evitando contaminar el resultado con el acompanamiento.
- **Generacion de pistas de karaoke**: usar `mel_band_roformer_karaoke_aufr33_viperx_sdr_10.1956.ckpt` para separar voz principal de coros e instrumental en temas comerciales, con un SDR reportado de 10,1956 dB en el nombre del checkpoint.
- **Instalacion reproducible de Yeufonic**: los instaladores descargan primero desde este mirror y validan byte size y SHA-256 antes de continuar; si falla la descarga, recurren a los repositorios upstream. Adecuado para despliegues con requisitos de integridad y trazabilidad.
- **Entrenamiento de modelos RVC personalizados**: los checkpoints `pretrained_v2` y `refinegan` sirven como inicializacion para fine-tuning de voces concretas a 32 kHz o 48 kHz dentro del ecosistema Applio.
- **Procesado por lotes de catalogos musicales**: combinar separacion de fuentes y conversion de voz para transformar un catalogo completo (por ejemplo, versiones cover) de forma automatizada, reutilizando los mismos pesos verificados.
- **Investigacion en separacion de fuentes**: usar los checkpoints RoFormer como linea base reproducible con hashes publicados para comparar resultados de SDR frente a otras implementaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos indicadores de rendimiento presentes son los valores de SDR incluidos en los nombres de fichero de los separadores RoFormer:

| Modelo | Metrica en nombre de fichero | Valor |
|---|---|---|
| BS-RoFormer (`model_bs_roformer_ep_317_sdr_12.9755.ckpt`) | SDR | 12,9755 dB |
| Mel-Band RoFormer Karaoke (`mel_band_roformer_karaoke_aufr33_viperx_sdr_10.1956.ckpt`) | SDR | 10,1956 dB |

No hay datos de MMLU, HumanEval, GSM8K ni metricas equivalentes porque el repositorio no contiene modelos de lenguaje.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explicita; como referencia orientativa, el checkpoint mayor (RoFormer Karaoke, 913 MB) y el BS-RoFormer (639 MB) requieren del orden de 2-4 GB de VRAM en FP32 para inferencia por pista, y los embedders (~378 MB cada uno) y predictores de pitch (43-181 MB) son mucho mas ligeros.
- **GPU recomendadas**: cualquier GPU NVIDIA con soporte CUDA y al menos 4 GB de VRAM para separacion de fuentes; para conversion de voz RVC, 4-6 GB suelen ser suficientes. GPUs como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son validas; las dos ultimas solo aportan ventaja en procesado por lotes.
- **Consumer GPU**: si, el conjunto cabe en GPUs de consumo con 6-8 GB de VRAM si se cargan los componentes de forma secuencial en lugar de simultanea.
- **Opciones de despliegue**: el repositorio esta pensado para el ecosistema Applio (RVC) y para pipelines PyTorch de separacion de fuentes (por ejemplo, `pymss`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de audio.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| `pshields/yeufonic-voice-models` | Mirror de checkpoints RVC + RoFormer | 3,1 GB en 13 ficheros | MIT | Hugging Face (mirror) |
| IAHispano/Applio (upstream) | Suite RVC v2 + embedders + predictores | Conjunto equivalente | MIT (segun el repo upstream) | Hugging Face / GitHub |
| TRvlvr/model_repo (upstream) | Checkpoints UVR / RoFormer | Conjunto equivalente | MIT (segun el repo upstream) | GitHub / Hugging Face |
| baicai1145/pymss (upstream) | Configuraciones y pipeline de separacion | Configuraciones YAML | MIT | GitHub |

La diferencia principal frente a los upstream es que este repositorio agrupa los artefactos en un unico lugar con hashes SHA-256 y tamanos verificados, lo que simplifica la instalacion reproducible. No aporta mejoras de rendimiento ni pesos nuevos.

## Limitaciones y advertencias

- **No es un modelo generativo de texto**: no debe evaluarse con criterios de LLM (contexto, parametros, benchmarks de lenguaje); cualquier comparacion de ese tipo carece de sentido.
- **Dependencia de los upstream**: los pesos son copias sin modificar; cualquier bug, sesgo o limitacion de calidad proviene de Applio/IAHispano, ContentVec, FCPE, RMVPE, Spin-v2, BS-RoFormer o Mel-Band RoFormer Karaoke.
- **Riesgo de uso indebido en conversion de voz**: la conversion de voz puede emplearse para suplantacion o deepfakes de audio; es responsabilidad del usuario cumplir la normativa aplicable y obtener consentimiento.
- **Sesgos en los modelos de voz**: los embedders y modelos RVC pueden reproducir sesgos de los datasets de entrenamiento upstream (acentos, generos, idiomas), no documentados en este repositorio.
- **Idiomas no declarados**: el repositorio no especifica idiomas soportados; el rendimiento linguistico dependera de los modelos RVC concretos que se entrenen o carguen.
- **Licencia MIT**: permite uso comercial, pero conviene verificar las licencias de los repositorios upstream y de los modelos RVC derivados que se entrenen a partir de estos pesos.
- **Sin benchmarks publicados**: no hay metricas de calidad de conversion de voz ni de separacion mas alla de los SDR en los nombres de fichero, por lo que la evaluacion en produccion debe hacerse con datos propios.
- **Integridad verificada pero sin firma**: los hashes SHA-256 permiten comprobar integridad, pero no autenticidad criptografica frente a un compromiso del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/pshields/yeufonic-voice-models
- Repositorio Yeufonic: https://github.com/yeufonic/yeufonic
- Applio / IAHispano (upstream RVC): https://github.com/IAHispano/Applio
- TRvlvr/model_repo (upstream UVR / RoFormer): https://github.com/TRvlvr/model_repo
- baicai1145/pymss (upstream configuraciones): https://github.com/baicai1145/pymss
