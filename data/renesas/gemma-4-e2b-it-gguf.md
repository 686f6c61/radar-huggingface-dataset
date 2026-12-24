# Renesas/Gemma-4-E2B-it-GGUF

## Resumen

Renesas/Gemma-4-E2B-it-GGUF es un paquete de distribucion en formato GGUF de Gemma-4-E2B-it, el modelo de lenguaje de la familia Gemma 4 de Google ajustado por instrucciones, empaquetado por Renesas Electronics para su ejecucion en la plataforma automotriz y de alto rendimiento R-Car X5H con unidad de procesamiento neural NPX6. El objetivo no es ofrecer un modelo nuevo, sino un artefacto especifico de despliegue (cuantizaciones, binarios y graficas optimizadas para NPU) que permite ejecutar inferencia de texto en hardware embebido de Renesas con una huella de memoria reducida.

La arquitectura subyacente es un transformer decoder-only de tipo "E2B" (elastic parameters) con ~4.647.450.147 parametros totales segun los metadatos del Hub, aunque el autor describe un modelo con ~2B de parametros efectivos. Esta version se limita a entrada y salida de texto; imagen, audio y video se anuncian como capacidades en hoja de ruta parcialmente implementada (audio) o futura (imagen y video).

Su relevancia radica en que demuestra la integracion real de un LLM instructivo de ~2B efectivos en un NPU (NPX6) con rendimiento medido: 11,3 tokens/s en FP16 y 27,2 tokens/s en W4A16 en una sola NPU de 12 nucleos a 1066 MHz. El paquete incluye un runner Linux, firmware y graficas cuantizadas int4/int8 ya compiladas para la placa R-Car X5H.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 decoder-only (E2B, parametros elasticos) |
| Parametros totales | 4.647.450.147 (metadatos Hub); ~2B efectivos segun el autor |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (GGUF F16) y W4A16 (4-bit pesos, 16-bit activaciones) en hoja de ruta; graficas NPU int4/int8 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (F16) y safetensors para el codificador de audio |

## Arquitectura y entrenamiento

Gemma-4-E2B-it deriva del modelo google/gemma-4-E2B-it, un transformer decoder-only de la familia Gemma 4 con parametros "elasticos" (el sufijo E2B indica ~2B efectivos). El repositorio de Renesas no anade entrenamiento propio: distribuye los pesos del modelo base junto con graficas de inferencia compiladas para la NPU NPX6, cuantizadas internamente en int4 e int8, mas un runner para Linux. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el metodo de alineacion (RLHF/DPO) del modelo base.

Detalles tecnicos del paquete: el GGUF FP16 ocupa 9,3 GB y contiene 601 tensores; el runner lee los pesos de texto del GGUF y, si se habilita audio, carga el codificador de audio desde un safetensors separado de ~615 MB (752 tensores: `model.audio_tower.*` y `model.embed_audio.*`). El instalador incluye 14 ELFs de firmware por cada NPU, modulos de nucleo (snps_accel, snps_arcsync, snps_rproc) y graficas con sus coeficientes int4/int8 de ~2,5 GB. Todo esta precompilado para la placa: no se compila nada en el dispositivo.

## Capacidades

- Generacion de texto y chat conversacional (entrada y salida solo de texto en esta version).
- Ajuste por instrucciones del modelo base (E2B-it).
- Entrada de audio opcional mediante un codificador de audio separado (wav 16 kHz mono, hasta 30 segundos).
- Encodificacion de audio medida en hardware: 81,6 ms para un clip de 30 segundos en W8A8.
- Plantilla de chat incluida (`chat_template.jinja`).
- Soporte de tool calling / function calling: no disponible en la documentacion de este repositorio.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentacion de este repositorio.
- Capacidades multilingues: no disponibles.
- Image y video input: anunciados como "coming soon".

## Casos de uso

