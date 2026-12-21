# Synapsr/komz-mini-v0.4

## Resumen

Komz Mini v0.4 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón (`br`) con soporte bilingüe para francés, desarrollado por Synapsr dentro de la familia Komz. Se construye sobre el checkpoint `nvidia/stt_fr_fastconformer_hybrid_large_pc` de NVIDIA, una arquitectura FastConformer híbrida con cabezas CTC y RNN-T de aproximadamente 115 millones de parámetros, adaptada mediante entrenamiento adicional a un corpus dialectalmente equilibrado de 854,2 horas de audio bretón y bilingüe.

El modelo se distribuye en formato ONNX cuantizado a INT8 con un tamaño de 177,8 MB, pensado para despliegue directo con `sherpa-onnx` en CPU y dispositivos móviles, alcanzando 125,5 veces tiempo real en 4 hilos de CPU. Su relevancia radica en que cubre un idioma con muy pocos recursos ASR de calidad (el bretón, con seis dialectos) manteniendo un rendimiento competitivo frente a alternativas basadas en Whisper mucho más grandes.

La versión v0.4 está marcada como heredada (legacy) en su propia model card: el autor recomienda usar `Synapsr/komz-mini-v1` o `v0.5` para proyectos nuevos, aunque mantiene este repositorio por reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA FastConformer Hybrid (CTC + RNN-T) |
| Parametros totales | ~115 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz mono PCM, `feature_dim=80`) |
| Tipos de cuantizacion | INT8 (`per_channel=True`, solo MatMul) y BF16 |
| Idiomas soportados | bretón (`br`) y francés (`fr`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (paquete `sherpa-onnx`); checkpoint base en NeMo |
| Tokenizer | BPE dedicado bretón (Peurunvan) + francés, 1.024 tokens |
| Tamano del paquete INT8 | 177,8 MB |
| Modelo base | `nvidia/stt_fr_fastconformer_hybrid_large_pc` |
| Libreria | `sherpa-onnx` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura FastConformer híbrida con dos cabezas de decodificación (CTC y RNN-T) sobre un encoder convolucional-auto-atencional de aproximadamente 115 M de parámetros. Parte del checkpoint preentrenado en francés de NVIDIA y se adapta al bretón con un tokenizador BPE propio de 1.024 tokens que cubre ortografía Peurunvan y francés.

El corpus de entrenamiento suma 854,2 horas de audio dialectalmente equilibrado: 89,3 horas de audio humano "Gold" procedente de Komzou, Treuz, BSDB, Common Voice 22 y ABC, más 586 horas de radio bretona de seis emisoras etiquetadas mediante consenso entre dos arquitecturas (incluyendo 134,7 horas de etiquetas de contexto largo de Komz Max v0.4) y 14,2 horas en francés. El entrenamiento incluye SpeedPerturbation, BPE-dropout (0,1), un pulido Gold de 25 h por emisora en los seis dialectos y un SWA Soup entre fases. La exportación INT8 es "zero-loss": solo se cuantizan las operaciones MatMul con `per_channel=True`, de modo que el rendimiento INT8 iguala o supera al BF16.

## Capacidades

- Transcripción de voz a texto en bretón con cobertura de los seis dialectos (incluye refuerzo específico de Gwenedeg/Vannetais).
- Reconocimiento bilingüe bretón-francés (10,33 % WER declarado en francés).
- Inferencia en tiempo real en CPU (125,5× RT en 4 hilos) y en GPU (1.376,5× RT en BF16).
- Despliegue plug-and-play con `sherpa-onnx` en móvil y CPU, con paquete INT8 de 177,8 MB.
- Salida CTC y RNN-T (decodificación híbrida).
- Sin bucles de alucinación declarados en los conjuntos Selaou y Common Voice 22.
- No soporta tool calling, agentes, visión ni otras modalidades: es un modelo ASR puro.

## Casos de uso

- Transcripción de radio y archivo sonoro en bretón: el modelo está entrenado con 586 h de radio bretona de seis emisoras, por lo que es adecuado para transcribir emisiones y generar subtítulos o archivos indexables en medios regionales.
- Subtitulado y accesibilidad en televisión y vídeo en línea: el paquete INT8 de 177,8 MB y 125,5× RT en CPU permiten transcripción en tiempo real en servidores sin GPU.
- Aplicaciones móviles de dictado o notas de voz en bretón: el formato `sherpa-onnx` está pensado para despliegue en dispositivo, con inferencia local sin conexión.
- Atención al público bilingüe bretón-francés: el soporte de ambos idiomas permite transcribir conversaciones mixtas en administraciones o servicios públicos de Bretaña.
- Investigación lingüística y corpus dialectales: la cobertura equilibrada de seis dialectos y la evaluación separada por dialecto (incluido Vannetais) facilitan estudios fonéticos y sociolingüísticos.
- Sistemas de búsqueda y minería de audio: transcripción masiva de archivos históricos o podcasts bretones para construir índices de búsqueda de texto completo.
- Integración en pipelines de CI/CD de datos de voz: servir como modelo de referencia rápido y ligero para validar datasets o comparar versiones de la familia Komz.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre conjuntos de test estrictamente separados del entrenamiento:

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 Test (WER / CER) | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Komz Mini v0.4 (CPU INT8) | 177,8 MB | 125,5× RT CPU (4 hilos) | 18,26 % / 9,84 % | 44,48 % / 24,49 % | 18,47 % / 7,79 % | 0 |
| Komz Mini v0.4 (GPU BF16) | NeMo | 1.376,5× RT GPU | 18,03 % / 9,57 % | 44,66 % / 24,36 % | 18,51 % / 7,82 % | 0 |
| `Synapsr/bretagne-whisper-ct2` (referencia) | 1.620 MB | 2,6× (dato parcial en la model card) | no disponible | 52,21 % (WER) | 11,79 % (CER) | no disponible |

Según la model card, v0.4 supera a `Synapsr/bretagne-whisper-ct2` en −7,73 puntos de WER en Public Gold (44,48 % frente a 52,21 %) y en −4,00 puntos de CER en Common Voice 22 (7,79 % frente a 11,79 %), con un tamaño 9× menor. Frente a Komz Mini v0.3 mejora −0,76 en Selaou WER, −1,52 en Public Gold y −4,05 en CV22 WER, con un 45 % más de velocidad en CPU (86× → 125,5× RT).

## Requisitos de hardware

- VRAM estimada: el paquete INT8 de 177,8 MB cabe en cualquier GPU consumer; la versión BF16 en NeMo requiere varios cientos de MB de VRAM según el framework.
- GPU recomendadas: cualquier GPU NVIDIA moderna (RTX 4090, A100, H100) para BF16; el modelo es lo bastante pequeño para GPUs de gama baja.
- Cabe en GPU consumer y en CPU: 125,5× RT en 4 hilos de CPU, lo que permite ejecución en portátiles y dispositivos móviles.
- Opciones de despliegue: `sherpa-onnx` (recomendado para CPU/móvil), ONNX Runtime, y NeMo para la variante BF16.
- Latencia y throughput: 125,5× tiempo real en CPU con 4 hilos; 1.376,5× tiempo real en GPU BF16 (datos del autor).

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Idiomas | WER Public Gold | WER CV22 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Komz Mini v0.4 (INT8) | ~115 M / 177,8 MB | br, fr | 44,48 % | 18,47 % | CC-BY-4.0 | Hugging Face (`sherpa-onnx`) |
| `Synapsr/bretagne-whisper-ct2` | 1.620 MB | br (derivado de Whisper) | 52,21 % | no disponible (CER 11,79 %) | no disponible | Hugging Face |
| `Synapsr/komz-mini-v1` | 194 MB | br, fr | 40,04 % (Vannetais 14,05 %, Selaou 16,67 %) | no disponible | CC-BY-4.0 | Hugging Face |
| `nvidia/stt_fr_fastconformer_hybrid_large_pc` | ~115 M (base) | fr | no disponible (no cubre bretón) | no disponible | no disponible | Hugging Face |

Komz Mini v1 y v0.5 son las versiones recomendadas por el autor y mejoran a v0.4 en todos los conjuntos declarados.

## Limitaciones y advertencias

- Versión heredada: la model card indica que v0.4 está superada por `Synapsr/komz-mini-v1` y `v0.5`; para proyectos nuevos se recomienda usar las versiones posteriores.
- Rendimiento desigual entre conjuntos: el WER en Public Gold Dev (44,48 %) es muy superior al de Selaou (18,26 %) y Common Voice 22 (18,47 %), lo que sugiere sensibilidad a la variabilidad de dominio y acento.
- Sesgos dialectales: aunque el entrenamiento está equilibrado entre seis dialectos, la evaluación se centra en bretón y francés; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación: el autor declara cero bucles en Selaou y CV22, pero no hay datos sobre otros dominios ni sobre audio con ruido severo.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor y la licencia.
- Datos de benchmarks no verificados: los resultados del model-index están marcados como `verified: false`; conviene reproducirlos antes de tomar decisiones de producción.
- Longitud de contexto y límites de audio: no disponibles en la información proporcionada; el modelo asume entrada de 16 kHz mono PCM con `feature_dim=80`.

## Enlaces

- Hugging Face: https://huggingface.co/Synapsr/komz-mini-v0.4
- Versión recomendada v1: https://huggingface.co/Synapsr/komz-mini-v1
- Versión v0.5: https://huggingface.co/Synapsr/komz-mini-v0.5
- Colección Komz: https://huggingface.co/collections/Synapsr/komz-breton-speech-to-text-6b12d00fc342c49b1d325f03
- Sitio del proyecto: https://komz.synapsr.io
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo base: https://huggingface.co/nvidia/stt_fr_fastconformer_hybrid_large_pc
- Modelo de referencia Whisper bretón: https://huggingface.co/Synapsr/bretagne-whisper-ct2
