# Xylolabs/Nemotron-3-Nano-4B-DEEPX

## Resumen

Nemotron-3-Nano-4B-DEEPX es una conversión del modelo NVIDIA Nemotron-3-Nano-4B (publicado por NVIDIA en formato BF16) a grafos DXNN ejecutables en el NPU DEEPX DX-M1, realizada por Xylolabs mediante su runtime abierto dx-open-runtime. El objetivo no es entrenar un modelo nuevo, sino permitir la inferencia local de un LLM de 4.000 millones de parámetros sobre una NPU de bajo consumo conectada por PCIe 3.0 x4, algo que hasta ahora requería GPU o CPU de gama alta.

La particularidad técnica del despliegue es la división de trabajo: las proyecciones lineales y la cabeza LM se ejecutan en la NPU con pesos cuantizados a 8 bits mediante GPTQ, mientras que la CPU del host ejecuta el scan de Mamba-2, la atención, las normalizaciones y la selección de los ocho outliers más grandes de cada token. Se distribuyen dos builds: uno principal a 8 bits (3,36 GiB en tarjeta) y una variante `t6/` mayoritariamente a 6 bits con algunas proyecciones a 4 bits (2,53 GiB).

Es relevante porque demuestra que la arquitectura híbrida Mamba-2 del Nemotron-3 Nano es viable en aceleradores de borde con soporte de cuantización agresiva y outliers selectivos, con una degradación de calidad medida frente al modelo BF16 original (KL de 0,0030 en WikiText-2 en el build principal).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 (SSM) + atención, modelo base NVIDIA Nemotron-3-Nano-4B |
| Parametros totales | 4B (según identificador del modelo base; no se detalla desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2048 tokens en el ejemplo de ejecución; no se especifica máximo soportado |
| Tipos de cuantizacion | GPTQ 8 bits en build principal; build `t6/` mayoritariamente 6 bits con 14 proyecciones a 4 bits; outliers en mayor precisión en host |
| Idiomas soportados | no disponibles |
| Licencia | NVIDIA Nemotron Open Model License (etiqueta `other` en Hugging Face) |
| Formato de pesos | Grafos DXNN (formato propietario de DEEPX/DXNN) + `pack/tokenizer.json`; no se ofrecen safetensors ni GGUF en esta conversión |

## Arquitectura y entrenamiento

El modelo subyacente, NVIDIA Nemotron-3-Nano-4B, emplea una arquitectura híbrida basada en Mamba-2 (state space model) combinada con capas de atención, con aproximadamente 4.000 millones de parámetros. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO) no se detallan en la model card de esta conversión; debe consultarse la ficha del modelo base en NVIDIA.

La conversión de Xylolabs se centra en el despliegue, no en el entrenamiento. Las capas de proyección y la cabeza LM se compilan a grafos DXNN para el NPU DX-M1 con cuantización GPTQ de 8 bits, separando los outliers más grandes de cada token para que el host (CPU x86-64 con AVX2/FMA) los procese en mayor precisión. El scan de Mamba-2, la atención y las normalizaciones se ejecutan íntegramente en CPU. Para el build `t6/` se rebaja la precisión de la mayoría de proyecciones a 6 bits y 14 de ellas a 4 bits, reduciendo el uso de memoria en tarjeta a cambio de un mayor error de cuantización (KL tres o cuatro veces mayor). Se incluyen grafos de prompt para reducir el tiempo a primer token de 12,7 s (procesado token a token) a 2,3 s con prompt de 128 tokens.

## Capacidades

- Generación de texto en modo autoregresivo con decodificación greedy.
- Razonamiento en modo "thinking" (etiquetas think) y modo sin razonamiento explícito: la model card reporta 33 respuestas planas y 7 con razonamiento evaluadas, alcanzando el mismo número de aciertos que el modelo BF16.
- Conversación con plantilla de chat compatible con marcadores de la familia Qwen (`<|im_start|>`, `<|im_end|>`), según el ejemplo de prompt.
- Ejecución local en NPU DEEPX DX-M1 mediante dx-open-runtime.
- Capacidad multilingüe: no documentada en esta ficha.
- Tool calling, uso de agentes y function calling: no documentados en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Asistente conversacional local en dispositivos de borde: el modelo puede gestionar conversaciones multi-turno con ventana de 2048 tokens ejecutándose íntegramente en el NPU DX-M1 con un consumo bajo, lo que permite integrarlo en NB industrial, IPC o gateways sin GPU.
- Prototipado de LLM en hardware DEEPX: permite a desarrolladores validar pipeline de tokenización, prompt y generación sobre DX-M1 usando el runtime abierto dx-open-runtime antes de pasar a producción.
- Clasificación y resumen de textos breves en el borde: con prompts de menos de 512 tokens y respuestas de hasta 128 tokens, es viable para resumen de correos, titulares, alertas o partes de mantenimiento en fábrica.
- Automatización de soporte técnico offline: el modelo puede atender consultas frecuentes con un catálogo cerrado, sin enviar datos a la nube, gracias a la ejecución local y a la latencia estable medida (9,2-10,5 tokens/s).
- Evaluación de cuantización para despliegue real: los builds `t6/` y el principal comparten respuestas en la batería de 40 preguntas del autor, por lo que sirven como caso de estudio para decidir si el ahorro de 0,83 GiB compensa el aumento de KL.
- Integración en sistemas embebidos de documentos: generación de resúmenes o reescrituras cortas dentro de aplicaciones con recursos limitados (Ubuntu x86-64, 6 hilos de CPU), aprovechando la ventana de contexto moderada para trozos de documento en lugar de libros enteros.
- Investigación en inferencia híbrida SSM + NPU: sirve como referencia para estudiar el reparto host/NPU de Mamba-2 y atención, incluyendo el tratamiento selectivo de outliers en CPU.

