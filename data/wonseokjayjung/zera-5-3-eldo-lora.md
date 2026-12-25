# WonseokJayJung/ZERA-5.3-ELDO-LoRA

## Resumen

ZERA 5.3 ELDO LoRA es un adaptador LoRA en formato GGUF desarrollado por WonseokJayJung (CONNECT AI LAB / EZER AI) que se monta sobre el modelo base Qwen/Qwen4-35B-A3B, un Mixture-of-Experts con arquitectura Gated DeltaNet. El adaptador, de solo 13,6 MB, 16 capas, rango 24 y 152 tensores, está entrenado específicamente para tareas de agente de navegador y teléfono (ELDO Browser, ELDO Phone) y funciona sobre cuatro variantes cuantizadas del modelo base: ZERA 5.3 Pro (33 GiB), Air-12 (12 GiB), Air-15 (15 GiB) y Lite (10 GiB).

Su relevancia reside en el enfoque de eficiencia extrema: en lugar de un modelo propio de gran tamaño, se distribuye un adaptador minúsculo que habilita comportamiento agéntico (navegación web, generación de publicaciones, control de un Galaxy SM-A175N físico) en entornos de consumo que van desde un Mac de 16 GB con Apple Silicon hasta GPU de 33 GiB. Emplea entrenamiento mediante Step-Unrolled Trajectory SFT con 632 objetivos de herramienta sin máscara y una permutación del eje `ssm_out` específica de Gated DeltaNet para mantener paridad numérica con el modelo base.

