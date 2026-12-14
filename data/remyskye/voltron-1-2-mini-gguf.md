# RemySkye/voltron-1.2-mini-GGUF

## Resumen

Voltron-1.2 Mini es un modelo de lenguaje compacto desarrollado por Akahsizrr, distribuido en formato GGUF por RemySkye. Se construye sobre una arquitectura tri-hibrida `Lfm3ForCausalLM` de 24 capas con aproximadamente 1.730 millones de parametros activos, complementada por un modulo de memoria condicional de n-gramas (Conditional N-gram Memory) de 6 capas y 3.035 millones de parametros dispersos. Esta separacion entre un backbone denso y una tabla de n-gramas dispersa permite intercambiar componentes en tiempo de ejecucion mediante el flag `--ple` de un fork personalizado de llama.cpp.

El modelo esta disenado como un agente ligero orientado a razonamiento, matematicas y codigo, con una ventana de contexto de 262.144 tokens (256K). Su relevancia actual radica en que combina un tamano reducido (apto para GPUs de consumo de 4-8 GB) con una longitud de contexto poco habitual en modelos de su escala, ademas de una memoria de n-gramas que puede residir en RAM o SSD en lugar de VRAM.

La licencia es la LFM Open License v1.0, lo que condiciona el uso comercial. El autor ha cesado el desarrollo de esta version en favor de Voltron 1.3 Mini, lo que conviene tener en cuenta para proyectos a largo plazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tri-hibrida `Lfm3ForCausalLM` (24 capas) + Conditional N-gram Memory (6 capas, dispersa) |
| Parametros totales | 2.047.703.878 (metadatos del Hub) |
| Parametros activos | 1.73B en el backbone + 3.035B dispersos en la memoria de n-gramas |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | BF16, Q8_XL, Q8_0, Q6_K_M, Q5_K_M, Q4_K_M (backbone); BF16, Q8_0, IQ4_NL, Q4_0 (tabla de n-gramas) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (safetensors del modelo base no disponible en esta ficha) |

## Arquitectura y entrenamiento

El backbone es un transformer tri-hibrido de 24 capas correspondiente a la clase `Lfm3ForCausalLM`, con aproximadamente 1.73B parametros activos. Sobre el se acopla un modulo de memoria condicional de n-gramas de 6 capas y 3.035B parametros dispersos, que actua como memoria asociativa externa. Este diseno permite separar el conocimiento memorizado (n-gramas) del razonamiento parametrico (backbone), y cargar cada componente con precision distinta. El fork `RemySkye/llama.cpp-voltron` anade soporte nativo para esta arquitectura, incluyendo el flag `--ple` para emparejar backbone y tabla de n-gramas, y la opcion `--lazy-mode on` para mantener la tabla en SSD.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona soporte de modo "thinking" mediante etiquetas think, desactivado por defecto en la plantilla de chat y activable con `preserve_thinking` para flujos agentivos. La cuantizacion Q6_K_M se presenta como practicamente sin perdida (KLD medio de 0.002925 frente a BF16, con 97.16% de coincidencia en top-p), y el autor recomienda cache KV en Q8_0 (evitando Q4_0 por perdida de calidad).

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 256K tokens.
- Razonamiento con modo "thinking" mediante etiquetas think, preservable en el historial de conversacion.
- Generacion de codigo: la model card reporta mejoras notables frente a LFM3-1.7B en HumanEval y LiveCodeBench.
- Razonamiento matematico (etiqueta `math` en los metadatos del modelo).
- Soporte de tool calling y function calling, orientado a flujos agentivos.
- Razonamiento multi-paso para agentes, con recomendacion explicita de `preserve_thinking` en estos escenarios.
- Memoria asociativa por n-gramas intercambiable en caliente, con cuatro niveles de cuantizacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente ligero en produccion con herramientas: el modelo esta pensado explicitamente como agente compacto que sigue instrucciones cuando se le proporcionan herramientas, con tool calling y modo thinking preservado para cadenas de razonamiento multi-paso.
- Asistente de codigo en estaciones de trabajo modestas: con Q4_K_M (1.6 GiB en disco, ~1.1 GiB en VRAM) puede ejecutarse en GPUs de 4 GB para autocompletado y generacion de funciones, apoyandose en HumanEval reportado del 93.29% pass@1.
- Procesamiento de documentos largos: la ventana de 256K tokens permite resumir o extraer informacion de contratos, informes o repositorios completos sin trocear, con cache KV Q8_0 de solo 1.59 GiB a maxima longitud.
- Analisis de logs o trazas extensas: ingestión de trazas de sistemas distribuidas de cientos de miles de tokens para deteccion de anomalias o resumen de incidentes.
- Despliegue en edge o en portatiles: gracias al modo `--lazy-mode on` y a mantener la tabla de n-gramas en RAM o SSD, es viable en equipos sin GPU dedicada o con 4-8 GB de VRAM.
- Razonamiento matematico asistido: resolucion de problemas paso a paso con modo thinking activado, util en entornos educativos o de validacion de calculos.
- Prototipado rapido de pipelines agentivos: al ser un modelo pequeno con contexto enorme, permite iterar sobre disenos de agentes antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card incluye una comparacion parcial frente a LFM3-1.7B:

