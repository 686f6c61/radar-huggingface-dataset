# prodbysimo/Qwen4-35B-A3B-DFlash2-loom-r9700

## Resumen

Qwen4-35B-A3B-DFlash2-loom-r9700 es un paquete de despliegue, no un modelo de pesos: contiene el programa Loom y los kernels compilados necesarios para ejecutar Qwen4-35B-A3B con decodificación especulativa DFlash2 sobre una GPU AMD Radeon AI PRO R9700 (arquitectura RDNA4, gfx1201). Lo publica el usuario prodbysimo como build de aficionado, sin afiliación con Qwen, AMD, Loom Fun ni RadixArk, y bajo licencia MIT. El modelo base es Qwen/Qwen4-35B-A3B, un transformer MoE con 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura del identificador.

El problema que resuelve es concreto: no existía un empaquetado de Qwen4-35B-A3B para Loom con contexto completo de 131.072 tokens y un draft model DFlash2 encima. El autor parcheó el generador de loom-skills para corregir cuatro incompatibilidades con la arquitectura de Qwen4 (lectura de hidden states con hyper-connections, atención causal en el draft, embeddings propios del draft y tamaño del buffer de streaming PLE) más un fallo de page fault en el indexador QSA. El resultado es un servidor con API compatible con OpenAI que alcanza 125-163 tok/s en decodificación corta y 56-58 tok/s tras prompts de 108k-129k tokens en hardware de consumo profesional.

Es relevante para quienes quieran evaluar inferencia especulativa de un MoE grande en GPUs AMD RDNA4 sin depender de CUDA, y como referencia técnica de cómo adaptar un drafter a una arquitectura con múltiples residual streams. La pega principal: los pesos no están incluidos y hay que descargarlos por separado de repositorios de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 40 capas (30 GDN + 10 de atención con indexador disperso QSA), 4 hyper-connection streams |
| Parametros totales | 35B (según identificador del modelo base) |
| Parametros activos | 3B (8 de 256 expertos activos por token) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q4_K_M para el modelo principal; Q8_0 para el draft DFlash2 |
| Idiomas soportados | no disponible |
| Licencia | MIT (el paquete Loom); pesos base Apache-2.0 según el autor; draft sin licencia declarada |
| Formato de pesos | GGUF (no incluidos en el repo; se descargan aparte) |
| Draft model | DFlash2 Q8_0, 5 capas, lee capas objetivo 20/24/28/32/36, atención causal, draft de 3 tokens |
| Cache KV | F16, 30.720 bytes por token (~4 GB a contexto completo) |
| Prefill | chunks de 512 tokens, 2 filas |
| Runtime | hrx-loom 0.3.0, solo dispositivo radeon-r9700 |
| Tamaño de pesos | 36.007.915.136 bytes (Q4_K_M) + 1.288.913.120 bytes (MTP) + 431.124.512 bytes (draft Q8_0) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas, de las cuales 30 son capas GDN y 10 son capas de atención con un indexador disperso denominado QSA. El MoE tiene 256 expertos con 8 activos por token, lo que da 3.000 millones de parámetros activos sobre 35.000 millones totales. Una particularidad estructural es el uso de 4 hyper-connection streams en lugar de un único flujo residual, lo que obliga a que cualquier componente que lea hidden states intermedios (como un draft model especulativo) calcule la media de los cuatro streams.

El entrenamiento del modelo base no está documentado en la información disponible: no se especifican tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Lo que sí documenta el autor es el proceso de construcción del paquete de despliegue: partiendo de loom-skills en el commit 948740ac, se inspecciona el GGUF para generar cfg.json, se activa `ple_ngram.stream=true`, se elimina el bloque de visión y se compila con `build.py` para 131.072 tokens de contexto, pool de 131.072, prefill de 512, 2 filas, máximo 4.096 tokens y draft DFlash2 con profundidad 3. La compilación genera aproximadamente 3.700 kernels y tarda varios minutos en el primer arranque. La tabla PLE n-gram no cabe en los 32 GB de la R9700 y se transmite desde disco en lugar de residir en VRAM.

