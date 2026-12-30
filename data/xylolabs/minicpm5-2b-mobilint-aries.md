# Xylolabs/MiniCPM5-2B-Mobilint-ARIES

## Resumen

MiniCPM5-2B-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo openbmb/MiniCPM5-2B, compilado específicamente para aceleradores NPU Mobilint ARIES (MLA100). Lo publica Xylolabs bajo su licencia propietaria, tomando como base el modelo Apache 2.0 de OpenBMB (commit `d51d4c66ed`). Su función es ejecutar un Transformer denso de 2B parámetros en hardware NPU dedicado con una cuantización híbrida W8A16 (`Global8`) que ocupa 2,83 GB en disco y 2,12 GiB de DRAM en la NPU.

El modelo resuelve el problema de desplegar un LLM de 2B en dispositivos locales de bajo consumo energético y sin GPU: los datos medidos en MLA100 reportan 22,47 tokens/s en generación y 23,98 W de potencia. Es relevante ahora porque el ecosistema `mblt-open-compiler` / `mblt-open-runtime` / `aries-open-driver` permite compilar y ejecutar modelos cuantizados directamente sobre NPU con una pérdida de calidad mínima (KL de 0,0043 en WikiText-2 y 0,0073 en prompts de chat frente a FP32).

Al tratarse de una cuantización, las capacidades de razonamiento, código, matemáticas y tool use heredan las del modelo base MiniCPM5-2B, pero están condicionadas a la precisión cuantizada y a la ventana de contexto original, cuyos datos específicos no se detallan en la información disponible para el paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base MiniCPM5-2B, familia LLaMA-like) |
| Parametros totales | 2B (según nombre y modelo base; cifra exacta no disponible) |
| Parametros activos | No aplica (denso) |
| Longitud de contexto | No disponible en la información del paquete |
| Tipos de cuantizacion | W8A16 (`Global8`), empaquetado en `mxqpack` |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Xylolabs Proprietary License 1.0 para los archivos compilados; Apache 2.0 para el modelo base |
| Formato de pesos | `.mxqpack` (formato propietario del bundle NPU; no GGUF ni safetensors) |

Dato adicional: tamaño del repositorio 2,8 GB; tamaño del archivo principal 2,83 GB; uso de DRAM NPU 2,12 GiB.

## Arquitectura y entrenamiento

El modelo subyacente es MiniCPM5-2B, un Transformer denso de aproximadamente 2B parámetros desarrollado por OpenBMB, segundo modelo de la serie MiniCPM5 tras MiniCPM5-1B. Está entrenado con la misma receta de entrenamiento que la serie y orientado a despliegue local y en dispositivos con recursos limitados. Los detalles sobre número de tokens de entrenamiento, composición del dataset, datasets utilizados y si se aplicó RLHF, DPO u otras técnicas de alineamiento no están disponibles en la información proporcionada.

El paquete publicado por Xylolabs no reentrena el modelo: aplica cuantización W8A16 con esquema `Global8` (agrupación de 8 bits/8 canales globales según la nomenclatura del bundle) y compila el grafo para la NPU MLA100 mediante `mblt-open-compiler` (build de desarrollo anterior a `v0.1.1`). La inferencia se ejecuta con `mblt-open-runtime` (`v0.1.5` o posterior) sobre `aries-open-driver` (`1.15.0`), con prefill por lotes de 8 núcleos (`M=64`). El 2026-12-28 se reconstruyó el archivo `.mxqpack` sin cambios en pesos, tamaño ni resultados.

## Capacidades

- Generación de texto en inglés, chino y multilingüe (el modelo base declara soporte multilingüe).
- Razonamiento, código y matemáticas: el modelo base se posiciona como SOTA en su clase 2B y competitivo frente a modelos de 4B en tareas de código y matemáticas.
- Comprensión de contexto largo (según las ventajas declaradas del modelo base; la longitud exacta no está disponible).
- Tool calling y uso de funciones: el modelo base declara ventajas en tool use y tareas agénticas.
- Razonamiento multi-paso y tareas agénticas (según el modelo base).
- Ejecución local en NPU Mobilint ARIES (MLA100) sin GPU, con perfil de consumo de ~24 W.
- Modo chat mediante el subcomando `aries-rt pack-llm ... --chat`.
- Prefill por lotes de 8 núcleos (`Global8`) para mejorar el TTFT.
- No se dispone de información sobre capacidades de visión, audio ni modo "thinking" en el paquete.

## Casos de uso

- Asistente de chat local en inglés y chino: ejecutar `aries-rt pack-llm` con `--chat` sobre un dispositivo con NPU MLA100 permite conversaciones de texto sin GPU dedicada, con 22,47 tokens/s de generación, adecuado para asistentes embebidos o de escritorio.
- Atención al cliente en dispositivo: el modelo base está orientado a despliegue local y a soportar tool use; puede gestionar diálogos multi-turno reduciendo la dependencia de la nube y con un consumo de 23,98 W.
- Autocompletado y generación de código en entornos de desarrollo con recursos limitados: el modelo base destaca en código y tool calling, y el bundle puede integrarse en un flujo local que llame al runtime de ARIES para tareas de autocompletado o explicación de código.
- Razonamiento matemático y resolución de problemas cortos: el modelo base declara ventajas en matemáticas en su clase; el despliegue cuantizado permite ejecutarlo en equipos modestos donde un 2B en FP16 sería excesivo.
- Prototipos de agentes multi-paso: el soporte de tool calling del modelo base y el prefill por lotes de 8 núcleos permiten arrancar demos agénticas sobre NPU con TTFT de 101,3 ms a 13 tokens de prompt.
- Despliegue en entornos con restricciones energéticas: el consumo medido de 23,98 W y 1,067 J/token lo hacen apto para dispositivos de borde, kioscos o soportes autónomos donde no hay GPU compatible.
- Evaluación de cuantización y benchmarking de NPU: útil para investigación reproducible de cuantización W8A16 sobre hardware dedicado, con métricas documentadas de KL y top-1 (95,31% WikiText-2, 95,70% chat).

