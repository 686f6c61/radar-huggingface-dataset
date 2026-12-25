# Xylolabs/granite-4.2-8b-Mobilint-ARIES

## Resumen

Granite-4.2-8b-Mobilint-ARIES es un paquete cuantizado del modelo ibm-granite/granite-4.2-8b preparado por Xylolabs Inc. para ejecutarse en la NPU Mobilint ARIES (MLA100). No se trata de un modelo nuevo, sino de una adaptación del transformer denso decoder-only de 8.000 millones de parámetros de IBM al formato propietario `.mxqpack`, compilado con `aries-open-compiler` y consumido mediante `aries-open-runtime` y `aries-open-driver`.

El modelo base resuelve tareas de razonamiento, generación de código, tool calling y diálogo multilingüe, con una ventana de contexto nativa de 128K tokens extrapolable a 512K y modo de razonamiento integrado mediante etiquetas think. La versión cuantizada emplea precisión W8A16 (esquema Global8) y ocupa 9,28 GB en disco, de los cuales 7,86 GiB residen en la DRAM de la NPU.

Su relevancia en el momento actual es de nicho: permite desplegar un modelo de 8B en una aceleradora NPU de bajo consumo (25,04 W medidos) fuera del ecosistema habitual de GPUs CUDA, con una fidelidad respecto al FP32 de referencia del 97,66 % de top-1 en WikiText-2 y del 98,83 % en prompts de chat EN+KO. La licencia Apache 2.0 se mantiene desde el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (GraniteForCausalLM), con modo de razonamiento chain-of-thought |
| Parámetros totales | 8 000 millones (8B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K nativo, extensión a 512K |
| Tipos de cuantización | W8A16 con esquema Global8 (activaciones en 16 bits) |
| Idiomas soportados | Inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (formato propietario de Mobilint ARIES); el modelo base estaría en bfloat16/safetensors, aunque este repo no distribuye esos pesos |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: empaqueta el checkpoint `ibm-granite/granite-4.2-8b` (revisión `a704214412`) en un único archivo `granite42_8b_w8a16o16_global8.mxqpack` de 9,28 GB. El modelo base es un decoder-only denso de la familia GraniteForCausalLM, derivado de Granite-4.1-8B-Base, con 8B parámetros y modo de razonamiento nativo basado en etiquetas think.

La cuantización sigue el esquema W8A16 Global8: pesos en 8 bits y activaciones en 16 bits, con un agrupamiento global de 8 núcleos para el préfill por lotes (`M=64`) en la NPU MLA100. Los detalles de dataset de entrenamiento, número de tokens, composición del corpus y si se aplicó RLHF o DPO no están disponibles en la información proporcionada; corresponden a la model card original de IBM, que aquí solo se cita parcialmente.

## Capacidades

- Generación de texto y razonamiento paso a paso mediante cadena de pensamiento nativa (etiquetas think).
- Generación y comprensión de código; el ejemplo de arranque rápido propone escribir una función `is_prime(n)` en Python.
- Tool calling y function calling, orientado a flujos agénticos multil paso.
- Diálogo multilingüe en 12 idiomas probados.
- Ventana de contexto larga: 128K nativo con extensión hasta 512K tokens.
- Ejecución sobre NPU Mobilint MLA100 con el runtime `aries-rt` v0.2.1 o superior, incluyendo modo chat con plantilla de conversación.

## Casos de uso

- Inferencia en hardware NPU de bajo consumo: el modelo se ejecuta en una MLA100 con 25,04 W de potencia medida y 3,599 J/token, adecuado para entornos sin GPU CUDA.
- Asistentes de razonamiento en local: el modo think permite resolver problemas de lógica y matemáticas de varios pasos antes de emitir la respuesta final.
- Generación de código asistida: uso mediante `aries-rt pack-llm --chat` para autocompletar o razonar sobre fragmentos de Python y otros lenguajes en estaciones de trabajo con NPU.
- Atención al cliente multilingüe: 12 idiomas soportados y contexto de 128K permiten mantener conversaciones multi-turno con historial extenso.
- Procesamiento de documentos largos: la extensión a 512K tokens facilita resumen y extracción de información en contratos, informes o expedientes.
- Automatización de agentes con tool calling: integración en flujos agénticos donde el modelo decide qué función invocar y encadena varias llamadas.
- Evaluación comparativa de calidad de cuantización: el paquete incluye métricas KL frente a FP32, útil para validar que la cuantización W8A16 no degrada la calidad en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card únicamente ofrece métricas de fidelidad de la cuantización y de rendimiento en la NPU:

| Métrica | Valor |
|---|---|
| Calidad WikiText-2 (256 tokens) | KL 0,0077 / 97,66 % top-1 frente a FP32 |
| Calidad chat EN+KO | KL 0,0048 / 98,83 % top-1 frente a FP32 |
| Throughput en MLA100 | 6,96 tok/s (tg128) |
| TTFT a 128 tokens | 911,7 ms |
| Consumo | 25,04 W |
| Eficiencia | 3,599 J/token |
| Precisión de pesos | W8A16 Global8 |
| Tamaño en NPU DRAM | 7,86 GiB |
| Tamaño del archivo | 9,28 GB |

Condiciones de medida: PCIe 4.0 x8, firmware 1.2.8, CPU Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación greedy y préfill por lotes de 8 núcleos con `M=64`.

## Requisitos de hardware

- NPU Mobilint MLA100 como hardware objetivo; el paquete `.mxqpack` no está diseñado para GPU.
- Memoria DRAM en NPU: 7,86 GiB para el archivo único Global8.
- Controlador y runtime: `aries-open-driver` (revisión 13c3856) y `aries-rt` v0.2.1 o superior sobre `/dev/aries0`.
- Entorno de pruebas: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, PCIe 4.0 x8.
- No cabe en GPUs de consumo (RTX 4090, etc.) con este formato, ya que requiere el runtime `mobilint` y el hardware ARIES.
- Despliegue: `hf download` para obtener el bundle, `aries-rt pack-llm` para la inferencia; no se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 6,96 tok/s de generación y 911,7 ms de TTFT a 128 tokens, con 25,04 W de potencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Granite-4.2-8b-Mobilint-ARIES | 8B (W8A16) | 128K (ext. 512K) | Apache 2.0 | Bundle `.mxqpack` para NPU MLA100 |
| ibm-granite/granite-4.2-8b (base) | 8B (bfloat16) | 128K (ext. 512K) | Apache 2.0 | Pesos HF estándar |
| Granite-4.1-8B-Base | 8B | No disponible | Apache 2.0 | Pesos HF |

El paquete ARIES es funcionalmente equivalente al modelo base en calidad (97,66–98,83 % top-1 frente a FP32), pero difiere en formato (`.mxqpack` frente a safetensors/bfloat16), en el runtime y en el hardware objetivo (NPU MLA100 frente a GPU/CPU). No se dispone de datos comparativos de rendimiento con otros modelos de 8B en la información proporcionada.

## Limitaciones y advertencias

- La licencia Apache 2.0 permite uso comercial, pero el formato y el runtime son propietarios de Mobilint; conviene revisar los términos de la NPU y del compilador.
- El proyecto es una iniciativa comunitaria independiente: no está afiliado, respaldado ni patrocinado por Mobilint, Inc. Mobilint y ARIES son marcas de Mobilint, Inc.
- El modelo base es un 8B denso con riesgo de alucinación habitual; el modo think puede aumentar la latencia pero no elimina errores factuales.
- Los idiomas no listados pueden funcionar, pero no han sido probados según la model card.
- `aries-rt` anterior a v0.2.1 no aplica correctamente la plantilla de chat, lo que degrada las respuestas en modo `--chat`.
- La cuantización W8A16 con esquema Global8 está calibrada para MLA100; emplearla en otro hardware o con otro runtime no está soportado.
- El throughput medido es de 6,96 tok/s, bajo para cargas interactivas exigentes; conviene prever latencias altas en TTFB y generación.
- No hay resultados de benchmarks estándar ni garantías de reproducibilidad fuera del entorno de medida descrito.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Mobilint-ARIES
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Repositorio aries-open-compiler: https://github.com/XylolabsInc/aries-open-compiler
- Repositorio aries-open-runtime: https://github.com/XylolabsInc/aries-open-runtime
- Repositorio aries-open-driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog técnico de Granite 4.2: https://huggingface.co/blog/ibm-granite/granite-4-2
- Repositorio Granite 4.2: https://github.com/ibm-granite/granite-4.2-language-models
- Colección Granite 4.2: https://huggingface.co/collections/ibm-granite/granite-42-language-models
