# Xylolabs/Mistral-7B-Instruct-v0.3-Tensix-BFP8

## Resumen

Mistral-7B-Instruct-v0.3-Tensix-BFP8 es una cuantización del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, adaptada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El trabajo lo desarrolla Xylolabs, que aplica una técnica propia de cuantización en coma flotante por bloques (block-floating-point, BFP) mediante su herramienta tensix-bfp-gptq, publicada en GitHub. El modelo base es un transformer denso de 7.248.023.552 parámetros (unos 7,25 mil millones) con licencia Apache 2.0.

El problema que resuelve es la falta de pesos optimizados para las NPU de Tenstorrent: en lugar de formatos genéricos como GGUF o AWQ, ofrece pesos ya empaquetados en tiles Tensix con dtypes nativos bfloat8_b y bfloat4_b, listos para cargarse con ttnn y tt-metal. La variante BFP8 del repositorio ocupa 7,953 GB empaquetada y presenta una divergencia media de KL frente a BF16 de 0,00070 sobre 16.288 posiciones de texto en inglés y coreano, un valor muy bajo que la sitúa cerca de la precisión original.

Es relevante ahora porque la familia Mistral-7B-Instruct-v0.3 sigue siendo una referencia habitual para despliegues de bajo coste, y esta cuantización abre la puerta a ejecutarla en hardware alternativo a GPU con una pérdida de calidad mínima. El repositorio incluye además una variante BFP4 de 4,463 GB con KL medio de 0,03221, pensada para escenarios con más restricción de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), basado en Mistral-7B-Instruct-v0.3 |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP8 (bfloat8_b en atención y MLP, resto bf16) y BFP4 (bfloat4_b en atención y MLP, resto bf16); versiones empaquetadas en tiles Tensix |
| Idiomas soportados | no disponible (los datos de calibración KL cubren inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp8/, bfp4/ y variantes -packed/ con tiles Tensix) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Mistral-7B-Instruct-v0.3 original: un transformer decoder-only denso con atención de múltiples cabezas y ventana deslizante, entrenado por Mistral AI y afinado para instrucciones. Xylolabs no reentrena el modelo, sino que aplica cuantización post-entrenamiento en formato block-floating-point mediante su pipeline tensix-bfp-gptq. En BFP8, las capas de atención y MLP se almacenan con el dtype bfloat8_b nativo de Tensix, mientras el resto de tensores permanece en bf16. La variante BFP4 reduce esas mismas capas a bfloat4_b.

La innovación técnica principal es el empaquetado en tiles Tensix: las carpetas bfp8-packed/ y bfp4-packed/ contienen los mismos valores que sus equivalentes sin empaquetar, pero almacenados como bytes de tile que cargan directamente con tensix-runner (commit 1cd8d64 o posterior). La verificación tensor a tensor confirma que los valores son idénticos salvo el signo del cero (-0.0 se carga como +0.0). La métrica de calidad empleada es la divergencia KL media frente a BF16 sobre 16.288 posiciones de WikiText-2 y Wikipedia en coreano, en texto plano y con plantilla de chat, con un límite de KL medio de 1,5 veces la referencia Q4_K_M. No se detallan en la información disponible datos sobre el número de tokens de calibración ni sobre el proceso de alineación del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat, como se muestra en los ejemplos de la model card.
- Razonamiento y respuesta a instrucciones, heredado del ajuste instructivo de Mistral-7B-Instruct-v0.3.
- Generación de código y tareas de matemáticas propias de un modelo de 7B afinado para instrucciones.
- Soporte multilingüe heredado del modelo base, aunque los idiomas exactos no están documentados en esta ficha.
- Ejecución en aceleradores Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn y tt-metal v0.81.1.
- Carga en transformers con dtype bfloat16 y device_map automático para inferencia estándar en GPU.
- Compatibilidad con tt-transformers y el demo simple_text_demo.py con configuraciones de precisión mixta (bfp8 en ff1_3, ff2, wqkv, wo y kv_cache).

## Casos de uso

