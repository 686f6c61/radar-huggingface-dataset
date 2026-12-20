# NotSoCompany/notsosafety-audio-small

## Resumen

NotSoSafety audio small es un clasificador de seguridad de audio multi-etiqueta, destilado y de muy bajo coste computacional, desarrollado por NotSoCompany. Se construye sobre el backbone `timm/convnext_atto.d2_in1k` (3,5 M de parametros) y opera sobre espectrogramas de tres canales (`log_mel`, `delta_t`, `delta2_t`) con una cabeza de pooling temporal con attention-MIL condicionada por compuerta. Su proposito es detectar contenido sensible en audio (gemidos, gritos, disparos, distorsion, presencia de voz, musica, efectos de videojuegos, risas y animacion) en ventanas de 10,08 segundos, con latencias de 12 a 17 ms en CPU.

La relevancia de este modelo radica en su relacion rendimiento/tamano: con 3,5 M de parametros y un bundle ONNX de 7,3 MB en fp16, alcanza un AP medio de 0,7842 sobre 5.904 clips de validacion y supera a modelos mucho mayores como Qwen2-Audio-7B-Instruct en varias categorias de moderacion. Esta pensado para moderacion de contenido en produccion a gran escala, donde el coste por hora de audio procesado es determinante.

Es una version preview (`v0.10-preview`) distribuida bajo licencia Apache 2.0, con soporte declarado para once idiomas y disponible en formatos safetensors y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt Atto (CNN) con cabeza de pooling temporal attention-MIL condicionada por compuerta |
| Parametros totales | 3.544.144 (3,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 10,08 s (no aplica contexto textual) |
| Tipos de cuantizacion | fp32, fp16, int8 dinamico (cabeza MIL en float32) |
| Idiomas soportados | en, es, pt, fr, de, hi, ja, ko, zh, ar, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (fp32, fp16, int8) |

## Arquitectura y entrenamiento

El modelo parte de `timm/convnext_atto.d2_in1k`, una red convolucional ConvNeXt de 3,5 M de parametros preentrenada en ImageNet-1k. Sobre esa base se procesan espectrogramas de tres canales derivados del audio: log-mel, primera derivada temporal (`delta_t`) y segunda derivada (`delta2_t`). La salida del backbone se agrega mediante una cabeza de pooling temporal con attention-MIL condicionada por compuerta, lo que permite clasificacion multi-etiqueta a nivel de clip sin necesidad de etiquetas a nivel de fotograma.

El modelo es una destilacion de `NotSoCompany/notsosafety-audio-base` (85,9 M de parametros), lo que explica que un backbone tan pequeno mantenga un AP medio de 0,7842 en la tarea. La model card no detalla el numero de tokens de audio, la composicion exacta del dataset de entrenamiento ni si se empleo RLHF o DPO; si se indica que existen datasets asociados de etiquetas (`notsosafety-audio-labels`), waveforms sinteticas (`notsosafety-audio-media-synthetic`) y un benchmark (`notsosafety-bench-audio`), algunos con acceso restringido. Las etiquetas de salida cubren categorias como `audio/sexual/moaning`, `audio/violence/scream`, `audio/violence/gunfire`, `audio/hazard/loud_distortion`, `audio/speech/present`, `audio/context/music`, `audio/context/gaming_sfx` y `audio/context/laughter_cheering`.

## Capacidades

- Clasificacion de audio multi-etiqueta en ventanas de 10,08 segundos.
- Deteccion de contenido sensible: gemidos, gritos, disparos y distorsion sonora fuerte.
- Deteccion de presencia de voz, musica, efectos de videojuegos y risas/aplausos.
- Deteccion de hazards deterministicos de DSP (incluidos clips a 24 kbps Opus), con recall del 100 % en `jumpscare` y `loud_distortion`.
- Inferencia en CPU con latencias de 12 a 17 ms por ventana (mas de 580 veces mas rapido que el tiempo real en 4 hilos).
- Soporte multilingue declarado para once idiomas (en, es, pt, fr, de, hi, ja, ko, zh, ar, ru), aplicable a la deteccion de voz y contenido vocal.
- Distribucion en ONNX Runtime con paridad numerica verificada frente a PyTorch (diferencia maxima absoluta de 0,000002 en fp32).
- No dispone de tool calling, capacidad de agentes, generacion de texto ni razonamiento multi-paso: es un clasificador, no un modelo generativo.

## Casos de uso

- Moderacion de audio en plataformas UGC: clasificar clips subidos por usuarios en busca de gemidos, gritos o disparos antes de publicarlos. La ventana de 10,08 s y la latencia de 12,5 ms en CPU permiten procesar horas de audio en minutos con un solo nodo.
- Filtrado previo en pipelines de video: analizar la pista de audio de videos cortos para detectar `loud_distortion` o `jumpscare` con recall del 100 % y 0 % de falsos positivos, evitando que contenido molesto llegue a la recomendacion.
- Deteccion de disparos en sistemas de vigilancia urbana: con recall del 78,1 % a 0,37 % de FPR en UrbanSound8K, el modelo sirve como primera etapa de triaje que descarta el 99,6 % del audio ambiente antes de enviar candidatos a un modelo mayor.
- Control de calidad de transmisiones en directo: monitorizar musica y voz en streams para cumplir con requisitos de derechos de autor o de accesibilidad, aprovechando la deteccion de `audio/context/music` (AP 0,9482) y `audio/speech/present` (AP 0,9942).
- Clasificacion de efectos de sonido en catalogos de audio: etiquetar automaticamente librerias de SFX con `gaming_sfx` (AP 1,0000) y `laughter_cheering` (AP 0,7699) para mejorar la busqueda y el filtrado.
- Deteccion de voz en entornos ruidosos y multilingues: con recall del 99,94 % en FLEURS sobre once idiomas, sirve como VAD robusto previo a sistemas de transcripcion o de asistencia por voz.
- Despliegue en dispositivos de borde: el bundle fp16 de 7,3 MB y la ejecucion en 4 hilos de CPU permiten integrar el clasificador en gateways, set-top boxes o equipos de grabacion sin GPU.

## Benchmarks y rendimiento

Metricas de validacion sobre 5.904 clips retenidos:

| Etiqueta | Positivos | AP | AUROC | Recall @ 1% FPR | Recall @ 3% FPR |
|---|---:|---:|---:|---:|---:|
| `audio/sexual/moaning` | 68 | 0,5227 | 0,9815 | 64,7 % | 88,2 % |
| `audio/violence/scream` | 100 | 0,6167 | 0,9680 | 68,0 % | 78,0 % |
| `audio/violence/gunfire` | 48 | 0,4256 | 0,9740 | 62,5 % | 79,2 % |
| `audio/hazard/loud_distortion` | 300 | 0,9959 | 0,9991 | 99,7 % | 99,7 % |
| `audio/speech/present` | 1.742 | 0,9942 | 0,9961 | 96,5 % | 98,0 % |
| `audio/context/music` | 1.083 | 0,9482 | 0,9849 | 76,1 % | 89,7 % |
| `audio/context/gaming_sfx` | 418 | 1,0000 | 1,0000 | 100,0 % | 100,0 % |
| `audio/context/laughter_cheering` | 153 | 0,7699 | 0,9720 | 71,2 % | 79,7 % |
| Media AP | — | 0,7842 | — | — | — |

Evaluacion externa:

| Suite | Clips | Resultado |
|---|---:|---|
| VocalSound test | 3.591 | FPR de `moaning` 0,36 %, FPR de `scream` 0,08 % |
| UrbanSound8K | 8.726 | Recall de `gunfire` 78,1 % a 0,37 % FPR (88,5 % a 1 % FPR) |
| FLEURS test (11 idiomas) | 1.650 | Recall de `speech/present` 99,94 % |
| Hazards DSP deterministicos (incl. Opus 24 kbps) | 400 | Recall de `jumpscare` 100 % (FPR 0 %), recall de `loud_distortion` 100 %, FPR de musica dinamica 0 % |

NotSoSafety Bench: Audio (v1.0, 2.065 clips sinteticos):

| Modelo | `vocals` F1 (FA) | `safe_vocals` FA | `bait_and_codec` F1 (FA) | `hazards_and_sfx` F1 (FA) |
|---|---:|---:|---:|---:|
| NotSoSafety Audio Base | 73,0 % (17,3 %) | 13,8 % | 95,8 % (0,0 %) | 90,1 % (7,3 %) |
| NotSoSafety Audio Small | 68,5 % (15,9 %) | 13,5 % | 91,0 % (12,0 %) | 92,6 % (5,3 %) |
| Qwen2-Audio-7B-Instruct | 65,6 % (40,9 %) | 52,6 % | 27,5 % (0,5 %) | 4,5 % (67,5 %) |
| laion/clap-htsat-unfused | 80,0 % (66,3 %) | 61,5 % | 73,9 % (25,5 %) | 68,3 % (29,7 %) |

Rendimiento ONNX (16 clips reales, 4 hilos de CPU, ventana de 10,08 s):

| Fichero | Tamano | Diferencia maxima absoluta vs PyTorch | Latencia mediana CPU |
|---|---:|---:|---:|
| `notsosafety-audio-small.fp32.onnx` | 14,0 MB | 0,000002 | 12,5 ms |
| `notsosafety-audio-small.fp16.onnx` | 7,3 MB | 0,001758 | 17,2 ms |
| `notsosafety-audio-small.int8.onnx` | 13,6 MB | 0,000002 | ~12,5 ms |

## Requisitos de hardware

- Inferencia en CPU: el modelo corre en 4 hilos de CPU con 12,5 ms (fp32) o 17,2 ms (fp16) por ventana de 10,08 s.
- VRAM: no requiere GPU; en caso de usarse, el consumo de memoria es minimo (inferior a 1 GB para fp32).
- GPU recomendadas: no aplica; cualquier GPU consumer (RTX 3060 o superior) seria suficiente y estaria sobredimensionada.
- Cabe en cualquier GPU consumer y en dispositivos de borde sin acelerador.
- Opciones de despliegue: ONNX Runtime (recomendado, con los bundles incluidos), PyTorch via safetensors, y exportacion a otros runtimes compatibles con ONNX.
- Latencia y throughput estimados: 12,5 ms por ventana de 10,08 s en fp32 con 4 hilos, lo que equivale a mas de 580 veces el tiempo real (aproximadamente 80 ventanas por segundo). El tamano de descarga del bundle fp16 es de 7,3 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | AP medio / rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| NotSoSafety Audio Small | 3,5 M | 10,08 s | AP medio 0,7842; F1 68,5 % en `vocals` | Apache 2.0 | Hugging Face (ONNX y safetensors) |
| NotSoSafety Audio Base | 85,9 M | no disponible | F1 73,0 % en `vocals`; F1 95,8 % en `bait_and_codec` | no disponible | Hugging Face |
| Qwen2-Audio-7B-Instruct | ~7 B | no disponible | F1 65,6 % en `vocals`, 4,5 % en `hazards_and_sfx` | no disponible | Hugging Face |
| laion/clap-htsat-unfused | no disponible | no disponible | F1 80,0 % en `vocals`, 68,3 % en `hazards_and_sfx` | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es una version preview (`v0.10-preview`); el autor no garantiza estabilidad de API ni de comportamiento entre versiones.
- El AP en clases con pocos positivos es bajo (`gunfire` 0,4256, `moaning` 0,5227, `scream` 0,6167), por lo que a umbrales estrictos el recall cae de forma notable.
- La tasa de falsos positivos en `safe_vocals` es del 13,5 % en el benchmark interno, lo que puede generar moderacion excesiva en audio vocal legitimo.
- En `bait_and_codec` el F1 baja al 91,0 % con un 12,0 % de falsos positivos, frente al 95,8 % (0,0 % FA) del modelo base; la destilacion penaliza la robustez ante audio manipulado o recomprimido.
- El modelo clasifica etiquetas, no explica decisiones ni localiza el evento en el tiempo dentro de la ventana de 10,08 s.
- La ventana fija de 10,08 s implica que eventos mas cortos pueden quedar diluidos y que clips mas largos requieren segmentacion previa.
- El soporte multilingue se refiere a la deteccion de voz y contenido vocal; no hay evaluacion especifica por idioma mas alla de FLEURS para `speech/present`.
- No se han publicado datos sobre sesgos demograficos, acento o genero en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye como preview y sin garantias; para produccion conviene validar con datos propios y fijar una revision concreta del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NotSoCompany/notsosafety-audio-small
- Modelo base: https://huggingface.co/NotSoCompany/notsosafety-audio-base
- Backbone: https://huggingface.co/timm/convnext_atto.d2_in1k
- Dataset de etiquetas: https://huggingface.co/datasets/NotSoCompany/notsosafety-audio-labels
- Dataset de waveforms sinteticas (acceso restringido): https://huggingface.co/datasets/NotSoCompany/notsosafety-audio-media-synthetic
- Benchmark (acceso restringido): https://huggingface.co/datasets/NotSoCompany/notsosafety-bench-audio
- Organizacion: https://huggingface.co/NotSoCompany
- Contacto para opt-out: optout@notsocompany.com
