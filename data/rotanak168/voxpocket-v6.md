# Rotanak168/VoxPocket-V6

## Resumen
VoxPocket v6.3 es un modelo de texto a voz (TTS) especializado en jemer (khmer) e ingles, desarrollado por Ing Muyleang y distribuido como espejo del repositorio original `muyleanging/VoxPocket-v6`. Se trata de un ajuste fino de VoxCPM 1.5 de OpenBMB, con 0,89 mil millones de parametros y una frecuencia de muestreo de salida de 44,1 kHz. Resuelve un problema concreto: la sintesis de voz de calidad en jemer, un idioma con poca cobertura en modelos TTS comerciales, incluyendo mezcla de codigo jemer-ingles.

El modelo permite clonar una voz subiendo unicamente un clip de audio sin transcripcion, y genera habla en 11 estilos distintos, con soporte de texto largo en una sola llamada mediante una funcion auxiliar `generate_long()`. Su relevancia actual radica en que ofrece una alternativa abierta (Apache-2.0) y ligera (2,0 GB de VRAM tras la carga) frente a modelos mas grandes como VoxCPM2 (2,38 B), con un factor de tiempo real de 0,28 frente a 0,38 en una RTX 5090.

La ficha se basa en la informacion publicada en la model card del repositorio espejo; no se dispone de documentacion adicional del autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS basado en VoxCPM 1.5; se mencionan componentes `audiovae.pth` y tokenizer) |
| Parametros totales | 801.729.856 (aproximadamente 0,89 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limite practico de unos 600 caracteres por llamada; texto largo via `generate_long()`) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, inferencia en PyTorch bf16 segun benchmarks) |
| Idiomas soportados | Jemer (km), ingles (en), y mezcla jemer-ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors`, `audiovae.pth`, tokenizer y `config.json` |
| Frecuencia de muestreo de salida | 44,1 kHz |
| Libreria | `voxcpm` |
| Modelo base | openbmb/VoxCPM1.5 |
| Tamano del repositorio | 3,6 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna mas alla de indicar que deriva de VoxCPM 1.5 e incluye un VAE de audio (`audiovae.pth`), tokenizer y fichero de configuracion. El repositorio incorpora en `code/` el codigo de VoxCPM con el modo de clonacion basado solo en clip de voz (sin transcripcion), y un script `voxpocket_long.py` con la funcion `generate_long()` para sintetizar texto largo.

El entrenamiento se realizo sobre 1.256 horas de audio en jemer, ingles y mezcla jemer-ingles, segun el dataset publicado `muyleanging/VoxPocket-TTS-Khmer-Data`. No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion destacable es la clonacion de voz sin transcripcion y el soporte de mezcla de codigo y 11 estilos en un modelo de menos de mil millones de parametros.

## Capacidades
- Sintesis de voz (TTS) en jemer, ingles y mezcla jemer-ingles.
- Clonacion de voz a partir de un clip de audio sin necesidad de transcripcion.
- Generacion en 11 estilos distintos (no se detallan cuales en la informacion disponible).
- Soporte de texto largo en una sola llamada mediante `generate_long()`, con 10 parrafos de 320-475 caracteres y 174 frases evaluadas.
- Control de emocion (etiqueta `emotion` en los tags del repositorio).
- Salida de audio a 44,1 kHz.
- No se menciona soporte de tool calling, agentes, vision ni audio de entrada mas alla del clip de referencia para clonacion.

## Casos de uso
- Audiolibros y narracion en jemer: el modelo permite sintetizar parrafos largos con `generate_long()` y mantener coherencia de voz gracias a la clonacion por clip, adecuado para contenido editorial en un idioma con poca oferta TTS.
- Atencion al cliente en jemer: integrable en flujos de respuesta automatica donde se necesita voz natural en jemer y mezcla con terminos tecnicos en ingles, con un modelo de 0,89 B que cabe en GPU de consumo.
- Accesibilidad y lectura de pantalla: conversion de texto jemer a voz para aplicaciones de accesibilidad, con 11 estilos para adaptar el tono al contexto.
- Doblaje y locucion de contenido educativo: la mezcla jemer-ingles permite leer materiales bilingues sin cambiar de modelo ni de voz.
- Generacion de contenido para redes sociales: creacion de clips de voz con voz clonada (previa autorizacion) para videos cortos, con un factor de tiempo real de 0,28 que permite generacion casi en tiempo real.
- Prototipado de asistentes de voz: al requerir solo 2,0 GB de VRAM tras la carga y 5,0 GB en pico, es viable en equipos de desarrollo con GPU de gama media-alta.
- Investigacion en TTS de bajos recursos: el modelo y el dataset de 1.256 horas sirven como referencia para experimentos de ajuste fino en idiomas con poca cobertura.

## Benchmarks y rendimiento
Los datos provienen de la model card y comparan VoxPocket v6.3 con VoxCPM2 (2,38 B) y versiones anteriores, usando las mismas voces, textos y ajustes (clip de voz, cfg 2,0, 10 pasos, seed 0). La metrica es el error de letra tras transcripcion con el reconocedor Sota, eliminando espacios y puntuacion.

### Clips cortos (283 clips: 3 voces x 11 estilos x jemer/ingles/mezcla, mas diseno de voz)

| Modelo | Error medio | Perfectos | Clips malos | Ingles | Jemer | Mezcla |
|---|---|---|---|---|---|---|
| VoxCPM2 | 6,5% | 129 | 16 | 11,3% | 0,8% | 3,1% |
| VoxPocket v6.1 | 2,3% | 160 | 0 | 3,0% | 0,3% | 3,0% |
| VoxPocket v6.2 | 4,0% | 154 | 6 | 6,4% | 0,4% | 3,1% |
| VoxPocket v6.3 | 2,7% | 161 | 3 | 3,8% | 0,3% | 3,1% |

### Texto largo en una llamada (10 parrafos de 320-475 caracteres x 3 voces, 174 frases)

| Modelo | Error medio | Mediana | Frases omitidas |
|---|---|---|---|
| VoxCPM2 | 2,9% | 2,6% | 1 / 174 |
| VoxPocket v6.1 | 15,1% | 13,9% | 26 / 174 |
| VoxPocket v6.2 | 2,8% | 2,4% | 1 / 174 |
| VoxPocket v6.3 | 3,4% | 2,5% | 0 / 174 |

### Longitud de texto en una llamada (3 voces, RTX 5090)

| Caracteres | 50 | 100 | 200 | 400 | 600 | 800 | 1.000 |
|---|---|---|---|---|---|---|---|
| VoxCPM2 | 5,3% | 4,7% | 3,6% | 1,9% | 2,5% | 12,3% | 110% |
| VoxPocket v6.2 | 4,7% | 4,4% | 2,5% | 3,2% | 3,4% | 9,4% | 83% |
| VoxPocket v6.3 | 4,1% | 4,1% | 2,4% | 2,6% | 6,5% | 37,5% | 65% |

### Recursos (RTX 5090, PyTorch bf16, mismos ajustes)

| Metrica | VoxPocket v6.3 | VoxCPM2 |
|---|---|---|
| Parametros | 0,89 B | 2,38 B |
| Memoria GPU tras carga | 2,0 GB | 5,0 GB |
| Memoria GPU pico (generacion) | 5,0 GB | 24,1 GB |
| Memoria RAM pico | 6,3 GB | 10,7 GB |
| Tiempo de carga | 10 s | 18 s |
| Factor de tiempo real | 0,28 | 0,38 |

## Requisitos de hardware
- VRAM estimada: 2,0 GB tras la carga y 5,0 GB en pico durante la generacion en bf16, segun mediciones en RTX 5090.
- RAM pico: 6,3 GB.
- GPU recomendadas: los benchmarks se realizaron en RTX 5090; por consumo de VRAM (5,0 GB en pico) cabe en GPU de consumo con al menos 6-8 GB, aunque no se publican mediciones en otras GPU.
- Cabe en GPU de consumo: si, segun el pico de 5,0 GB reportado; no se especifican modelos concretos probados aparte de la RTX 5090.
- Opciones de despliegue: la libreria `voxcpm` con PyTorch, el codigo incluido en `code/` y el script `voxpocket_long.py`; existe una demo en Hugging Face Spaces. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: factor de tiempo real de 0,28 (26% mas rapido que VoxCPM2, con 0,38); tiempo de carga de 10 s.

## Comparativa con modelos similares

| Modelo | Parametros | Memoria GPU pico | Error medio (clips cortos) | Error medio (texto largo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VoxPocket v6.3 | 0,89 B | 5,0 GB | 2,7% | 3,4% | Apache-2.0 | Hugging Face (repo espejo y original) |
| VoxCPM2 | 2,38 B | 24,1 GB | 6,5% | 2,9% | No disponible en la informacion | Hugging Face (referenciado en benchmarks) |
| VoxPocket v6.2 | No disponible | No disponible | 4,0% | 2,8% | Apache-2.0 (segun repositorio) | Hugging Face (referenciado en benchmarks) |
| VoxPocket v6.1 | No disponible | No disponible | 2,3% | 15,1% | Apache-2.0 (segun repositorio) | Hugging Face (referenciado en benchmarks) |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: en TTS se manifiesta como errores de pronunciacion u omision de frases; la model card reporta 0 frases omitidas en texto largo para v6.3, pero el error medio sube por encima de 600 caracteres en una sola llamada.
- Limite de longitud: todos los modelos comparados, incluido VoxCPM2, fallan por encima de unos 800 caracteres en una llamada; el autor recomienda hasta unos 600 caracteres y usar `generate_long()` para textos mas largos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el acceso esta condicionado a un formulario (`extra_gated_fields`) que exige acreditar a "VoxPocket, Ing Muyleang", clonar solo voces con permiso y no suplantar identidades ni generar audio enganoso.
- Caveat de produccion: el repositorio es un espejo de respaldo (`muyleanging/VoxPocket-v6`); todos los creditos pertenecen al autor original. La clonacion de voz sin transcripcion exige el codigo de `code/`, no solo los pesos.
- Idiomas: solo jemer e ingles (y mezcla); no se garantiza soporte de otros idiomas.
- Datos incompletos: no se detallan arquitectura interna, cuantizaciones soportadas ni rendimiento en GPU distintas de la RTX 5090.

## Enlaces
- Repositorio en Hugging Face (espejo): https://huggingface.co/Rotanak168/VoxPocket-V6
- Repositorio original: https://huggingface.co/muyleanging/VoxPocket-v6
- Modelo base: https://huggingface.co/openbmb/VoxCPM1.5
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/muyleanging/VoxPocket-v6-Demo
- Dataset de entrenamiento: https://huggingface.co/datasets/muyleanging/VoxPocket-TTS-Khmer-Data
- Dataset de benchmark: https://huggingface.co/datasets/muyleanging/VoxPocket-v6-Benchmark
- Pagina de donaciones del autor: https://muyleanging.github.io/sota-web/#donate
- Video demo: https://huggingface.co/spaces/muyleanging/VoxPocket-v6-Demo/resolve/main/media/voxpocket_v6_facebook.mp4