## Capacidades

- Generación de texto autoregresiva con contexto largo verificado: el autor localizó una aguja (needle) a 129k tokens con un prefill de 34,7 s (~3,7k tok/s) y sin desbordamiento a RAM del sistema.
- Decodificación especulativa con DFlash2: draft de 3 tokens por paso, con tasas de aceptación de ~30% en prosa, ~45% en código y 55% en los prompts de spec_check.
- Salida idéntica con y sin drafting en 13 de 13 peticiones según `spec_check.py`, lo que indica que la especulación no altera el resultado.
- Soporte de tool calling en el tokenizador incluido (el autor advierte que el tokenizador alternativo `tokenizer-compat` marcaba las etiquetas think y tool_call como especiales y las eliminaba de la salida, impidiendo las llamadas a herramientas).
- Razonamiento con etiquetas think: el tokenizador propio del repo las preserva correctamente en la salida.
- API compatible con OpenAI en `/v1/chat/completions`, lo que permite integrarlo con clientes y frameworks existentes.
- Reutilización de caché tras cancelar respuestas largas (corregido en el parche: 3 de 3 sin crash, frente a fallo sistemático antes).
- Capacidad de visión: el bloque de visión se elimina explícitamente en la configuración de compilación, por lo que no está disponible en este paquete.

## Casos de uso

- Evaluación de decodificación especulativa en AMD RDNA4: el paquete sirve para medir tasas de aceptación del draft y ganancia de throughput en una R9700 sin montar el stack desde cero, usando `spec_check.py` para verificar equivalencia de salidas.
- Procesamiento de documentos largos: con 131.072 tokens de contexto y recuperación verificada a 129k, es adecuado para resumir contratos, analizar informes extensos o hacer preguntas sobre corpus que no caben en modelos de 8k-32k.
- Asistente de código en local: la tasa de aceptación del draft sube al ~45% en código y la decodificación alcanza 159-163 tok/s, lo que lo hace viable para autocompletado y generación de funciones en un entorno de desarrollo sin conexión.
- Servicio interno con API OpenAI: al exponer `/v1/chat/completions`, se puede conectar a herramientas que ya hablan el protocolo (clientes de chat, orquestadores de agentes) apuntando a `127.0.0.1:8080`.
- Investigación sobre arquitecturas con hyper-connections: el parche documenta cómo leer hidden states cuando hay 4 residual streams y por qué el tap debe colocarse tras el kernel mixer de la capa siguiente, material útil para quien adapte drafters a modelos similares.
- Pruebas de estabilidad de caché KV: el caso de cancelar una respuesta de ~31k tokens y reutilizar su caché para una petición siguiente es un escenario de regresión reproducible para validar el indexador QSA.
- Despliegue en estación de trabajo con GPU única: con un cap de memoria de 28,9 GB (dejando margen para el escritorio en la misma tarjeta), encaja en un equipo de trabajo con R9700 sin servidores dedicados.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Drafting on vs off (equivalencia) | Salida idéntica, 13/13 peticiones |
| Aceptación del draft (prosa) | ~30% |
| Aceptación del draft (código) | ~45% |
| Aceptación del draft (spec_check) | 55% |
| Needle a 2,3k tokens | Encontrado |
| Needle a 129k tokens | Encontrado; prefill 34,7 s (~3,7k tok/s), sin spill a RAM |
| Decodificación, relato corto | 125-135 tok/s |
| Decodificación, código | 159-163 tok/s |
| Decodificación tras prompt de 108k / 129k | 58 / 56 tok/s |
| Cancelar respuesta de ~31k y reutilizar caché | Sin crash, 3/3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El propio autor advierte que no ha comparado logits contra llama.cpp, por lo que estas cifras miden rendimiento y estabilidad, no precisión.

