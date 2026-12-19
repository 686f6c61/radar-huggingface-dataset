# nexuslink/musubi-rattle

## Resumen

`musubi-rattle` es una arquitectura de inferencia híbrida publicada por el usuario `nexuslink` bajo licencia Apache-2.0. No se trata de un modelo de lenguaje en el sentido habitual, sino de un motor de inferencia y conjunto de crates de host escritos en Rust y verificados formalmente con las herramientas Rattle y AnTT, diseñado para servir localmente la pila MoE `Yuri-Musubi` (referencia 35B-A3B) sobre hardware de consumo: una única RTX 3090 de 24 GB (`sm_86`) y una CPU AMD Ryzen 9 7900X con AVX-512 y 61 GiB de RAM. El plano de datos GPU permanece en kernels CUDA `sm_86`, mientras que la lógica de host (cuerpo digital, FSM de gramática, asignador KV, verificación especulativa, cargador GGUF, SIMD de cuantización y puente CUDA) se compila y demuestra con Rattle + AnTT.

La relevancia del proyecto radica en su enfoque de verificación formal: siete crates de host aparecen marcados como `PROVED` con cero axiomas (salvo el puente CUDA, con 6 axiomas `extern "C"`), lo que permite razonar sobre propiedades de seguridad y terminación del código de inferencia. El repositorio de Hugging Face tiene un tamaño de 0.0 GB, sin descargas ni likes, y la model card se presenta explícitamente como un borrador de "Engine Card" pendiente de revisión final por el coordinador antes de su subida definitiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia híbrido (CUDA `sm_86` + crates Rust verificados con Rattle/AnTT); pila de referencia MoE 35B-A3B |
| Parametros totales | 35B (pila de referencia Yuri-Musubi, no del motor) |
| Parametros activos | 3B (pila de referencia MoE 35B-A3B) |
| Longitud de contexto | 512K (SealKV 512K en la pila de referencia) |
| Tipos de cuantizacion | `IQ4_XS`, `DFlash2 int8`, `Q8_0` (GEMV medido) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cargador `gguf_loader` verificado) |

## Arquitectura y entrenamiento

El proyecto no describe el entrenamiento de un modelo, sino la construcción de un motor de inferencia. La arquitectura combina un plano de datos en GPU con kernels CUDA para `sm_86` (tensor cores) y siete crates de host en Rust compilados y probados con Rattle + AnTT: `yuri_digital_body` (15/15 tests, 0 axiomas), `grammar_fsm` (6/6 tests, 0 axiomas), `kv_seal2_alloc` (6 lemas de conservación, 7/7 tests, 0 axiomas), `spec_verify` (9/9 tests, 0 axiomas), `gguf_loader` (17/17 tests, 0 axiomas), `cpu_quant_simd` (6/6 tests, 0 axiomas) y `musubi_cuda_bridge` (6 axiomas `extern "C"`, 0 callbacks, 0 `asm fn`, 1/1 self-test de stub C). El bootstrap de la verificación se midió en `1h43m28s` byte a byte, con SHA256 de `build/rattle` `f33002fb...`.

Entre las innovaciones técnicas destacadas figuran la verificación formal de propiedades como `commit_len == accepted + 1 >= 1` en `spec_verify` (decodificación especulativa), la terminación por medidas de recursión mutua en `gguf_loader`, el uso de `Simd<i8/i32/u8, 16>` y `MaybeNan<f32>` en `cpu_quant_simd`, y la conservación de memoria en `kv_seal2_alloc`. La model card indica que no se copia código C++ de `seppia` (BSL 1.1) y que el proyecto es una implementación "clean-room".

## Capacidades

- Inferencia local de una pila MoE 35B-A3B en una única GPU de consumo (RTX 3090 24 GB).
- Decodificación especulativa verificada formalmente (`spec_verify`).
- Gestión de contexto largo mediante `SealKV 512K`.
- Carga de pesos en formato GGUF con terminación demostrada.
- Cuantización SIMD en CPU con tipos `i8/i32/u8` de 16 carriles y `MaybeNan<f32>`.
- Arbitraje de prefijos compartidos y buffer pendiente en la FSM de gramática (`grammar_fsm`).
- Puente CUDA con interfaz `extern "C"` sin callbacks ni `asm fn`.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Servicio local de un modelo MoE 35B-A3B en estación de trabajo con una RTX 3090: el motor está diseñado específicamente para este perfil de hardware, con `IQ4_XS` + `DFlash2 int8` y `SealKV 512K`, lo que permite ejecutar la pila de referencia sin GPU de centro de datos.
- Decodificación especulativa en producción: el crate `spec_verify` demuestra la propiedad `commit_len == accepted + 1 >= 1`, adecuada para pipelines que requieren garantías formales sobre el número de tokens confirmados por paso.
- Generación con gramáticas restringidas: `grammar_fsm` implementa arbitraje de prefijos compartidos y buffer pendiente, útil para salidas estructuradas (JSON, DSL, protocolos) con verificación formal del autómata.
- Contexto largo en memoria limitada: `kv_seal2_alloc` con 6 lemas de conservación permite razonar sobre el uso de memoria de la caché KV en ventanas de hasta 512K tokens.
- Carga segura de pesos GGUF: `gguf_loader` con medidas de terminación por recursión mutua es adecuado para entornos donde la carga de modelos de terceros debe ser auditable.
- Inferencia en CPU con AVX-512: `cpu_quant_simd` habilita GEMV cuantizado en Ryzen 9 7900X cuando no hay GPU disponible (`CUDA_VISIBLE_DEVICES=""`), con checksums bit-idénticos entre brazos.
- Auditoría formal de código de inferencia: los veredictos `PROVED` con 0 axiomas permiten integrar el motor en flujos de revisión de seguridad, aunque la propia model card advierte que no sustituye a una auditoría externa.

