# Xylolabs/LFM3-VL-2B-DEEPX

## Resumen

LFM3-VL-2B-DEEPX es una compilación del decodificador de texto del modelo multimodal LiquidAI/LFM3-VL-2B para la NPU DEEPX DX-M1, publicada por Xylolabs. No es un modelo nuevo ni un fine-tuning: es una cuantización y compilación a grafos ejecutables sobre hardware de borde (edge NPU), con grafos de 6 bits para decodificación y grafos INT8 que procesan el prompt en bloques de 128 tokens. El host (CPU) se encarga de embeddings, normalizaciones, las convoluciones cortas, la atención y el muestreo; la NPU ejecuta las proyecciones lineales empaquetadas como grafos DXNN.

El interés de esta ficha está en que permite ejecutar un modelo visión-lenguaje de 2B parámetros sobre una tarjeta NPU de bajo consumo (DX-M1 en formato M.2, PCIe Gen3 x4), con 23,3 tokens/s de decodificación y 298,5 ms de time-to-first-token medidos en un Ryzen 5 9600X. Es relevante para despliegues en borde donde no hay GPU y se busca un consumo energético reducido, aunque el ecosistema de ejecución (driver `dxm1-open`, runtime `dx-open-runtime` en Rust) es propietario y requiere Linux.

