# Xylolabs/gemma-4-E4B-Mobilint-ARIES

## Resumen
`Xylolabs/gemma-4-E4B-Mobilint-ARIES` es un paquete cuantizado y empaquetado del modelo Google Gemma 4 E4B, orientado a ejecución en NPU ARIES (MLA100) de Mobilint mediante el formato `.mxqpack`. Lo publica Xylolabs Inc. como proyecto comunitario independiente, no afiliado ni patrocinado por Mobilint, y deriva del modelo base `google/gemma-4-E4B`. El repositorio ocupa 8,3 GB y contiene una sola variante cuantizada W8A16 (Global8) del decodificador de texto, sin torre de visión ni módulos adicionales multiplano indicados en la model card.

El problema que resuelve es permitir la ejecución local de Gemma 4 E4B sobre aceleradores NPU específicos (MLA100, PCIe 4.0 x8) con `aries-open-runtime`, para aplicaciones de generación de texto en inglés, coreano y multilingüe. La relevancia actual es que añade una ruta de despliegue alternativa a GPU/CPU, con un binario precompilado de 8,28 GB y un consumo de DRAM de NPU de 4,39 GiB.

La model card reporta paridad de calidad frente al modelo BF16 original en benchmarks propios: MMLU en 1.000 preguntas zero-shot el modelo BF16 obtiene 66,6% y el paquete cuantizado 66,5%; KLD de WikiText-2 de 0,0103 y de chat de 0,0200. Es un proyecto con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (decodificador de texto de `google/gemma-4-E4B`; el modelo base es Gemma 4 E4B) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | W8A16 (Global8), formato `.mxqpack` |
| Idiomas soportados | en, ko, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (bundle para runtime `aries-open-runtime` v0.1.5 o posterior) |

Metadatos adicionales del paquete:

| Parámetro | Valor |
|---|---|
| Modelo base | `google/gemma-4-E4B` (revisión `11b8250ef5`) |
| Tipo de relación | quantized |
| Pipeline | text-generation |
| Librería | mobilint |
| Hardware objetivo | NPU Mobilint ARIES (MLA100), PCIe 4.0 x8, firmware 1.2.8 |
| Tamaño del archivo principal | 8,28 GB (`gemma4_e4b_w8a16o16_global8.mxqpack`) |
| DRAM de NPU requerida | 4,39 GiB |
| Tamaño del repositorio | 8,3 GB |
| Compilador | `aries-open-compiler` v0.1.1 (fuente de 2026-12-19) |
| Runtime | `aries-open-runtime` v0.1.5 o posterior |
| Driver | `aries-open-driver` v0.1.0 (fuente de 2026-12-15) |

## Arquitectura y entrenamiento
El paquete es una cuantización y reempaquetado del modelo base `google/gemma-4-E4B`: no se ha entrenado desde cero. La model card únicamente indica que se trata del decodificador de texto del modelo base preentrenado ("text decoder only, pretrained base model"), por lo que no documenta la arquitectura interna, el número de parámetros, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco especifica si el modelo base es denso o de mezcla de expertos.

La innovación técnica documentada está en el pipeline de cuantización y empaquetado para NPU. El archivo usa cuantización W8A16 con una configuración llamada Global8, compilado con `aries-open-compiler` para el runtime y driver de Mobilint ARIES. La evaluación reportada compara frente a FP32 en WikiText-2 de 256 tokens y en prompts en inglés y coreano, con decodificación greedy y prefill por lotes con `M=64`. El proveedor de compilación y runtime es el propio ecosistema de Mobilint, pero el empaque lo firma Xylolabs Inc.

## Capacidades
- Generación de texto en inglés, coreano y otros idiomas agrupados como multilingües.
- Modelo base preentrenado, sin ajuste de instrucciones documentado en el paquete; la model card lo describe como modelo base y el benchmark de MMLU se ejecuta en modo zero-shot.
- Decodificación autoregresiva con prefill por lotes `M=64` y decodificación greedy en la medición de la NPU.
- Uso mediante línea de comandos con `aries-rt pack-llm` y el archivo `.mxqpack`.
- No se documentan capacidades de visión, audio, tool calling, función de agente, modo de razonamiento explícito ni etiquetas think.

## Casos de uso
- Inferencia de texto en borde sin GPU: desplegar Gemma 4 E4B sobre un sistema con NPU MLA100 y ejecutar generación de texto local con `aries-open-runtime`, evitando dedicar una GPU discreta al modelo.
- Prototipos en coreano e inglés: usar prompts bilingües en un NPC o asistente local, ya que la model card valida la calidad frente a FP32 con prompts EN+KO en WikiText-2 y chat.
- Generación de texto en dispositivos con memoria limitada: el paquete requiere 4,39 GiB de DRAM de NPU y un archivo de 8,28 GB, una huella menor que una ejecución en FP32 o BF16 del modelo base de mayor precisión.
- Evaluación de cuantización: comparar la salida del paquete W8A16 frente a FP32/BF16 con las métricas publicadas (KLD de 0,0103 en WikiText-2 y 0,0200 en chat, 95,3% y 96,1% de top-1), útil para validar el impacto de cuantizar antes de pasar a producción.
- Investigación sobre aceleradores NPU: servir como referencia reproducible para estudiar el rendimiento de MLA100 con un modelo transformer de texto y el stack `aries-open-compiler`/`aries-open-runtime`/`aries-open-driver`.
- Integración en pipelines de generación de texto por lotes: aprovechar el prefill por lotes `M=64` para procesar solicitudes documentales cortas (hasta 256 tokens de contexto en la evaluación) en entornos con un único NPU MLA100.
- Uso offline en equipos de escritorio x86 con Ryzen y PCIe 4.0: la configuración validada por el autor es un Ryzen 5 9600X, 64 GB DDR5 y Ubuntu 26.04.1 LTS, lo que permite montar estaciones de trabajo locales sin servidores GPU.

