# pawanpaudel93/cascadia-playground-runtime

## Resumen

Cascadia Playground runtime (Linux arm64) no es un modelo de lenguaje, sino un paquete de binarios de inferencia publicado por pawanpaudel93 en Hugging Face para ejecutar el servidor de LLM Cascadia y sus dependencias (parte del servidor en arquitecturas arm64 y parte en WebAssembly). El repositorio contiene las compilaciones de Cascadia, de unkernel (Linux en el navegador), del plugin Vulkan de OpenVINO, de OpenVINO y llama.cpp compilados a WASM, y un paquete npm de unkernel, que en conjunto permiten al Cascadia Web Playground servir modelos como Qwen3, Qwen3.5 e Inkling-2-Mini dentro del navegador.

Su relevancia es de infraestructura: hasta ahora Cascadia no tenía descarga oficial para arm64, el build de unkernel incluye cambios no liberados y los plugins de OpenVINO y los binarios WASM de OpenVINO y llama.cpp no existían como binarios descargables. Este repo reúne exactamente esos ficheros. El tamaño total del repositorio es de 0,3 GB y no se distribuyen pesos de ningún modelo aquí: los modelos se cargan desde sus fuentes oficiales (por ejemplo, Qwen3-0.6B desde Hugging Face) verificándose contra sus SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje: paquete de binarios y plugins de inferencia (Cascadia, unkernel, OpenVINO, llama.cpp) |
| Parametros totales | No aplica (servidor de inferencia y plugins) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo servido, no del runtime) |
| Tipos de cuantizacion | No disponible en el runtime; declara soporte para modelos int8 e int4 de Qwen3, Qwen3.5 e Inkling-2-Mini mediante el plugin Vulkan de OpenVINO |
| Idiomas soportados | No disponibles |
| Licencia | other (con ficheros LICENSE/NOTICE por componente) |
| Formato de pesos | No aplica a este repo; los modelos se cargan desde fuentes oficiales en formatos compatibles con llama.cpp (GGUF) y OpenVINO GenAI |

## Arquitectura y entrenamiento

No aplica: este repositorio no contiene un modelo entrenado, sino artefactos de ejecución. Los componentes son: `cascadia` (build estático musl de 16,0 MB que ejecuta modelos con llama.cpp), `cascadia-ov/cascadia` (build glibc de 22,2 MB enlazado contra OpenVINO GenAI 2026.5.0, con un parche `arm64-libdir.patch` de 1,3 KB para localizar las librerías de Intel bajo `lib/aarch64`), `unkernel-0.3.0-261208-a1.tgz` (paquete npm de unkernel, 6,7 MB), `ov-vulkan/libopenvino_vulkan_plugin.so` (plugin de dispositivo "VULKAN" de OpenVINO 2026.5.0 para arm64, 1,6 MB), `ov-wasm/ovserve.wasm` (OpenVINO 2026.5.0 compilado a `wasm32-wasip1-threads`, 83,9 MB) con `ov-wasm/libopenvino_ovwasm_plugin.so` (plugin "OVWASM", 200 KB) y `llama-wasm/llama-server.wasm` (llama.cpp b12843 compilado a WASM, 24,3 MB).

Los binarios de Cascadia se generaron desde el commit `812ed1efdff11991b6eb3445edca37de95fa105b` de la rama `pawan/playground-latest-261209` (no publicada), que parte de `main` en `e4f014adeddfb7626be53c9704b08006c2d5392c` más los pull requests abiertos #199, #201, #202 y #204; las compilaciones se hicieron desde el commit padre `55b68887cd7468abcd17bb2b40599b2711ad1804` con rustc 1.97.1 y cargo-zigbuild/zig 0.13.0 sobre Ubuntu 24.04 x86_64. Los cambios incluidos en esos PRs son: la ruta por defecto (stateful) de OpenVINO que emite la respuesta token a token, el manejo de plantillas de chat que necesita Inkling-2-Mini (sus marcadores de razonamiento y respuesta) y la aplicación de stop words solo después del razonamiento. El paquete de unkernel (0.3.0-261208-a1) incorpora instrucciones dot-product arm (SDOT/UDOT, `asimddp`) que OpenVINO necesita para mantener pesos comprimidos en memoria, una ruta GPU más rápida (command buffer reutilizado enviado una vez, submit que devuelve lo escrito, envío de trabajo GPU sin esperar el turno de CPU) y un anillo compartido que despierta a su propietario al vaciarse en lugar de un temporizador que una pestaña oculta ejecuta aproximadamente una vez por segundo.

