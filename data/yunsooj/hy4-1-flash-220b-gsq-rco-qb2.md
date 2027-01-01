# yunsooJ/hy4.1-flash-220b-gsq-rco-qb2

## Resumen

`yunsooJ/hy4.1-flash-220b-gsq-rco-qb2` es un paquete de despliegue (`tt-model`, esquema 5.1, tipo `http-server`) que sirve el checkpoint BF16 de `tencent/Hy4.1-flash`, un modelo de 220B de parámetros con arquitectura MoE, sobre hardware Tenstorrent QuietBox 2 (dos Blackhole P300c, cuatro ASICs, 480 tiles Tensix). No es un modelo entrenado desde cero: es un fine-tune/empaquetado del modelo base de Tencent, publicado por el usuario yunsooJ, con pesos cuantizados en formatos propietarios de Blackhole (`BFP8_B` y `BFP4_B`).

La relevancia del paquete reside en la propuesta de ejecución: un contenedor OCI autocontenido con firmware RISC-V/Tensix bare-metal sin PCIe y un servidor HTTP/SSE compatible con OpenAI escrito en C++20, que evita depender de vLLM o TTNN. El autor reporta 107,67 GiB de pesos empaquetados en cuatro chips, decodificación especulativa con un drafter DFly2.1 de 5 capas sobre chip, contexto máximo declarado de 1.048.576 tokens y un worker de visión CPU (SigLIP2-So400m) sin VRAM.