## Benchmarks y rendimiento

Resultados publicados por el autor en DX-M1 M.2 (PCIe 3.0 x4), Ryzen 5 9600X, `dxm1-open 3.2.2`, prompt de WikiText-2, 128 tokens greedy, media de 5 ejecuciones desde <= 70 °C. KL y top-1 frente al modelo BF16 en 6 ventanas de WikiText-2 y 12 respuestas de chat.

| Metrica | Build principal | Build `t6/` |
|---|---:|---:|
| Decode | 9,2 tokens/s (109,2 ms) | 10,5 tokens/s (95,0 ms) |
| Time to first token, prompt 128 / 512 tokens | 2,27 s / 9,46 s | 2,23 s / 9,38 s |
| WikiText-2 KL / top-1 | 0,0030 / 96,8% | 0,0089 / 95,4% |
| Chat KL / top-1 | 0,0021 / 98,7% | 0,0082 / 96,6% |
| Aciertos (33 planas + 7 con thinking; BF16: 29, 7) | 29, 7 | 29, 7 |
| Memoria en tarjeta, con grafos de prompt | 3,36 GiB, 8 bits | 2,53 GiB, mayoritariamente 6 bits |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Acelerador: NPU DEEPX DX-M1 (M.2, PCIe 3.0 x4) con driver `dxm1-open` (probado con 3.2.2).
- Memoria en tarjeta: 3,36 GiB (build principal 8 bits) y 2,53 GiB (build `t6/`); además, el mapa de outliers ocupa 2,35 GB en host.
- Host: Ubuntu 26.04 x86-64 con instrucciones AVX2/FMA; el ejemplo usa 6 hilos de CPU (Ryzen 5 9600X).
- GPU dedicadas: no aplica ni se recomiendan; el runtime no usa CUDA.
- Cabe en GPU de consumo: no procede; el modelo se ejecuta en NPU más CPU, no en GPU.
- Despliegue: dx-open-runtime v0.7.2 con el binario `dx_open_vlm`, descarga vía `huggingface-hub` y tokenizador cargado con `tokenizers<1`.
- Rendimiento observado: 9,2-10,5 tokens/s de decodificación; primer token en 2,3 s (prompt 128) o 9,4 s (prompt 512) con grafos de prompt; sin ellos, 12,7 s token a token.
- Repo de 20,4 GB, mayor que la memoria en tarjeta, porque incluye todos los packs y grafos para ambos builds.

## Comparativa con modelos similares

| Modelo | Desarrollador | Parametros | Contexto | Licencia | Ejecucion |
|---|---|---|---|---|---|
| Nemotron-3-Nano-4B-DEEPX | Xylolabs (base NVIDIA) | 4B | 2048 en ejemplo | NVIDIA Nemotron Open Model License | NPU DX-M1 + host CPU |
| NVIDIA-Nemotron-3-Nano-4B-BF16 | NVIDIA | 4B | no disponible | NVIDIA Nemotron Open Model License | GPU (CUDA) o CPU con BF16 |
| Nemotron-3-Nano-4B en GGUF (comunidad) | Terceros | 4B | no disponible | misma licencia base | CPU / GPU / llama.cpp | 
| Modelos ~4B tipo Llama-3.2-3B Instruct | Meta | 3,2B-4B | típicamente 128K | Llama Community License | GPU / CPU | 

No hay datos comparativos de benchmarks entre estas opciones en la información proporcionada; la única referencia directa es la propia comparación frente al BF16 del mismo modelo.

## Limitaciones y advertencias

- La cuantización introduce error: KL de 0,0030 en el build principal y 0,0089 en `t6/` frente al BF16; el top-1 baja al 96,8% y 95,4% en WikiText-2.
- El desglose de outliers debe permanecer en host: 2,35 GB extra de memoria y dependencia de CPU con AVX2/FMA; sin AVX2 el despliegue no está soportado.
- Solo se ha demostrado decodificación greedy; el muestreo (temperatura, top-p) no aparece en la documentación de la conversión.
- Ventana de contexto práctica limitada al rango probado (128-512 tokens de prompt, 2048 en CLI); el máximo real del modelo base no se indica.
- Plataforma restringida: Ubuntu 26.04 x86-64 y DX-M1; no hay soporte documentado para Windows, ARM, otras NPU ni GPU.
- El runtime y los grafos dependen de una versión concreta (v0.7.2, `dxm1-open 3.2.2`), sin garantía de compatibilidad futura.
- Licencia NVIDIA Nemotron Open Model License: conviene revisar los términos de uso comercial y de redistribución en el fichero LICENSE y NOTICE antes de producción.
- Proyecto comunitario independiente, sin afiliación ni respaldo de DEEPX ni de NVIDIA.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y mantenimiento no verificados.
- Riesgo de alucinación propio de un modelo de 4B; no se documentan evaluaciones de seguridad ni de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-DEEPX
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Modelo base (revisión concreta): https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16/tree/dfaf35de3e30f1867dd8dbc38a7fc9fb52d3914f
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Instalador v0.7.2: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.2/scripts/install.sh
- Utilidades tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks (referencia a BENCHMARKS.md en el repo de Hugging Face): https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-DEEPX/blob/main/BENCHMARKS.md
- Licencia y NOTICE en el repo: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-DEEPX/blob/main/LICENSE
