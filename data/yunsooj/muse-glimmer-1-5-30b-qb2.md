# yunsooJ/muse-glimmer-1.5-30b-qb2

## Resumen

Muse-Glimmer-1.5-30B-qb2 es un paquete de despliegue publicado por el usuario yunsooJ que empaqueta el modelo base `meta-models/Muse-Glimmer-1.5-30B` junto con su borrador especulativo `meta-models/Muse-Glimmer-1.5-30B-assistant` (DFlash-2) para ejecutarse íntegramente en hardware Tenstorrent QuietBox 2 (dos P300c, cuatro ASIC Blackhole, 480 tiles Tensix y anillo Ethernet de 8 enlaces). No es un modelo nuevo ni un reentrenamiento, sino un contenedor `tt-model` con un servidor HTTP/SSE nativo en C++20 y firmware RISC-V/Tensix/ERISC1 que sirve el modelo por completo en chip, sin PCIe.

El modelo subyacente es un transformer de 30.000 millones de parámetros con 52 capas y un vocabulario compartido de 202.000 tokens, orientado a generación de texto y razonamiento estructurado. Su relevancia radica en que demuestra una ruta de inferencia alternativa a GPU: cuantización directa BF16 a `orig_bfp4` nativo del hardware (4,197 GB por chip, `avg_cos = 0.9947`), decodificación especulativa con DFlash-2 y un modo de razonamiento nativo con niveles configurables (`direct`, `low`, `medium`, `high`, `xhigh`).

El repositorio tiene 0,1 GB porque los pesos no se incluyen en la imagen: el contenedor resuelve los checkpoints BF16 desde la caché `HF_HOME` en el primer arranque y los empaqueta en un volumen persistente `/weight-cache` (unos 16,8 GiB en los cuatro chips) en aproximadamente 45 segundos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas con GQA 8:1 y FlashAttention (modelo base); no se especifica si el modelo base es MoE o denso |
| Parámetros totales | 30.000 millones (según el nombre del modelo) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (el perfil de servicio se denomina `bh-muse-1k`, pero no se confirma como longitud de contexto) |
| Tipos de cuantización | BF16 original y `orig_bfp4` (BFP4_B nativo de Blackhole); sin cuantización doble; también `Bfp8_b` para operaciones de all-reduce |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors BF16 (empaquetado a `orig_bfp4` en `/weight-cache`); contenedor OCI con esquema `tt-model` 5.1 |

## Arquitectura y entrenamiento