## Benchmarks y rendimiento

Línea base CUDA `sm_86` (pila de referencia Yuri-Musubi 35B-A3B, `IQ4_XS` + `DFlash2 int8` + `SealKV 512K`):

| Metrica | Valor |
|---|---|
| Hard-20 IQ | 20/20 |
| Hard-20 mediana de decodificación | 539.33 tok/s |
| Prefill sin caché (16K / 350K) | 6,635 / 4,759 tok/s |
| Lectura DRAM RTX 3090 (CUPTI 10501 MHz) | 969.91 GB/s (96.2% nominal) |

Microbenchmarks en CPU (`Ryzen 9 7900X`, `CUDA_VISIBLE_DEVICES=""`, medianas de 3 ensayos, checksums bit-idénticos):

| Prueba | C++ | Rust | Rattle O3 |
|---|---|---|---|
| Compilación Debug/Dev | 606.0 ms | 89.0 ms | 9.57 ms |
| Compilación Release/O3 | 707.0 ms | 196.0 ms | 88.14 ms |
| Binario stripped | 18.3 KiB | 373.2 KiB | 134.4 KiB |
| Q8_0 GEMV (4096x4096) | 24.51 GB/s | 25.11 GB/s | 4.85 GB/s (escalar) |
| Grammar/Rollback FSM (1M B) | 1,247.6 MB/s | 765.4 MB/s | 533.3 MB/s |
| KV `seal2` Allocator (1M ops) | 322.98 ns/op | 252.67 ns/op | 338.92 ns/op |
| Yuri Brain Dump + Lyapunov (100K) | 7.81 ns/req | 11.46 ns/req | 4.02 ns/req |

Compilación incremental (`--incremental`): comentario 0.305 ms, código 0.687 ms. El harness `bench_rattle` usa un dialecto `#![dialect(Rust)]` no demostrado con GEMV escalar.

## Requisitos de hardware

- GPU objetivo: 1x RTX 3090 24 GB (`sm_86`).
- CPU objetivo: x86-64 Linux con AVX-512 (Ryzen 9 7900X en las mediciones).
- RAM del host: 61 GiB.
- VRAM estimada para inferencia: no disponible de forma explícita; la pila de referencia 35B-A3B en `IQ4_XS` + `DFlash2 int8` está dimensionada para 24 GB.
- GPU recomendadas: RTX 3090 (objetivo declarado); otras GPU `sm_86` o superiores no se mencionan.
- Cabe en GPU de consumo: sí, en RTX 3090 24 GB.
- Opciones de despliegue: motor propio `musubi-rattle` con backend CUDA `sm_86` y crates Rust; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de decodificación 539.33 tok/s en Hard-20; prefill 6,635 tok/s (16K) y 4,759 tok/s (350K); DRAM 969.91 GB/s.

## Comparativa con modelos similares

No se han publicado resultados de benchmarks frente a motores de inferencia alternativos (llama.cpp, vLLM, TensorRT-LLM) en la información disponible. La model card solo compara Rattle con C++ y Rust en microbenchmarks de compilación y kernels, no frente a otros motores de serving.

| Motor | Plano GPU | Verificación formal | Licencia | Disponibilidad |
|---|---|---|---|---|
| `musubi-rattle` | CUDA `sm_86` | Rattle + AnTT (0 axiomas salvo 6 `extern "C"`) | Apache-2.0 | Repo HF 0.0 GB, 0 descargas |
| llama.cpp | CUDA/Metal/CPU | no | MIT | Ampliamente disponible |
| vLLM | CUDA | no | Apache-2.0 | Ampliamente disponible |

## Limitaciones y advertencias

- Dirigido exclusivamente a x86-64 Linux con CPU AVX-512 y GPU CUDA `sm_86` opcional; no hay soporte declarado para ARM, macOS ni GPU AMD.
- Rattle es un "research preview" Apache-2.0 sin mantenimiento; bajo axiomas foráneos, los veredictos cubren solo MIR y no los bytes emitidos, y prohíben `asm fn` y callbacks `extern "C" fn`.
- La verificación formal no sustituye a una auditoría de seguridad externa, según la propia model card.
- El repositorio de Hugging Face tiene 0.0 GB, 0 descargas y 0 likes; la model card indica que no debe subirse hasta aprobación del coordinador tras verificación cruzada final, por lo que su estado de publicación es dudoso.
- El harness `bench_rattle` usa un dialecto no demostrado y GEMV escalar, por lo que sus cifras de Q8_0 GEMV (4.85 GB/s) no son representativas del rendimiento con SIMD.
- Idiomas soportados: no disponible.
- Sesgos conocidos y riesgo de alucinación: no disponibles (el proyecto es un motor, no un modelo entrenado).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el proyecto declara no copiar código BSL 1.1 de `seppia`.

## Enlaces

- Hugging Face: https://huggingface.co/nexuslink/musubi-rattle
- Repositorio fuente (objetivo borrador): https://github.com/nexuslinkproductions/musubi-rattle
- Licencia: Apache-2.0
