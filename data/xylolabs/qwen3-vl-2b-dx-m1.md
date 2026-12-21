# Xylolabs/Qwen3-VL-2B-DX-M1

## Resumen

Qwen3-VL-2B-DX-M1 es una compilación del decodificador de texto de Qwen/Qwen3-VL-2B-Instruct para la NPU DEEPX DX-M1, publicada por Xylolabs. No es un modelo nuevo: es un artefacto de despliegue que convierte los pesos del transformer de 2.000 millones de parámetros en grafos ejecutables sobre la NPU (DXNN), con cuantización mixta de 4, 6 y 8 bits (5,49 bits por peso de media) y grafos de prompt en INT8. El host se encarga de las partes no compiladas: embeddings, normalizaciones, atención, los 8 mayores inputs de la proyección `down` de la feed-forward por token en 13 capas, y el muestreo.

Su relevancia es práctica: demuestra que un VLM de 2B puede ejecutarse en hardware de borde con NPU dedicada a velocidad interactiva (22,3 tok/s de decodificación y 712 ms de TTFT en un DX-M1 M.2 sobre PCIe 3.0 x4), con una degradación de calidad medida frente a BF16 (KL de 0,0332 en WikiText-2, top-1 del 90,2%). Está pensado para desarrolladores que despliegan inferencia multimodal en dispositivos con restricciones de consumo y espacio, no para entrenamiento ni fine-tuning.

