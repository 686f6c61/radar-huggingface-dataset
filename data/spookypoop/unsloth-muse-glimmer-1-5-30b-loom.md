# spookypoop/unsloth-Muse-Glimmer-1.5-30B-loom

## Resumen
`unsloth-Muse-Glimmer-1.5-30B-loom` es un paquete de despliegue para **AMD Loom** (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `Muse-Glimmer-1.5-30B-UD-Q4_K_XL.gguf` del repositorio base `unsloth/Muse-Glimmer-1.5-30B-GGUF`. Lo publica el usuario `spookypoop` el 20 de diciembre de 2026 y su utilidad es servir un modelo de 30B en cuantización Q4_K_XL sobre GPUs AMD Radeon AI PRO R9700 con `loom-serve`, exponiendo una API compatible con OpenAI.

El interés del paquete no está en el modelo (que no se modifica) sino en el rendimiento del motor: según la model card, sobre una Radeon AI PRO R9700 entrega 81,5 tok/s en decodificación con prompt corto frente a 41,1 tok/s de roofline teórico y 37,7 tok/s de llama.cpp ROCm (+116 %), y 49,7 tok/s de decodificación con 32k tokens de contexto frente a 36,5 tok/s de llama.cpp. El repositorio tiene 0 descargas, 0 likes y un tamaño de 0,0 GB, por lo que debe tratarse como una publicación experimental recién creada.

La ficha se centra en lo que el paquete documenta; los detalles arquitectónicos del modelo base no aparecen en la información disponible y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF de un transformer no especificado en la informacion) |
| Parametros totales | 30B (segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 36 864 tokens en las pruebas de llama.cpp (`-c 36864`) y 32 768 en las pruebas de 4 streams (`-c 32768`); máximo oficial no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); el drafter de especulacion usa Q4_K_M (DFlash) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) dentro de un paquete `.loom` con `model.json` |

Datos adicionales del paquete: motor `hrx-loom==0.3.0` (instalable con `pipx install "hrx-loom[hf]==0.3.0"`), dispositivo objetivo `amdgpu://` (familia `gfx1201`), y soporte de decodificación especulativa mediante DFlash (profundidad 3 en el preset del paquete).

## Arquitectura y entrenamiento
No se dispone de información sobre la arquitectura del modelo base `unsloth/Muse-Glimmer-1.5-30B-GGUF`: la model card del paquete no detalla tipo de transformer, datos de entrenamiento, tokens vistos, composición del corpus ni si hubo ajuste por RLHF o DPO. Tampoco se menciona ningún innovación dentro del propio modelo. Cualquier afirmación al respecto sería especulativa y no se incluye.

Lo que sí documenta la card es la capa de ejecución: el paquete es un artefacto de Loom que contiene programas `.loom` y una tarjeta `model.json`, generado con el flujo `loom-skills` sobre un Radeon AI PRO R9700 sin modificar los pesos. El motor usa un pool de memoria fijo (`--pool_backing=fixed`), carga de parámetros en modo preload (`--parameter_mode=preload`) y espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`), parámetro con el que se midieron las cifras de rendimiento. Para aceleración de decodificación emplea DFlash, un esquema de decodificación especulativa con un modelo borrador (`dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf` en el caso de llama.cpp Vulkan) de profundidad 3 en el preset de Loom.

## Capacidades
- Generación de texto por chat multi-turno a través de un endpoint `/v1/chat/completions` con formato de mensajes OpenAI (`model`, `messages`).
- API compatible con OpenAI servida localmente en `http://127.0.0.1:8080`, lo que permite reutilizar clientes existentes.
- Despliegue con decodificación especulativa (DFlash) para reducir la latencia por token en decodificación.
- Concurrencia de 4 peticiones simultáneas medidas en el paquete (141,1 tok/s agregados).
- Ventana de contexto de trabajo verificada de 32k tokens en pruebas (36 864 configurado en llama.cpp).
- Cuantización de baja precisión (Q4_K_XL) que permite ejecutar un modelo de 30B en un único acelerador de 32 GB.
- Razonamiento avanzado, código, matemáticas, tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso
- **Asistente de chat local con privacidad de datos**: servir el paquete con `loom-serve` en una estación de trabajo con Radeon R9700 y consumir el endpoint compatible con OpenAI desde una interfaz interna, de modo que las conversaciones no salgan de la máquina.
- **Procesamiento de documentos largos en local**: con 32k tokens de contexto medidos y 1 581 tok/s de prefill para un documento de 32k en Loom (frente a 1 208 tok/s en llama.cpp ROCm), es adecuado para resumir o extraer información de contratos e informes en una única pasada.
- **Prototipado rápido de aplicaciones LLM**: el endpoint `/v1/chat/completions` permite conectar frameworks que esperan la API de OpenAI sin cambiar el código de cliente.
- **Servicio multiusuario ligero**: con 4 streams en paralelo y 141,1 tok/s agregados, puede atender un pequeño equipo interno (unos pocos usuarios concurrentes) en una sola GPU.
- **Banco de pruebas de motores de inferencia**: el paquete incluye cifras comparativas frente a llama.cpp ROCm y Vulkan que permiten reproducir la metodología (`completion_spin_ns`, pool fijo, DFlash profundidad 3) y validar mejoras de Loom en gfx1201.
- **Evaluación de decodificación especulativa**: sirve como caso de estudio de DFlash con un modelo borrador Q4_K_M y un objetivo Q4_K_XL sobre un modelo de 30B.
- **Despliegue en hardware AMD de consumo profesional**: los 32 GB del R9700 son el límite que Q4_K_XL permite ajustar, lo que convierte al paquete en una opción para entornos Windows 11 con driver ROCm/Vulkan sin GPUs NVIDIA.