- Asistentes conversacionales embebidos en el vehiculo: el runner ejecuta chat de texto sobre la NPU NPX6 dentro del sistema R-Car X5H, sin GPU dedicada, con 27,2 tokens/s (cold) o 29,5 tokens/s (warmup) en W4A16, suficiente para interacciones de voz-a-texto y texto-a-respuesta en cabina.
- Procesamiento de comandos de voz con audio: el codificador de audio acepta clips de hasta 30 segundos (16 kHz mono) y los transcribe/procesa en 81,6 ms, permitiendo pipelines de asistente en el borde sin salir del SoC.
- Informacion operativa en pantallas de instrumentacion: generar resumenes o mensajes para el cuadro de instrumentos a partir de datos del vehiculo, aprovechando que el paquete incluye toda la pila (kernel modules, firmware, runner) preintegrada.
- Inferencia local en cajas de gateway o centralitas con xOS v4.34: el repositorio ofreceria un artefacto listo para instalar con `setup_npu.sh` y un unico ejecutable (`gemma4-e2b-runner <PROMPT>`), reduciendo el trabajo de integracion en produccion automotriz.
- Prototipado de agentes para pruebas de hardware (HIL): el autor reporta mediciones con hardware-in-the-loop; el runner permite evaluar el modelo en placa real antes de fijar un diseño de producto.
- Tareas de generacion de texto en equipos con restriccion de memoria: el modelo E2B con ~2B efectivos y cuantizacion W4A16 encaja en presupuestos de memoria menores que un LLM de 7B, habilitando asistentes en paneles y dispositivos con recursos acotados.
- Evaluacion de la puerta Gemma 4 para fabricantes Tier-1: el paquete permite probar calidad de chat/instrucciones del modelo base de Google sobre hardware Renesas, con la hoja de ruta hacia audio, imagen y video como ventaja comercial.

## Benchmarks y rendimiento

El repositorio publica rendimiento medido (no precision de benchmarks) sobre Renesas R-Car X5H (xOS-v4.34, NPX_Custom), 1 NPU, 12 nucleos, 1066 MHz, batch size 1, entrada de texto:

| Modelo | Precision | Dispositivo | Rendimiento | Tipo |
|---|---|---|---|---|
| decode | FP16 | X5H · 1 NPU · 12 core · 1066 MHz | 11,3 tokens/s | Medido |
| decode | W4A16 | X5H · 1 NPU · 12 core · 1066 MHz | 27,2 tokens/s (cold), 29,5 tokens/s (warmup) | Medido |
| prefill | W4A16 | X5H · 1 NPU · 12 core · 1066 MHz | input 829 tokens: 0,708 s @ 1170 tps (cold); 0,577 s @ 1436 tps (warmup) | Medido |
| audio-encode | W8A8 | X5H · 1 NPU · 12 core · 1066 MHz | clip de 30 s: 81,6 ms | Medido |

En precision (MMLU, HumanEval, GSM8K u otros) el autor indica: "TBD — not yet measured/published for this repo". No se han publicado resultados de benchmarks de precision en la informacion disponible.

## Requisitos de hardware

- Plataforma obligatoria: placa Renesas R-Car X5H (b001, doble NPX48K, acceso root) con xOS-v4.34 y NPU NPX6. El paquete no esta pensado para ejecutarse con el stack estandar de GPU o CPU.
- Almacenamiento libre: ~2 GB para el paquete de instalacion y ~2,5 GB adicionales una vez instalado (graficas con coeficientes int4/int8).
- Pesos de texto: `gemma-4-E2B-it-F16.gguf`, 9,3 GB, 601 tensores.
- Pesos de audio (opcional): `gemma-4-E2B-it-audio.safetensors`, ~615 MB, extraibles del checkpoint de 10 GB de google/gemma-4-E2B-it mediante peticiones HTTP range.
- GPU recomendadas: no disponible; el artefacto es para NPU integrada en SoC Renesas, no para A100/H100/RTX 4090.
- Consumer GPU (RTX 4090, etc.): no es el escenario documentado; el paquete se distribuye como binarios y graficas especificas de la placa, por lo que no hay soporte declarado para llama.cpp, Ollama, vLLM o TGI en este repositorio.
- Despliegue: instalador Linux autodescomprimible (`gemma4-e2b-runner-0.1.0-Linux.sh` para FP16, `gemma4-e2b-runner-0.3.0-Linux.sh` para W4A16), `setup_npu.sh` para inicializar la NPU y ejecucion con `./gemma4-e2b-runner <PROMPT>`.
- Latencia y throughput estimados: ver tabla anterior (11,3 tokens/s FP16; 27,2-29,5 tokens/s W4A16; prefill 1170-1436 tokens/s; audio-encode 81,6 ms por 30 s).

