# RTorney/Inkling-2-Mini-Tarkh-v2

## Resumen
Inkling-2-Mini-Tarkh-v2 es una cuantización extrema del modelo base thinkingmachines/Inkling-2-Mini, un transformer con razonamiento en bucle (looped transformer) de 26.100 millones de parámetros y arquitectura MoE. El autor, RTorney, distribuye los pesos en un formato propietario `.tarkh` (TARKH001) que combina cuantización vectorial por trellis (TVQ) con ajuste PV, logrando un archivo de 6,63 GiB a 2,18 bits por peso. El objetivo declarado es ejecutar un modelo de razonamiento de escala frontier en dispositivos sin GPU dedicada: móviles de 12 GB de RAM, Raspberry Pi 5 de 16 GB o equipos de 8 GB mediante un pool de expertos en RAM.

La relevancia de esta ficha reside en que demuestra una vía de compresión muy agresiva con pérdida acotada y verificada frente a BF16 (KL forward de 0,1353, 88,08 % de coincidencia Top-1, 98,95 % Top-5), e incluye un borrador especulativo de decodificación (DF2P v2) de 210 MiB con verificación sin pérdida. No es un modelo nuevo, sino una redistribución cuantizada del modelo base, con licencia Apache 2.0 y publicada en diciembre de 2026.

