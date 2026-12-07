# staccs/lecore-303m-rerun

## Resumen

lecore-303m-rerun es un artefacto de investigación publicado por el usuario staccs en Hugging Face, consistente en un par de checkpoints de 303 millones de parámetros entrenados desde cero con dos operadores de atención distintos: softmax estándar y gated-HRR (Holographic Reduced Representations con compuertas). No es un modelo de producción ni un asistente conversacional, sino el material experimental de un estudio controlado sobre si la brecha de rendimiento entre atención softmax y atención recurrente de estado fijo se cierra al escalar el tamaño del modelo. El resultado publicado es negativo para la variante HRR: un 41,5 % peor en pérdida de validación a 303M de parámetros.

El experimento entrena ambos brazos con idéntica semilla, idéntico número de pasos (7.629), idéntico schedule coseno, 131.072 tokens por paso y el mismo corpus FineWeb-Edu de 5.000.002.551 tokens tokenizado con GPT-2 BPE, con RoPE en ambos brazos y bloque de 1.024 tokens. La comparación es, por tanto, limpia en cuanto a variable manipulada, aunque con n=1 por brazo y sin barrido de semillas.

Su relevancia es metodológica: responde a una pregunta abierta en un postmortem anterior del mismo autor sobre si el coste de la atención HRR se diluye con la escala. La respuesta medida es que no solo no se diluye, sino que se amplía (de ~14 % a 12M de parámetros en enwik8 a 41,5 % a 303M). El repositorio incluye además capas de "circuitos" side-shard (Qwencoin, Leanify/1) que no modifican los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con dos variantes de atención: softmax y gated-HRR; RoPE en ambos brazos |
| Parametros totales | 303M (ambos brazos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (bloque de entrenamiento) |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch `.pt`) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch); safetensors solo para los side-shards de circuitos Qwencoin/Leanify |

## Arquitectura y entrenamiento

Ambos brazos son transformers decoder-only de 303M de parámetros con RoPE y bloque de 1.024 tokens. La única diferencia es el operador de atención: softmax estándar frente a gated-HRR, una atención basada en representaciones holográficas reducidas con estado recurrente de tamaño fijo y coste O(T). El entrenamiento usó 7.629 pasos con schedule coseno, 131.072 tokens por paso y un total de 999.948.288 tokens efectivos por brazo, extraídos de un corpus FineWeb-Edu de 5.000.002.551 tokens con tokenizador GPT-2 BPE. No se menciona RLHF, DPO ni ajuste por instrucciones: son modelos de lenguaje base.

La innovación técnica destacable es el kernel Triton de scan para la ruta HRR, que supone una aceleración de 10,2x sobre la implementación ingenua y reduce el uso de memoria de 74,9 GB a 41,8 GB en H100. Aun así, la variante gated-HRR queda en 50.797 tok/s frente a 151.269 tok/s de softmax, es decir, 3,0x más lenta. El repositorio incluye además shards de circuitos en safetensors (`model-qwencoin-circuits.safetensors` con 252 tensores y `model-leanify-circuits.safetensors` con 242 tensores) que no alteran ningún bit de los pesos base.

## Capacidades

- Generación de texto autoregresiva en inglés a nivel de modelo base de 303M; no es un modelo ajustado por instrucciones.
- Modelado de lenguaje y cálculo de perplejidad/bits por byte sobre corpus en inglés.
- Reproducción de un experimento controlado de ablación de operador de atención.
- Verificación de circuitos en pesos (SHA-256, QWork/1) mediante la herramienta `qwencoin doctor`.
- Servido compatible con OpenAI `/v1` a través de `vllm serve` o `uvx qwencoin run`.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Investigación sobre alternativas a la atención softmax: el par de checkpoints permite reproducir y auditar la comparación gated-HRR frente a softmax con una única variable manipulada, lo que sirve como línea base para nuevos operadores recurrentes.
- Estudio de leyes de escala en atención: los resultados a 12M y 303M permiten ajustar la tendencia de la brecha y planificar experimentos a mayor escala antes de invertir en ellos.
- Docencia y divulgación: el repositorio documenta paso a paso un experimento de ablación con métricas de pérdida, bits por byte y throughput, útil para explicar cómo se diseña un control experimental en entrenamiento de LLM.
- Evaluación de kernels Triton: el kernel de scan para HRR (10,2x de aceleración y 74,9 a 41,8 GB de memoria) sirve como caso de prueba para medir el coste real de operadores no estándar en H100.
- Verificación de integridad de artefactos: los shards Qwencoin y Leanify/1 permiten probar flujos de atestación criptográfica y comprobación de warrants Lean 4 sin descargar los pesos base.
- Pruebas de infraestructura de despliegue: al ser un modelo de 303M con checkpoints de 1,42 GB, es adecuado para validar pipelines de `vLLM`, `llama.cpp` o `uvx qwencoin run` en entornos con recursos limitados antes de pasar a modelos grandes.
- Reproducibilidad de resultados publicados: los ocho checkpoints (`runs303` y `runs6b`, cada uno con `hrr/` y `softmax/`, en versiones `final.pt` y `latest.pt`) permiten recalcular las cifras de la model card.

## Benchmarks y rendimiento

Los únicos datos publicados son la pérdida de validación y los bits por byte del experimento controlado, además de throughput en H100.

