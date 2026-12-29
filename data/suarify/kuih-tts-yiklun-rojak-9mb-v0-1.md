# Suarify/kuih-tts-yiklun-rojak-9mb-v0.1

## Resumen

Kuih TTS (yeelun_v1) es un modelo de sintesis de voz (text-to-speech) en formato ONNX int8 de 9,27 MB, desarrollado por Suarify. Genera audio mono a 24 kHz a partir de texto en un entorno multilingue de tipo "rojak" que combina ingles, bahasa malayo (BM) y chino mandarin (ZH), incluyendo frases mezcladas entre los tres idiomas. La voz clonada corresponde a un hablante masculino ("Yeelun") y el modelo se distribuye bajo licencia Apache-2.0.

El modelo sigue una arquitectura de dos etapas: una etapa de texto que convierte la entrada en representaciones acusticas (con K = 96 armonicos y voicing a 70 Hz para voz masculina) y una etapa de sonido basada en GAN que sintetiza la forma de onda. Se ha ajustado finamente a partir de la voz de referencia v0.2 sobre 4.103 clips clonados de Yeelun. Es relevante por su tamano reducido (apto para inferencia en CPU con onnxruntime) y por su soporte nativo de code-switching EN/BM/ZH, un caso poco cubierto por los TTS convencionales.