El interés para desarrolladores e investigadores es doble: por un lado, muestra el estado del arte en cuantización post-entrenamiento mediante mapas de sensibilidad RCO (ISTA-DASLab); por otro, documenta un stack de inferencia alternativo a GPU. Conviene tratarlo como un artefacto de despliegue experimental (0 descargas, 0 likes en el momento de la consulta), no como un checkpoint de propósito general listo para producción en GPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (42 capas, MLA hiperconectada, indexador 4:1, 512 expertos) + 4 tablas Engram + drafter DFly2.1 de 5 capas + vision SigLIP2 |
| Parametros totales | 220B (checkpoint BF16 del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (`max_context`); verificado con NIAH a 4K, 32K y 128K |
| Tipos de cuantizacion | `BFP8_B` (52,61 GiB) y `BFP4_B` (55,05 GiB) nativos de Blackhole; sin `BFP2` ni `IQ3`; preset `orig_rco_hq_sweet_v2` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Safetensors BF16 de origen, empaquetados a formatos nativos Blackhole (no GGUF); el pack se genera en el primer arranque |
| Hardware objetivo | Tenstorrent p300x2 (2x Blackhole P300c = 4 ASICs, 480 tiles Tensix, 2.400 nucleos RISC-V, anillo Ethernet de 8 enlaces) |
| Tamano del repo | 0,3 GB (los pesos no se incluyen en la imagen) |
| Pipeline | text-generation |
| Modelo base | tencent/Hy4.1-flash (rev e08355106a4203e212bc512c809912a28d2509ff) |

## Arquitectura y entrenamiento

El modelo base combina 42 capas con attention multi-head latente hiperconectada (MLA), un indexador 4:1, una capa MoE de 512 expertos con `swiglu_limit=10.0` y atención con ventana deslizante de 1024 (SWA-1024, gestionada con un ring buffer). Sobre esa columna se añaden cuatro tablas Engram de n-gramas BF16 (L1/L11/L21/L31, 126,7 GB en total) y un drafter especulativo DFly2.1 de 5 capas que ocupa 0,234 GiB por chip. El paquete no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos pertenecen a la model card del modelo base y aquí no están disponibles.

La innovación técnica del paquete es la cuantización directa de BF16 a formatos nativos de Blackhole usando mapas de sensibilidad RCO de ISTA-DASLab (un mapa de texto de ~40 KB; no se descargan GGUF). El reparto asignado por el pack es 52,61 GiB en `BFP8_B` (coseno medio 0,9999715) y 55,05 GiB en `BFP4_B` (coseno medio 0,9941478), para un total de 107,67 GiB repartidos en 26,92 GiB por chip, más 6,75 GiB de caché KV en chip de 128K (114,42 GiB de 115,0 GiB disponibles). Las tablas Engram se mapean con `mmap` desde los shards de Hugging Face sin ocupar GDDR6. El firmware es bare-metal, con kernels FPU en Tensix para MLA y MoE, all-reduce por anillo Ethernet ERISC1 y una tasa de acceso a memoria de pico de 791,1 GB/s.

## Capacidades

- Generación de texto y razonamiento de cadena larga, con modo de pensamiento: el servidor separa las etiquetas think en el campo `reasoning_content` de la API.
- Tool calling / function calling en formato OpenAI `tool_calls` (etiquetas `tool_call` traducidas por el servidor C++).
- Razonamiento multi-paso orientado a agentes, con contexto de hasta 1.048.576 tokens y verificación NIAH a 4K, 32K y 128K.
- Capacidad multimodal de visión delegada a un worker CPU BF16 SigLIP2-So400m (`0,0 MiB` de GDDR6, 1,35 s de TTFT), desactivable con el perfil `zero-pcie-novision`.
- Memoria de n-gramas vía tablas Engram, con paridad de hash bit-exacta respecto al oráculo BF16 dorado.
- Decodificación especulativa sin pérdida con DFly2.1 (modo determinista disponible con `zero-pcie-nodfly`).
- Servidor HTTP/SSE nativo con prioridad de etapa caliente: 382 ms de TTFT a 4K, 625 ms a 32K y 1,77 s a 128K.
- Multilingüismo: no disponible (no se declaran idiomas).

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con diálogos extensos aprovechando el contexto de 1M tokens y la caché KV en chip de 128K, con un TTFT de 382 ms a 4K frente a los 625 ms a 32K en la ventana caliente.
- Asistente de código en pipelines de CI/CD: el soporte de `tool_calls` en formato OpenAI permite integrarlo en agentes que consultan repositorios, ejecutan linters y abren parches, sin necesidad de un runtime vLLM adicional.
- Análisis de documentos largos (informes, contratos, expedientes): el modelo mantiene 1M de contexto con parqueo de KV en RAM en 8 slots, adecuado para reanudar consultas sobre el mismo documento a coste de first-token reducido.
- Investigación en cuantización: el paquete permite reproducir un flujo directo BF16 a `BFP8_B`/`BFP4_B` con mapas RCO y comparar cosenos medios (0,9999715 y 0,9941478) frente al modelo de referencia.
- Evaluación de inferencia especulativa: con el drafter DFly2.1 se pasa de 47,62 tok/s autoregresivo a 85,53 tok/s de media y 123,83 tok/s de pico (factor 1,726), con verificaciones bit-identidad de 5/5 en generación corta y 2/2 en cruce de ventana SWA-1024.
- Asistente con entrada de imagen: el worker SigLIP2 en CPU añade descripción de imágenes con 1,35 s de TTFT sin consumir GDDR6, útil en tareas de búsqueda visual o triaje de tickets con captura adjunta.
- Sandbox de pruebas de modelos en hardware alternativo a GPU: permite a un equipo evaluar un MoE de 220B en un QuietBox 2 con `tt serve` y perfiles conmutables (`zero-pcie-novision`, `zero-pcie-nodfly`) sin recompilar.

## Benchmarks y rendimiento

El autor reporta resultados de precisión en el README. Se reproducen tal cual, indicando que son cifras del propio autor y no han sido verificadas de forma independiente.

| Benchmark | Paquete GSQ-RCO | Modelo base BF16 oficial |
|---|---|---|
| AIME25 Matched-32K | 100,0% (30/30) | 99,58% |
| GPQA-Diamond Matched-32K | 96,00% (48/50) | 92,76% |
| ARC-Challenge | 97,99% (293/299) | 95,00% |
| Combinado AIME25 + GPQA-Diamond | 97,50% (78/80) | no disponible |

| Métrica de despliegue | Valor |
|---|---|
| Decodificación autoregresiva | 47,62 tok/s |
| Decodificación especulativa DFly2.1 (media / pico) | 85,53 / 123,83 tok/s (1,726x) |
| TTFT con etapa caliente (4K / 32K / 128K) | 382 ms / 625 ms / 1,77 s |
| Recarga en caliente del pack | ~9–17 s |
| Ancho de banda de pico Tensix | 791,1 GB/s |
| Ahorro por parqueo de KV en RAM | hasta 927,1x |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM no aplicable: el despliegue objetivo es un QuietBox 2 de Tenstorrent con p300x2 (4 ASICs Blackhole), 115 GiB de memoria total en chip y 107,67 GiB ocupados por pesos más 6,75 GiB de caché KV.
- Los pesos no van en la imagen: el primer arranque requiere el checkpoint `tencent/Hy4.1-flash` en `HF_HOME`, más el mapa RCO de ~40 KB, y genera el pack en el volumen `/weight-cache` en varios minutos (compilación de kernels incluida).
- No cabe en GPU de consumo (RTX 4090, etc.): 220B en BF16 equivaldría a ~440 GB, muy por encima de la VRAM disponible; el paquete está diseñado para Blackhole, no para CUDA.
- Opciones de despliegue: `tt serve yunsooJ/hy4.1-flash-220b-gsq-rco-qb2` (con tt-cli), `tt-model serve ...` (tt-model-manager 0.1.0) o la imagen OCI con servidor HTTP/SSE propio en el puerto 20000, con perfiles `zero-pcie-novision` y `zero-pcie-nodfly`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Requisito de contenedor: Docker y `tt-model-manager`; el servidor debe loguear `"event": "ready"` para indicar disponibilidad.
- Limitación térmica: se incorpora un watchdog térmico lock-free vía `/sys/class/hwmon` con umbral de 85,0 °C.
- Latencia y throughput: los valores arriba (382 ms–1,77 s de TTFT, 47,62 tok/s autoregresivo, 85,53 tok/s especulativo) son cifras del autor en QuietBox 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yunsooJ/hy4.1-flash-220b-gsq-rco-qb2 | 220B MoE (activos no disponibles) | 1.048.576 tokens | 78/80 = 97,50% en AIME25 + GPQA-Diamond según autor | apache-2.0 | paquete en HF para hardware Tenstorrent p300x2 |
| tencent/Hy4.1-flash (base) | 220B MoE | no disponible | 99,58% AIME25, 92,76% GPQA-Diamond, 95,00% ARC-Challenge (cifras de la ficha del paquete) | no disponible | checkpoint en HF (rev e0835510) |
| ISTA-DASLab/Hy4.1-flash-GSQ-RCO-GGUF | 220B MoE | no disponible | no disponible | no disponible | mapas RCO y GGUF en HF (rev 3391f588) |

No se han identificado otros modelos de 220B comparables en la información disponible. La comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Los pesos viven en formatos propietarios de Blackhole (`BFP8_B`, `BFP4_B`); no hay conversión documentada a GPU, CUDA, GGUF de llama.cpp ni a otros formatos.
- Las cifras de rendimiento y precisión provienen únicamente del README del autor: no hay benchmark independiente, publicación ni revisión por pares asociados.
- El modelo es un empaquetado de terceros (`yunsooJ`) sobre un base model (`tencent/Hy4.1-flash`); no se documenta quién entrenó el modelo base ni con qué datos, por lo que los sesgos son desconocidos.
- Riesgo de alucinación: no se han publicado curvas de calibración ni evaluaciones de factualidad; el rendimiento NIAH es la única garantía de contexto y debe corroborarse con tareas de razonamiento.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe más allá de la que el modelo base declare en su propia ficha.
- Licencia apache-2.0 declarada en el paquete: debe verificarse que la licencia del modelo base `tencent/Hy4.1-flash` permite la redistribución y el uso comercial antes de desplegar; no se dispone de ese dato.
- Consumo de RAM del host elevado: las tablas Engram (126,7 GB) se mapean en RAM vía `mmap`, y el perfil por defecto ejecuta el worker de visión CPU.
- Arranque no trivial: el primer arranque empaqueta y compila kernels durante varios minutos y exige el checkpoint BF16 en la caché de Hugging Face; no hay imagen con los pesos incluidos.
- Despliegue limitado a hardware Tenstorrent p300x2 (QuietBox 2): no hay soporte documentado para otras configuraciones ni para servicio multimodelo en la misma máquina.
- El estado del repositorio (0 descargas, 0 likes, tamaño 0,3 GB al publicarse) sugiere que el despliegue no ha pasado por una comunidad amplia; el soporte a los problemas de instalación es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunsooJ/hy4.1-flash-220b-gsq-rco-qb2
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Mapas de sensibilidad RCO / GGUF: https://huggingface.co/ISTA-DASLab/Hy4.1-flash-GSQ-RCO-GGUF
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI y prerrequisitos: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Paper o blog del modelo base: no disponible
- Demo pública: no disponible