El encoder de visión no está en este repositorio: se distribuye por separado en Xylolabs/LFM3-VL-2B-Vision-DEEPX. El repo pesa 5,1 GB e incluye los grafos compilados y el tokenizador en `pack/tokenizer.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de texto de LFM3-VL-2B (transformer híbrido con convoluciones cortas y atención, según el modelo base) compilado a grafos DXNN para NPU DX-M1; encoder de visión en repo separado |
| Parametros totales | 2B (heredados del modelo base LiquidAI/LFM3-VL-2B); número exacto de parámetros del decodificador no disponible |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | El ejemplo de uso emplea `--ctx 1024`; la longitud máxima soportada por el modelo base no se detalla en la información disponible |
| Tipos de cuantizacion | Grafos de 6 bits para decodificación y grafos INT8 para prefill (bloques de 128 tokens); el modelo base se distribuye en FP32/BF16 para comparación |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (heredada de LiquidAI/LFM3-VL-2B); etiqueta `license: other` con `license_name: lfm1.0` |
| Formato de pesos | Grafos DXNN compilados (no safetensors ni GGUF) más `pack/tokenizer.json`; librería `dxrt` |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-VL-2B es un modelo visión-lenguaje de 2B parámetros de LiquidAI. Esta publicación no entrena ni ajusta el modelo: toma el decodificador de texto del commit `2c4698d322e04fd09df81e41d9a21dbe88b438ea` y lo compila para la NPU DX-M1. La partición de cómputo es explícita: la NPU ejecuta 90 grafos de decodificación (6 bits) y 120 grafos de prefill INT8 de 128 filas; el host ejecuta embeddings, normas, convoluciones cortas, atención y muestreo. Los grafos ocupan 2,61 GiB en la tarjeta.

No se documentan datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF/DPO en la información disponible, porque corresponden al modelo base y no se reproducen aquí. La innovación técnica destacable es la cuantización a 6 bits de los grafos de decodificación con una pérdida de fidelidad medida frente a FP32: KL de 0,0323 y top-1 del 91,9 % en WikiText-2 tras el prompt, y KL de 0,0090 con top-1 del 98,1 % en un conjunto de chat. La comprobación de respuestas da 27/33 frente a 26/33 en BF16, sin respuestas perdidas.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy (el ejemplo usa `--max-new 128`).
- Procesamiento de prompts por bloques de 128 tokens mediante grafos INT8 de prefill; sin `--prefill`, el prompt se procesa token a token por los grafos de decodificación (unos 4,8 s para 128 tokens).
- Capacidad multimodal heredada del modelo base LFM3-VL-2B, con el encoder de visión en el repositorio Xylolabs/LFM3-VL-2B-Vision-DEEPX; la integración completa visión-texto no se detalla en esta model card.
- Ejecución sobre NPU DX-M1 con reparto host/NPU; el host puede paralelizar la pasada de prefill con `--threads 4`.
- Soporte de tool calling, agentes, modo thinking o razonamiento multi-paso: no disponible en la información proporcionada (depende del modelo base, no documentado aquí).
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia en borde sin GPU: despliegue de un VLM de 2B en un equipo con tarjeta DX-M1 M.2 y CPU de escritorio, con 23,3 tokens/s de decodificación y 298,5 ms de TTFT, adecuado para asistentes locales con presupuesto energético ajustado.
- Procesamiento de documentos en dispositivo: uso del encoder de visión separado más el decodificador para describir o resumir imágenes y capturas en entornos donde no se puede enviar datos a la nube.
- Clasificación y extracción de información por lotes: con prompts de hasta 1024 tokens y 128 tokens de salida, el modelo puede etiquetar o extraer campos de textos cortos en un flujo offline por lotes.
- Validación de pipelines de cuantización: comparar la salida de los grafos de 6 bits/INT8 frente a FP32/BF16 con las métricas KL y top-1 publicadas (0,0323/91,9 % en WikiText-2; 0,0090/98,1 % en chat) para decidir si la pérdida es aceptable en una aplicación concreta.
- Prototipado de aplicaciones de voz o chat local: con TTFT de ~300 ms y 23 tokens/s, es viable un chat de turnos cortos en un host de escritorio con NPU, siempre que el contexto se mantenga en torno a 1024 tokens.
- Evaluación de hardware de borde: usar el benchmark publicado (128 tokens de WikiText-2, 128 tokens greedy, 5 ejecuciones) como referencia reproducible para comparar la DX-M1 con alternativas como llama.cpp `Q4_K_M` en CPU.

## Benchmarks y rendimiento

Medidos en una tarjeta DX-M1 M.2 (PCIe Gen3 x4) con host Ryzen 5 9600X y driver `dxm1-open 3.2.2`; prompt de 128 tokens de WikiText-2 por los grafos de prefill y 128 tokens greedy de salida, media de 5 ejecuciones con la tarjeta a 70 °C o menos. KL y top-1 se calculan sobre los tokens posteriores al prompt.

| Metrica | Valor |
|---|---:|
| Decodificacion | 23,3 tokens/s (42,89 ms por token) |
| Time to first token | 298,5 ms |
| Grafos en la tarjeta | 2,61 GiB (90 de decodificacion, 120 de prefill) |
| WikiText-2 KL / top-1 vs FP32, tras el prompt | 0,0323 / 91,9 % |
| Chat KL / top-1 vs FP32, tras el prompt | 0,0090 / 98,1 % |
| Answer check | 27/33 (BF16: 26/33, ninguna perdida) |

La model card remite a `BENCHMARKS.md` para la comparación con llama.cpp `Q4_K_M`, la release INT8 anterior y las cifras publicadas por DEEPX; esos valores no están incluidos en la información disponible.

## Requisitos de hardware

- NPU: tarjeta DEEPX DX-M1 en formato M.2 con enlace PCIe Gen3 x4; los grafos ocupan 2,61 GiB en la tarjeta.
- Host: Linux con el driver `dxm1-open` cargado; el benchmark usa un Ryzen 5 9600X. El host ejecuta embeddings, normas, convoluciones cortas, atención y muestreo, por lo que necesita CPU con AVX2 o superior (no especificado).
- VRAM en GPU: no aplica; no hay ruta de ejecución en GPU documentada. El modelo no cabe en una NPU de menor capacidad que la DX-M1 tal como está compilado.
- Despliegue: runtime `dx-open-runtime` (Rust, binario `dx_open_llm`, commit `e58ceda`), compilado con `cargo build --release`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 298,5 ms de TTFT con `--prefill`, 23,3 tokens/s de decodificación, y ~4,8 s para procesar un prompt de 128 tokens sin `--prefill`. El prefill puede repartirse en 4 hilos de host con `--threads 4`.
- Consumo y temperatura: el benchmark se ejecuta en rondas que arrancan a 70 °C o menos; no se publican cifras de vatios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LFM3-VL-2B-DEEPX | 2B (decodificador) | 1024 en el ejemplo de uso | NPU DX-M1 + host Linux | 23,3 tok/s, TTFT 298,5 ms | LFM Open License v1.0 | Hugging Face, repo 5,1 GB |
| LiquidAI/LFM3-VL-2B (base) | 2B | no disponible | GPU/CPU convencional | no disponible en esta informacion | LFM Open License v1.0 | Hugging Face |
| llama.cpp `Q4_K_M` del base | 2B | no disponible | CPU | Comparativa referenciada en `BENCHMARKS.md`, valores no disponibles | LFM Open License v1.0 | No disponible |
| Release INT8 anterior de Xylolabs | 2B | no disponible | NPU DX-M1 | Comparativa referenciada en `BENCHMARKS.md`, valores no disponibles | LFM Open License v1.0 | No disponible |

No se dispone de cifras de benchmarks de los modelos comparables en la información proporcionada, salvo la referencia cualitativa a que la comprobación de respuestas de esta versión (27/33) es igual o mejor que la de BF16 (26/33).

## Limitaciones y advertencias

- Dependencia de hardware propietario: solo se ejecuta en NPU DEEPX DX-M1 con el driver `dxm1-open` y el runtime `dx-open-runtime`; no hay ruta documentada en GPU ni en CPU sin NPU.
- Ecosistema inmaduro: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el runtime se compila desde un commit concreto (`e58ceda`), lo que implica riesgo de cambios incompatibles.
- El encoder de visión está en otro repositorio; la integración multimodal completa no está documentada en esta model card.
- El contexto de ejemplo es de 1024 tokens; no se especifica la longitud máxima real del modelo base, por lo que no debe asumirse un contexto mayor.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinación; el modelo base es de 2B parámetros y las métricas de fidelidad publicadas son frente a FP32, no frente a la verdad de referencia.
- Licencia LFM Open License v1.0: es una licencia con condiciones (etiquetada como `other` en Hugging Face); hay que revisar `LICENSE` y `NOTICE` antes de uso comercial.
- La cuantización a 6 bits introduce una pérdida medible: top-1 del 91,9 % en WikiText-2 frente a FP32, aunque en chat sube al 98,1 %.
- Proyecto comunitario independiente: no está afiliado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/LFM3-VL-2B-DEEPX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Encoder de visión: https://huggingface.co/Xylolabs/LFM3-VL-2B-Vision-DEEPX
- Runtime de ejecución: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio de Hugging Face
- Licencia: `LICENSE` y `NOTICE` en el repositorio de Hugging Face