## Benchmarks y rendimiento

Datos publicados en la model card (medidos en MLA100, PCIe 4.0 x8, fw 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación greedy, prefill Global8 M=64):

| Métrica | Valor |
|---|---|
| Calidad WikiText-2 (256 tokens) | KL 0,0043; 95,31% top-1 frente a HF FP32 |
| Calidad chat EN+KO | KL 0,0073; 95,70% top-1 frente a HF FP32 |
| Throughput de generación (`tg128`) | 22,47 tok/s |
| TTFT a 13 tokens de prompt | 101,3 ms |
| Consumo | 23,98 W |
| Energía por token | 1,067 J/tok |
| Tamaño del archivo | 2,83 GB |
| DRAM en NPU | 2,12 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para este paquete.

## Requisitos de hardware

- Acelerador obligatorio: NPU Mobilint ARIES (MLA100); no se ejecuta en GPU o CPU estándar porque el formato `.mxqpack` es propietario de la NPU.
- DRAM en NPU estimada: 2,12 GiB para el bundle W8A16 `Global8`.
- Tamaño en disco del bundle: 2,83 GB (repositorio 2,8 GB).
- Software requerido: `mblt-open-runtime` v0.1.5 o posterior, `aries-open-driver` 1.15.0, dispositivo en `/dev/aries0`, y `mblt-open-compiler` (build de desarrollo anterior a v0.1.1) para compilar.
- No cabe en GPU de consumo porque el formato no es soportado por runtimes CUDA; no hay opciones equivalentes en llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput medidos: 22,47 tok/s y TTFT de 101,3 ms en la configuración de referencia.
- Host probado: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, PCIe 4.0 x8.

## Comparativa con modelos similares

| Aspecto | MiniCPM5-2B-Mobilint-ARIES | openbmb/MiniCPM5-2B (base) | MiniCPM5-1B (base) |
|---|---|---|---|
| Parámetros | ~2B (heredados) | ~2B | ~1B |
| Arquitectura | Transformer denso | Transformer denso | Transformer denso |
| Proposito | Ejecución en NPU MLA100 | Referencia FP (Apache 2.0) | Modelo más pequeño |
| Contexto | No disponible | No disponible en la info | No disponible en la info |
| Formato | `.mxqpack` W8A16 | Pesos del hub (formato no detallado) | Pesos del hub (no detallado) |
| Licencia | Xylolabs Proprietary 1.0 (compilado) / Apache 2.0 (base) | Apache 2.0 | Apache 2.0 |
| Hardware | NPU ARIES MLA100 | GPU/CPU estándar | GPU/CPU estándar |
| Rendimiento | 22,47 tok/s, 23,98 W, KL 0,0043-0,0073 | No disponible | No disponible |
| Disponibilidad | Repo público en HF, licencia propietaria | Público en HF | Público en HF |

No se dispone de otros modelos embebidos de la misma categoría (cuantizados para NPU Mobilint) en la información proporcionada.

## Limitaciones y advertencias

- El formato `.mxqpack` solo es compatible con la NPU Mobilint ARIES (MLA100) y su stack propietario; no es portátil a GPU convencional ni a runtimes estándar como llama.cpp, Ollama, vLLM o TGI.
- La licencia Xylolabs Proprietary 1.0 se aplica a los archivos compilados y textos; el modelo base queda bajo Apache 2.0. Es necesario revisar los términos de la licencia para uso comercial del bundle compilado.
- El modelo base puede alucinar y reproducir sesgos de sus datos de entrenamiento; no hay información sobre mitigaciones ni evaluaciones de sesgo.
- El soporte multilingüe se declara para inglés, chino y multilingüe; la calidad fuera de esos idiomas no está verificada (la model card advierte de que versiones antiguas de `aries-rt` tokenizan mal thai, hindi y scripts similares, corregido en v0.1.5).
- La cuantización W8A16 introdujo una pérdida medida de ~0,4% de top-1 en WikiText-2 y chat; no se publican otras evaluaciones (razonamiento, código, matemáticas) del paquete cuantizado.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Mobilint, Inc.; "Mobilint" y "ARIES" son marcas registradas.
- La fecha de creación (2026-12-20) y la baja tracción del repositorio (0 descargas, 0 likes) requieren validación propia antes de usar en producción.
- No se ha detallado la longitud máxima de contexto efectiva en el paquete y el prefill se mide con `M=64` y ventanas cortas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-Mobilint-ARIES
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Modelo base (commit): https://huggingface.co/openbmb/MiniCPM5-2B/tree/d51d4c66ed6602a87bb6db31e61f0517e04cac22
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/minicpm5-2b-mobilint-aries/
- Suite de herramientas: https://github.com/XylolabsInc/mblt-open-suite
- Compilador: https://github.com/XylolabsInc/mblt-open-compiler
- Runtime: https://github.com/XylolabsInc/mblt-open-runtime
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks del NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper MiniCPM (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- Paper adicional (arXiv 2602.09003): no disponible como enlace directo en la información
- Wiki MiniCPM: https://openbmb.cn/docs/
- GitHub OpenBMB/MiniCPM: https://github.com/OpenBMB/MiniCPM
- UltraData: https://ultradata.openbmb.cn/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-2B-Demo
