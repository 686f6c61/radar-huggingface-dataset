# pawanpaudel93/cascadia-playground-runtime

## Resumen

Cascadia Playground runtime (Linux arm64) es un repositorio de artefactos binarios publicado por pawanpaudel93 que reúne las piezas necesarias para ejecutar el playground web de Cascadia, un servidor de inferencia de LLM escrito en Rust. El repositorio no contiene pesos de modelos: contiene dos compilaciones de Cascadia para Linux arm64 (una estática con musl y otra enlazada contra OpenVINO GenAI 2026.5.0), una compilación de unkernel (Linux en el navegador), un plugin de dispositivo Vulkan para OpenVINO, OpenVINO CPU compilado como WebAssembly nativo junto con su plugin invitado, y `llama-server` de llama.cpp b12843 compilado también como WebAssembly.

Su relevancia es de infraestructura más que de modelado: permite que el navegador ejecute inferencia real de Qwen3, Qwen3.5 e Inkling-2-Mini sin depender de binarios oficiales de arm64 que aún no existen para Cascadia ni de versiones publicadas de unkernel con las mejoras incluidas. El repositorio ocupa 0,3 GB y tiene licencia "other", con licencias y avisos por componente dentro de cada subdirectorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de binarios de runtime (servidor de inferencia Cascadia, unkernel, plugins de OpenVINO y llama-server en WASM) |
| Parametros totales | No disponible (no contiene pesos de modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio; la model card menciona modelos int8/int4 ejecutados por el plugin Vulkan de OpenVINO |
| Idiomas soportados | No disponible |
| Licencia | other (licencias y avisos por componente en `ov-vulkan/LICENSE`, `ov-vulkan/NOTICE`, `ov-wasm/LICENSE`, `ov-wasm/NOTICE`, `ov-wasm/third-party-licenses/`, `llama-wasm/LICENSE` y `llama-wasm/third-party-licenses/`) |
| Formato de pesos | No aplica (binarios ELF arm64 y módulos WebAssembly; los modelos se descargan de fuentes oficiales) |

## Arquitectura y entrenamiento

No es un modelo entrenado, sino un conjunto de artefactos de despliegue. Los componentes son: `cascadia` (binario estático musl de 16.014.456 bytes, ejecuta modelos con llama.cpp), `cascadia-ov/cascadia` (binario glibc de 22.177.152 bytes enlazado contra OpenVINO GenAI 2026.5.0, sin incluir las librerías de Intel), `unkernel/unkernel-0.3.0-261208-a1.tgz` (paquete npm de 6.705.991 bytes con instrucciones Arm SDOT/UDOT y `asimddp`, ruta GPU más rápida y un anillo compartido que despierta a su propietario al vaciarse en lugar de usar un temporizador), `ov-vulkan/libopenvino_vulkan_plugin.so` (plugin de dispositivo VULKAN de 1.578.272 bytes), `ov-wasm/ovserve.wasm` (83.862.414 bytes, OpenVINO 2026.5.0 core, frontend IR y plugin CPU compilados en `wasm32-wasip1-threads` con SIMD128, relaxed SIMD y threads), `ov-wasm/libopenvino_ovwasm_plugin.so` (200.048 bytes, plugin OVWASM que arranca `ovserve.wasm` y le envía cada paso por TCP 127.0.0.1) y `llama-wasm/llama-server.wasm` (24.339.428 bytes, llama.cpp b12843 compilado en `wasm32-wasip1-threads` con SIMD128, threads y exception handling).

Las compilaciones de Cascadia provienen del commit `812ed1efdff11991b6eb3445edca37de95fa105b` de la rama `pawan/playground-latest-261209`, que es `main` en `e4f014adeddfb7626be53c9704b08006c2d5392c` más los pull requests abiertos #199, #201, #202 y #204: ruta por defecto (stateful) de OpenVINO que emite token a token, gestión de plantilla de chat para los marcadores de razonamiento y respuesta de Inkling-2-Mini, y stop words aplicadas solo después del razonamiento. Los binarios se construyeron desde el commit padre `55b68887cd7468abcd17bb2b40599b2711ad1804` con rustc 1.97.1, cargo-zigbuild y zig 0.13.0 sobre Ubuntu 24.04 x86_64; la variante OpenVINO aplica el parche `cascadia-ov/arm64-libdir.patch` para localizar las librerías de Intel en `lib/aarch64`. Todo lo que carga OpenVINO está compilado contra 2026.5.0 (`libopenvino.so.2650`): las compilaciones 2026.4.1 de la revisión `74b9fd37` no cargan en 2026.5.0 y viceversa.

## Capacidades

- Ejecución de un servidor de inferencia LLM (Cascadia) en Linux arm64, tanto con backend llama.cpp como con OpenVINO GenAI.
- Ejecución de OpenVINO dentro del navegador mediante WebAssembly nativo (`wasm32-wasip1-threads`) en lugar de la emulación del plugin CPU arm64.
- Aceleración por GPU Vulkan desde el plugin VULKAN de OpenVINO, que en el playground se corresponde con WebGPU del navegador a través de unkernel.
- Ejecución de `llama-server` de llama.cpp b12843 como WebAssembly nativo para inferencia en CPU.
- Servicio de modelos Qwen3, Qwen3.5 e Inkling-2-Mini en el playground web.
- Soporte de modelos cuantizados int8 e int4 mediante el plugin Vulkan.
- Verificación de integridad: cada archivo incluye su SHA-256 en la model card.
- Gestión de plantillas de chat y stop words posteriores al razonamiento para Inkling-2-Mini.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Demostración de LLM en navegador sin backend: el playground ejecuta Cascadia dentro de unkernel y sirve Qwen3, Qwen3.5 e Inkling-2-Mini, de modo que un usuario puede probar inferencia real sin instalar nada ni enviar datos a un servidor.
- Inferencia local en Linux arm64: los binarios `cascadia` permiten levantar un servidor con llama.cpp en máquinas arm64 (por ejemplo, portátiles o servidores con CPU Arm) donde no existe descarga oficial de Cascadia para esa arquitectura.
- Aceleración GPU con OpenVINO: `cascadia-ov/cascadia` junto con el plugin VULKAN ejecuta modelos int8/int4 en GPU Vulkan, útil para equipos arm64 con GPU compatible y para reducir el consumo de memoria frente a pesos en punto flotante.
- Ejecución de OpenVINO en el navegador: `ovserve.wasm` y el plugin OVWASM permiten correr el plugin CPU de OpenVINO de forma nativa en WebAssembly, evitando la penalización de emular arm64 y manteniendo los pesos comprimidos en memoria gracias a las instrucciones SDOT/UDOT.
- Integración en aplicaciones web con WebGPU: el plugin VULKAN expone la GPU del navegador a través de unkernel, adecuado para prototipos de asistentes o demos interactivas que aprovechan la GPU del cliente.
- Servidor llama.cpp en WebAssembly: `llama-server.wasm` permite ofrecer una API compatible con llama.cpp desde el navegador, útil para entornos de pruebas y validación de plantillas de chat sin infraestructura de servidor.
- Reproducibilidad de despliegues: los SHA-256 y las instrucciones de compilación permiten reconstruir y auditar cada binario en pipelines internos, algo relevante en entornos con requisitos de cadena de suministro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible para el repositorio en conjunto; depende del modelo servido (Qwen3, Qwen3.5 o Inkling-2-Mini) y de la cuantización int8/int4 usada por el plugin Vulkan.
- GPU recomendadas: no se especifican modelos concretos; se requiere una GPU con soporte Vulkan para el plugin VULKAN y WebGPU en el navegador para el playground.
- CPU: los binarios están compilados para Linux arm64; `ovserve.wasm` y `llama-server.wasm` requieren un navegador con WebAssembly threads, SIMD128 y relaxed SIMD.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Cascadia (estático musl o enlazado a OpenVINO GenAI 2026.5.0), unkernel 0.3.0-261208-a1, plugin VULKAN de OpenVINO, plugin OVWASM con `ovserve.wasm` y `llama-server.wasm` de llama.cpp b12843.
- Dependencias externas verificadas por SHA-256: llama.cpp b12843, OpenVINO GenAI 2026.5.0, imagen Debian de unkernel y dos paquetes Debian, y Qwen3-0.6B desde Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, sino un conjunto de binarios de runtime; no se han proporcionado alternativas comparables en la información.

## Limitaciones y advertencias

- No contiene pesos de modelo: es un repositorio de binarios; el rendimiento real depende de los modelos que se descarguen de sus fuentes oficiales.
- Compatibilidad estricta de versiones: todo lo que carga OpenVINO está compilado contra 2026.5.0 (`libopenvino.so.2650`); las compilaciones 2026.4.1 de la revisión `74b9fd37` no son intercambiables.
- `cascadia-ov/cascadia` no incluye las librerías de OpenVINO: hay que aportar `openvino_genai_ubuntu22_2026.5.0.0_arm64.tar.gz` de Intel.
- Las compilaciones de Cascadia provienen de una rama no publicada (`pawan/playground-latest-261209`) con pull requests abiertos, por lo que su estado es previo a una release estable.
- El paquete de unkernel incluye cambios que aún no están en una release de unkernel.
- Licencia "other": las condiciones concretas dependen de las licencias y avisos por componente incluidos en el repositorio; no se detalla si permite uso comercial.
- Solo Linux arm64: no hay binarios para x86_64 ni para otras plataformas.
- Idiomas soportados no documentados.
- Riesgo de alucinación y sesgos: no evaluables a partir de la información disponible, al no tratarse de un modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pawanpaudel93/cascadia-playground-runtime
- Cascadia: https://github.com/labscommunity/cascadia
- unkernel: https://github.com/pithings/unkernel