## Capacidades

- Servir modelos de lenguaje (Qwen3, Qwen3.5, Inkling-2-Mini) desde un servidor Cascadia compilado para Linux arm64, con backend llama.cpp o con backend OpenVINO GenAI.
- Ejecución acelerada en GPU Vulkan mediante el plugin "VULKAN" de OpenVINO 2026.5.0; en el playground equivale a WebGPU a través de unkernel.
- Ejecución en WebAssembly nativa en el navegador: `ovserve.wasm` para el plugin CPU de OpenVINO y `llama-server.wasm` para llama.cpp, ambos con SIMD128 (y relaxed SIMD en el caso de OpenVINO) y threads (`wasm32-wasip1-threads`); llama.cpp con exception handling.
- Compatibilidad con dos rutas de ejecución OpenVINO: la ruta por defecto stateful con streaming token a token y la ruta por plugin OVWASM que delega cada paso por TCP en 127.0.0.1 a `ovserve.wasm`.
- Soporte de cuantizaciones int8 e int4 para modelos Qwen3, Qwen3.5 e Inkling-2-Mini al correr sobre el plugin Vulkan.
- Gestión de plantillas de chat específicas, incluida la de Inkling-2-Mini (marcadores de razonamiento y respuesta y stop words aplicados tras el razonamiento).
- No se declaran capacidades de tool calling, agentes, visión o audio en la información disponible; dependen del modelo servido y del runtime, no documentadas aquí.

## Casos de uso

- Pruebas de inferencia de LLM en navegador: el playground ejecuta unkernel (Linux en WebAssembly) y dentro Cascadia, permitiendo cargar Qwen3-0.6B y evaluar la respuesta del modelo sin instalar nada en local.
- Ejecución de llama-server en el navegador: `llama-server.wasm` (llama.cpp b12843) permite servir un modelo GGUF desde una pestaña con el motor nativo WASM en CPU en vez de la CPU arm64 emulada, útil para demos reproducibles y fáciles de enlazar.
- Despliegue en placas y servidores arm64 sin build propio: el binario estático `cascadia` (musl) y el binario `cascadia-ov/cascadia` (glibc + OpenVINO 2026.5.0) cubren Linux arm64, donde Cascadia no tiene descarga oficial todavía.
- Aceleración GPU mediante Vulkan en arm64: `libopenvino_vulkan_plugin.so` habilita los modelos int8/int4 de Qwen3, Qwen3.5 e Inkling-2-Mini sobre una GPU Vulkan, escenario habitual en SoC arm con GPU integrada.
- Integración de OpenVINO GenAI en entornos sin binarios de Intel para arm64: `ovserve.wasm` + `libopenvino_ovwasm_plugin.so` compilan el modelo en el guest y lo ejecutan en WASM nativo por TCP en 127.0.0.1, evitando el plugin CPU arm64 emulado.
- Reproducción de builds de referencia: las instrucciones de compilación y los SHA-256 publicados permiten auditar y reconstruir cada artefacto (incluido el parche de 1,3 KB) en pipelines propios de CI para arm64.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del modelo servido (el playground usa Qwen3-0.6B) y de la cuantizacion (int8 o int4 en la ruta Vulkan).
- GPU recomendadas: no se especifican modelos concretos; se requiere una GPU con Vulkan para el plugin "VULKAN" (en navegador, WebGPU a través de unkernel).
- CPU: Linux arm64 con extensiones dot-product (SDOT/UDOT, `asimddp`), necesarias para que OpenVINO mantenga pesos comprimidos en memoria.
- Navegador: soporte de WebAssembly con SIMD128, threads y relaxed SIMD (OpenVINO); llama.cpp WASM requiere además exception handling.
- Opciones de despliegue: binario nativo Cascadia (musl o glibc con OpenVINO GenAI 2026.5.0, que debe obtenerse por separado del archivo `openvino_genai_ubuntu22_2026.5.0.0_arm64.tar.gz` de Intel), llama.cpp b12843, OpenVINO GenAI 2026.5.0 y el entorno unkernel (imagen Debian de su release de GitHub más dos paquetes Debian).
- Latencia y throughput: no disponibles. Como referencia estructural, la model card menciona mejoras en la ruta GPU (envío de command buffer reutilizado y envíos que devuelven lo escrito) y en la sincronización de unkernel, pero sin cifras.