La version v0.1 presenta una calidad vocal algo suave o difusa en la banda de 1-4 kHz debido a que la etapa de sonido se limito a 2.698 pasos de entrenamiento; el autor anuncia una v1.1 con un ajuste mas largo. El modelo expone controles de velocidad, tono (pitch en semitonos, por defecto 0) y rango de entonacion, ademas de un post-filtro de ecualizacion (`--eq`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS de dos etapas: etapa de texto + etapa de sonido basada en GAN |
| Parametros totales | no disponible (peso ONNX int8 de 9,27 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | Ingles (EN), bahasa malayo (BM), chino mandarin (ZH) y mezclas EN/BM/ZH ("rojak") |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`yeelun_v1_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo emplea una ruta directa de dos etapas: una etapa de texto que procesa los IDs de vocabulario (vocab v1.1 tras la capa local) y una etapa de sonido basada en GAN que genera la forma de onda final. La etapa de sonido se ajusto finamente a partir de la voz de referencia v0.2 directamente sobre 4.103 clips clonados de Yeelun, con K = 96 armonicos y voicing a 70 Hz para adecuarse a una voz masculina. La salida es audio mono a 24 kHz.

El entrenamiento de la etapa de sonido se limito a 2.698 pasos (time-capped), lo que el autor atribuye a una voz algo suave o difusa en la banda de 1-4 kHz; el plan es ampliar el ajuste en la version v1.1. El pipeline de sintesis incluye tokenizacion mediante `misaki==0.9.4` con segmentacion y herramientas de fonemas para mandarin, y un post-filtro de ecualizacion (`--eq match|bright|off`) cuya curva se ajusto por voz sobre 120 clips de validacion (desviaciones <= ~1,4 dB respecto al clon). No se informa de datos de RLHF, DPO ni de composicion detallada del dataset de entrenamiento mas alla de los 4.103 clips.

## Capacidades

- Sintesis de voz (TTS) a 24 kHz mono a partir de texto.
- Soporte multilingue de tipo code-switching: ingles, bahasa malayo y chino mandarin, incluidos enunciados mezclados EN/BM, ZH/EN, ZH/BM y MIX_TRI (los tres).
- Control de velocidad (`speed`: 1 normal, >1 mas rapido).
- Control de tono (`pitch` en semitonos, por defecto 0) y de rango de entonacion (`range`: 1 normal, 0.5 mas plano, 1.5 mas vivo).
- Post-filtro de ecualizacion configurable (`match`, `bright`, `off`).
- Clonacion de voz fija a un hablante masculino concreto (Yeelun); no se describe funcionalidad de clonacion arbitraria en inferencia.
- No disponible: tool calling, agentes, razonamiento multi-paso, capacidades de vision o audio de entrada.

## Casos de uso

- Asistentes de voz en Malasia y Singapur: el modelo sintetiza respuestas en enunciados mixtos EN/BM/ZH, que es el patron real de habla de la region, con control de pitch y velocidad para adaptar el registro.
- Generacion de audiolibros y locuciones en bahasa malayo y chino mandarin: la salida a 24 kHz mono es suficiente para narracion y el tamano de 9 MB permite empaquetarlo en aplicaciones de escritorio o moviles.
- Integracion en aplicaciones en tiempo real en el dispositivo (edge): al ser ONNX int8 y ejecutarse con `onnxruntime`, se puede desplegar en CPU sin GPU, por ejemplo en interfaces de voz de kioscos o sistemas embebidos.
- Locuciones publicitarias o de telebanca con mezcla de idiomas: el control de `pitch` y `range` permite ajustar la expresividad sin reentrenar; el filtro `--eq bright` compensa la suavidad en 1-4 kHz.
- Accesibilidad y lectura de notificaciones: sintesis de avisos con speed ajustable (speed > 1) para mensajes largos en un unico idioma o mezclados.
- Prototipado de productos conversacionales multilingues: el pipeline `synth.py` con `misaki` y segmentacion de mandarin permite generar corpus de prueba rapidos para evaluar productos de voz antes de invertir en un TTS mayor.
- Avisos automaticos en transporte y puntos de atencion (segun la muestra etiquetada como "BUS"): frases cortas y repetitivas en varias lenguas sin necesidad de GPU.

## Benchmarks y rendimiento

El autor publica evaluaciones de caracter error de ASR (menor es mejor) sobre conjuntos de validacion:

| Evaluacion | Resultado |
|---|---|
| 10 frases nuevas solo texto (`samples/`), mediana de CER | 0,00 |
| 120 lineas de clonacion en validacion, decodificador con timing/pitch del clip: modelo estudiante | 0,077 |
| 120 lineas de clonacion en validacion, reproduccion del clon | 0,028 |
| Peor caso por idioma mixto: MIX_TRI | 0,38 |
| Segundo peor caso: MIX_ZH_BM | 0,16 |
| Error observado en BM: "lima belas" transcrito como "15" | unica falla en las 10 frases text-only |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de TTS estandar (MOS, MCD) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en GPU; el modelo puede ejecutarse en CPU con `onnxruntime` (peso int8 de 9,27 MB mas overhead de runtime).
- GPU recomendadas: no requerida; si se usa GPU, cualquier GPU con soporte ONNX Runtime (por ejemplo RTX 4090, A100, H100) funcionaria, aunque el modelo no esta escalado para ella.
- Cabe en GPU de consumo: si, y tambien en CPU; no es necesario hardware dedicado.
- Opciones de despliegue: `onnxruntime` con `synth.py` del repositorio GitHub (pip: `onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4` y herramientas de segmentacion/fonemas de mandarin). No se indica soporte nativo de vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo TTS ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos comparativos con otros modelos TTS (Piper, VITS, XTTS, Kokoro, etc.) en la informacion disponible. Por tanto esta comparativa no disponible en cuanto a parametros, rendimiento y latencia.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Kuih TTS yeelun_v1 (este modelo) | int8 9,27 MB (total no disponible) | no aplica | EN/BM/ZH con mezclas | Apache-2.0 | ONNX Runtime |
| Alternativas TTS open source | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad vocal: la etapa de sonido se entreno con tope de 2.698 pasos; el autor advierte de una voz algo suave o difusa en la banda de 1-4 kHz hasta la v1.1.
- Robustez en mezclas: el error de caracter de ASR sube a 0,38 en MIX_TRI y 0,16 en MIX_ZH_BM, frente a 0,077 global en las 120 lineas de validacion; los enunciados con los tres idiomas son el caso mas fragil.
- Unica voz: el modelo esta ajustado a un hablante masculino concreto (Yeelun) y a 70 Hz de voicing; no se documenta soporte para otras voces ni para clonacion arbitraria.
- Cobertura limitada de idiomas: EN, BM y ZH; no se declara soporte para otras lenguas.
- Requisito de vocabulario: la entrada `input_ids` debe venir del vocabulario v1.1 tras la capa local; usar tokenizacion distinta produce salidas invalidas.
- Riesgo de pronunciacion incorrecta en numeros y frases cortas en BM (ejemplo: "lima belas" transcrito como "15").
- Licencia: Apache-2.0 para pesos y codigo, pero el autor declara fuentes de terceros con licencias distintas (CC BY-SA 4.0 para lexicones de wiktionary/hokkien, CC BY 4.0 para fuentes en cantones) cuyos terminos estan en `LICENSE` y `NOTICE` del repositorio GitHub; hay que revisarlos antes de uso comercial.
- Sin garantia: el modelo se distribuye "AS IS", sin responsabilidad del autor.
- Repositorio Hugging Face con 0 descargas y 0 likes en la fecha de consulta; el archivo `yeelun_v1_int8.onnx` no esta en git (`*.onnx` ignorado), por lo que hay que descargarlo explicitamente.
- Nota: no se dispone de datos de sesgos demograficos ni de evaluaciones de robustez fuera de los conjuntos indicados.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-9mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio (configuracion en la model card): `samples/01_BM.wav` a `samples/10_ZH_MY.wav` bajo `https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-9mb-v0.1/resolve/main/samples/`
- Paper, demo o blog adicionales: no disponibles en la informacion proporcionada.
