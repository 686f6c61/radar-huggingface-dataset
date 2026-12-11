# Synapsr/komz-mini-v0.4

## Resumen

Komz Mini v0.4 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón (br) y francés (fr), desarrollado por Synapsr dentro de la familia Komz. Se trata de un ajuste fino del checkpoint `nvidia/stt_fr_fastconformer_hybrid_large_pc` de NVIDIA, con una arquitectura FastConformer Hybrid (CTC + RNN-T) de aproximadamente 115 millones de parámetros y un tokenizador BPE dedicado de 1.024 tokens que cubre bretón (ortografía Peurunvan) y francés.

El modelo resuelve el problema de la transcripción de voz en bretón, un idioma de bajos recursos con seis dialectos principales y escasez de corpus etiquetados. Synapsr entrenó sobre 854,2 horas de audio dialectalmente equilibrado, incluyendo 89,3 horas de oro humano puro y 586 horas de radio bretona con consenso entre dos arquitecturas. El resultado se distribuye como un paquete `sherpa-onnx` INT8 de 177,8 MB, pensado para despliegue en móvil, escritorio y servidor CPU.

La relevancia actual del modelo radica en su eficiencia: alcanza 125,5× tiempo real en 4 hilos de CPU con una exportación QInt8 que, según el autor, iguala o supera al BF16 en precisión. La model card lo marca como versión Legacy, superada por `Synapsr/komz-mini-v0.5`, aunque sigue siendo la última release de producción recomendada según el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA FastConformer Hybrid (CTC + RNN-T) |
| Parametros totales | 115 M (aproximado, según model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz mono PCM, `feature_dim=80`) |
| Tipos de cuantizacion | INT8 (QInt8, `per_channel=True`, solo MatMul) y BF16 |
| Idiomas soportados | bretón (br) y francés (fr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (INT8) para `sherpa-onnx`; BF16 en NeMo |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `nvidia/stt_fr_fastconformer_hybrid_large_pc`, una arquitectura FastConformer con cabezas híbridas CTC y RNN-T. Synapsr sustituyó el tokenizador por uno BPE dedicado de 1.024 tokens que cubre bretón (Peurunvan) y francés, y ajustó el modelo sobre un corpus de 854,2 horas dialectalmente equilibrado. Ese corpus combina 89,3 horas de oro humano puro (Komzou, Treuz, BSDB, CV22 y ABC) con 586 horas de radio bretona de seis emisoras procesadas mediante consenso entre dos arquitecturas, incluyendo 134,7 horas de etiquetas de contexto largo generadas por Komz Max v0.4, más 14,2 horas de francés.

El entrenamiento incorpora SpeedPerturbation, BPE-dropout con tasa 0,1, un pulido de oro por dialecto (25 horas por emisora sobre seis dialectos) y un SWA Soup entre fases. La innovación técnica destacable es la exportación QInt8 `per_channel=True` limitada a operaciones MatMul, que según el autor produce una pérdida cero: el INT8 iguala o supera al BF16 en los conjuntos de evaluación (44,48 % frente a 44,66 % en Public Gold; 18,47 % frente a 18,51 % en CV22; 18,26 % frente a 18,03 % en Selaou). El paquete resultante ocupa 177,8 MB y se ejecuta con `sherpa-onnx`.

## Capacidades

- Transcripción de voz a texto en bretón con cobertura de los seis dialectos principales, incluyendo Gwenedeg/Vannetais con refuerzo específico (Radio Bro Gwened, Komzou, Treuzskrivyarduriou).
- Reconocimiento bilingüe bretón-francés con cambio de código (code-switching); el autor reporta 10,33 % WER en una prueba de estrés de 20 clips de radio.
- Reconocimiento en francés con 10,33 % WER según la model card.
- Inferencia en tiempo real en CPU (125,5× RT con 4 hilos) y en GPU (1.376,5× RT en BF16).
- Robustez ante silencio y música con Silero VAD: 100 % PASS y cero bucles de alucinación en Selaou y CV22.
- Entrada de audio a 16 kHz mono PCM con `feature_dim=80`.
- No soporta tool calling ni razonamiento multi-paso: es un modelo puramente ASR.

## Casos de uso

- Subtitulado y transcripción de radio bretona: el modelo está entrenado con 586 horas de radio de seis emisoras y mantiene cero bucles de alucinación en Selaou y CV22, lo que lo hace adecuado para transcribir programas de radio de forma desatendida.
- Aplicaciones móviles de dictado en bretón: el paquete INT8 de 177,8 MB se integra directamente en `sherpa-onnx` para iOS y Android, con 125,5× RT en CPU y latencia apta para dictado en tiempo real.
- Archivado y búsqueda de patrimonio oral: permite indexar grabaciones dialectales (incluido Vannetais) y hacerlas consultables por texto, con cobertura equilibrada de los seis dialectos.
- Atención al cliente bilingüe bretón-francés: el soporte de code-switching con 10,33 % WER permite transcribir conversaciones mixtas en centros de contacto de Bretaña.
- Servidores de transcripción de bajo coste: al ejecutarse en CPU a 125,5× RT con 4 hilos, permite desplegar servicios de transcripción sin GPU dedicada.
- Investigación lingüística y dialectología: las transcripciones con BPE dedicado y equilibrio dialectal sirven para análisis de corpus y estudios comparativos entre dialectos.
- Accesibilidad para hablantes de bretón: subtitulado automático de vídeo y reuniones en este idioma, con VAD para filtrar silencios y música.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 Test (WER / CER) | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Komz Mini v0.4 (CPU INT8) | 177,8 MB | 125,5× RT CPU (4 hilos) | 18,26 % / 9,84 % | 44,48 % / 24,49 % | 18,47 % / 7,79 % | 0 |
| Komz Mini v0.4 (GPU BF16) | NeMo | 1.376,5× RT GPU | 18,03 % / 9,57 % | 44,66 % / 24,36 % | 18,51 % / 7,82 % | 0 |
| Synapsr/bretagne-whisper-ct2 (referencia) | 1.620 MB | 2,6× CPU / 54,9× GPU | 15,10 % / 8,51 % | 52,21 % / 29,79 % | 17,14 % / 11,79 % | 1 |

Pruebas adicionales reportadas: 10,33 % WER en cambio de código francés (20 clips de radio) y 100 % PASS en pruebas de estrés de silencio y música con Silero VAD.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU el checkpoint BF16 en NeMo ocupa del orden de cientos de MB (tamaño exacto no disponible).
- GPU recomendadas: cualquier GPU moderna para la variante BF16 en NeMo; el autor reporta 1.376,5× RT sin especificar modelo de GPU.
- Cabe en GPU de consumo: sí, dado el tamaño del modelo (115 M de parámetros); modelos concretos no especificados en la información disponible.
- Despliegue: `sherpa-onnx` (móvil, escritorio y servidor CPU) con los cinco ficheros del repositorio (`encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`, `tokens.txt`, `config.json`); la variante BF16 requiere NeMo.
- Latencia y throughput: 125,5× RT en CPU con 4 hilos (INT8) y 1.376,5× RT en GPU (BF16), según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER Public Gold | WER CV22 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Komz Mini v0.4 | 115 M (aprox.) | no disponible | 44,48 % | 18,47 % | CC-BY-4.0 | Hugging Face, `sherpa-onnx` |
| Synapsr/bretagne-whisper-ct2 | no disponible | no disponible | 52,21 % | 17,14 % | no disponible | Hugging Face |
| Komz Mini v0.5 | no disponible | no disponible | 41,49 % (Full) | 16,23 % (clean) | no disponible | Hugging Face |

Frente a `bretagne-whisper-ct2`, Komz Mini v0.4 mejora 7,73 puntos de WER en Public Gold y 4,00 puntos de CER en CV22 con un tamaño 9× menor, aunque empeora en Selaou (18,26 % frente a 15,10 %). Frente a Komz Mini v0.5, la versión 0.4 queda por detrás en todas las métricas reportadas por el autor (por ejemplo, 44,48 % frente a 41,49 % en Public Gold Full y 18,47 % frente a 16,23 % en CV22 limpio).

## Limitaciones y advertencias

- Modelo marcado como Legacy en la model card: el autor lo considera superado por `Synapsr/komz-mini-v0.5`, que mejora todas las métricas y reduce el tamaño a 194 MB.
- Rendimiento desigual entre conjuntos: 44,48 % WER en Public Gold Dev frente a 18,26 % en Selaou y 18,47 % en CV22, lo que indica sensibilidad a la distribución del audio (probablemente radio frente a otros dominios).
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- Cobertura limitada a bretón y francés; no soporta otros idiomas.
- Riesgo de alucinación mitigado con Silero VAD (cero bucles reportados), pero sin VAD el comportamiento en silencio y música no está garantizado.
- Sesgos dialectales: aunque se equilibran los seis dialectos, el refuerzo explícito de Gwenedeg/Vannetais puede introducir ventajas o desventajas relativas en otros dialectos no medidas en la información disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar los términos de los datos de entrenamiento subyacentes antes de producción.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento; su uso está acotado a ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-mini-v0.4
- Versión sucesora: https://huggingface.co/Synapsr/komz-mini-v0.5
- Modelo base: https://huggingface.co/nvidia/stt_fr_fastconformer_hybrid_large_pc
- Modelo de referencia: https://huggingface.co/Synapsr/bretagne-whisper-ct2
- Sitio del proyecto Komz: https://komz.synapsr.io
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Common Voice 22.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_22_0