| Benchmark | LFM3-1.7B | Voltron-1.2 Mini | Delta |
|---|---|---|---|
| LiveCodeBench test6 pass@1 | 20.11% | 36.46% | +16.35 pp |
| HumanEval pass@1 | 64.02% | 93.29% (dato truncado en la informacion disponible) | no disponible con exactitud |

No se han publicado en la informacion disponible resultados de MMLU, GSM8K ni otros benchmarks estandar. La tabla de calidad de cuantizaciones (KLD medio y coincidencia top-p frente a BF16) si esta documentada por el autor.

## Requisitos de hardware

- VRAM del backbone segun cuantizacion: Q4_K_M ~1.1 GiB, Q5_K_M ~1.35 GiB, Q6_K_M ~1.59 GiB, Q8_0 ~1.81 GiB, Q8_XL ~1.93 GiB, BF16 ~3.41 GiB.
- Tabla de n-gramas: BF16 5.65 GiB, Q8_0 3.00 GiB, IQ4_NL y Q4_0 1.59 GiB. Recomendado mantenerla fuera de VRAM con `--lazy-mode on` (SSD) o `-ot ".*ngram\.table\.weight=CPU"` (RAM).
- Cache KV Q8_0: 204 MiB a 32K, 408 MiB a 64K, 816 MiB a 128K, 1.59 GiB a 256K.
- GPUs de consumo: cabe en GPUs de 4-8 GB (GTX 1650, RTX 3050, RTX 4060, etc.) usando Q4_K_M o Q5_K_M y manteniendo n-gramas y `token_embd` en CPU.
- GPUs profesionales: A100, H100 o RTX 4090 permiten BF16 completo con n-gramas en VRAM y contexto largo.
- Despliegue: exclusivamente mediante el fork `RemySkye/llama.cpp-voltron` (builds CUDA, Vulkan y CPU). No hay soporte documentado en vLLM, TGI u Ollama.
- Throughput y latencia: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Voltron-1.2 Mini | 1.73B + 3.035B dispersos | 256K | LFM Open License v1.0 | Requiere fork de llama.cpp; agente ligero |
| LFM3-1.7B | ~1.7B | no disponible | no disponible | Referencia directa; peor en HumanEval y LiveCodeBench segun el autor |
| Qwen2.5-1.5B | 1.5B | 32K (128K en variantes) | Apache 2.0 | Ecosistema amplio, sin memoria de n-gramas |
| SmolLM2-1.7B | 1.7B | 8K | Apache 2.0 | Menor contexto, sin soporte de n-gramas |

La ventaja diferencial de Voltron-1.2 Mini es la combinacion de contexto de 256K con memoria de n-gramas externa y bajo consumo de VRAM, a costa de depender de un fork especifico de llama.cpp y de una licencia mas restrictiva.

## Limitaciones y advertencias

- El autor advierte explicitamente que no es un buen modelo para "vibe coding" y que no debe compararse con modelos de mayor tamano de uso diario.
- Requiere un fork no estandar de llama.cpp; no funciona en vLLM, TGI, Ollama ni otras herramientas sin adaptacion.
- La licencia LFM Open License v1.0 impone condiciones al uso comercial; es necesario revisar el texto completo antes de desplegar en produccion.
- El desarrollo de esta version esta detenido en favor de Voltron 1.3 Mini, por lo que no habra mejoras ni correcciones.
- Riesgo de alucinacion inherente a un modelo de 1.7B activos, especialmente en tareas de conocimiento factual extenso.
- Idiomas soportados no documentados; no se recomienda asumir buen rendimiento fuera del ingles sin evaluacion previa.
- El modo thinking esta desactivado por defecto en la plantilla de chat; en flujos agentivos hay que activarlo explicitamente con `preserve_thinking`.
- La cache KV en Q4_0 degrada la calidad de forma notable segun el autor; usar Q8_0.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/RemySkye/voltron-1.2-mini-GGUF
- Modelo base: https://huggingface.co/Akahsizrr/voltron-1.2-mini
- Fork de llama.cpp: https://github.com/RemySkye/llama.cpp-voltron
- Licencia: LICENSE (referenciada en la model card, no enlazada de forma directa)
