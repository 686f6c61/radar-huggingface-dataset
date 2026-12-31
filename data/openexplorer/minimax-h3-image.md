# OpenExplorer/MiniMax-H3-Image

## Resumen

MiniMax-H3-Image para Horizon Matrix6P es un port optimizado del modelo de generacion de imagenes MiniMax-H3-Image de MiniMaxAI, publicado por OpenExplorer para ejecutarse en las placas Horizon Matrix6P (plataforma J6P / nash-p) con aceleracion BPU. Se trata de un flujo completo de text-to-image compuesto por un refiner de 2 capas, un DiT (Diffusion Transformer) de 50 capas y un VAE de imagen 2D con backbone ViT de 24 capas, empaquetado junto con binarios aarch64 precompilados, pesos cuantizados y una API de servidor daemon.

El modelo resuelve la generacion de imagenes a partir de texto en hardware embebido de automocion, donde no hay GPU dedicada de gran presupuesto: en Matrix6P se generan imagenes de 512x512 en 1,86 s y de 1024x1024 en 6,98 s, incluyendo prefill del refiner, 6 pasos de muestreo Euler y decodificacion del VAE en tiles. La relevancia inmediata es que demuestra que un DiT de 50 capas puede ejecutarse en un SoC con BPU + CPU ARM Cortex-A78AE + GPU Mali-G78AE mediante cuantizacion W4A8/W8 y kernels HPC personalizados.

El repositorio tiene 10,8 GB y no registra descargas en la informacion disponible. Toma como base el GGUF `UD-Q4_K_XL` de `unsloth/MiniMax-H3-Image-GGUF` y el checkpoint oficial `MiniMaxAI/MiniMax-H3-Image`. La licencia es `openexplorer-llm` (tipo `other`), con textos en chino e ingles en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de 50 capas + Refiner de 2 capas + VAE 2D ViT de 24 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (s_txt del encoder: hasta 99 tokens en las pruebas, con s_all hasta 1123 tokens) |
| Tipos de cuantizacion | W4 en DiT y Refiner (formato `b30.load4bit`), W8 en el VAE 2D; tag `w4a8` |
| Idiomas soportados | en, zh (segun metadatos del modelo; los prompts de ejemplo son en chino e ingles) |
| Licencia | `openexplorer-llm` (campo `license: other`, con `LICENSE.zh` y `LICENSE.en`) |
| Formato de pesos | Slabs `.bin` propietarios preempaquetados (dit_l4b, refiner, vae2d) + ficheros `.hbm` de horizon + manifiestos JSON; no se distribuyen safetensors ni GGUF en este repo |
| Pipeline | text-to-image |
| Repo | 10,8 GB |
| Tarea | Generacion de imagenes a partir de texto |

## Arquitectura y entrenamiento

El pipeline consta de tres motores heterogeneos ejecutados sobre la placa Matrix6P: un refiner de 2 capas (0,36 GiB en W4) que actua como prefill de condicionamiento, un DiT de 50 capas (9,09 GiB en W4) con 6 pasos de muestreo Euler sin CFG, y un VAE de imagen 2D con backbone ViT de 24 capas (0,39 GiB en W8) decodificado por tiles (9 tiles para 512x512, 25 tiles para 1024x1024). El reparto de computo combina la BPU (unidades de aceleracion del SoC), la CPU ARMv8.2 con NEON (AdaLN, proyecciones host, LayerNorm) y la GPU Mali-G78AE mediante OpenCL para el postprocesado.

La optimizacion clave es la cuantizacion agresiva W4 con un esquema `load4bit` propio y kernels HPC para las capas MLP, junto con una grilla dinamica de compilacion: se precompilan 6 tamano de bucket `M` (288, 608, 832, 1056, 1120 y 1152) y 3 etapas del DiT (S1, S2, S3), de modo que la resolucion de salida y la longitud del prompt determinan el bucket ejecutado (por ejemplo `M=1056` para 1024x1024 con prompt habitual y `M=1152` con prompt muy largo). Tambien se fusionan automaticamente dos segmentos S1 para `M=832` (608+288) y `M=1120/1152` (608+608). La carga completa en HBM de los tres motores junto con los kernels OpenCL de Mali se realiza una sola vez en unos 4,5 s, y los cambios de bucket entre peticiones cuestan 34 ms (0 ms en el mismo bucket).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo original empleo RLHF o DPO; esta ficha no inventa dichos datos. El checkpoint del que parte es un finetune de `MiniMaxAI/MiniMax-H3-Image` segun los metadatos de `base_model`.

## Capacidades

