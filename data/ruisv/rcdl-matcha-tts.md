# ruisv/rcdl-matcha-tts

## Resumen

`ruisv/rcdl-matcha-tts` es un paquete de grafos precompilados del modelo de síntesis de voz Matcha-TTS en su variante bilingüe chino-inglés (`matcha-icefall-zh-en`), empaquetados específicamente para la NPU de los SoC Rockchip RK3588 y RK3588S. Lo publica el autor `ruisv` como parte del proyecto RCDL, una biblioteca en C++17 y Python para visión y voz en placas Rockchip que integra NPU, RGA y VPU en un pipeline sin copias. El objetivo es que el texto se convierta en audio de 16 kHz íntegramente en la placa, sin PyTorch, sin exportación a ONNX y sin `rknn-toolkit2` en tiempo de ejecución.

El repositorio no contiene pesos en formato estándar (safetensors, GGUF), sino grafos `.rknn` compilados con `rknn-toolkit2` 2.3.2 para el runtime `librknnrt`, y grafos `.rnpu` equivalentes compilados por el compilador propio de RCDL para su runtime de NPU, que solo requiere el driver `rknpu` del kernel de la placa. Cada variante incluye dos grafos en fp16: un codificador de texto con predictor de duración (hasta 128 tokens, 16,7 MB en `.rknn`) y un decodificador con tres pasos de flow matching compilados dentro (hasta 512 frames, unos 8,2 s de audio, 42,5 MB en `.rknn`). Se acompaña de la tabla de embeddings (1,6 MB, consultada en CPU), la tabla de tokens y el léxico chino.

Su relevancia es de nicho pero muy concreta: permite desplegar TTS neuronal bilingüe en placas embebidas RK3588 con un factor de tiempo real medido de 0,27 (0,90 s para generar 3,3 s de audio, incluyendo el vocoder Vocos) y sin dependencias de frameworks pesados. Es un artefacto de despliegue, no un modelo entrenado desde cero: el modelo base es `csukuangfj/matcha-icefall-zh-en`, derivado de la arquitectura Matcha-TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (encoder-decoder con flow matching y predictor de duración); grafos compilados para NPU Rockchip |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS): codificador hasta 128 tokens de texto; decodificador hasta 512 frames (8,2 s de audio) |
| Tipos de cuantizacion | fp16 (grafos `.rknn` y `.rnpu`); embeddings en `.npy` consultados en CPU |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache-2.0 (con reserva sobre los datos de entrenamiento, ver limitaciones) |
| Formato de pesos | `.rknn` (runtime `librknnrt`), `.rnpu` (runtime NPU propio de RCDL), `.npy` (embeddings), `.txt` (tokens y léxico) |

## Arquitectura y entrenamiento

El modelo subyacente es Matcha-TTS, una arquitectura de síntesis de voz no autorregresiva basada en flow matching con un predictor de duración explícito. En este repositorio el modelo se distribuye ya compilado en dos grafos separados: el codificador de texto junto con el predictor de duración, y el decodificador con tres pasos de flow matching fusionados en un único grafo. Entre ambos grafos, en CPU, se ejecutan la regulación de duración y el ruido inicial del decodificador. El front end de texto de RCDL reproduce el de sherpa-onnx para este modelo (verificado identificador a identificador en 100 frases): normaliza puntuación, expande dígitos, divide frases y hace búsqueda de coincidencia más larga en el léxico.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card no lo detalla. La innovación técnica destacable está en la compilación para NPU: como la activación SnakeBeta del decodificador es `sin²(αx)` y la NPU del RK3588 no tiene instrucción `Sin`, esta build pliega la entrada a `[0, π/2]` con `Abs` anidados (exacto) y evalúa un polinomio, evitando ejecutar 18 senos por llamada en CPU (que suponían la mitad de un decodificador de 955 ms). En el runtime propio de RCDL, además, el polinomio `sin²` se resuelve como una tabla de búsqueda en la convolución previa, el GroupNorm enmascarado se convierte en escala y desplazamiento por canal en NPU (solo las estadísticas en CPU) y la máscara de atención se aplica como sesgo en tiempo de ejecución sobre las puntuaciones.