La fecha de creación del repositorio es el 22 de diciembre de 2026 (actualización el 25 de diciembre de 2026), por lo que se trata de un lanzamiento muy reciente con adopción incipiente (52 descargas, 1 like al momento de redactar esta ficha).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (GGUF) sobre Qwen/Qwen4-35B-A3B (Mixture-of-Experts con Gated DeltaNet, etiquetado como `deltanet` y `moe`) |
| Parametros totales | No disponible para el adaptador (13,6 MB, 16 capas, rango 24, 152 tensores). El modelo base se denomina 35B-A3B, pero el recuento no está verificado por el autor |
| Parametros activos | No disponible (el modelo base es MoE, con ~3B activos según un nombre no verificado) |
| Longitud de contexto | No disponible en la model card; el ejemplo de arranque usa `-c 8192` |
| Tipos de cuantizacion | El adaptador se distribuye en GGUF. Las variantes del modelo base citadas incluyen UD-Q4_K_M, GSQ-RCO IQ2_S, Q3_K, UD-IQ1_M y PLE-Q1_0 |
| Idiomas soportados | Coreano (`ko`), inglés (`en`) |
| Licencia | ZERA SF-1.1 (etiqueta `license: other`, licencia personal, de investigación y para un solo usuario) |
| Formato de pesos | GGUF (adaptador LoRA compatible con llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se ha entrenado con Step-Unrolled Trajectory SFT, con 632 objetivos de herramienta sin máscara, 64×3 ejemplos de identidad ZERA con prompt cero y 44 pasos compactos de teléfono con notación `@pN`. Se exporta con una permutación exacta del eje `ssm_out` propia de Gated DeltaNet, con una paridad coseno de 0,065470 → 0,999963 (26 de 26 pruebas superadas según el autor). Al tratarse de un LoRA, hereda la arquitectura del base Qwen/Qwen4-35B-A3B, un Mixture-of-Experts con capas Gated DeltaNet.

El despliegue se realiza con `llama.cpp` (`llama-server`), el adaptador cargado con `--lora` y, según la variante, con un fichero externo de embeddings posicionales (`--ple`) y decodificación especulativa con token de predicción múltiple (MTP). El autor reporta velocidad de 87–112 tok/s en Pro, 83–114 tok/s en Air-12, 79–102 tok/s en Air-15 y 70–92 tok/s en Lite (29,9 tok/s en un M5 de 16 GB). No se detallan en la model card la composición exacta del dataset, el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en coreano e inglés con razonamiento y cumplimiento de instrucciones.
- Comportamiento de agente de navegador web («ELDO Browser»): interacción multi-paso, lectura de páginas y ejecución de tareas de navegación.
- Generación de publicaciones (posting) en flujo agéntico, evaluado en una tarea denominada Gate B.
- Control de un teléfono Android real (Galaxy SM-A175N) mediante pasos compactos con notación `@pN`, incluyendo tareas como calculadora o YouTube.
- Llamada a herramientas y encadenamiento multi-paso de acciones (el entrenamiento se basa en objetivos de herramienta supervisados).
- Identidad ZERA con prompt cero (Zero-Prompt ID), para mantener coherencia de comportamiento del asistente.
- Modo ligero de razonamiento y tolerancia a cuantizaciones muy agresivas (hasta 1,5 bits en la variante Lite S7).
- No se declara soporte de visión ni de audio en esta variante (la variante Omni, otro adaptador, añade visión Ap-2).

## Casos de uso

- Automatización de navegación web en escritorio: el adaptador convierte a Qwen4-35B-A3B en un agente que ejecuta tareas de navegación multi-paso; en Air-12 logra 15/15 en el benchmark Gate A de navegador, con contexto ajustado a 8192 tokens en el ejemplo de arranque.
- Asistente de publicaciones en redes: Gate B obtiene 6/6 en las variantes Pro, Air-12 y Air-15, por lo que sirve para generar hilos y publicaciones en flujo agéntico con llamada a herramientas de publicación.
- Automatización de smartphones Android: con la integración ELDO Phone logra 9/10 o 10/10 en Gate D según la variante, mediante pasos `@pN` sobre un Galaxy SM-A175N real; útil para tareas de automatización de dispositivo como calculadora o YouTube.
- Agente local en un portátil Apple Silicon de 16 GB: la variante Lite (10 GiB) más PLE permite ejecutar el agente a 29,9 tok/s en un M5 con 16 GB, con una mejora del 75% en Gate D respecto a la versión anterior; adecuado para pruebas y uso personal sin GPU dedicada.
- Generación de código de integración con `llama.cpp`: el ejemplo `llama-server --lora ... --jinja` permite empaquetar el modelo en un servidor HTTP local con interfaz compatible OpenAI; util para sustituir servicios en la nube por inferencia local.
- Despliegue en GPU de consumo de 12–15 GiB (por ejemplo, RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB): las variantes Air-12 y Air-15 ofrecen 91–94% de acierto en el benchmark de 34 tareas manteniendo el adaptador en 13,6 MB.
- Investigación sobre adaptadores LoRA para modelos MoE con DeltaNet: el material incluye la permutación `ssm_out` y las pruebas de paridad numérica, útil para quien investigue reproducción de paridad exacta en capas de estado recurrente.

## Benchmarks y rendimiento

Todas las cifras proceden de la model card del autor; el conjunto de pruebas es un benchmark propio de 34 tareas deterministas (Gate A/B/C/D, Identity) más una prueba «Live Galaxy» sobre un SM-A175N físico.

| Variante (RAM objetivo) | GPU GiB | Velocidad (tok/s) | Gate A (Browser /15) | Gate B (Posting /6) | Gate C (Video+KO50 /3) | Gate D (Phone /10) | Zero-Prompt ID | Total (/34) | Live Galaxy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Pro (48–64 GB) | 33 | 87–112 | 14/15 | 6/6 | 2/3 | 10/10 | 5/10 | 32/34 (94,1%) | v5.2 2/2 PASS |
| Air-12 (24 GB, MTP) | 12+PLE | 83–114 | 15/15 | 6/6 | 2/3 | 9/10 | 3/10 | 32/34 (94,1%) | 3/5 (4/5 func) |
| Air-15 (24–32 GB, MTP) | 15+PLE | 79–102 | 14/15 | 6/6 | 2/3 | 9/10 | 4/10 | 31/34 (91,2%) | 5/5 func (1,95 s) |
| Lite (16 GB Mac) | 10+PLE | 70–92 (29,9 en M5) | 14/15 | 6/6 | 1/3 | 7/10 | 2/10 | 28/34 (82,4%) | 5/5 func |

No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible. Las cifras de paridad `ssm_out` (0,999963 de similitud coseno, 26/26 PASS) y la velocidad en un M5 con 16 GB (29,9 tok/s) figura como mediciones del autor.

## Requisitos de hardware

- El adaptador en sí ocupa 13,6 MB en disco; el consumo real viene del modelo base cuantizado.
- Variante Pro: 33 GiB de VRAM con `UD-Q4_K_M` y MTP; requiere GPU de 40 GB o más (A100 40/80 GB, H100).
- Variante Air-12: 12 GiB de VRAM más PLE externo y MTP; cabe en GPUs de 16 GB como la RTX 4060 Ti 16 GB o en un Mac con 24 GB unificados.
- Variante Air-15: 15 GiB de VRAM más PLE y MTP; adecuada para GPUs de 24 GB (RTX 4090, RTX 3090) o Mac de 32 GB.
- Variante Lite: 10 GiB más PLE en un Mac de 16 GB (Apple Silicon M5); no requiere GPU dedicada y evita swap según el autor.
- Opciones de despliegue: `llama.cpp` (`llama-server`) es el camino documentado, con flags `--lora`, `--ple`, `-ngl 99`, `--jinja` y `-c 8192`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Throughput reportado: 83–114 tok/s en Air-12, 79–102 tok/s en Air-15, 87–112 tok/s en Pro y 70–92 tok/s en Lite (29,9 tok/s en un M5 de 16 GB). No se reporta la latencia de primer token.
- Para la variante Lite de 1,5 bits S7 se recomienda `--repeat-penalty 1.05` para evitar bucles de tokens.

## Comparativa con modelos similares

Comparativa con las otras variantes de la propia familia ZERA 5.3, que aparecen enlazadas en la model card:

| Modelo | Base / formato | GPU GiB | Total (/34) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| ZERA 5.3 ELDO LoRA (este) | LoRA GGUF sobre Qwen4-35B-A3B | 33 / 12 / 15 / 10 según variante | 32/34 (Pro, Air-12), 31/34 (Air-15), 28/34 (Lite) | ZERA SF-1.1 | Hugging Face (52 descargas) |
| ZERA 5.3 Omni LoRA | LoRA sobre el mismo base, con visión Ap-2 | 16 | 34/34 (100%) | No disponible | Hugging Face, enlazado en la card |
| ZERA 5.3 Nano GGUF | GGUF autónomo | 5,3 | 24/34 (70,6%) | No disponible | Hugging Face, enlazado en la card |
| ZERA 5.3 Pico GGUF | GGUF autónomo | 2,6 | 26/34 (76,5%) | No disponible | Hugging Face, enlazado en la card |

No se proporcionan comparativas con modelos de terceros en la información disponible.

## Limitaciones y advertencias

- Modelo base no verificado: la denominación Qwen/Qwen4-35B-A3B lleva el alcance de recuento de parámetros «sin verificar»; el tamaño real del modelo base no está confirmado por el autor.
- Licencia ZERA SF-1.1: licencia «other» descrita como personal, de investigación y para un solo usuario; no se autoriza uso comercial sin permiso; revisar el fichero LICENSE antes de producción.
- Cobertura lingüística limitada a coreano e inglés; no se declara soporte de castellano.
- Benchmark propio: las cifras de 34 tareas son ejercicios ad-hoc del autor, no benchmarks estándar; no permiten comparar con MMLU, HumanEval o GSM8K de terceros.
- Riesgo de bucles de token en cuantizaciones agresivas (Lite S7 de 1,5 bits): el autor recomienda `--repeat-penalty 1.05`; hay que anticipar artefactos en producción con esos niveles.
- Longitud de contexto no declarada; el ejemplo usa 8192 tokens, lo que limita tareas que requieran ventanas mayores.
- Dependencia de componentes externos: PLE y MTP, con orquestación manual en `llama.cpp`; no hay integración lista para vLLM, TGI u Ollama documentada.
- Sin datos de sesgos ni de tasas de alucinación más allá del comportamiento de agente evaluado.
- Adopción muy incipiente (1 like, 52 descargas) y ecosystem de terceros mínimo; se recomienda validación independiente antes de adoptarlo en flujos críticos.

## Enlaces

- Hugging Face: https://huggingface.co/WonseokJayJung/ZERA-5.3-ELDO-LoRA
- Variante Omni LoRA: https://huggingface.co/WonseokJayJung/ZERA-5.3-Omni-LoRA
- Variante Nano GGUF: https://huggingface.co/WonseokJayJung/ZERA-5.3-Nano-GGUF
- Variante Pico GGUF: https://huggingface.co/WonseokJayJung/ZERA-5.3-Pico-GGUF
- Paper (Working Paper v4.0, ZERA 5.3 Edition): https://doi.org/10.5281/zenodo.25519550
- Concept DOI: https://doi.org/10.5281/zenodo.25285054
- Ecosistema oficial: https://www.ezerai.xyz