La ficha cubre las especificaciones técnicas, la arquitectura subyacente, las capacidades heredadas del modelo base, los benchmarks publicados por el autor y los requisitos de hardware para su despliegue en ARM64.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con razonamiento en bucle (looped transformer), 3 bucles sobre 48 capas lógicas, MoE con enrutamiento K=8 exacto |
| Parámetros totales | 26,1 B (26.100 millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el pack especulativo incluye una shortlist multilingüe de 16K) |
| Tipos de cuantización | TVQ2 (expertos MoE y proyecciones de atención), TVQ4 (lm_head), INT8 por fila (embeddings), BF16/FP32 exacto (gates de bucle, routers, RMSNorm) |
| Idiomas soportados | no disponible (el autor reporta evaluación multilingüe de tool calling en 16 tareas, sin listar idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tarkh` (TARKH001), más un pack especulativo `.pack` (DF2P v2); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento
El modelo base es un transformer con razonamiento en bucle: 48 capas lógicas que se ejecutan en 3 pasadas recurrentes, con una capa MoE que concentra el 93,7 % de los parámetros (24,46 B) y mantiene el enrutamiento K=8 exacto sin poda. La cuantización de RTorney preserva en BF16/FP32 los componentes sensibles (gates de bucle, routers y RMSNorm, 40,7 M de parámetros) y aplica TVQ2 al resto de pesos, con TVQ4 en la cabeza de salida para mantener logits exactos de 0 ULP sobre el vocabulario completo.

No se dispone de información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, uso de RLHF o DPO). La innovación técnica de esta distribución es doble: la cuantización vectorial por trellis con calibración extremo a extremo sobre las tres pasadas del bucle, y un borrador especulativo de 5 capas entrenado con QAT (DF2P v2) que acelera la decodificación con verificación sin pérdida. El autor publica la metodología completa en su repositorio de GitHub.

## Capacidades
- Generación de texto y razonamiento multi-paso, heredados del modelo base con bucle de razonamiento.
- Tool calling y function calling: el autor reporta 14/16 tareas multilingües superadas con plantilla nativa de Hugging Face y vocabulario completo.
- Salida estructurada en JSON: tasa de flips de alta confianza del 0,000 % en JSON estructurado según la evaluación del autor.
- Generación de código: paridad exacta en HumanEval con la cuantización UD-IQ2_XXS (57,93 %).
- Matemáticas: 76,50 % en GSM8K con el motor C++20 quanta_core.
- Decodificación especulativa integrada mediante el pack DF2P v2.
- Capacidades multilingües: evaluadas en tool calling, sin detalle de idiomas en la información disponible.
- Ejecución en ARM64: Android, iOS y Raspberry Pi.
- No se mencionan capacidades de visión ni audio en la información proporcionada.

## Casos de uso
- Asistentes locales en móvil: el archivo de 6,63 GiB cabe en dispositivos de 12 GB de RAM y permite razonamiento y tool calling sin conexión a la nube, con el pack especulativo para reducir latencia.
- Automatización de agentes en Raspberry Pi 5: con 16 GB de RAM se puede desplegar un agente multi-paso que invoque herramientas y genere JSON estructurado, aprovechando el 0 % de flips en JSON del autor.
- Enrutamiento de herramientas en asistentes de voz o chat: la tasa de 87,5 % en tool calling multilingüe lo hace apto para seleccionar funciones y extraer argumentos en pipelines de atención al cliente.
- Generación de código en entornos con recursos limitados: con HumanEval de 57,93 % puede asistir en autocompletado y refactorización local en estaciones de trabajo sin GPU.
- Procesamiento de documentos con salida estructurada: la preservación de logits exactos en lm_head y la estabilidad en JSON permiten extraer campos de contratos o facturas en servidores ARM de bajo consumo.
- Investigación en cuantización extrema: sirve como referencia reproducible para estudiar el compromiso entre bits por peso y fidelidad (KL, perplejidad) en arquitecturas MoE con bucles.
- Despliegue en dispositivos de 8 GB: el pool Quanta Hot-Expert RAM permite ejecución sin OOM, útil para demos y pruebas de campo en hardware de gama baja.

## Benchmarks y rendimiento

| Variante | Tamaño | MMLU | ARC-C | HellaSwag | WinoGrande | Media 4 bench | GSM8K | HumanEval | PPL WT2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 / UD-Q8_K_XL (techo) | 21,30 GiB | 80,26 % | 69,45 % | 78,00 % | 72,14 % | 74,96 % | 90,50 % | 63,41 % | 7,212 |
| Unsloth UD-Q4_K_M | 15,47 GiB | 80,53 % | 69,03 % | 77,60 % | 73,01 % | 75,04 % | 90,00 % | 67,07 % | 7,224 |
| Unsloth UD-IQ2_XXS | 7,90 GiB | 78,77 % | 67,15 % | 76,50 % | 69,69 % | 73,03 % | 90,00 % | 57,93 % | 7,742 |
| Inkling-2-Mini Tarkh v2.0 | 6,63 GiB | 73,60 % | 61,26 % | 74,70 % | 68,59 % | 69,54 % | 76,50 % | 57,93 % | 9,033 |

Fidelidad frente a BF16: KL forward 0,1353, Top-1 88,08 %, Top-5 98,95 % (código 99,73 %), flips de alta confianza 0,599 % (JSON estructurado 0,000 %), perplejidad en 6 dominios de 3,093 a 3,350 (+8,32 %). Tool calling multilingüe: 14/16 (87,5 %) frente a 12/16 de UD-IQ2_XXS y 15/16 de UD-Q4_K_M. Los datos proceden de la model card del autor.

## Requisitos de hardware
- VRAM/RAM estimada: 6,63 GiB para los pesos más overhead del motor; ejecución sin OOM en 8 GB mediante el pool Quanta Hot-Expert RAM.
- Dispositivos objetivo: móviles de 12 GB (Android, iOS), Raspberry Pi 5 de 16 GB, equipos ARM64 en general.
- GPU dedicada: no requerida según el autor; no se publican requisitos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Despliegue: motor Tarkh v2.0 (`RubenTorney/tarkh`) con `quanta_core` C++20; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el pack especulativo DF2P v2 está orientado a reducir la latencia de decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Contexto | Media 4 bench | Licencia | Formato |
|---|---:|---:|---|---:|---|---|
| Inkling-2-Mini Tarkh v2.0 | 26,1 B | 6,63 GiB | no disponible | 69,54 % | Apache 2.0 | `.tarkh` |
| Unsloth UD-Q4_K_M | 26,1 B | 15,47 GiB | no disponible | 75,04 % | Apache 2.0 | GGUF |
| Unsloth UD-IQ2_XXS | 26,1 B | 7,90 GiB | no disponible | 73,03 % | Apache 2.0 | GGUF |
| BF16 / UD-Q8_K_XL | 26,1 B | 21,30 GiB | no disponible | 74,96 % | Apache 2.0 | safetensors / GGUF |

La comparativa se limita a las variantes del mismo modelo base publicadas por el autor; no se dispone de datos de modelos alternativos de otros fabricantes.

## Limitaciones y advertencias
- La cuantización a 2,18 bpw degrada la calidad: media de 69,54 % en 4 benchmarks frente a 74,96 % de BF16 (92,8 % del techo) y GSM8K de 76,50 % frente a 90,50 %.
- Perplejidad en WikiText-2 de 9,033 frente a 7,212 de BF16, con mayor divergencia en texto libre que en JSON o código.
- Formato propietario `.tarkh`: requiere el motor Tarkh v2.0 y no es compatible con el ecosistema GGUF, llama.cpp, vLLM ni Ollama.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base thinkingmachines/Inkling-2-Mini.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario inexistentes.
- Los benchmarks son autoinformados por el autor y no han sido replicados de forma independiente.
- La ejecución en 8 GB depende del pool de expertos en RAM; el rendimiento en ese escenario no está cuantificado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/RTorney/Inkling-2-Mini-Tarkh-v2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del motor Tarkh v2.0: https://github.com/RubenTorney/tarkh
- Metodología de calidad: https://github.com/RubenTorney/tarkh/blob/main/docs/QUALITY-PAPER-v2.md
- Protocolo de benchmarks: https://github.com/RubenTorney/tarkh/blob/main/benchmarks/QUALITY-PROTOCOL.md