## Capacidades

- Síntesis de voz (text-to-speech) a 16 kHz a partir de texto en chino e inglés.
- Front end de texto completo: normalización de puntuación, lectura de dígitos, segmentación de frases y búsqueda léxica de coincidencia más larga para chino.
- Predicción de duración fonética y regulación de longitud, ejecutadas en CPU entre los dos grafos.
- Decodificación con flow matching en tres pasos integrados en el grafo del decodificador.
- Ejecución íntegra en NPU Rockchip RK3588/RK3588S con dos backends alternativos: `librknnrt` (`.rknn`) o el runtime NPU propio de RCDL (`.rnpu`), conmutable mediante la variable de entorno `RCDL_OPEN_NPU=1`.
- Integración con el vocoder `ruisv/rcdl-vocos` para obtener audio final de 16 kHz en la propia placa.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente un modelo de TTS.

## Casos de uso

- Asistentes de voz embebidos en placas RK3588: el modelo sintetiza respuestas en chino o inglés con un factor de tiempo real de 0,27, lo que permite conversación interactiva en dispositivos sin GPU ni framework de deep learning.
- Lectura de notificaciones y avisos en dispositivos IoT y paneles industriales: el front end normaliza dígitos y puntuación, de modo que mensajes con números, fechas o abreviaturas se leen correctamente sin preprocesado externo.
- Kioscos y terminales de atención al público bilingües: al cubrir zh y en con un único paquete de 0,1 GB, se puede atender a usuarios de ambos idiomas en el mismo dispositivo.
- Sistemas de accesibilidad (lectores de pantalla) en dispositivos de bajo consumo: la inferencia completa, incluido el vocoder, ocurre en la NPU con 0,90 s para 3,3 s de audio, adecuado para lectura continua.
- Integración en pipelines de robótica o automoción embebida: al no requerir PyTorch ni ONNX en tiempo de ejecución, el binario resultante es pequeño y arranca rápido, lo que simplifica el despliegue en imágenes de placa.
- Evaluación y prototipado de TTS en edge: el paquete permite comparar directamente los grafos `.rknn` y `.rnpu` con el mismo código Python (`rcdl.TextToSpeech.from_files`), útil para medir latencia y precisión de cada backend antes de decidir un despliegue.
- Verificación de calidad mediante reconocimiento automático: la model card indica que el audio sintetizado, pasado por `ruisv/rcdl-paraformer`, se transcribe de vuelta a su propio texto, lo que habilita tests automáticos de regresión en producción.

## Benchmarks y rendimiento

Datos medidos por el autor en una placa RK3588S con `librknnrt` 2.3.2 y driver NPU 0.9.8, a través de `TextToSpeech` de RCDL:

| Metrica | Valor |
|---|---|
| Una frase → 3,3 s de audio (con Vocos) | 0,90 s (factor de tiempo real 0,27) |
| Decodificador de 512 frames, una llamada | 0,23 s de NPU |
| Error absoluto medio por token de mel frente al modelo en float | 0,05–0,10 log-mel; ninguna duración desviada en un frame |
| Codificador (un núcleo NPU de RK3588S, relojes fijos) | 8,4 ms por llamada |
| Decodificador de 512 frames en runtime propio de RCDL (RK3588S) | 67,9 ms |
| Round-trip de reconocimiento con `rcdl-paraformer` | transcribe de vuelta a su propio texto |

