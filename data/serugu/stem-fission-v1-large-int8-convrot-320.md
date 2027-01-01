# Serugu/Stem-Fission-v1-Large-INT8-ConvRot-320

## Resumen

Stem Fission v1-Large INT8 ConvRot 320 es una version cuantizada de forma no oficial del modelo facebook/stem-fission (v1-Large), un sistema de separacion de fuentes musicales desarrollado por Meta. Su funcion es descomponer una mezcla de audio en cuatro pistas o "stems": voz, bateria, bajo y "otro" (el resto de instrumentos). El autor de la cuantizacion es Serugu, que publica el modelo bajo licencia MIT.

El problema que resuelve es el de ejecutar separacion de fuentes de alta calidad en entornos de consumo, concretamente dentro de ComfyUI. Para ello consolida el encoder y los tres separadores del modelo original (cuatro ficheros que suman 4,137 GB) en un unico safetensors de 1,081 GB, lo que supone una reduccion del 73,9% en tamano. La cuantizacion aplica W8A8 ConvRot con group size 256 a 320 capas, manteniendo el resto de pesos en BF16.

Es relevante porque demuestra que es posible reducir drasticamente el peso de un modelo de separacion de audio de gran tamano sin apenas perder calidad medible: en la evaluacion del autor sobre MUSDB18, la version de 320 capas obtiene un SDR medio de 13,5659 dB frente a 13,5810 dB de la version publica de 398 capas, con un tiempo de procesamiento un 2,85% menor. El modelo esta pensado para su uso con el nodo ComfyUI-Song-Stems y un cargador dedicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo original facebook/stem-fission: encoder y tres separadores; 320 capas cuantizadas de 398 (128 capas del encoder y 64 en cada uno de vocals, drums y bass) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | W8A8 ConvRot, group size 256, escalas FP32 por canal de salida, MSE clipping; resto de pesos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT (modelo base de Meta bajo MIT; encoder PupuM2D bajo MIT) |
| Formato de pesos | safetensors (un unico fichero de 1,081 GB) |

## Arquitectura y entrenamiento

El modelo base es Stem Fission v1-Large de Meta, publicado bajo licencia MIT. La arquitectura completa consta de un encoder y tres separadores dedicados a vocals, drums y bass; el cuarto stem, "other", se obtiene como residuo de la mezcla original. La model card no detalla la arquitectura interna del modelo base (tipo de bloque, atencion, cabezas, etc.), solo que la version cuantizada interviene sobre 398 capas lineales en total, de las que 128 pertenecen al encoder y 64 a cada uno de los tres separadores.

La cuantizacion se aplica mediante W8A8 ConvRot con group size 256, escalas FP32 por canal de salida y clipping seleccionado por error cuadratico medio (MSE). De las 398 capas, 320 se cuantizan a INT8 y las 78 restantes se conservan en BF16. El autor justifica la eleccion de 320 capas por un compromiso entre velocidad y calidad: la version de 320 capas procesa tres extractos de 6,80 segundos en 26,9685 segundos en una RTX 5070 Ti, frente a 27,5224 segundos de la variante de 398 capas, a costa de 0,0151 dB menos de SDR medio en seis extractos.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, numero de tokens o horas de audio, ni sobre si hubo fases de ajuste fino o refinamiento. El modelo cuantizado no se ha reentrenado: solo se ha comprimido.

## Capacidades

- Separacion de audio en cuatro stems: voz, bateria, bajo y "otro" (residual).
- Procesamiento de audio a audio mediante pipeline `audio-to-audio`.
- Integracion especifica en ComfyUI a traves del nodo ComfyUI-Song-Stems y un cargador dedicado (`Load Stem Fission (INT8 ConvRot)`).
- Soporte de audio de entrada en extractos; la evaluacion del autor cubre extractos de 6,80 segundos, aunque no se especifica un limite maximo de duracion.
- No ofrece generacion de texto, razonamiento, codigo, vision ni capacidades multilingues: es un modelo especializado exclusivamente en separacion de fuentes musicales.
- No dispone de tool calling ni de soporte de agentes.

## Casos de uso

- Creacion de karaokes y pistas instrumentales: el modelo separa la voz del resto de la mezcla, permitiendo generar una pista vocal aislada y una base instrumental para karaoke.
- Remezclas y produccion musical: los stems separados permiten atenuar o sustituir la bateria o el bajo manteniendo la voz y el resto de instrumentos.
- Limpieza y restauracion de grabaciones: aislar voces para reducir ruido en grabaciones antiguas o de directo antes de editar.
- Analisis musical automatico: disponer de bateria y bajo aislados facilita la deteccion de tempo, beats y lineas de bajo en pipelines de analisis.
- Composicion y sampling creativo: extraer fragmentos de voz o bateria de una mezcla para reutilizarlos en producciones nuevas.
- Edicion en flujos ComfyUI: integrar la separacion en un workflow existente de ComfyUI que encadene separacion, procesado de stems y exportacion, aprovechando el ahorro de 73,9% en almacenamiento.
- Despliegue en GPU de consumo: ejecutar separacion en equipos con una RTX 5070 Ti u otras GPU BF16, donde la version original de 4,137 GB llegaria con mas holgura a los limites de memoria.

