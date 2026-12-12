# smdesai/re-use

## Resumen

RE-USE Core AI V3 es un port optimizado para Apple Silicon del modelo de mejora de voz `nvidia/NVIDIA-NemotronLabs-RE-USE`, desarrollado originalmente por NVIDIA y adaptado por el usuario smdesai. Se trata de un modelo de audio-a-audio de muy pequeno tamano (9,36 millones de parametros) basado en la arquitectura SEMamba (Mamba selectivo bidireccional), disenado para la mejora universal de voz: eliminacion de ruido, dereverberacion y restauracion de senal en condiciones adversas.

La relevancia de esta version concreta reside en su empaquetado para Core AI en iOS (iOS 27.0+), con pesos precompilados AOT para las arquitecturas `h17p`, `h18p` y `h19p`. Incorpora un layout NHWC sin transposiciones, escaneos selectivos Metal bidireccionales fusionados (proyeccion `dt_proj`, broadcast SIMDgroup y epilogos de LayerNorm, con `k=6` bloques TF-Mamba por dispatch) y pesos Mamba empaquetados, lo que permite ejecutar mejora de voz en el dispositivo (on-device) en iPhone sin depender de la nube.

El modelo resuelve el problema de la mejora de audio en tiempo real con un coste computacional minimo, algo critico para aplicaciones moviles donde el consumo energetico y la latencia importan. El repositorio ocupa 0,1 GB e incluye variantes en FP16 mixto y FP32 exacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SEMamba (Mamba selectivo bidireccional, bloques TF-Mamba) |
| Parametros totales | 9,36 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | FP16 mixto (GEMMs/codecs en FP16, escaneos/normas en FP32) y FP32 completo |
| Idiomas soportados | no disponible (procesamiento de senal de voz, independiente del idioma) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | `.aimodel` (fuente Core AI) y `.aimodelc` (AOT compilado); pesos Mamba empaquetados `.f32` y `.f16` |

## Arquitectura y entrenamiento

El modelo se basa en SEMamba, una arquitectura de mejora de voz que sustituye la atencion del transformer por escaneos selectivos de estado (Mamba). El port Core AI V3 aplica un layout NHWC sin transposiciones y fusiona los escaneos selectivos bidireccionales en Metal, incluyendo la proyeccion `dt_proj`, el broadcast SIMDgroup y los epilogos de LayerNorm dentro del mismo kernel, procesando `k=6` bloques TF-Mamba por dispatch. Los pesos se empaquetan en tres ficheros: `mamba_weights_aux.f32` (2,7 MiB, parametros de escaneo/norma/conv1d), `mamba_weights_gemm.f16` (14,0 MiB, proyecciones Mamba en FP16) y `mamba_weights_gemm.f32` (28,0 MiB, proyecciones en FP32).

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; estos datos corresponden al modelo base de NVIDIA y no se detallan en la informacion proporcionada. La innovacion tecnica destacable de esta version es la compilacion AOT para GPU de iOS con kernels Metal fusionados que reducen el numero de dispatches y el trafico de memoria.

## Capacidades

- Mejora de voz universal: eliminacion de ruido, dereverberacion y restauracion de senal.
- Procesamiento audio-a-audio en el dispositivo (pipeline `audio-to-audio`).
- Ejecucion acelerada por GPU en Apple Silicon mediante kernels Metal fusionados.
- Variante FP32 con paridad exacta y variante FP16 mixta para mayor rendimiento.
- Soporte de compilacion AOT para plataformas iOS 27.0+ (`h17p`, `h18p`, `h19p`).
- No soporta generacion de texto, razonamiento, codigo, vision ni tool calling: es exclusivamente un modelo de senal de audio.

## Casos de uso

- Llamadas VoIP en iPhone: el modelo limpia la senal de voz del usuario en tiempo real antes de codificarla, aprovechando su reducido tamano (9,36 M de parametros) para ejecutarse on-device sin latencia de red.
- Notas de voz y transcripcion: preprocesar el audio capturado por la app de dictado para eliminar ruido de fondo y reverberacion antes de pasarlo a un motor ASR, mejorando la tasa de acierto en entornos ruidosos.
- Grabacion de reuniones en movil: mejora de la pista de audio de cada participante antes de la mezcla o el almacenamiento, usando la variante FP16 para minimizar el consumo de bateria.
- Videollamadas y podcasts grabados con el movil: restauracion de la voz del hablante en grabaciones domesticas con reverberacion de sala.
- Asistentes de voz integrados: limpieza de la senal de entrada del microfono antes de la deteccion de palabra clave y el reconocimiento de comandos.
- Accesibilidad auditiva: mejora de la inteligibilidad de audio en apps de amplificacion o subtitulado en directo sobre iPhone, con la variante FP32 cuando se prioriza la fidelidad sobre el rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo esta pensado para memoria unificada de Apple Silicon. Los pesos ocupan aproximadamente 14 MiB (FP16) o 28 MiB (FP32) para las proyecciones Mamba, mas 2,7 MiB de parametros auxiliares.
- GPU recomendadas: GPU integrada de los SoC Apple `h17p`, `h18p` y `h19p` (iPhone con iOS 27.0 o superior).
- Cabe en cualquier dispositivo Apple Silicon objetivo; el tamano del bundle AOT es de aproximadamente 2,6 MiB (FP16 mixto) y 5,0 MiB (FP32).
- Opciones de despliegue: Core AI con bundles `.aimodel` (fuente) o `.aimodelc` (AOT compilado) para `--platform iOS --preferred-compute gpu`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| RE-USE Core AI V3 (este) | 9,36 M | Mamba (SEMamba) | OpenMDW-1.1 | Hugging Face, iOS AOT |
| nvidia/NVIDIA-NemotronLabs-RE-USE | 9,36 M | Mamba (SEMamba) | OpenMDW-1.1 | Hugging Face (modelo base) |
| Alternativas de mejora de voz | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en audio: no procesa texto, codigo ni imagenes.
- Al estar compilado para iOS 27.0+ y arquitecturas concretas (`h17p`, `h18p`, `h19p`), no es portable a otras plataformas sin recompilar.
- La variante FP16 mixta puede presentar diferencias numericas frente a FP32; para paridad exacta debe usarse `v3_fp32`.
- No se dispone de informacion sobre sesgos, tasas de alucinacion o degradacion en condiciones acusticas extremas.
- La licencia OpenMDW-1.1 impone condiciones especificas; debe revisarse antes de un uso comercial.
- El rendimiento real depende del hardware Metal concreto y del driver de iOS.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smdesai/re-use
- Modelo base: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-RE-USE