No se han publicado resultados de benchmarks estándar (MOS, MCD, WER) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU de Rockchip RK3588 o RK3588S (plataforma linux-aarch64). No está pensado para GPU ni CPU de escritorio.
- VRAM: no aplica; el modelo reside en la NPU y en memoria del sistema. El paquete completo ocupa 0,1 GB en disco.
- Grafos: codificador de 16,7 MB (`.rknn`) o 15,5 MB (`.rnpu`); decodificador de 42,5 MB (`.rknn`) o 53,6 MB (`.rnpu`); embeddings de 1,6 MB; léxico de 1,3 MB.
- GPU recomendadas: no aplica. No hay soporte para A100, H100 ni RTX 4090 en esta distribución.
- Cabe en consumer GPU: no aplica; requiere NPU Rockchip.
- Opciones de despliegue: RCDL (C++17/Python) mediante `rcdl.TextToSpeech.from_files`; runtime `librknnrt` 2.3.2 para los `.rknn`; runtime NPU propio de RCDL 0.3.0 o superior para los `.rnpu` (sin `librknnrt`, solo el driver `rknpu` del kernel). Instalación vía conda desde `https://mirrors.ruis.ai/conda` y descarga con `hf download`.
- Latencia y throughput: 0,90 s para 3,3 s de audio con Vocos (RTF 0,27); codificador 8,4 ms por llamada; decodificador de 512 frames 0,23 s en `librknnrt` y 67,9 ms en el runtime de RCDL.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / limite | Licencia | Plataforma | Disponibilidad |
|---|---|---|---|---|---|
| `ruisv/rcdl-matcha-tts` | no disponible | 128 tokens de texto; 512 frames (8,2 s) de audio | Apache-2.0 (reserva sobre datos) | NPU RK3588/RK3588S | Hugging Face, grafos `.rknn` y `.rnpu` |
| `csukuangfj/matcha-icefall-zh-en` (modelo base) | no disponible | no disponible | no disponible | sherpa-onnx (CPU, ONNX) | Hugging Face / ModelScope |
| `ruisv/rcdl-vocos` | no disponible | no aplica (vocoder) | no disponible | NPU RK3588/RK3588S | Hugging Face |
| `ruisv/rcdl-paraformer` | no disponible | no disponible | no disponible | NPU RK3588/RK3588S | Hugging Face |

La comparativa se limita al ecosistema del propio autor y al modelo base, ya que no hay datos de benchmarks ni de parámetros que permitan contrastar con otras familias de TTS.

## Limitaciones y advertencias

- Licencia y datos de entrenamiento: la model card declara Apache-2.0, pero advierte de que no especifica con qué datos se entrenó. El modelo zh-en anterior del autor usaba una receta basada en el corpus Baker (BZNSYP, no comercial) y no se aclara si ese dato está presente en este modelo; conviene verificarlo antes de un uso comercial.
- El decodificador no contiene la operación `Sin` nativa de Matcha: se sustituye por un polinomio con plegado exacto a `[0, π/2]`. La model card reporta un error medio de 0,05–0,10 log-mel frente al modelo en float, pero es una aproximación numérica que conviene validar en el dominio de aplicación.
- Solo cubre chino e inglés; no hay soporte para otros idiomas.
- Límites de longitud: el codificador admite hasta 128 tokens de texto y el decodificador hasta 512 frames (8,2 s de audio); frases más largas deben segmentarse.
- Dependencia de plataforma: requiere NPU Rockchip RK3588/RK3588S; no es ejecutable en GPU ni en CPU convencional con esta distribución.
- El front end (normalización, léxico, duración) se ejecuta en CPU entre los dos grafos; el rendimiento total depende también de esa parte.
- Riesgo de alucinación en el sentido de pronunciación incorrecta de términos fuera del léxico o de números y abreviaturas no cubiertos por la normalización; la model card no documenta tasas de error.
- No hay fila de este modelo en la tabla de benchmarks de RCDL; las cifras publicadas proceden del changelog y de mediciones del autor.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ruisv/rcdl-matcha-tts
- Modelo base: https://huggingface.co/csukuangfj/matcha-icefall-zh-en
- Modelo original en ModelScope: https://modelscope.cn/models/dengcunqin/matcha_tts_zh_en_20251010
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Documentación del runtime NPU propio: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Arquitectura Matcha-TTS: https://github.com/shivammehta25/Matcha-TTS
- Vocoder: https://huggingface.co/ruisv/rcdl-vocos
- Reconocedor para verificación: https://huggingface.co/ruisv/rcdl-paraformer