## Benchmarks y rendimiento

El autor publica mediciones propias sobre extractos de MUSDB18 de 6,80 segundos, ejecutando cada version en la misma GPU con el orden de ejecucion rotado. La latencia se mide sobre tres extractos (primera pasada) y el SDR sobre seis extractos y cuatro stems, calculado por error en dominio temporal.

| Version | Tiempo total (3 extractos) | SDR medio (6 extractos) |
|---|---:|---:|
| 320 capas, esta distribucion | 26,9685 s | 13,5659 dB |
| 398 capas, control con 320 capas fijas | 27,5224 s | 13,5807 dB |
| 398 capas, publica de Duong0211 | 27,7600 s | 13,5810 dB |

La version de 320 capas es un 2,85% mas rapida que la publica de 398 capas y un 2,01% mas rapida que la de control. En SDR, la publica de 398 capas supera a la de 320 en 0,0151 dB de media; por pista, el resultado es de 3 victorias y 3 derrotas. El autor advierte que no se han evaluado pistas largas, otras GPU, percepcion auditiva ni comparacion con el modelo original sin cuantizar.

## Requisitos de hardware

- GPU NVIDIA con soporte BF16; el modelo requiere CUDA.
- Dependencias especificas: `comfy-kitchen` (backend CUDA) y `int8_linear` con soporte ConvRot.
- El tamano del fichero (1,081 GB) no equivale a la VRAM real de inferencia, que no se especifica en la model card.
- Entorno validado por el autor: Windows, ComfyUI 0.48.0, PyTorch 2.11.0+cu130, comfy-kitchen 0.2.43 y RTX 5070 Ti.
- Modo de carga indicado: `high` en el workflow de ComfyUI.
- Rendimiento medido en RTX 5070 Ti: 26,9685 s para tres extractos de 6,80 s (aproximadamente 1,3x tiempo real por extracto en esa configuracion).
- Opciones de despliegue: ComfyUI con el nodo ComfyUI-Song-Stems y el cargador dedicado `Load Stem Fission (INT8 ConvRot)`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de texto.

## Comparativa con modelos similares

| Version | Capas cuantizadas | Tamano | SDR medio (6 extractos) | Tiempo (3 extractos) | Licencia | Origen |
|---|---|---:|---:|---:|---|---|
| Esta distribucion | 320 | 1,081 GB | 13,5659 dB | 26,9685 s | MIT | Serugu |
| Control 320/398 | 320 | aproximadamente 1,081 GB | 13,5807 dB | 27,5224 s | MIT (base) | Control del autor |
| Publica 398 capas | 398 | no disponible | 13,5810 dB | 27,7600 s | MIT (base) | Duong0211 |
| facebook/stem-fission v1-Large | sin cuantizar | 4,137 GB (4 ficheros) | no medido en la model card | no medido en la model card | MIT | Meta |

## Limitaciones y advertencias

- La cuantizacion pierde 0,0151 dB de SDR medio frente a la version publica de 398 capas; el autor reconoce que no se ha comparado contra el modelo original sin cuantizar, por lo que la perdida real frente al modelo base es desconocida.
- Medidas obtenidas solo en tres y seis extractos de 6,80 segundos; no hay datos para pistas completas ni para otras GPU.
- Sin evaluacion perceptual (escucha) ni metricas subjetivas.
- El modelo esta restringido a audio: no tiene capacidades de texto, codigo, vision ni multilingues.
- Requiere dependencias concretas no estandar (comfy-kitchen con ConvRot e `int8_linear`); no funciona con el cargador estandar de Stem Fission, que descarga los pesos originales.
- No se documenta el limite de duracion de audio de entrada ni el consumo de VRAM real.
- No se especifican sesgos, riesgos de alucinacion ni composicion del dataset de entrenamiento del modelo base.
- La licencia MIT del modelo base y del encoder PupuM2D permite uso comercial, pero cada dependencia externa (comfy-kitchen, int8_linear, ComfyUI) tiene su propia licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Serugu/Stem-Fission-v1-Large-INT8-ConvRot-320
- Modelo base (Meta): https://huggingface.co/facebook/stem-fission
- Version publica de 398 capas (Duong0211): https://huggingface.co/Duong0211/stem_fission/tree/46a1c390722fda698de99380b14f21c1f84dac11
- Paper de Stem Fission: https://arxiv.org/abs/2612.27694
- Implementacion oficial: https://github.com/facebookresearch/stem-fission
- Nodo ComfyUI-Song-Stems: https://github.com/b2renger/ComfyUI-Song-Stems/tree/ae2fc2eb6aec2f7ffe36bc1f4a9f2ab2a92810e1
- comfy-model-tools: https://github.com/Comfy-Org/comfy-model-tools
- Verificacion SHA256: https://huggingface.co/Serugu/Stem-Fission-v1-Large-INT8-ConvRot-320/blob/main/SHA256SUMS
- Licencia MIT del modelo: https://huggingface.co/Serugu/Stem-Fission-v1-Large-INT8-ConvRot-320/blob/main/LICENSE
- Licencia del encoder PupuM2D: https://huggingface.co/Serugu/Stem-Fission-v1-Large-INT8-ConvRot-320/blob/main/LICENSE_PupuM2D
