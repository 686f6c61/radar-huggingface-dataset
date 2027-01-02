# Xylolabs/Qwen3-1.7B-DX-M1

## Resumen

Qwen3-1.7B-DX-M1 es un paquete de grafos DXNN precompilados por Xylolabs para ejecutar el modelo Qwen3-1.7B (desarrollado por Qwen Team, Alibaba) sobre el acelerador NPU DEEPX DX-M1. No es un modelo nuevo ni un reentrenamiento: es una cuantización y compilación específica del Qwen3-1.7B en formato propietario dxrt/dxnn, orientada a despliegue en hardware de borde. El problema que resuelve es permitir inferencia de un LLM de 1.700 millones de parámetros en un módulo NPU de bajo consumo (DX-M1 M.2), algo que habitualmente requiere GPUs de varios cientos de vatios.

La cuantización principal emplea W6 en la mayoría de capas (grafos de decode) con W8 en las capas FFN de las capas 24 a 27, y grafos de prompt de 64 filas en W8. El contexto máximo del paquete es de 1.024 tokens, muy por debajo del contexto nativo de Qwen3-1.7B, lo que limita los casos de uso a interacciones cortas. El repositorio ocupa 7 GB e incluye el pack, los grafos y el tokenizador. La relevancia actual radica en que el formato dxrt exige el runtime propietario dx-open-runtime y una placa DX-M1, por lo que su utilidad está restringida a proyectos de inferencia en borde con ese hardware concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), compilado a grafos DXNN para NPU DEEPX DX-M1 |
| Parámetros totales | 1.7B (modelo base Qwen3-1.7B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (límite del pack en DX-M1) |
| Tipos de cuantización | W6 en decode con W8 FFN en capas 24-27; grafos de prompt de 64 filas en W8 |
| Idiomas soportados | no disponible (heredados de Qwen3-1.7B) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN + pack dxrt (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer decoder-only de Qwen3-1.7B, con atención GQA y modo de pensamiento (etiquetas think) en la plantilla de chat. Xylolabs no entrena el modelo: aplica cuantización post-entrenamiento (post-training quantization) mediante su pipeline tensix-bfp-gptq y compila los grafos para el acelerador DX-M1. La cuantización es mixta: W6 para la mayoría de las operaciones de decode y W8 para las capas FFN 24-27 y para los grafos de prompt de 64 filas, que se ejecutan en una fase de prefill separada.

El repositorio se recalibró el 31 de diciembre de 2026 con texto de WikiText-2 y chat de OpenAssistant. Incluye variantes alternativas en subdirectorios `t5/` y `t5.5/` con sus propios packs y grafos (se ejecutan omitiendo `--prefill`). Existe además un paquete de simulación probado con runtime v0.18.0 que coincide con las diez respuestas de referencia del simulador.

## Capacidades

- Generación de texto en modo chat con la plantilla estándar de Qwen3 (incluye etiquetas think para razonamiento interno).
- Razonamiento de cadena de pensamiento: la plantilla de prompt incluye bloque think vacío antes de la respuesta, con la lógica de Qwen3.
- Capacidades heredadas de Qwen3-1.7B (código, matemáticas, multilingüe según el modelo base), condicionadas al contexto reducido de 1.024 tokens.
- Ejecución de inferencia en NPU DEEPX DX-M1 mediante el runtime dx-open-runtime.
- Grafos de prompt de 64 filas con fase de prefill dedicada.
- No dispone de tool calling, visión, audio ni capacidades de agente documentadas en este paquete.

## Casos de uso

- Asistentes locales en dispositivos de borde: con 1.024 tokens de contexto, el modelo puede resolver consultas cortas de un turno o dos en un dispositivo con NPU DX-M1 y bajo consumo (2,55 GiB de memoria NPU), sustituyendo a un servidor en la nube.
- Clasificación y resumen de textos breves: se puede usar la fase de prefill W8 con prompts de hasta 64 filas para extraer etiquetas o resúmenes de documentos cortos.
- Prototipado de pipelines de IA en hardware DEEPX: el paquete sirve como referencia oficial del Model Zoo de Xylolabs para validar el stack dx-open-runtime y dxm1-open antes de desplegar otros modelos en el mismo NPU.
- Automatización de respuestas en sistemas embebidos: integración vía dx_open_llm con un script CLI que lee `prompt.ids` y devuelve tokens en `out/prompt.tokens`, útil para tareas de clasificación o generación determinista sin dependencias de Python pesadas en producción.
- Evaluación comparativa de cuantizaciones: las variantes `t5/` y `t5.5/` permiten comparar calidad de respuestas (25/33 y 26/33 aciertos frente al pack principal) en una tarea fija, útil para decidir el compromiso entre calidad y memoria de NPU.
- Educación y demostración de inferencia en borde: el repositorio incluye instrucciones de instalación y un quickstart reproducible para Ubuntu 26.04, útil en talleres sobre deployment de LLMs en NPU.
- Aplicaciones con requisitos de determinismo: el paquete ha verificado coincidencia exacta de respuestas con el simulador, lo que interesa en validaciones de sistemas críticos.

## Benchmarks y rendimiento

| Prompt rows | Primer token (ms) | Decode (tok/s) | Decode (ms/token) | Memoria NPU |
| --- | ---: | ---: | ---: | ---: |
| 64 | 415,2 | 23,77 | 42,07 | 2,55 GiB |

Condiciones: DX-M1 M.2 sobre PCIe Gen3 x4 (firmware 2.8.1, 1.000 MHz), host Ryzen 5 9600X, dxm1-open 3.2.3, 128 tokens de prompt y 128 de salida, dx-open-runtime v0.7.4, 28 de diciembre de 2026.

Resultados adicionales documentados en la model card: el 2 de enero de 2027, en DX-M1 con runtime v0.18.0, carga de 1,733 s, primer token mediano de 198,2 ms y decode de 23,99 tok/s. Las variantes `t5.5/` obtuvieron 26/33 respuestas correctas y `t5/` 25/33.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Acelerador NPU DEEPX DX-M1 (módulo M.2 sobre PCIe Gen3 x4) obligatorio; el formato dxrt/dxnn no se ejecuta en GPUs convencionales.
- Memoria NPU: 2,55 GiB según el benchmark del pack principal.
- Host validado: Ubuntu 26.04 x86-64 con AVX2/FMA y curl; CPU de referencia Ryzen 5 9600X.
- GPU: no aplica; no cabe en GPU consumer porque el formato de pesos es propietario.
- Opciones de despliegue: runtime dx-open-runtime v0.7.4 (o v0.18.0 en el paquete recalibrado), CLI `dx_open_llm` con flags `--pack`, `--graphs`, `--prefill`, `--ctx 1024`, `--max-new`, `--threads`, `--fast`, `--spin-us`. No hay soporte vLLM, llama.cpp, TGI ni Ollama.
- Latencia y throughput: primer token de 198,2 a 415,2 ms según versión de pack y runtime; decode de 23,77 a 23,99 tok/s; carga de 1,733 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-DX-M1 | 1,7B | 1.024 | NPU DEEPX DX-M1 | Apache 2.0 | HF, 174 descargas |
| Qwen/Qwen3-1.7B (original) | 1,7B | contexto nativo de Qwen3 (no detallado en esta ficha) | GPU genérica | Apache 2.0 | HF |
| Xylolabs/Qwen3-1.7B-DEEPX (pack referenciado en la card) | 1,7B | 1.024 | NPU DEEPX DX-M1 | Apache 2.0 | HF |
| Variantes `t5/` y `t5.5/` del mismo repo | 1,7B | 1.024 | NPU DEEPX DX-M1 | Apache 2.0 | incluidas en el repo |

No se han documentado modelos cuantizados alternativos comparables para DX-M1 en la información disponible.

## Limitaciones y advertencias

- Contexto limitado a 1.024 tokens: cualquier tarea que exija memoria larga o conversaciones de varios turnos extensos queda fuera del alcance del pack.
- Dependencia de hardware propietario: sin una placa DX-M1 y el runtime dx-open-runtime, el repositorio no es ejecutable en GPU o CPU convencional.
- Formato de pesos propietario (dxrt/dxnn): no es compatible con safetensors, GGUF ni con pipelines estándar de Hugging Face (transformers, vLLM, llama.cpp).
- Licencia Apache 2.0 con aviso de marcas: DEEPX y DX-M1 son marcas de DEEPX Co., Ltd., y el proyecto es una iniciativa comunitaria independiente; no implica endorsement de DEEPX.
- Riesgo de alucinación y sesgos heredados de Qwen3-1.7B, acentuados por la cuantización W6 en capas sensibles.
- Idiomas soportados no declarados en el paquete; la calidad multilingüe dependerá de Qwen3-1.7B y de la cuantización.
- Uso comercial permitido por la licencia Apache 2.0, pero la viabilidad en producción está condicionada a la disponibilidad y soporte del runtime y del firmware DX-M1.
- El repositorio ocupa 7 GB, lo que puede ser un inconveniente para despliegues con almacenamiento reducido en el host.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-1.7b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime v0.7.4: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Instalador de uv: https://astral.sh/uv/0.14.0/install.sh
- Assets de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/
- Benchmarks del autor: BENCHMARKS.md en el repositorio del modelo
- Licencia: LICENSE en el repositorio del modelo (Apache 2.0)
- Aviso legal: NOTICE en el repositorio del modelo