## Benchmarks y rendimiento
La model card publica rendimiento de inferencia (no benchmarks de calidad tipo MMLU o HumanEval, que no están disponibles). Motor comparado: llama.cpp ROCm `llamacpp-rocm/b12973` y llama.cpp Vulkan `llamacpp-vulkan/b13548`, mismo GGUF, misma máquina, 2026-12-20, median de 1 sesión.

| Metrica | llama.cpp ROCm | llama.cpp Vulkan | Loom | Margen vs mejor llama.cpp | Roofline | % del roofline |
|---|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 37,7 | 35,3 | 81,5 | +116 % | 41,1 | 198 % |
| Decode tok/s, contexto 2k | 37,0 | 55,0 | 69,8 | +27 % | 40,8 | 171 % |
| Decode tok/s, contexto 32k | 36,5 | 49,1 | 49,7 | +1 % | 39,7 | 125 % |
| Prefill tok/s, documento 1k | 1 105,0 | 1 042,3 | 1 585,0 | +43 % | 4 216,5 | 38 % |
| Prefill tok/s, documento 2k | 1 165,0 | 1 086,0 | 1 661,2 | +43 % | 4 181,4 | 40 % |
| Prefill tok/s, documento 8k | 1 255,6 | 1 123,8 | 1 695,8 | +35 % | 4 077,1 | 42 % |
| Prefill tok/s, documento 16k | 1 243,9 | 1 114,5 | 1 673,0 | +34 % | 4 012,0 | 42 % |
| Prefill tok/s, documento 32k | 1 208,3 | 1 064,1 | 1 581,2 | +31 % | 3 887,8 | 41 % |
| 4 streams, decode agregado tok/s | 112,7 | 117,1 | 141,1 | +20 % | 163,8 | 86 % |
| Tokens especulativos aceptados | — | — | — | n/a | n/a | n/a |

Notas de metodología relevantes: las filas de 1 stream usan DFlash profundidad 3 en Loom, sin drafting en llama.cpp ROCm y `draft-dflash2` con `n-max 15` en llama.cpp Vulkan (no es la misma configuración en ambos motores). Los 4 streams se midieron sin drafting en ambos motores. El roofline se calculó para una Radeon AI PRO R9700S (gfx1201, 32 GB, 2,35 GHz) con 613 GB/s de ancho de banda efectivo y 214 TFLOP/s. Los valores marcados con ‡ en la card (198 %, 171 % y 125 %) superan el techo modelado, que es una estimación. El margen de ±3 % se considera empate por ruido de medida. Ventaja: prefill +31-43 % en todos los tamaños de documento; en decodificación con 32k de contexto la ventaja de Loom es de solo +1 %.