## Comparativa con modelos similares

No hay datos comparativos publicados en la informacion disponible que enfrenten este paquete con alternativas. Como referencia de categoria, la tabla siguiente resume lo que se puede inferir sin inventar datos adicionales:

| Aspecto | Renesas/Gemma-4-E2B-it-GGUF | google/gemma-4-E2B-it (base) | Otros GGUF comunitarios de Gemma 4 E2B |
|---|---|---|---|
| Parametros totales | 4.647.450.147 (Hub); ~2B efectivos | Igual (es el modelo fuente) | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Licencia | gemma | gemma | no disponible |
| Hardware objetivo | NPU NPX6 en R-Car X5H | GPU/CPU genericos | CPU/GPU genericos (chasqui) |
| Cuantizaciones | FP16 y W4A16 (graficas int4/int8) | pesos completos | no disponible |
| Rendimiento | 11,3 / 27,2 / 29,5 tokens/s en NPU | no disponible | no disponible |

## Limitaciones y advertencias

- Version text-only en esta entrega: sin imagen, video ni (en la documentacion principal) audio; el soporte de imagen y video figura como "coming soon".
- Precision (exactitud de respuestas): sin benchmarks publicados; el autor marca la seccion de precision como "TBD". No hay evidencia de calidad en tareas estandar.
- Dependencia cerrada de hardware: requiere placa R-Car X5H con NPU NPX6 y xOS-v4.34; no es un GGUF portable para llama.cpp, Ollama o GPU de escritorio.
- Riesgo de alucinacion: inherente a un LLM de ~2B efectivos; el paquete no documenta medidas de mitigacion.
- Sesgos e idiomas: no se especifica la cobertura linguistica ni se documentan sesgos del modelo fuente en esta information.
- Licencia: Gemma Terms of Use; uso comercial permitido con condiciones que deben revisarse (restricciones de uso prohibido y obligaciones de politica de uso aceptable).
- Mantenimiento: el artefacto se actualiza con fecha 2026-12-23 y el autor Renesas no tiene historial de seguimiento destacado en el Hub; conviene verificar integridad con los hash SHA-256 proporcionados.
- Dependencia de artefactos externos: el GGUF F16 se descarga desde un tercero (SthRen0125) y el audio requiere extraccion selectiva del checkpoint de Google, lo que anade riesgo de cadena de suministro.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Renesas/Gemma-4-E2B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Model card oficial de Gemma 4: https://ai.google.dev/gemma/docs/core/model_card_4
- Banner de Gemma 4: https://ai.google.dev/gemma/images/gemma4_banner.png
- Descarga del GGUF F16 (tercero): https://huggingface.co/SthRen0125/google_gemma-4-E2B-it/resolve/main/gemma-4-E2B-it_text_model_gguf/gemma-4-E2B-it-F16.gguf
- Renesas Electronics: https://www.renesas.com/en
- Renesas productos y microcontroladores: https://www.renesas.com/en/products y https://www.renesas.com/en/products/microcontrollers-microprocessors
- Wikipedia Renesas Electronics: https://en.wikipedia.org/wiki/Renesas_Electronics