- Text-to-image: generacion de imagenes a partir de prompts en chino e ingles, con resoluciones desde 512x512 hasta 1280x768, pasando por 768x768, 768x1024, 1024x768 y 1024x1024.
- Renderizado de texto en imagen: los ejemplos del repositorio incluyen la muestra `sign` a 1024x1024, pensada para probar la generacion de rotulos.
- Prompts largos y muy largos: soporta `s_txt` de hasta 99 tokens con `s_all` de 1123, con un sobrecoste medido de 8,11 s frente a 6,98 s en 1024x1024.
- Control de semilla (`--seed`) en el cliente.
- Ejecucion en inferencia local sobre dispositivo: servidor daemon aarch64 con API en el puerto 18080 y cliente Python ligero.
- Ejecucion con samples precomputados sin encoder de texto ni GPU: las muestras `sign` y `lake` incluyen prompt pre-codificado y ruido fijo, lo que permite medir velocidad de forma aislada.
- Compatibilidad con encoders de texto externos: el cliente y el Web Studio se conectan a un `text_encoder` (documentado para Qwen3-VL-32B) para prompts personalizados.
- Web Studio opcional: interfaz web en `web/server.py` + `index.html`.
- No dispone de tool calling, agentes, vision ni audio: el pipeline es estrictamente text-to-image.

## Casos de uso

- Generacion de imagenes en vehiculo sin GPU generalista: desplegar `minimax_h3_j6p_daemon` como servicio residente en el SoC J6P y servir imagenes de 512x512 en menos de 2 s para interfaces de cabina, avatares de asistente o fondos dinamicos.
- Renders de marcadores y rotulos en entornos aislados: con una latencia de 7 s a 1024x1024 y la muestra de texto `sign`, se pueden generar carteles y avisos en un sistema sin conectividad cloud.
- Demostraciones y benchmarking de BPU: el script `bench.sh` reproduce una tabla manual de resultados end-to-end (35 ms de prefill de refiner, 20,27 ms por capa en `M=1056`, 0,50 s de decodificacion VAE) para validar placas y builds.
- Prototipado de funcionalidades de cabina con prompts en chino e ingles: conectar el Web Studio al puerto 18080 y un text encoder local para iterar prompts (`s_txt` de 18 a 99) y semillas sobre la placa fisica.
- Investigacion en cuantizacion W4A8 sobre transformers de difusion: la estructura del repo documenta los ficheros por capa (`dit_l4b_L00..49.bin`), los manifiestos y los `.hbm` por bucket, lo que facilita comparar configuraciones de precision (W4 DiT y W8 VAE).
- Servicio de generacion de imagenes en red local: el daemon escucha en `0.0.0.0:18080` y permite a varios equipos en LAN lanzar peticiones de generacion o de testing, con carga fria de 4,5 s y cambios de bucket a 34 ms.
- Evaluacion de latencia por resolucion en producto: las tablas de tiempo por bucket `M` sirven como datos de planificacion de cuotas de generacion por sesion en aplicaciones embebidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos medidos disponibles son de rendimiento en placa Matrix6P (J6P / nash-p), con 6 pasos Euler sin CFG, ejecutando `minimax_h3_j6p_daemon` en modo residente:

| Resolucion | Bucket M | Tiempo total | Prefill refiner | DiT 6 pasos (por capa) | VAE 2D (tiles) |
|---|---:|---:|---:|---:|---:|
| 512x512 | 288 | 1,86 s | 35,0 ms | 1,63 s (4,86 ms/L) | 0,19 s (9) |
| 768x768 | 608 | 3,74 s | 35,0 ms | 3,38 s (10,42 ms/L) | 0,32 s (16) |
| 768x1024 / 1024x768 | 832 | 5,10 s | 62,7 ms | 4,63 s (14,46 ms/L) | 0,41 s (20) |
| 1024x1024 (prompt habitual, s_txt=18) | 1056 | 6,98 s | 34,8 ms | 6,44 s (20,27 ms/L) | 0,50 s (25) |
| 1280x768 (prompt habitual, s_txt=18) | 1056 | 6,97 s | 35,1 ms | 6,43 s (20,29 ms/L) | 0,50 s (25) |
| 1024x1024 (prompt largo, s_txt=41, s_all=1065) | 1120 | 7,69 s | 63,5 ms | 7,13 s (22,53 ms/L) | 0,50 s (25) |
| 1024x1024 (prompt muy largo, s_txt=99, s_all=1123) | 1152 | 8,11 s | 132,8 ms | 7,48 s (23,68 ms/L) | 0,50 s (25) |