## Requisitos de hardware
- **VRAM**: el checkpoint es Q4_K_XL de un modelo de 30B; apunta a una GPU de 32 GB (Radeon AI PRO R9700 / R9700S, gfx1201). No se publica un desglose exacto de VRAM en la card.
- **GPU medidas**: AMD Radeon AI PRO R9700 (gfx1201, 32 GB, 2,35 GHz) y, en la máquina de prueba, AMD RYZEN AI MAX+ 395 con Radeon 8060S; el backend ROCm falló en gfx1151 por falta de librerías `hipblaslt`/`rocblas` para gfx1201.
- **Sistema**: Windows 11 26H2 en la medición; poco habitual para cargas ROCm, lo que conviene tener en cuenta al reproducir.
- **GPU de consumidor**: el paquete está pensado para GPUs AMD profesionales; no hay datos de ejecución en GPUs de consumo tipo RTX 4090.
- **Despliegue**: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve`; alternativamente el GGUF base se puede servir con llama.cpp (ROCm o Vulkan, con `-ngl 99 -fa on -c 36864 -np 1`). vLLM, TGI y Ollama no están mencionados en la información disponible.
- **Rendimiento esperado**: 81,5 tok/s de decode con prompt corto, 49,7 tok/s con 32k de contexto, 1 585-1 696 tok/s de prefill (1k-32k) y 141,1 tok/s agregados con 4 streams en Loom sobre R9700.

## Comparativa con modelos similares
No hay modelos comparables identificados en la información disponible (no se mencionan otras alternativas de 30B ni otros paquetes equivalentes). La comparación disponible es de motores, no de modelos:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b12973 | llama.cpp Vulkan b13548 |
|---|---|---|---|
| Mismo GGUF (Muse-Glimmer-1.5-30B, UD-Q4_K_XL) | Si | Si | Si |
| Decode prompt corto (tok/s) | 81,5 | 37,7 | 35,3 |
| Decode 32k contexto (tok/s) | 49,7 | 36,5 | 49,1 |
| Prefill 8k (tok/s) | 1 695,8 | 1 255,6 | 1 123,8 |
| Decode 4 streams agregados (tok/s) | 141,1 | 112,7 | 117,1 |
| Drafting en 1 stream | DFlash profundidad 3 | No | draft-dflash2 n-max 15 |
| API OpenAI | Si (`/v1/chat/completions`) | Si | Si |
| Licencia del paquete | MIT | MIT | MIT |
| Disponibilidad | 0 descargas, 0 likes (2026-12-20) | Build publico | Build publico |

## Limitaciones y advertencias
- **Riesgo de alucinación**: no evaluado; no se publican benchmarks de calidad del modelo base, solo rendimiento.
- **Sesgos**: no evaluados ni documentados en la información disponible.
- **Idioma**: los idiomas soportados no están especificados en la card; no se puede asumir castellano.
- **Ventaja de Loom en contexto largo casi nula**: con 32k de contexto, Loom (49,7 tok/s) solo supera en +1 % a llama.cpp Vulkan (49,1 tok/s), dentro del ruido de ±3 %. La ventaja grande (+116 %, +27 %) se concentra en prompts cortos y medios.
- **Configuración asimétrica de la comparativa**: llama.cpp ROCm se midió sin drafting en 1 stream y con el flag `--spec-type draft-dflash2` en Vulkan; los números no son estrictamente equivalentes en metodología.
- **Números por encima del roofline**: 198 %, 171 % y 125 % del techo estimado en decode, lo que indica que la estimación de roofline o la medición del margen deben interpretarse con cautela.
- **Una única sesión de medida**: mediana de 1 sesión (1 también en 4 streams); no hay intervalos de confianza ni barrido de tuning.
- **Alcance hardware muy concreto**: solo se documenta gfx1201 y una máquina concreta; el backend ROCm falló en gfx1151 por librerías ausentes.
- **Madurez del repositorio**: 0 descargas, 0 likes, creado y actualizado el 2026-12-20, tamaño de repo 0,0 GB; verificar los archivos antes de usarlo en producción.
- **Motor experimental**: `hrx-loom 0.3.0` y el flujo `loom-skills` (commit desconocido en el roofline) no son pilas maduras; la espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU.
- **Licencia**: MIT para el paquete; no se detallan restricciones adicionales del modelo base, que deberían consultarse en `unsloth/Muse-Glimmer-1.5-30B-GGUF` antes de un uso comercial.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/spookypoop/unsloth-Muse-Glimmer-1.5-30B-loom
- Modelo base: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Runtime Loom: https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
