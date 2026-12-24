# Xylolabs/Qwen3-4B-Mobilint-ARIES

## Resumen

Qwen3-4B-Mobilint-ARIES es un conjunto de paquetes cuantizados (formato `.mxqpack`) del modelo Qwen/Qwen3-4B, preparados por Xylolabs Inc. para ejecutarse sobre la NPU Mobilint ARIES (MLA100), el acelerador de inferencia de Mobilint. El objetivo es doble: reducir el peso de los pesos (entre 3,80 GB y 4,87 GB por variante, frente a los 26,6 GB del repositorio completo con todas las variantes) y adaptar los cálculos al pipeline de compilación y ejecución propio del SDK abierto de Xylolabs (`aries-open-compiler`, `aries-open-runtime` y `aries-open-driver`).

El modelo subyacente es Qwen3-4B, un transformer denso de 4.000 millones de parámetros con contexto largo y capacidad multilingüe. Este repositorio no cambia la arquitectura ni el entrenamiento: solo aplica cuantización de pesos y activaciones (W6A16, W8A16, W8A8 o W4A16) y empaqueta los tensores para el formato de la NPU MLA100. La model card publica métricas de degradación respecto a BF16 (KL, top-1 y MMLU) y mediciones reales de latencia, potencia y eficiencia energética sobre el hardware, lo que permite decidir qué variante desplegar según el compromiso entre calidad, memoria DRAM y velocidad.