## Comparativa con modelos similares

No disponible: este repositorio no es un modelo de lenguaje, por lo que no hay parámetros, contexto ni benchmarks comparables con modelos de la misma categoría. Como referencias de la misma función (servidores de inferencia para arm64 y WASM) cabría citar llama.cpp y OpenVINO GenAI, cuyas versiones exactas utiliza este paquete (llama.cpp b12843 y OpenVINO GenAI 2026.5.0); no se dispone de datos comparativos de rendimiento.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos; los modelos se descargan de sus fuentes oficiales y se verifican con SHA-256.
- Acoplamiento de versiones estricto: todos los ficheros que cargan OpenVINO están compilados contra OpenVINO 2026.5.0 (`libopenvino.so.2650`); los builds 2026.4.1 de la revisión `74b9fd37` no cargan en 2026.5.0 y estos no cargan en 2026.4.1.
- `cascadia-ov/cascadia` no incluye las librerías de OpenVINO: hay que aportar el archivo de Intel `openvino_genai_ubuntu22_2026.5.0.0_arm64.tar.gz` (sha256 `b6c44334efa577c3b30a1c380c9b2b07f72b27feb628eaf36ef5d96587f16c13`).
- Los binarios de Cascadia proceden de un commit y una rama no publicados (`pawan/playground-latest-261209`), por lo que pueden divergir de `main` y de los PRs abiertos #199, #201, #202 y #204 hasta que se integren.
- El build de unkernel incluye cambios que no están en ninguna release de unkernel.
- La licencia es "other" y los componentes tienen licencias y avisos propios (`ov-vulkan/LICENSE`, `ov-vulkan/NOTICE`, `ov-wasm/LICENSE`, `ov-wasm/NOTICE`, `ov-wasm/third-party-licenses/`, `llama-wasm/LICENSE`, `llama-wasm/third-party-licenses/`): hay que revisar cada una antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni idiomas soportados, y no se documentan sesgos, riesgo de alucinación ni limitaciones de contexto, que dependerían de los modelos servidos.
- El rendimiento en navegador depende de WebAssembly con SIMD y threads, y en la ruta Vulkan de WebGPU; sin esas capacidades no se puede usar la aceleración prevista.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pawanpaudel93/cascadia-playground-runtime
- Cascadia (repositorio del servidor): https://github.com/labscommunity/cascadia
- unkernel (Linux en el navegador): https://github.com/pithings/unkernel
- llama.cpp (release b12843): https://github.com/ggml-org/llama.cpp/releases
- OpenVINO GenAI 2026.5.0 (archivo arm64 de Intel): https://storage.openvinotoolkit.org/repositories/openvino_genai/packages/2026.5.0/
- Qwen3-0.6B en Hugging Face: https://huggingface.co/Qwen/Qwen3-0.6B
