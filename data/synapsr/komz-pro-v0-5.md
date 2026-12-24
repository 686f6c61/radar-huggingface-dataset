# Synapsr/komz-pro-v0.5

## Resumen

Komz Pro v0.5 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón (con soporte para sus cuatro dialectos, incluido el gwenedeg/vannetais) y francés. Lo desarrolla Synapsr y se distribuye a través de Hugging Face con licencia CC-BY-4.0. El modelo resuelve el problema de la transcripción de voz en una lengua minoritaria con pocos recursos como el bretón, un ámbito donde los sistemas ASR multilingües genéricos rinden notablemente peor.

Está construido sobre NVIDIA Parakeet-TDT 0.6B v3 (arquitectura NeMo con decodificación TDT) y se ha afinado con un tokenizador BPE-2048 específico para bretón y francés. Se publica en dos formatos: ONNX cuantizado en INT8 para sherpa-onnx (pesos de unos 922,7 MB, ejecutable en CPU) y pesos NeMo en BF16 para GPU. Según el autor, supera a la versión anterior (Komz Pro v0.4) en los siete benchmarks evaluados y reduce el WER en bretón limpio (Common Voice 22) hasta el 15,87 % en CPU.

El modelo es relevante porque demuestra que un modelo compacto de 0,6B de parámetros, ejecutable en CPU a 31–46× tiempo real y en GPU a 420–516× tiempo real, puede ofrecer calidad competitiva en una lengua de bajos recursos sin recurrir a modelos tipo Whisper de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet-TDT (NeMo, transformer con decodificación token-and-duration) |
| Parametros totales | 0,6B (heredados de NVIDIA Parakeet-TDT 0.6B v3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (ONNX para sherpa-onnx); BF16 (NeMo) |
| Idiomas soportados | Bretón (br, los cuatro dialectos incluido gwenedeg) y francés (fr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (sherpa-onnx) y NeMo (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Parakeet-TDT de NVIDIA (0,6B de parámetros), un transformer con decodificación token-and-duration (TDT) que predice simultáneamente el token y su duración. Sobre esta base, Synapsr ha sustituido el tokenizador por uno específico BPE de 2048 entradas para bretón y francés, orientado a capturar las particularidades ortográficas y dialectales del bretón.

No se detalla en la información disponible el volumen de tokens de audio empleado, la composición exacta del dataset de entrenamiento ni si se aplicó RLHF o DPO (no aplica habitualmente en ASR). La model card sí indica que los benchmarks "Public Gold" se construyeron con un 91,8 % de archivos dialectales rurales (BSDB/CRBC) y un 7,7 % de Lingua Libre, y que el conjunto de evaluación de Common Voice 22 está exento de material con herencia "Bretagne/*", lo que sugiere una cuidada limpieza de datos para evitar sesgos de fuente. También se menciona el uso opcional de un modelo de lenguaje de 5-gramas para mejorar el WER.

## Capacidades

- Transcripción de voz a texto en bretón (incluidos los dialectos gwenedeg/vannetais) y en francés.
- Reconocimiento en audio bilingüe bretón-francés (prueba French Radio 20 con WER del 9,75 % en CPU y 8,60 % en GPU).
- Ejecución en CPU mediante sherpa-onnx con cuantización INT8 (sin pérdida de cuantización según el autor, 0 bucles de repetición).
- Ejecución en GPU mediante NeMo en BF16 con velocidades de 420–516× tiempo real.
- Integración opcional de un modelo de lenguaje de 5-gramas para reducir el WER (por ejemplo, de 42,50 % a 40,97 % en Public Gold).
- No dispone de capacidades de generación de texto, visión, tool calling ni razonamiento multietapa; es exclusivamente un modelo ASR.

## Casos de uso

- Subtitulado y transcripción de archivos de radio en bretón: el modelo está evaluado específicamente en radio bretón limpia (Selaou-Expert-Clean, WER 16,93 %) y en Archives BSDB/CRBC, lo que lo hace adecuado para digitalizar fondos sonoros en dialectos rurales.
- Atención al ciudadano en lenguas minoritarias: permite transcribir llamadas o mensajes de voz en bretón y francés para su posterior procesamiento, con la ventaja de ejecutarse en CPU a 31–46× tiempo real sin necesidad de GPU.
- Evaluación de corpus lingüísticos: investigadores del bretón pueden transcribir grabaciones dialectales (gwenedeg incluido) para estudios sociolingüísticos, usando la variante NeMo BF16 con el modelo de 5-gramas para maximizar precisión.
- Herramientas de accesibilidad en tiempo real: la velocidad de 420–516× RT en GPU permite procesar streams de audio continuos con baja latencia en aplicaciones de transcripción en vivo.
- Integración en pipelines de archivado: el formato ONNX INT8 (922,7 MB) permite desplegar en servidores sin GPU o en entornos edge, transcribiendo lotes de audio de forma asíncrona.
- Aplicaciones educativas para aprendizaje del bretón: transcripción de grabaciones de alumnos para practicar la lengua, incluidas variantes dialectales como el vannetais.
- Validación de calidad en producción local: por su tamaño reducido (0,6B) y licencia CC-BY-4.0, puede integrarse en aplicaciones de dictado sin depender de servicios en la nube.

## Benchmarks y rendimiento

Los siguientes datos provienen del model-index declarado por el autor (no verificados de forma independiente):

| Conjunto de evaluación | WER Sherpa INT8 CPU | CER Sherpa INT8 CPU | WER NeMo BF16 GPU | WER NeMo BF16 + 5-gram |
|---|---|---|---|---|
| Public Gold Breton Full (2.725 segs) | 42,50 % | 23,71 % | 42,06 % | 40,97 % |
| Common Voice 22 Breton Test (2.865 segs) | 15,87 % | 6,38 % | no disponible | 14,02 % |
| Selaou-Expert-Clean Breton Radio (365 segs) | 16,93 % | 8,88 % | 16,71 % | 16,05 % |
| Selaou-Vannetais-Eval Gwenedeg (559 segs) | 16,98 % | 6,39 % | no disponible | 16,29 % |
| French Radio 20 Blind (20 segs) | 9,75 % | no disponible | 8,60 % | no disponible |

Comparativas citadas por el autor en la model card (no verificadas):
- Common Voice 22: Komz Pro v0.5 (15,87 %) frente a Komz Pro v0.4 (18,44 %), gweltou/whisper-small-br_260315 (27,66 %) y gweltou/vosk-model-br-26.01 (28,17 %).
- Selaou-Vannetais-Eval: 16,98 % frente a Komz Pro v0.4 (32,50 %) y Bretagne/whisper-large-v3-turbo (33,25 %).
- Public Gold: 42,50 % frente a Komz Pro v0.4 (46,14 %) y Bretagne/whisper-large-v3-turbo (56,21 %).
- Selaou-Expert-Clean: 16,93 % frente a Pro v0.4 (17,88 %), Vosk (31,21 %) y gweltou Whisper-small (37,01 %).

Además, el autor indica que la versión posterior Synapsr/komz-pro-v1 mejora estos resultados (Vannetais 12,73 % y Public Gold 40,41 %) y recomienda su uso para nuevos proyectos.

## Requisitos de hardware

- VRAM estimada en GPU: no disponible de forma explícita; al tratarse de un modelo de 0,6B en BF16, cabe con holgura en cualquier GPU moderna (estimación no publicada).
- GPU recomendadas: no disponible en la información proporcionada; el modelo cita velocidades de 420–516× tiempo real con NeMo BF16 en GPU sin especificar modelo.
- Ejecución en consumer GPU: al ser 0,6B y ofrecer formato INT8 de 922,7 MB, es compatible con GPUs de consumo y CPU, aunque no se detallan modelos concretos.
- Opciones de despliegue: sherpa-onnx (formato ONNX INT8, CPU) y NeMo (BF16, GPU).
- Latencia y throughput: 31–46× tiempo real en CPU y 420–516× tiempo real en GPU según la model card (hardware concreto no especificado).

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | WER CV22 bretón (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Komz Pro v0.5 | 0,6B | Parakeet-TDT, bretón+francés | 15,87 % (Sherpa INT8) | CC-BY-4.0 | Hugging Face, sherpa-onnx / NeMo |
| Komz Pro v0.4 | no disponible | Versión anterior | 18,44 % | no disponible | Hugging Face |
| Komz Pro v1 | no disponible | Versión recomendada por el autor | mejor que v0.5 (Vannetais 12,73 %, Public Gold 40,41 %) | no disponible | Hugging Face |
| gweltou/whisper-small-br_260315 | Whisper small | Whisper afinado para bretón | 27,66 % | no disponible | Hugging Face |
| gweltou/vosk-model-br-26.01 | no disponible | Vosk (Kaldi) | 28,17 % | no disponible | Hugging Face |
| Bretagne/whisper-large-v3-turbo | Whisper large-v3-turbo | Whisper multilingüe con datos bretón | peor en Selaou (33,25 %) y Public Gold (56,21 % según el autor) | no disponible | Hugging Face |

Los datos comparativos son los declarados por el autor del modelo; no se han verificado de forma independiente.

## Limitaciones y advertencias

- Los resultados de benchmarks son autodeclarados y no están verificados ("verified: false" en el model-index); conviene reproducirlos antes de tomar decisiones críticas.
- El WER en el conjunto Public Gold es elevado (40,97–42,50 %), reflejo de la dificultad de los archivos dialectales rurales (BSDB/CRBC); el modelo no es fiable para transcripción de alta precisión en ese dominio.
- Sólo cubre bretón y francés; no debe esperarse un rendimiento multilingüe fuera de esos dos idiomas.
- El repositorio está marcado como versión anterior archivada: el autor recomienda migrar a Synapsr/komz-pro-v1 para nuevos proyectos.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige citar al autor y queda sujeta a las condiciones de la licencia del modelo base (NVIDIA Parakeet-TDT-0.6b-v3) y de los datos de entrenamiento, cuya licencia no se detalla en la información disponible.
- No se especifican datos de sesgo ni de robustez frente a ruido o acentos no representados en el conjunto de evaluación (French Radio 20 sólo tiene 20 segmentos, muestra muy pequeña).
- Riesgo de bucles de repetición en salidas: el autor afirma que no hay bucles en las pruebas realizadas, pero es un comportamiento a vigilar en producción con audio fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-pro-v0.5
- Versión posterior recomendada: https://huggingface.co/Synapsr/komz-pro-v1
- Colección Komz: https://huggingface.co/collections/Synapsr/komz-breton-speech-to-text-6b12d00fc342c49b1d325f03
- Sitio del proyecto: https://komz.synapsr.io
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