Su relevancia actual reside en que es un ejemplo de cuantización agresiva con objetivos de eficiencia energética (del orden de 1,4 a 1,8 J/token medidos sobre MLA100) orientada a edge y servidores de bajo consumo, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B), empaquetado para NPU MLA100 |
| Parametros totales | 4B (heredados de Qwen/Qwen3-4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredado de Qwen3-4B) |
| Tipos de cuantizacion | W6A16 Global8, W8/W6A16 Global8, W8A16 Global8, W8A16 4-core, W8A8 4-core, W4A16 mixed (W8/S8) |
| Idiomas soportados | Ingles, coreano, multilingue (segun etiquetas del repo; el runtime v0.1.5+ corrige tokenizacion de tailandes, hindi y otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (paquete propietario de Mobilint ARIES); no hay safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3-4B es un transformer denso con atención de causalidad completa y entrenamiento mixto de instrucciones y razonamiento, del que esta ficha no aporta detalles de corpus. Xylolabs no entrenó el modelo; su trabajo es la cuantización y el empaquetado. Cada archivo `.mxqpack` se produce con `aries-open-compiler` (versión 0.2.0 para los dos archivos de 6 bits, 0.1.1 para el W8A16 Global8 y 0.1.0 para el resto) y se carga con `aries-open-runtime` ≥ v0.1.5 sobre `aries-open-driver` en `/dev/aries0`.

La cuantización se hace en tres ejes: precisión de pesos (W6, W8 o W4), precisión de activaciones (A16 o A8) y esquema de lectura/procesamiento (Global8 frente a 4-core). Los archivos Global8 leen 64 tokens de prompt a la vez en el prefill y alcanzan mayor throughput; los archivos 4-core leen prompt token a token y priorizan fidelidad al modelo BF16. Las métricas de calidad se calculan comparando KL y top-1 frente a BF16 sobre 2.048 tokens de WikiText-2, más una puntuación de MMLU.

## Capacidades

- Generación de texto autoregresiva en inglés, coreano y multilingüe, heredada de Qwen3-4B.
- Modo chat habilitado en el comando de ejemplo (`--chat`).
- Razonamiento de cadena de pensamiento del modelo base (las etiquetas think de Qwen3 están presentes en el modelo original; la model card no detalla cómo se activan en el runtime).
- Cálculo factual y respuesta a preguntas (el ejemplo oficial es "capital de Francia").
- Ejecución sobre NPU dedicada con cuantización 6/8/4 bits, sin requerir GPU.
- Perfilado energético integrado: mediciones de potencia en vatios y J/token dentro de la propia tabla de variantes.

## Casos de uso

- Inferencia en edge con presupuesto energético: desplegar `qwen3_4b_w6a16o16_global8.mxqpack` en un MLA100 que consume 24,20 W y 1,418 J/token para un asistente local de preguntas y respuestas sin GPU.
- Servidor de bajo consumo en centros de datos con límite de refrigeración: usar la variante W8/W6A16 Global8 (15,45 tok/s, 24,51 W) para tareas de chat de baja concurrencia donde importa más la estabilidad térmica que el pico de throughput.
- Despliegue de procesado de texto en el borde en una placa con poca DRAM: el archivo Global8 deja el consumo en 2.936 MiB, insuficiente para los 3.882 MiB del W8A16, lo que puede ser la diferencia entre ejecutar y no ejecutar en placas de 4 GB.
- Integración en un pipeline de traducción o transcreación EN→KO/ES con un modelo de 4B: los dos idiomas del repo (inglés y coreano) permiten cubrir ese par directamente sin un modelo multilingüe de mayor tamaño.
- Banchmarking comparativo de cuantizaciones: el repo publica KL, top-1 y MMLU de cada variante, útil para investigación reproducible sobre cuantización de 4B con NPU.
- Prototipado con el SDK `aries-open-runtime`: el comando `aries-rt pack-llm ... --chat --prompt ...` permite validar instalaciones y tokenizadores antes de integrar en producción.

## Benchmarks y rendimiento

Datos publicados por la model card (calidad frente a BF16 sobre 2.048 tokens de WikiText-2; latencia sobre MLA100 con firmware 1.2.8, decodificación greedy, 128 tokens generados):

| Archivo | Precision | Tamano | DRAM NPU | KL | Top-1 | MMLU | Prefill / tg128 |
|---|---|---|---|---|---|---|---|
| `qwen3_4b_w6a16o16_global8.mxqpack` | W6A16, Global8 | 3,87 GB | 2.936 MiB | 0,0107 | 95,31 % | 68,2 % | pp128 656 ms / 17,06 tok/s, 24,20 W, 1,418 J/tok |
| `qwen3_4b_w8w6a16o16_global8.mxqpack` | W8/W6A16, Global8 | 4,36 GB | 3.400 MiB | 0,0042 | 96,78 % | 67,5 % | pp128 560 ms / 15,45 tok/s, 24,51 W, 1,587 J/tok |
| `qwen3_4b_w8a16o16_global8_m64_h4.mxqpack` | W8A16, Global8 | 4,87 GB | 3.882 MiB | 0,0030 | 97,80 % | 67,2 % | pp128 462 ms / 13,95 tok/s, 24,74 W, 1,771 J/tok |
| `qwen3_4b_w8a16_4core.mxqpack` | W8A16, 4-core | 4,85 GB | 3.883 MiB | 0,0023 | 98,00 % | 7/8 QA | pp51 3.868 ms / 11,40 tok/s |
| `w8a8/qwen3_4b_w8a8_4core.mxqpack` | W8A8, 4-core | 4,85 GB | 3.874 MiB | 0,0341 | 89,50 % | 68,4 % | pp51 3.724 ms / 11,72 tok/s |
| `w4a16/qwen3_4b_w4a16o16_mixedw8_s8.mxqpack` | W4A16 mixed W8/S8 | 3,80 GB | 2.927 MiB | 0,1028 | 88,13 % | 67,2 % | pp51 3.028 ms / 13,92 tok/s, 22,61 W, 1,624 J/tok |

Según la model card, el primer archivo decodifica un 22 % más rápido y consume un 24 % menos de DRAM que el W8A16 Global8; el segunda variante es un 13 % mayor y un 9 % más lenta que la primera, pero más cercana al original. Las cinco variantes con score MMLU tienen resultados estadísticamente equivalentes según el propio autor.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint ARIES (MLA100), firmware 1.2.8; no funciona sobre GPU, CPU ni Apple Silicon con este formato `.mxqpack`.
- DRAM requerida en la NPU: entre 2.927 MiB (`w4a16`) y 3.883 MiB (`w8a16_4core`); la variante por defecto usa 2.936 MiB.
- Disco: 26,6 GB para el repositorio completo, entre 3,80 y 4,87 GB por archivo individual.
- Software: `aries-open-driver` + `aries-rt` ≥ v0.1.5 en `/dev/aries0`; compilación disponible con `aries-open-compiler` 0.1.0/0.1.1/0.2.0.
- No cabe en GPU consumer tipo RTX 4090, A100, H100 ni en `llama.cpp`, `Ollama` o `vLLM`: el formato es específico de la NPU.
- Latencia y throughput reales (medidos sobre MLA100): entre 462 ms y 3.868 ms de prefill y entre 11,40 y 17,06 tok/s en decodificación greedy, depende de la variante.

## Comparativa con modelos similares

| Modelo | Tamano | Formato | Hardware | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Mobilint-ARIES (W6A16 Global8) | 4B | `.mxqpack` | NPU MLA100 | no disponible | Apache 2.0 | Hugging Face (0 descargas al cierre) |
| Qwen/Qwen3-4B (BF16) | 4B | safetensors | GPU/CPU | no disponible | Apache 2.0 | Hugging Face |
| Qwen3-4B en GGUF (comunidad) | 4B | GGUF Q4/Q5/Q8 | CPU/GPU/MPS | no disponible | Apache 2.0 | Hugging Face |

No se han publicado en la información proporcionada comparativas con otros modelos sobre MLA100.

## Limitaciones y advertencias

- El modelo solo es ejecutable con el runtime `aries-rt` sobre NPU MLA100; no hay pesos en safetensors ni GGUF en este repositorio, por lo que no se puede cargar en vLLM, llama.cpp u Ollama.
- La card advierte de que versiones de `aries-open-runtime` anteriores a v0.1.5 tokenizan incorrectamente tailandés, hindi y otros alfabetos, lo que puede degradar el multilingüismo.
- La variante `w4a16` reduce bastante la fidelidad (KL 0,1028, top-1 88,13 %), lo que puede incrementar alucinaciones y errores en cálculo.
- La variante W8A8 4-core presenta la peor fidelidad entre las cuantizadas (KL 0,0341, top-1 89,50 %) pese a tener buen MMLU.
- El modelo es un proyecto comunitario independiente: no está afiliado ni respaldado por Mobilint, y "Mobilint" y "ARIES" son marcas registradas de Mobilint, Inc.
- No hay información sobre sesgos, peligros de contenido, restricciones de uso comercial más allá de Apache 2.0, o sobre evaluación de seguridad en la información disponible.
- Los benchmarks MMLU publicados son equivalentes estadísticamente entre las cinco variantes con score; no se deben usar diferencias de 1-2 puntos para decidir la variante.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Mobilint-ARIES
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Runtime de Mobilint/Xylolabs: https://github.com/XylolabsInc/aries-open-runtime
- Benchmarks de la propia NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del compilador y artefactos: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks (referenciados en la card): BENCHMARKS.md (en la raíz del repo HF)
- NOTICE y avisos legales: NOTICE (en la raíz del repo HF)