## Benchmarks y rendimiento

Evaluación del paquete frente a FP32 y frente a BF16 del modelo base, publicada en la model card:

| Métrica | BF16 / FP32 | Paquete W8A16 Global8 |
|---|---|---|
| MMLU (1.000 preguntas zero-shot) | 66,6% (BF16) | 66,5% |
| WikiText-2, KL | referencia | 0,0103 |
| WikiText-2, top-1 agree | referencia | 95,3% |
| Chat, KL | referencia | 0,0200 |
| Chat, top-1 agree | referencia | 96,1% |
| Throughput en MLA100 | no disponible | 11,37 tok/s |
| TTFT a 512 tokens | no disponible | 2.080 ms |

Las condiciones de medición son: MLA100 por PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, configuración Global8 con prefill por lotes `M=64` y decodificación greedy. La evaluación de WikiText-2 y prompts EN+KO es de 256 tokens. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- Inferencia en NPU: requiere un dispositivo Mobilint ARIES con MLA100 y enlace PCIe 4.0 x8; el paquete consume 4,39 GiB de DRAM de NPU.
- Runtime y driver: `aries-open-runtime` v0.1.5 o posterior, `aries-open-driver` v0.1.0 o posterior, firmware 1.2.8 en la configuración de referencia.
- Host de referencia: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, 8 núcleos lógicos usados en la configuración Global8.
- No está pensado para GPU consumer (RTX 4090, etc.): el formato `.mxqpack` está compilado para la NPU MLA100 y no hay soporte documentado de llama.cpp, vLLM, Ollama o TGI en la model card.
- Despliegue: descarga con `hf download` y ejecución con `aries-rt pack-llm` y `--max-tokens`; el binario principal es `gemma4_e4b_w8a16o16_global8.mxqpack`.
- Rendimiento medido: 11,37 tok/s y TTFT de 2.080 ms a 512 tokens en la configuración de referencia. No hay latencias publicadas para GPU o CPU.

## Comparativa con modelos similares

| Modelo | Formato | Cuantización | Tamaño | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-E4B-Mobilint-ARIES` | `.mxqpack` | W8A16 Global8 | 8,28 GB | Apache 2.0 | NPU MLA100 |
| `google/gemma-4-E4B` | no disponible en la información proporcionada | no disponible | no disponible | no disponible | GPU/CPU (no documentado aquí) |
| Alternativas cuantizadas de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

El único término de comparación directo es el modelo base `google/gemma-4-E4B` en BF16, del que se conoce MMLU de 66,6% frente al 66,5% del paquete. No se dispone de información de otros paquetes NPU de la misma categoría para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias
- Es un modelo base preentrenado, no un modelo de chat ajustado por instrucciones; para conversación o asistentes requiere ajuste adicional no incluido en el paquete.
- La cuantización W8A16 introduce una pérdida medida pero no nula: 0,0103 de KLD en WikiText-2 y 0,0200 en chat, con 95,3% y 96,1% de coincidencia top-1. La salida no es idéntica a FP32.
- El benchmark de calidad se limita a WikiText-2 de 256 tokens, prompts EN+KO y una muestra de 1.000 preguntas de MMLU; no cubre razonamiento largo, código, matemáticas ni contexto extendido.
- La longitud de contexto soportada no está documentada; no debe asumirse que la ventana de contexto del modelo base esté disponible tras el empaquetado.
- Riesgo de alucinación: propio de un modelo de lenguaje preentrenado sin refuerzo de instrucciones ni verificación factual; no hay evaluación de factibilidad en la model card.
- Sesgos conocidos: no documentados en la información disponible; el modelo solo declara cobertura en inglés, coreano y multilingüe sin evaluación de idiomas adicionales.
- Restricción de hardware: el formato `.mxqpack` solo funciona en NPU Mobilint ARIES (MLA100) con el stack de runtime de Mobilint; no es portable a CUDA, ROCm ni CPU.
- Licencia Apache 2.0 declarada, derivada de `google/gemma-4-E4B`; el uso comercial debe respetar también la licencia del modelo base, que no se detalla en la información disponible.
- Proyecto comunitario independiente, no afiliado a Mobilint; los nombres Mobilint y ARIES son marcas de Mobilint, Inc. El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación externa del paquete.
- La compilación usa snapshot de fuentes de `aries-open-compiler` de 2026-12-19 y del driver de 2026-12-15; cambios posteriores del driver o del runtime pueden afectar la compatibilidad.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/gemma-4-E4B/tree/11b8250ef59eb3ebc5dae7b21144d7b84f2c06dd
- Repositorio de benchmarks del autor: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del proyecto de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- `BENCHMARKS.md` y `MANIFEST` referenciados en la model card: no se proporciona URL directa en la información disponible.