## Requisitos de hardware

- GPU: exclusivamente AMD Radeon AI PRO R9700 (RDNA4, gfx1201). El autor solo compiló para `radeon-r9700`; otras tarjetas no funcionan.
- VRAM: el build sugiere 47e9 bytes, pero en la R9700 la tabla PLE n-gram se transmite desde disco, por lo que el autor opera con `--memory_bytes=28900000000` (28,9 GB) dejando margen para el escritorio. La caché KV F16 consume ~4 GB a contexto completo (30.720 bytes por token).
- Almacenamiento: los pesos suman aproximadamente 37,7 GB (Q4_K_M + MTP + draft Q8_0), más el espacio de la tabla PLE transmitida.
- Sistema operativo probado: Windows 11 con aplicaciones de fondo abiertas (Discord, Firefox).
- Runtime: `pip install hrx-loom==0.3.0`; arranque con `loom-serve --model=model.json "--device=amdgpu://?completion_spin_ns=4294967295" --memory_bytes=28900000000 --listen=127.0.0.1:8080`.
- Primer arranque: varios minutos por compilación de ~3.700 kernels.
- Alternativas de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles para este paquete concreto; el autor menciona llama.cpp solo como referencia de comparación de logits pendiente.
- Throughput: 125-163 tok/s en decodificación corta; 56-58 tok/s tras prompts de 108k-129k; prefill de ~3,7k tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-loom-r9700 (este paquete) | 35B totales / 3B activos | 131.072 | MIT (paquete); pesos base Apache-2.0 | Solo R9700, hrx-loom 0.3.0 |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face, pesos completos |
| loom-fun/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF Q4_K_M para Loom |
| RadixArk/Qwen4-35B-A3B-Dflash2 | draft de 5 capas | no disponible | sin licencia declarada | Hugging Face, checkpoint original |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: solo el programa Loom y los kernels. Hay que descargar los GGUF de repositorios de terceros siguiendo los comandos de la model card.
- Compatibilidad de hardware extremadamente restringida: solo Radeon AI PRO R9700. No funciona en NVIDIA, otras AMD ni en RDNA3.
- El archivo MTP (`mtp-Qwen4-35B-A3B-Q4_K_M.gguf`, 1,29 GB) no lo usa nada, pero `model.json` lo referencia y debe estar presente o el arranque falla.
- El draft DFlash2 y su conversión a GGUF no tienen licencia declarada, lo que genera incertidumbre legal para uso comercial aunque el paquete sea MIT.
- El tokenizador es crítico: usar el `tokenizer-compat` del repo de Qwen elimina las etiquetas think y tool_call de la salida, lo que rompe el razonamiento y las llamadas a herramientas.
- No hay comparación de logits contra llama.cpp, así que la corrección numérica del build no está validada.
- Sin soporte de cuantización de caché KV (solo F16), lo que limita el contexto máximo efectivo en tarjetas con menos VRAM.
- El bloque de visión se elimina en la compilación: no hay capacidades multimodales.
- Las cifras de rendimiento son ejecuciones únicas en un equipo con aplicaciones de fondo, no mediciones controladas.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible.
- Idiomas soportados: no disponible.

## Enlaces

- Repositorio del paquete: https://huggingface.co/prodbysimo/Qwen4-35B-A3B-DFlash2-loom-r9700
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos GGUF del modelo principal: https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF (revisión 900d704785a9c33062361bf7d773655f99d30fe6)
- Draft DFlash2 en GGUF: https://huggingface.co/foobarbif/Qwen4-35B-A3B-DFlash2-GGUF (revisión 968bfc9877f4b31a46abe753342e83eb85fb830d)
- Checkpoint original del draft: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Generador loom-skills: https://github.com/loom-fun/loom-skills (commit 948740ac97f43fdb6e1f389fe3c64632a406a73e)
