# VinyVan/stt-bm-quartznet15x5-v1

## Resumen

`stt-bm-quartznet15x5-v1` es un modelo de reconocimiento automático del habla (ASR) para bambara (`bm`), una lengua mande hablada principalmente en Mali. Lo publica el usuario VinyVan en Hugging Face como un ajuste fino del modelo `RobotsMali/stt-bm-quartznet15x5-v0` del proyecto RobotsMali, y esta pensado para transcribir audio en bambara a texto en su conjunto estandar de caracteres.

El modelo emplea la arquitectura QuartzNet 15x5, una red convolucional con convoluciones separables en tiempo y canal (1D time-channel separable convolutions) y alrededor de 18 millones de parametros. Se entrena con perdida CTC (Connectionist Temporal Classification) usando el toolkit NVIDIA NeMo, lo que permite alineamientos sin segmentacion previa y una decodificacion greedy sencilla. El ajuste fino se realizo durante 64.300 pasos sobre el subconjunto revisado por humanos del dataset `RobotsMali/kunkado`, de unas 40 horas de habla en bambara transcrita.

Su relevancia radica en que cubre un idioma con muy pocos recursos y sin modelos ASR abiertos de calidad consolidada. Aunque los errores siguen siendo altos (WER del 55,67 % en Kunkado y 57,20 % en Nyana Eval con decodificacion greedy y sin modelo de lenguaje externo), el modelo supone una base reproducible y de baja huella de memoria (repo de 0,1 GB) para investigacion y para prototipos de transcripcion en contextos de bajos recursos. La licencia CC-BY-4.0 facilita su reutilizacion y adaptacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | QuartzNet 15x5 (CNN con convoluciones separables 1D time-channel) |
| Parametros totales | ~18M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por segmentos de audio; entrada recomendada a 16 kHz mono) |
| Tipos de cuantizacion | no disponible (pesos PyTorch/NeMo en el repo) |
| Idiomas soportados | bambara (`bm`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo / PyTorch (`.nemo`), tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

QuartzNet 15x5 es una arquitectura convolucional disenada para ASR que sustituye las capas recurrentes por bloques de convolucion separable en tiempo y canal (1D time-channel separable convolutions), lo que reduce drasticamente el numero de parametros manteniendo capacidad representativa. En esta configuracion 15x5 se emplean 15 bloques repetidos con kernel 5, lo que da un total aproximado de 18 millones de parametros. La salida es una secuencia de logits a nivel de caracter que se decodifica mediante CTC; esto implica que el modelo no produce mayusculas ni puntuacion, sino el conjunto estandar de caracteres visto en entrenamiento.

El entrenamiento consistio en un ajuste fino del checkpoint `RobotsMali/stt-bm-quartznet15x5-v0` durante 64.300 pasos con NVIDIA NeMo sobre el subconjunto revisado por humanos del dataset `RobotsMali/kunkado` (~40 horas de habla en bambara transcrita). El texto se normalizo previamente con `bambara-normalizer` (normalizacion de numeros, eliminacion de puntuacion y de etiquetas). Los codigos y configuraciones de entrenamiento publicos se encuentran en el repositorio `RobotsMali-AI/bambara-asr`. El autor advierte de que el modelo forma parte de un esfuerzo de investigacion en curso y que su capacidad de generalizacion entre condiciones de habla y dialectos es limitada.

## Capacidades

- Transcripcion automatica de voz a texto en bambara (`bm`) con salida a nivel de caracter.
- Entrada de audio WAV mono a 16 kHz (el preprocesador admite tasas de muestreo superiores y re-muestrea internamente).
- Decodificacion CTC greedy; no requiere modelo de lenguaje externo (aunque no se ofrece uno empaquetado).
- Conjunto de caracteres estandar limitado al vocabulario de entrenamiento; no genera puntuacion ni mayusculas.
- Longitud de audio no especificada en la model card: no disponible.
- No soporta tool calling, agentes, capacidades multilingues fuera del bambara, vision ni audio multimodal.

## Casos de uso

- Transcripcion de entrevistas y encuestas de campo en Mali y zonas bambarahablantes: el modelo puede procesar grabaciones a 16 kHz en bloque y devolver texto normalizado en bambara, apropiado para proyectos de investigacion linguistica y documentacion de lenguas con baja representacion digital.
- Construccion y depuracion de corpus: la salida a nivel de caracter sin puntuacion encaja directamente con los datasets de investigacion (kunkado), y su baja huella (0,1 GB) permite generar transcripciones borrador que despues se revisan manualmente.
- Prototipos de asistentes de voz en lengua bambara: el modelo es lo suficientemente ligero para ejecutarse en CPU o GPUs modestas y servir como componente ASR en pruebas de concepto de interfaz conversacional.
- Anotacion asistida en proyectos de IA para idiomas africanos: con WER en el entorno del 55-57 %, funciona como sistema de preetiquetado que reduce el coste de transcripcion manual cuando se combina con revision humana.
- Educacion y acceso a contenido: transcripcion de lecciones o material audiovisual en bambara para generar subtitulos en conjunto de caracteres normalizado.
- Evaluacion y punto de partida para fine-tuning: al ser un checkpoint abierto bajo CC-BY-4.0 con codigo de entrenamiento en GitHub, sirve como baseline para nuevas iteraciones con mas datos, modelos de lenguaje en decodificacion o adaptacion dialectal.
- Investigacion sobre ASR en lenguas de bajos recursos: permite reproducir la cadena NeMo + QuartzNet + CTC en un idioma con escasez de modelos publicos y comparar WER/CER frente a futuras versiones.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por un tercero); decodificacion CTC greedy sin modelo de lenguaje externo:

