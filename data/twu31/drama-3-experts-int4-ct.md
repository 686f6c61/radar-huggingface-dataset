# Twu31/Drama-3-Experts-INT4-CT

## Resumen

Drama-3-Experts-INT4-CT es una cuantizacion comunitaria del modelo de sintesis de voz Fish Audio Drama 3, un sistema text-to-speech de tipo mezcla de expertos (MoE) con 35.900 millones de parametros totales y aproximadamente 3.000 millones activos por token. Lo desarrolla el usuario Twu31 a partir del checkpoint FP8 oficial de fishaudio/drama-3 (revision del 29 de octubre), y su proposito es reducir el peso del modelo de 39,60 GB a 24,00 GB decimales sin tocar la atencion, los expertos compartidos ni el decodificador de audio, que se mantienen en BF16.

La relevancia de esta version esta en que hace viable el despliegue de un TTS de 35B en GPUs de 48 GB, manteniendo el codec DAC que produce audio a 44,1 kHz. La cuantizacion se aplica unicamente a las 30.720 matrices de expertos enrutados, mediante round-to-nearest simetrico a 4 bits con grupo de 128 y escalas BF16, sin datos de calibracion ni ajuste fino posterior.

El modelo esta pensado para dialogos multi-hablante y sintesis multilingue. Segun el autor, en pruebas pareadas de seis tomas este build y el FP8 original presentaron una toma con un tramo interno de baja energia de al menos 2 segundos, frente a cinco del build denso mas pequeno, lo que lo convierte en la opcion recomendada de las dos variantes comunitarias para dialogos con varios locutores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con decodificador de audio codebook-MTP y codec DAC externo |
| Parametros totales | 35.899.643.008 (35,9B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 INT4 simetrico round-to-nearest, grupo de 128; atencion, expertos compartidos y decodificador en BF16 |
| Idiomas soportados | Multilingue (lista concreta no disponible) |
| Licencia | fish-audio-community-license (other) |
| Formato de pesos | safetensors (compressed-tensors pack-quantized), mas codec.pth |
| Tamano de pesos | 24,00 GB decimales en 29 shards (mas 1,87 GB de codec.pth) |
| Frecuencia de audio de salida | 44,1 kHz |
| Libreria de inferencia | vllm-omni |

## Arquitectura y entrenamiento

El modelo base Drama 3 es un TTS de mezcla de expertos con 35B parametros totales y unos 3B activos, disenado por Fish Audio. Combina capas de atencion y proyecciones Gated DeltaNet, y anade un decodificador de audio basado en codebook-MTP (multi-token prediction sobre el codebook). El codec DAC se carga por separado y genera la forma de onda final a 44,1 kHz. Los detalles completos de arquitectura y entrenamiento estan en el informe tecnico de Drama 3 (arXiv:2610.18010), que no forma parte de la informacion proporcionada en detalle.

Esta build concreta no reentrena el modelo: parte del checkpoint FP8 oficial y reconstruye en FP32 los valores de los expertos enrutados multiplicando por sus escalas FP32 almacenadas (una por bloque de 128x128) antes de redondear a INT4. Los 805 tensores no pertenecientes a expertos se verificaron byte a byte contra el snapshot base. No se uso calibracion ni ajuste fino. Las 251.658.240 escalas de grupo almacenadas resultaron positivas y finitas, y las 32.212.254.720 nibbles empaquetadas quedaron en el rango esperado 1-15. Un desempaquetador independiente comprobo 360 matrices de expertos enrutados (todas las capas y los tres tipos de proyeccion) con un error relativo L2 medio de reconstruccion de 0,120-0,121.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, con salida de audio a 44,1 kHz mediante el codec DAC.
- Dialogo multi-hablante: soporta sintesis de conversaciones con varios locutores, que es el escenario para el que el autor recomienda esta build frente a la densa.
- Multilingue: etiquetado como multilingue, aunque la lista concreta de idiomas no esta disponible.
- Clonacion o condicionamiento por muestras de hablante: los scripts de servicio referencian un directorio de muestras de hablante (speaker-samples).
- Generacion de audio condicionada por plantilla de chat (chat template incluida en el repo).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni razonamiento multi-paso; es un modelo especializado en voz.

## Casos de uso

- Audiolibros y narracion multi-personaje: el modelo puede sintetizar dialogos con varios locutores en una sola sesion, y esta build mantiene la calidad del FP8 en ese escenario segun las pruebas del autor.
- Doblaje y localizacion de contenido: al ser multilingue y trabajar a 44,1 kHz, permite generar pistas de voz para distintos idiomas conservando el timbre mediante muestras de hablante.
- Asistentes de voz en produccion: el despliegue con vLLM-Omni y kernels Marlin WNA16 MoE permite servir el modelo en una GPU de 48 GB, con un perfil de despliegue incluido (deploy-48gb.yaml).
- Generacion de voces para videojuegos: la sintesis multi-hablante y el condicionamiento por muestras facilitan producir lineas de dialogo de varios personajes de forma automatizada.
- Accesibilidad y lectura de contenido: conversion de texto largo a voz de alta fidelidad (44,1 kHz) para lectores de pantalla o servicios de audio bajo demanda.
- Prototipado e investigacion en TTS: al ser una cuantizacion INT4 verificada byte a byte en los tensores no expertos, sirve para estudiar el impacto de la cuantizacion W4A16 en la calidad de audio sin reentrenar.
- Podcasts y contenido conversacional generado: la ventana de dialogo multi-turno con varios hablantes encaja con la produccion de episodios sinteticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo de sintesis de voz. Los unicos datos de evaluacion aportados son cualitativos y de reconstruccion de pesos:

| Metrica | Resultado |
|---|---|
| Error relativo L2 medio de reconstruccion (expertos enrutados) | 0,120-0,121 |
| Escalas de grupo verificadas | 251.658.240 (todas positivas y finitas) |
| Nibbles empaquetadas verificadas | 32.212.254.720 (todas en rango 1-15) |
| Tensores no expertos verificados byte a byte | 805 |
| Prueba pareada de dialogos (6 tomas) | 1 toma con tramo de baja energia >= 2 s (igual que FP8; el build denso tuvo 5) |

## Requisitos de hardware

- VRAM estimada: los pesos cuantizados ocupan 24,00 GB decimales mas 1,87 GB de codec.pth, por lo que se necesita holgura adicional para activaciones BF16 y cache; el perfil incluido se denomina deploy-48gb.yaml, lo que sugiere una GPU de 48 GB como objetivo.
- GPU recomendadas: A100 80 GB, H100, L40S 48 GB o A6000 48 GB; el autor probo con CUDA 13.2 y driver NVIDIA 595.91.07.
- GPU de consumo: con 24 GB de pesos mas codec y overhead, no cabe con comodidad en GPUs de 24 GB; no se documenta soporte para GPUs de consumo en la informacion disponible.
- Despliegue: vLLM 0.31.0 con vLLM-Omni en la revision fijada 9778e52bd1dcdc29d05fdc7d1d3ff776758652e8, compressed-tensors 0.17.0, Transformers 5.14.1, PyTorch 2.13.0+cu130 y FlashInfer 0.7.0.post1; se seleccionan los kernels Marlin WNA16 MoE. Requiere nvcc y nvidia-cuda-mps-control en PATH; el servidor gestiona su propia sesion CUDA MPS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Drama-3-Experts-INT4-CT (este) | 35,9B totales, ~3B activos | no disponible | safetensors INT4 W4A16 + codec.pth | fish-audio-community-license | 24,00 GB; recomendado por el autor para multi-hablante |
| Drama-3-Experts-Dense-INT4-CT | 35,9B totales, ~3B activos | no disponible | safetensors INT4 | fish-audio-community-license | Build densa mas pequena; 5 de 6 tomas con tramo de baja energia |
| fishaudio/drama-3 (FP8 oficial) | 35,9B totales, ~3B activos | no disponible | safetensors FP8 | fish-audio-community-license | 39,60 GB; referencia de calidad del autor |

No se dispone de comparativas con otros modelos TTS (por ejemplo, alternativas de otros laboratorios) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT4 introduce un error de reconstruccion de pesos con L2 relativo medio de 0,120-0,121 en los expertos enrutados; puede degradar matices de prosodia o timbre frente al FP8 en algunos casos.
- El autor documenta que tanto este build como el FP8 presentaron una toma con un tramo de baja energia de al menos 2 segundos en seis pruebas pareadas, es decir, existe riesgo de artefactos o silencios anomalos en dialogos largos.
- Licencia fish-audio-community-license: es una licencia "other" con condiciones especificas; debe revisarse el archivo LICENSE antes de cualquier uso comercial.
- El modelo es multilingue pero no se detalla la lista de idiomas ni la calidad por idioma; el rendimiento fuera de los idiomas principales puede ser inferior.
- La longitud de contexto no esta disponible, lo que limita la planificacion de sintesis de textos muy largos sin fragmentacion.
- El entorno de despliegue esta muy fijado (versiones concretas de vLLM, compressed-tensors, Transformers, PyTorch y CUDA); el autor indica que no se completo una instalacion limpia de extremo a extremo, solo se verifico en el entorno ya fijado.
- El perfil requiere una etapa de vocoder V1 y un runtime que aun la soporte, lo que puede romperse en versiones futuras de vLLM-Omni.
- Riesgo de alucinacion o de pronunciacion incorrecta en texto ambiguo, comun en modelos TTS; no se aportan metricas de inteligibilidad (WER, MOS) en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Twu31/Drama-3-Experts-INT4-CT
- Build densa alternativa: https://huggingface.co/Twu31/Drama-3-Experts-Dense-INT4-CT
- Modelo base (checkpoint FP8, revision 78e5ab79e49aa9a25abe8799eff2c4d73a1c3216): https://huggingface.co/fishaudio/drama-3/tree/78e5ab79e49aa9a25abe8799eff2c4d73a1c3216
- Informe tecnico de Drama 3: https://arxiv.org/abs/2610.18010
- Repositorio vLLM-Omni (revision fijada): https://github.com/vllm-project/vllm-omni/commit/9778e52bd1dcdc29d05fdc7d1d3ff776758652e8
- Release de vLLM 0.31.0: https://github.com/vllm-project/vllm/releases/tag/v0.31.0