Carga fria completa: 4,5 s para 9,09 GiB de DiT, 0,36 GiB de refiner y 0,39 GiB de VAE, mas kernels HBM y Mali.

## Requisitos de hardware

- Destino unico documentado: placa Horizon Matrix6P (J6P / nash-p), con BPU, ARM Cortex-A78AE (ARMv8.2 con NEON) y GPU Mali-G78AE; requiere las librerias del sistema `/usr/hobot/lib/libbpu.so` y `/usr/hobot/lib/libOpenCL.so.1`, mas el `libhbrt4.so` incluido.
- No hay soporte documentado para GPU de consumo: la inferencia se hace en el SoC, no via CUDA. Para prompts personalizados el cliente puede ejecutar el text encoder en otra maquina.
- Presupuesto de memoria en placa: peso total cargado de 9,09 GiB (DiT W4) + 0,36 GiB (refiner W4) + 0,39 GiB (VAE W8), ademas de los `.hbm` de cada bucket y el scratch; la cifra de VRAM/HBM total de trabajo no esta disponible.
- Opciones de despliegue: `minimax_h3_j6p_daemon` precompilado (aarch64) con `run.sh`, `bench.sh` para reproduccion de benchmarks, `client.py` y, opcionalmente, Web Studio en `web/server.py`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 1,86 s a 512x512; 6,97-6,98 s a 1024x1024 en bucket 1056; hasta 8,11 s en bucket 1152. Cambio de bucket: 34 ms; mismo bucket: 0 ms. Cold start: 4,5 s.
- Compilacion local o cruzada desde x86_64 documentada en `Matrix6P/runner/build.sh`.

## Comparativa con modelos similares

No se dispone de datos sobre modelos de referencia equivalentes en la informacion proporcionada; se compara unicamente con las fuentes del propio repositorio.

| Modelo | Plataforma | Cuantizacion | Contexto de prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenExplorer/MiniMax-H3-Image | Horizon Matrix6P (BPU) | W4 DiT/refiner, W8 VAE | s_txt hasta 99 | openexplorer-llm | HF (0 descargas) |
| unsloth/MiniMax-H3-Image-GGUF | GGUF, no disponible | `UD-Q4_K_XL` | no disponible | no disponible | HF |
| MiniMaxAI/MiniMax-H3-Image | no disponible | no disponible | no disponible | no disponible | HF |

## Limitaciones y advertencias

- Hardware exclusivo: el despliegue depende de BPU y librerias del sistema de Horizon Matrix6P; el repo no valida el modelo en GPU de consumo ni en x86.
- Formato de pesos propietario: no se distribuyen safetensors ni GGUF, sino slabs `.bin` y `.hbm` ligados a los buckets precompilados; cambiar resolucion fuera de los buckets o longitud de prompt fuera de los rangos (s_txt > 99) no esta soportado por la informacion disponible.
- Calidad de imagen condicionada por W4: el DiT y el refiner se ejecutan en 4 bits y el VAE en 8, con 6 pasos Euler y sin CFG (segun indica la model card); no hay evaluacion de calidad (FID, CLIPScore) publicada en la informacion disponible.
- Riesgo de alucinacion: como generador de imagenes, puede producir texto ilegible, anatomia incorrecta o composiciones incoherentes con el prompt, sobre todo en prompts muy largos.
- Encoder de texto no incluido en el repo: los prompts personalizados requieren un text encoder externo (documentado para Qwen3-VL-32B), por lo que sin el solo funcionan las muestras precomputadas.
- Idiomas: oficialmente en y zh; el comportamiento en castellano no esta documentado.
- Licencia: `openexplorer-llm` con campo `license: other`; las condiciones de uso comercial y redistribucion deben revisarse en `LICENSE.zh` y `LICENSE.en` antes de emplear el modelo en producto.
- Adopcion minima: el repositorio tiene 0 descargas y 1 like en la informacion disponible, y su ID de autor es `OpenExplorer`, distinto del repositorio oficial de MiniMaxAI.
- Usos nocivos: no se documentan filtros de contenido ni moderacion de prompts en el pipeline; los prompts pueden generar contenido inapropiado si no se aplican filtros propios.

## Enlaces

- Hugging Face: https://huggingface.co/OpenExplorer/MiniMax-H3-Image
- Modelo base oficial: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Finetune GGUF: https://huggingface.co/unsloth/MiniMax-H3-Image-GGUF
- Licencia: `LICENSE` (deriva a `LICENSE.zh` y `LICENSE.en` dentro del repositorio)