El repositorio ocupa 3,9 GB e incluye los grafos de NPU (2,43 GiB, 116 grafos de decodificación y 112 de prompt), el tokenizador y los pesos de outliers en BF16. La torre de visión se distribuye por separado en Xylolabs/Qwen3-VL-2B-Vision-DEEPX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-VL) compilado a grafos DXNN para NPU DEEPX DX-M1; atención y normas en host |
| Parametros totales | 2B (modelo base Qwen/Qwen3-VL-2B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea `--ctx 1024` |
| Tipos de cuantizacion | Pesos de 4, 6 y 8 bits en grafos (5,49 bits/peso de media); grafos de prompt en INT8; outliers en BF16 |
| Idiomas soportados | no disponible (heredados del modelo base Qwen3-VL-2B-Instruct) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (librería `dxrt`) + `pack/` con tokenizer.json, outliers_wt.bf16 y prefill.txt |

## Arquitectura y entrenamiento

El artefacto parte de Qwen3-VL-2B-Instruct, un transformer decoder-only multimodal de 2.000 millones de parámetros con torre de visión separada. La compilación para DX-M1 divide el cómputo: la NPU ejecuta los grafos de feed-forward cuantizados (4/6/8 bits) y los grafos de prompt en INT8, mientras que el host ejecuta embeddings, normalizaciones, atención, el muestreo y, en 13 capas sin grafo de feed-forward fusionado, el cálculo de los 8 mayores inputs de la proyección `down` por token (activación de outliers en BF16). Esta división híbrida es la innovación técnica principal del paquete: permite cuantizar agresivamente sin perder los canales de activación más sensibles.

No se detallan en la información disponible los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO; esos detalles corresponden al modelo base Qwen3-VL-2B-Instruct y no se reproducen en esta model card. Tampoco se documenta el método exacto de cuantización más allá de la referencia al repositorio `tensix-bfp-gptq` de Xylolabs, que sugiere GPTQ con formato BFP.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen3-VL-2B-Instruct (no se enumeran capacidades específicas en la model card).
- Capacidad multimodal a través de la torre de visión separada Qwen3-VL-2B-Vision-DEEPX.
- Ejecución de inferencia en NPU DEEPX DX-M1 con runtime `dx_open_vlm` (Rust, dx-open-runtime).
- Decodificación greedy y muestreo en host; soporte de prefill mediante grafos de prompt (`--prefill`).
- Gestión de outliers de activación en host (`--outliers`) para preservar precisión en capas seleccionadas.
- Soporte de tool calling, agentes, modo thinking o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia VLM en dispositivos de borde: despliegue de un modelo de 2B con visión en equipos industriales o embebidos con NPU DX-M1, donde el consumo y el espacio impiden usar GPU; los grafos DXNN y el runtime `dx_open_vlm` permiten ejecutar decodificación a 22,3 tok/s.
- Asistentes locales con privacidad: procesamiento de consultas y descripciones de imágenes sin salida a la nube, aprovechando que todo el pipeline (tokenizador, grafos, outliers) se distribuye en un repositorio de 3,9 GB.
- Clasificación y etiquetado de imágenes en línea de producción: uso de la torre de visión más el decodificador para generar descripciones o etiquetas cortas con latencia de TTFT de 712 ms, adecuada para inspección visual en tiempo casi real.
- Prototipado de aplicaciones multimodales en Linux: integración del binario `dx_open_vlm` en scripts o servicios que reciben IDs de prompt y devuelven texto, con control de contexto (`--ctx`) y longitud de salida (`--max-new`).
- Evaluación de cuantización en hardware real: comparación de la calidad del modelo cuantizado (KL 0,0332 en WikiText-2, top-1 90,2%) frente a BF16 para decidir si la pérdida es aceptable en una aplicación concreta.
- Investigación en despliegue híbrido NPU/host: estudio de la división de cómputo (atención y outliers en host, feed-forward en NPU) como referencia para compilar otros transformers a DX-M1.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en DX-M1 M.2 (PCIe 3.0 x4), Ryzen 5 9600X, `dxm1-open 3.2.2`, prompt de 128 tokens de WikiText-2 y 128 tokens greedy de salida, media de 5 ejecuciones:

| Metrica | Valor |
|---|---:|
| Decode | 22,3 tok/s (44,86 ms/tok) |
| TTFT | 712 ms |
| Grafos NPU | 2,43 GiB (116 decode, 112 prompt) |
| WikiText-2 KL / top-1 | 0,0332 / 90,2% |
| Chat KL / top-1 | 0,0325 / 97,3% |
| Answer check | 30/33 (BF16: 30/33; 0 perdidos, 1 casi empate) |

La model card remite a BENCHMARKS.md para comparaciones con llama.cpp `Q4_K_M`, la release INT8 anterior y cifras publicadas por DEEPX; esos datos no están incluidos en la información disponible.

## Requisitos de hardware

- NPU: DEEPX DX-M1 (probado en formato M.2 sobre PCIe 3.0 x4); los grafos ocupan 2,43 GiB en la NPU.
- Host: CPU x86-64 Linux con 6 hilos recomendados en el ejemplo (`--threads 6`); probado con Ryzen 5 9600X.
- Memoria del host: no disponible de forma explícita; el repositorio de 3,9 GB y los pesos de outliers en BF16 requieren varios GB de RAM.
- GPU: no aplica; el artefacto está compilado para NPU DX-M1, no para CUDA ni ROCm.
- Despliegue: runtime `dx_open_vlm` de dx-open-runtime (Rust, compilado con cargo) más el driver `dxm1-open`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 22,3 tok/s de decodificación y 712 ms de TTFT en la configuración de benchmark citada.
- Temperatura: las mediciones se realizaron en rondas que comienzan a 70 °C o menos en un host silencioso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B-DX-M1 (este) | 2B | no disponible | 22,3 tok/s, TTFT 712 ms en DX-M1; KL 0,0332 vs BF16 | Apache 2.0 | Hugging Face, runtime dx-open |
| Qwen/Qwen3-VL-2B-Instruct | 2B | no disponible | Referencia BF16 (answer check 30/33) | Apache 2.0 | Hugging Face |
| Qwen3-VL-2B-Vision-DEEPX | torre de visión | no disponible | no disponible | Apache 2.0 | Hugging Face (Xylolabs) |
| llama.cpp `Q4_K_M` del modelo base | 2B | no disponible | Comparación referenciada en BENCHMARKS.md, no incluida | Apache 2.0 | llama.cpp |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo el answer check de BF16 (30/33) frente al 30/33 del modelo cuantizado.

## Limitaciones y advertencias

- Es un artefacto de despliegue, no un modelo entrenado: no admite fine-tuning y su calidad depende íntegramente de Qwen3-VL-2B-Instruct.
- La cuantización introduce pérdida medible: KL de 0,0332 en WikiText-2 y top-1 del 90,2% frente a BF16; en aplicaciones sensibles a la precisión debe validarse el impacto.
- Requiere hardware DEEPX DX-M1 y el driver `dxm1-open`; no funciona en GPU ni en CPU genérica sin recompilar.
- La torre de visión no está en este repositorio: hay que descargar Qwen3-VL-2B-Vision-DEEPX por separado para uso multimodal.
- El contexto máximo no está documentado; el ejemplo usa `--ctx 1024`, por lo que ventanas largas no están garantizadas.
- Los idiomas soportados no se detallan en la model card; deben consultarse en el modelo base.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; se heredan del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Torre de visión: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Vision-DEEPX
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, no enlazado con URL completa en la información disponible)