| Benchmark (split test) | Decodificacion | WER (%) | CER (%) |
|---|---|---|---|
| Kunkado (`RobotsMali/kunkado`) | CTC | 55,67 | 26,68 |
| Nyana Eval (`RobotsMali/nyana-eval`) | CTC | 57,20 | 25,71 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: al tratarse de un modelo de ~18 M de parametros con pesos de ~0,1 GB en el repo, cabe holgadamente en memoria de CPU y en cualquier GPU consumer; una estimacion conservadora en fp32 es inferior a 1 GB de VRAM incluyendo activaciones y overhead de NeMo.
- GPU recomendadas: cualquier GPU NVIDIA para ejecucion con NeMo; el modelo es viable en CPU para inferencia por lotes pequenos dado su tamano.
- Cabe en GPU consumer (GTX 1060 en adelante, RTX series) y en entornos sin GPU.
- Opciones de despliegue: NVIDIA NeMo (`nemo_toolkit['asr']`), exportacion a ONNX u otros formatos no documentada en la informacion disponible; llama.cpp, Ollama y TGI no son aplicables a un modelo ASR CTC de NeMo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables de ASR especificos de bambara en la informacion proporcionada. Como referencia estructural se puede situar frente a otros checkpoints de la misma familia, aunque el autor no aporta cifras de comparacion:

| Modelo | Parametros | Contexto/idioma | WER/CER | Licencia |
|---|---|---|---|---|
| `VinyVan/stt-bm-quartznet15x5-v1` | ~18M | Bambara (`bm`) | 55,67 / 26,68 (Kunkado) | CC-BY-4.0 |
| `RobotsMali/stt-bm-quartznet15x5-v0` (modelo base) | ~18M (QuartzNet 15x5) | Bambara (`bm`) | Valor exacto no disponible en esta informacion | No disponible |
| Otros ASR abiertos de tamanos similares | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor advierte de que el modelo forma parte de una investigacion en curso y puede no generalizar bien entre condiciones de habla y dialectos distintos a los del conjunto de entrenamiento.
- Tasa de error elevada: WER superior al 55 % y CER superior al 25 % en las evaluaciones declaradas, sin modelos de lenguaje externos. Uso en produccion solo con revision humana o con un postprocesado/PkeL adicional.
- No genera puntuacion ni mayusculas; la salida se restringe al conjunto de caracteres estandar del entrenamiento.
- Riesgo de alucinacion: al ser un modelo CTC a nivel de caracter, no produce texto inventado en sentido generativo, pero puede emitir transcripciones incorrectas o caracteres espurios ante audio ruidoso o fuera de dominio.
- Cobertura limitada a un solo idioma (bambara) y a jargon/dominios representados en `kunkado`; no se documentan sesgos especificos en la informacion disponible.
- Los resultados del model-index estan marcados como `verified: false`; deben tomarse como declarados por el autor.
- Licencia CC-BY-4.0: permite uso comercial y modificaciones con atribucion; requiere indicar la licencia y otorgar credito a los autores.
- No se documentan longitudes maximas de audio ni umbrales de sample rate de salida en la model card; la entrada recomendada es WAV mono a 16 kHz.
- El identificador de la model card y su ejemplo de carga usan `RobotsMali/stt-bm-quartznet15x5-v1`, mientras que el repositorio publicado en esta ficha es `VinyVan/stt-bm-quartznet15x5-v1`; conviene verificar la ruta exacta al cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VinyVan/stt-bm-quartznet15x5-v1
- Modelo base: https://huggingface.co/RobotsMali/stt-bm-quartznet15x5-v0
- Dataset Kunkado: https://huggingface.co/datasets/RobotsMali/kunkado
- Codigo de fine-tuning: https://github.com/RobotsMali-AI/bambara-asr/
- Repositorio de NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Documentacion de QuartzNet en NeMo: https://docs.nvidia.com/nemo-framework/user-guide/latest/nemotoolkit/asr/models.html#quartznet
- `bambara-normalizer`: https://pypi.org/project/bambara-normalizer/