El modelo base es un transformer de 52 capas con atención de grupos de consulta 8:1 y FlashAttention implementada en las unidades FPU HiFi2 de Tensix. La cabeza de salida comparte un vocabulario de 202.000 tokens y el autor menciona un mecanismo de "AttnGate" con SFPU de 32 anchos y una agregación all-gather con doble NoC (`NOC0 || NOC1`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El paquete incorpora innovaciones de despliegue más que de entrenamiento: empaquetado directo de BF16 a `BFP4_B` sin cuantización doble (`min_cos = 0.988768`), un all-reduce sobre anillo Ethernet de 8 enlaces que ejecuta 104 operaciones consecutivas (`B=32, d=6656`) en 2,572 ms (`24,73 us` por operación, `cos = 0.9999884` frente a FP32), y una decodificación especulativa con un borrador DFlash-2 de 5 capas bidireccional que eleva la longitud de aceptación `tau` de 5,0 a 8,0-10,5+. El pipeline completo del objetivo (52 capas más la cabeza LM) tarda 22,17 ms de pared con `B=32`.

## Capacidades

- Generación de texto en inglés y otros idiomas: no disponible la lista concreta.
- Razonamiento estructurado nativo con niveles de esfuerzo configurables (`direct`, `low`, `medium`, `high`, `xhigh`) y salida separada en `reasoning_content` y `content`.
- Decodificación especulativa con árbol adaptativo (Adaptive-K Tree) y decodificación paralela de sufijos/predicción de tokens múltiples (PLD).
- Servidor HTTP con API compatible con OpenAI y streaming SSE en el puerto 20000.
- Prefill paralelo de dos ranuras con `B=48` y lotes dinámicos de 1 o 2.
- Tokenizador BPE nativo `o200k`.
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes en la información disponible.

## Casos de uso

- Servicio de razonamiento con nivel de esfuerzo controlable: las peticiones pueden solicitar `reasoning_effort` bajo o alto para equilibrar latencia y profundidad, devolviendo la cadena de razonamiento en un campo separado del texto final.
- Evaluación de hardware alternativo a GPU: útil para equipos que quieran medir el rendimiento real de un modelo de 30B sobre aceleradores Tenstorrent sin depender de CUDA ni de vLLM.
- Despliegue en infraestructura de borde o laboratorio sin PCIe: el diseño 100% en chip permite servir el modelo en un QuietBox 2 con un único doorbell del host, lo que reduce la dependencia de un bus PCIe de alta velocidad.
- Investigación en decodificación especulativa: el par objetivo y borrador DFlash-2 permite estudiar la longitud de aceptación `tau` y el impacto de la cuantización BFP4 en la calidad de generación.
- Prototipado de aplicaciones con API OpenAI: el servidor expone endpoints compatibles, por lo que un cliente existente puede apuntar al puerto 20000 sin cambios mayores.
- Pruebas comparativas de cuantización: el empaquetado `orig_bfp4` con métricas de similitud coseno publicadas (`avg_cos = 0.9947`) sirve para validar metodologías de cuantización sin doble paso.
- Servicios de generación de texto en entornos con restricciones de memoria: los 4,197 GB por chip y el arranque en caliente de unos 3 segundos facilitan reinicios rápidos tras mantenimiento.

## Benchmarks y rendimiento

El autor informa de resultados de evaluación para el perfil `zero-pcie-reason` con `reasoning_effort=low`:

| Benchmark | Resultado |
|---|---|
| KMMLU | 73,11 % |
| KMMLU-HARD | 64,00 % |

| Métrica de sistema | Valor |
|---|---|
| All-reduce Bfp8_b (`B=32, d=6656`) | 24,73 us por operación (`cos = 0.9999884` frente a FP32) |
| Paso completo de 52 capas + cabeza LM (`B=32`) | 22,17 ms de pared |
| Ancho de banda en `ffn_down` | 417 GB/s (97 % del techo de hardware) |
| Ingesta GDDR6 de 5 puntos (DFlash-2) | 0,47 ms |
| Borrador DFlash-2 de 5 capas | 4,19 ms |
| Proyección `selector_hidden` | 0,01 ms |
| Empaquetado inicial `orig_bfp4` | Aproximadamente 45 s |
| Arranque en caliente | Aproximadamente 3 s |
| Longitud de aceptación `tau` | 8,0-10,5+ |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent QuietBox 2 con dos P300c (cuatro ASIC Blackhole, 480 tiles Tensix, 2.400 núcleos RISC-V, anillo Ethernet de 8 enlaces, 8 ASIC lógicos en dos P300c).
- Memoria por chip tras empaquetado: 4,197 GB en `orig_bfp4`; total aproximado de 16,8 GiB en los cuatro chips.
- No cabe en GPU de consumo: el paquete no está diseñado para CUDA ni para GPUs convencionales.
- Opciones de despliegue: `tt serve yunsooJ/muse-glimmer-1.5-30b-qb2` mediante el CLI `tt` de Tenstorrent, o `tt-model serve` con `pip install tt-model-manager`. Requiere Docker y el hardware p300x2.
- Perfiles de servicio: `zero-pcie-fast` (por defecto, Adaptive-K Tree-2x24 + Suffix/PLD), `zero-pcie-reason` (razonamiento nativo por defecto con `reasoning_effort=low`), `zero-pcie-linear16` (modo lineal determinista 2x16, `B=32`).
- Latencia y throughput: el paso de 52 capas con `B=32` tarda 22,17 ms por paso; no se publican cifras de tokens por segundo en el material disponible.
- La primera ejecución compila los kernels para el dispositivo, lo que tarda varios minutos; el servidor está listo cuando registra `"event": "ready"`.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (este paquete) | 30B | No disponible | Apache-2.0 | Tenstorrent p300x2 | Repositorio Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El paquete es específico de hardware Tenstorrent p300x2 y no puede ejecutarse en GPU convencional ni mediante vLLM, llama.cpp, Ollama o TGI.
- Los pesos no están incluidos en la imagen del contenedor: el primer arranque requiere acceso a la caché `HF_HOME` con los checkpoints `meta-models/Muse-Glimmer-1.5-30B` y `meta-models/Muse-Glimmer-1.5-30B-assistant` en las revisiones fijadas `4bc2b405` y `f8417c12`.
- El autor no especifica la lista de idiomas soportados ni la longitud de contexto real; no debe asumirse correcto el nombre del perfil (`bh-muse-1k`) como contexto nativo.
- La cuantización a `BFP4_B` introduce pérdida de precisión residual (`min_cos = 0.988768`), aunque el autor reporta calidad de generación preservada; conviene validar en la tarea concreta.
- No hay datos publicados sobre sesgos, riesgo de alucinación ni evaluación de seguridad.
- La licencia Apache-2.0 permite uso comercial, pero debe respetarse la atribución y el aviso de cambios; el modelo base y el borrador tienen sus propias condiciones que el autor no detalla en este repositorio.
- El repositorio no tiene descargas ni valoraciones, por lo que no existe evidencia pública de uso en producción.
- El servidor expone la API en el puerto 20000 sin mención de autenticación en la documentación revisada; en producción sería necesario añadir un proxy con control de acceso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yunsooJ/muse-glimmer-1.5-30b-qb2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Borrador especulativo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Herramienta tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos del CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
