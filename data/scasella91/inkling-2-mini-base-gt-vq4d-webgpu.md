# scasella91/Inkling-2-Mini-Base-GT-VQ4D-WebGPU

## Resumen

Inkling-2-Mini-Base-GT-VQ4D-WebGPU es una cuantizacion del modelo base thinkingmachines/Inkling-2-Mini-Base, publicada por el usuario scasella91. Se trata de un checkpoint de un transformer de tipo Mixture-of-Experts (MoE) con 26,4 mil millones de parametros totales y 5,4 mil millones activos, con una arquitectura de bucle de 48 pasadas (looped MoE) y preentrenado como modelo base, sin ajuste de instrucciones. La cuantizacion GT-VQ4D (variante "High-IQ", vq8/sc3) reduce el peso en disco a 6,659 GiB repartidos en 86 fragmentos.

El objetivo declarado es la inferencia nativa en navegador mediante WebGPU, con enfasis en dispositivos iPhone de 8 GB de RAM unificada a traves de streaming OPFS con SyncAccessHandle. El autor reporta un consumo de 1,16 GiB de buffers WebGPU activos en el modo iPhone (Hot-4 + LRU-8) y una velocidad de mas de 14 tokens por segundo en modo Desktop Turbo.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de despliegue en el borde (edge) para un MoE grande en hardware movil; por otro, al ser un modelo base sin alineacion, sus capacidades de instruccion son limitadas y su uso en produccion requiere ajuste posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con bucle de 48 pasadas (looped MoE) |
| Parametros totales | 26,4 mil millones |
| Parametros activos | 5,4 mil millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GT-VQ4D High-IQ (vq8/sc3) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (checkpoint WebGPU con 86 fragmentos, 6,659 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas MoE que aplica un esquema de bucle de 48 pasadas, lo que implica reutilizar el mismo bloque de parametros varias veces por token en lugar de apilar 48 capas distintas. Con 26,4 mil millones de parametros totales y 5,4 mil millones activos por token, el coste computacional se aproxima al de un modelo denso de ~5,4B, mientras que la capacidad de almacenamiento de conocimiento se acerca a la de un modelo de 26B. Esta es la innovacion principal del diseno: alta capacidad con bajo coste de inferencia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El checkpoint publicado es un modelo base, es decir, preentrenado sin alineacion de instrucciones. La cuantizacion GT-VQ4D aplica una compresion vectorial por bloques (vq8/sc3) que, segun el autor, mantiene una perplejidad de 6,041 frente a 5,309 del modelo profesor en WikiText-2, con una divergencia KL de 0,10366 nats. Se reporta paridad exacta de decodificacion greedy (16/16) con MLX en el modo iPhone.

## Capacidades

- Generacion de texto autoregresiva como modelo base; no esta ajustado para seguir instrucciones ni para formato conversacional.
- Razonamiento y conocimiento general derivados del preentrenamiento, sin garantia de alineacion.
- Capacidad de completar codigo y texto tecnico, limitada por la ausencia de ajuste especifico.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Soporte multilingue no disponible en la informacion proporcionada.
- No se documentan modos especiales (thinking, vision, audio).
- Despliegue nativo en WebGPU para navegador, con modos iPhone 8 GB, iPhone Pro 12 GB y Desktop Turbo.

## Casos de uso

- Demostracion de inferencia LLM en navegador: el checkpoint permite ejecutar un MoE de 26B en Safari con WebGPU sin instalar software, util para prototipos y demos publicas.
- Pruebas de concepto en iPhone: con 1,16 GiB de buffers activos en modo Hot-4 + LRU-8, sirve para validar experiencias de texto generativo en movil con memoria unificada limitada.
- Investigacion sobre cuantizacion extrema: la tecnica GT-VQ4D y el streaming OPFS son un caso de estudio para comprimir modelos grandes y medir la degradacion (PPL 5,309 a 6,041).
- Evaluacion de arquitecturas looped MoE: al ser un modelo base, permite medir capacidades de conocimiento y perplejidad sin sesgo de alineacion.
- Generacion de texto offline en el borde: el almacenamiento en OPFS permite cachear los 86 fragmentos y operar sin conexion tras la primera carga.
- Benchmarking de WebGPU: el modo Desktop Turbo (1 submit por 48 pasadas, mas de 14 tok/s) sirve para comparar backend y drivers de GPU en navegador.
- Base para fine-tuning: al estar bajo Apache 2.0, puede servir como punto de partida para ajuste supervisado en tareas concretas antes de desplegar.

## Benchmarks y rendimiento

| Metrica | Modelo profesor | Cuantizado GT-VQ4D |
|---|---|---|
| Perplejidad WikiText-2 (validacion) | 5,309 | 6,041 |
| Divergencia KL (nats) | - | 0,10366 |
| Paridad greedy con MLX | - | 16/16 exacta |
| Throughput Desktop Turbo | - | mas de 14 tok/s |
| Buffers WebGPU iPhone 8 GB | - | 1,16 GiB |
| Buffers WebGPU iPhone Pro 12 GB | - | ~1,75 GiB |
| Buffers WebGPU Desktop Turbo | - | ~6,65 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en iPhone 8 GB: 1,16 GiB de buffers WebGPU activos (420,4 MiB densos + 196,4 MiB Hot-4 + 392,8 MiB LRU-8 + 173,1 MiB GT-KV + 5,2 MiB scratch), dentro del limite de 1,25 GiB de RAM unificada.
- iPhone Pro de 12 GB: modo Hot-16 + LRU-8 con ~1,75 GiB de buffers activos.
- Escritorio: modo full_gpu con ~6,65 GiB de buffers de GPU.
- Almacenamiento: 6,659 GiB en disco u OPFS, repartidos en 86 fragmentos; el mayor fragmento y buffer de GPU es de 115,80 MiB, por debajo del limite de 128 MiB de maxStorageBufferBindingSize en Safari iOS.
- GPU de escritorio: se requiere una GPU con soporte WebGPU y al menos ~7 GiB de memoria de video para el modo full_gpu; no se especifican modelos concretos (A100, H100, RTX 4090).
- Compatibilidad con GPU de consumo: no confirmada para el modo completo; el modo iPhone esta disenado para memoria unificada de 8 GB.
- Opciones de despliegue: WebGPU en navegador (Safari iOS, navegadores de escritorio con WebGPU), con streaming OPFS mediante SyncAccessHandle; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mas de 14 tok/s en Desktop Turbo; no se reporta latencia en iPhone.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Despliegue | Rendimiento |
|---|---|---|---|---|---|
| Inkling-2-Mini-Base-GT-VQ4D-WebGPU | 26,4B / 5,4B | no disponible | Apache 2.0 | WebGPU navegador | PPL 6,041 (WikiText-2) |
| thinkingmachines/Inkling-2-Mini-Base | 26,4B / 5,4B | no disponible | no disponible | Servidor/GPU | PPL 5,309 (profesor) |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no sigue ordenes de forma fiable ni mantiene formato conversacional; requiere fine-tuning para uso en produccion.
- La cuantizacion GT-VQ4D introduce degradacion medible: la perplejidad sube de 5,309 a 6,041 y la KL es de 0,10366 nats, lo que puede afectar a tareas sensibles a la precision.
- Riesgo de alucinacion inherente a un modelo base sin alineacion; no se documentan filtros de seguridad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Longitud de contexto e idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- El despliegue esta atado a WebGPU y OPFS; la compatibilidad fuera de Safari iOS y navegadores con WebGPU no esta verificada.
- El limite de 128 MiB por buffer en Safari iOS condiciona el troceado; cambios en el navegador pueden romper la inferencia.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de un modelo base cuya licencia original no se detalla, conviene verificar los terminos del modelo de origen.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/scasella91/Inkling-2-Mini-Base-GT-VQ4D-WebGPU
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Demo WebGPU Studio: https://huggingface.co/spaces/scasella91/Inkling-2-Mini-Base-WebGPU-Studio