- Despliegue en NPU Tenstorrent: cargar la carpeta bfp8-packed/ con tensix-runner para servir generación de texto en Wormhole o Blackhole, aprovechando el formato de tile nativo y evitando conversiones en tiempo de ejecución.
- Inferencia de bajo coste en GPU de consumo: usar la carpeta bfp8/ con transformers en bfloat16 para tareas de chat y resumen, ya que el peso empaquetado de 7,953 GB cabe en GPUs con 16 GB o más.
- Evaluación de calidad de cuantización: comparar la divergencia KL de BFP8 (0,00070) y BFP4 (0,03221) frente a BF16 para decidir qué formato usar en producción según la tolerancia a la pérdida de precisión.
- Prototipado de asistentes conversacionales: emplear la plantilla de chat y el pipeline text-generation para construir bots multi-turno en entornos de investigación con hardware Tenstorrent.
- Integración en pipelines de tt-metal: ejecutar el demo de rendimiento batch-1 con configuraciones de precisión mixta para medir latencia y throughput antes de desplegar en un cluster Tensix.
- Investigación en formatos block-floating-point: reutilizar el código de tensix-bfp-gptq y los scripts pack_tensix.py y verify_grid.py para experimentar con otras cuantizaciones BFP sobre modelos de 7B.
- Generación de código asistida en local: desplegar el modelo en una estación con GPU o NPU Tensix para autocompletado y explicación de código sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta métricas de fidelidad de cuantización:

| Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| BFP4 (bfp4/) | 4,463 | 0,03221 |
| BFP4 empaquetado (bfp4-packed/) | 4,466 | 0,03221 |
| BFP8 (bfp8/) | 7,953 | 0,00070 |
| BFP8 empaquetado (bfp8-packed/) | 7,956 | 0,00070 |

La métrica KL se calcula sobre 16.288 posiciones de WikiText-2 (inglés) y Wikipedia en coreano, en texto plano y con plantilla de chat, con un límite de referencia de 1,5 veces el KL medio de Q4_K_M. El repositorio remite a BENCHMARKS.md para la comparación completa con otros formatos, no incluida en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 8 GB para la variante BFP8 y unos 4,5 GB para BFP4, según los tamaños empaquetados reportados.
- GPU recomendadas: A100, H100 o RTX 4090 para la carga en transformers con bfloat16; cualquier GPU con 16 GB o más puede alojar BFP8.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 4080 y modelos con 16 GB o más para BFP8; BFP4 reduce el requisito a unos 8 GB.
- Aceleradores objetivo: NPU Tenstorrent Wormhole y Blackhole, con tt-metal v0.81.1 y la opción --use_hf_rope.
- Opciones de despliegue: transformers con device_map auto, ttnn para Tensix, tensix-runner para las carpetas empaquetadas y tt-transformers para el demo de rendimiento.
- Latencia y throughput: no disponibles en la información proporcionada; el demo simple_text_demo.py permite medir rendimiento batch-1 en Tensix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3-Tensix-BFP8 | 7,25 mil millones | no disponible | Apache 2.0 | Hugging Face, pesos BFP8/BFP4 para Tensix |
| mistralai/Mistral-7B-Instruct-v0.3 | 7,25 mil millones | no disponible | Apache 2.0 | Hugging Face, pesos BF16 originales |
| Mistral-7B-Instruct-v0.2 | 7,25 mil millones | no disponible | Apache 2.0 | Hugging Face, versión anterior del mismo tamaño |

La comparativa se limita a variantes del mismo modelo base porque no se han proporcionado datos de rendimiento frente a alternativas de otros fabricantes. La diferencia principal de esta ficha frente al original es el formato de pesos (BFP8/BFP4 empaquetado en tiles Tensix) y el hardware objetivo (NPU Tenstorrent), manteniendo el mismo número de parámetros y licencia.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,03221 frente a BF16, muy superior a la de BFP8 (0,00070); conviene validar la calidad en la tarea concreta antes de usar BFP4 en producción.
- Los pesos están pensados para Tensix; fuera de ese hardware deben cargarse las carpetas sin empaquetar con transformers, no las versiones -packed/.
- Requiere tt-metal v0.81.1 y la opción --use_hf_rope para el despliegue en Tensix; versiones distintas pueden no ser compatibles.
- El modelo hereda los sesgos y el riesgo de alucinación del Mistral-7B-Instruct-v0.3 original, no evaluados en esta ficha.
- La lista de idiomas soportados no está documentada; los datos de calibración KL solo cubren inglés y coreano.
- La longitud de contexto no se especifica en la información disponible, por lo que debe consultarse en la model card del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo cuantizado en dominios sensibles.
- El repositorio tiene 187 descargas y ningún like en el momento de la consulta, lo que indica una validación comunitaria todavía limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tensix-BFP8
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner (commit 1cd8d64): https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- tt-metal v0.81.1: https://github.com/tenstorrent/tt-metal
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tensix-BFP8/blob/main/BENCHMARKS.md