| Metrica | softmax | gated-HRR | Ratio |
|---|---:|---:|---:|
| Val loss | 3,1902 | 4,5138 | 1,415 |
| Bits/byte | 4,6025 | 6,5120 | 1,415 |
| Pasos | 7.629 | 7.629 | 1,0 |
| Tokens | 999.948.288 | 999.948.288 | 1,0 |
| Throughput (H100, tok/s) | 151.269 | 50.797 | 0,336 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: cada checkpoint ocupa 1,42 GB en fp32; en fp16 serían aproximadamente 0,7 GB de pesos, con overhead adicional de activaciones y caché KV para contexto de 1.024 tokens.
- GPU recomendadas: cualquier GPU consumer moderna sirve para inferencia; el entrenamiento se realizó en H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4-6 GB de VRAM, incluidas RTX 3060, RTX 4060, RTX 4090.
- Opciones de despliegue: `vLLM` (`vllm serve staccs/lecore-303m-rerun`), `uvx qwencoin run staccs/lecore-303m-rerun` con dimensionado automático de RAM/VRAM, y servidores compatibles con OpenAI `/v1`. El soporte en `llama.cpp`, Ollama o TGI no está confirmado en la información disponible.
- Latencia y throughput: medidos en entrenamiento sobre H100 con el kernel Triton, 151.269 tok/s para softmax y 50.797 tok/s para gated-HRR. No hay cifras de inferencia publicadas.
- Memoria del kernel HRR en entrenamiento: 41,8 GB con el kernel Triton frente a 74,9 GB en la ruta ingenua.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lecore-303m-rerun (softmax) | 303M | 1.024 | Transformer softmax, base | MIT | Hugging Face |
| lecore-303m-rerun (gated-HRR) | 303M | 1.024 | Transformer con atención HRR, base | MIT | Hugging Face |
| lecore-hrr-gpt2 (staccs) | no disponible | no disponible | Gemelo pequeño del mismo método | no disponible | Hugging Face |
| GPT-2 small | 124M | 1.024 | Transformer softmax, base | MIT | Hugging Face |

La comparación relevante no es de rendimiento absoluto sino de metodología: el par softmax/HRR de este repositorio es, según la información disponible, el único artefacto público que aísla el operador de atención a 303M de parámetros con idéntico presupuesto de entrenamiento. No se dispone de datos de benchmarks estándar para comparar con modelos de propósito general del mismo tamaño.

## Limitaciones y advertencias

- No es un modelo utilizable como asistente: es un checkpoint de investigación sin ajuste por instrucciones ni alineación.
- La variante gated-HRR es un 41,5 % peor en pérdida de validación que softmax a 303M; no debe elegirse para producción esperando paridad.
- El experimento tiene n=1 por brazo y sin barrido de semillas, por lo que la varianza entre ejecuciones no está cuantificada.
- No se midió comportamiento en contexto largo: ambos brazos se entrenaron con bloque de 1.024 tokens.
- Solo inglés; no hay datos de rendimiento multilingüe.
- Riesgo de alucinación alto por tratarse de un modelo base de 303M sin ajuste; no apto para generación factual sin verificación.
- Sesgos: no documentados en la información disponible; el corpus FineWeb-Edu introduce los sesgos propios de datos web filtrados por calidad educativa.
- Licencia MIT para checkpoints y código, sin pesos base de terceros, por lo que el uso comercial está permitido por licencia, aunque la calidad del modelo lo hace impráctico para ello.
- El repositorio incluye material promocional del ecosistema Qwencoin/Leanify y enlaces a servicios externos (aichat.fyi, scripts de arranque vía `curl | sh`); deben tratarse con cautela y no como parte del modelo.
- El tamaño del repo es de 79,5 GB, muy superior a la suma de los ocho checkpoints de 1,42 GB, lo que sugiere artefactos adicionales no detallados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/lecore-303m-rerun
- Modelo relacionado (gemelo pequeño): https://huggingface.co/staccs/lecore-hrr-gpt2
- Qwen3-32B con gates HRR: https://huggingface.co/staccs/Qwen3-32B-lecore-hrr
- Llama-3.3-70B-Instruct con gates HRR: https://huggingface.co/staccs/Llama-3.3-70B-Instruct-lecore-hrr
- QwQ-32B con gates HRR: https://huggingface.co/staccs/QwQ-32B-lecore-hrr
- Qwen2.5-72B-Instruct con gates HRR: https://huggingface.co/staccs/Qwen2.5-72B-Instruct-lecore-hrr
- Apertus-70B-Instruct con gates HRR: https://huggingface.co/staccs/Apertus-70B-Instruct-2509-lecore-hrr
- Repositorio de entrenamiento y preparación del corpus: https://github.com/staccDOTsol/supercontext
- Colección Qwencoin Universal Models: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Colección Leanify/1: https://huggingface.co/collections/staccs/leanify-6b14afe133d79537dcc10c04
- Leanify-1-Kernel: https://huggingface.co/staccs/Leanify-1-Kernel
- Verificador de circuitos en navegador: https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Código fuente de Qwencoin: https://github.com/staccdotsol/qwencoin
- Chat alojado: https://aichat.fyi/?model=staccs/lecore-303m-rerun
- Perfil del autor: https://huggingface.co/staccs
