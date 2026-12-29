# xThr45hx/Tensor_G4-NPU-kernels

## Resumen
Tensor_G4-NPU-kernels es un repositorio de programas NPU compilados por xThr45hx que permiten ejecutar el modelo LFM2.5-8B-A1B (un transformer MoE de 8.000 millones de parametros totales y 1.000 millones activos) sobre la NPU del SoC Google Tensor G4, integrado en los smartphones Pixel 9. No contiene pesos del modelo: los programas fueron compilados con pesos placeholder y el backend `ggml-g4npu` de llama.cpp empaqueta los pesos reales desde un GGUF en tiempo de carga. El repositorio ocupa aproximadamente 0,2 GB y esta pensado para inferencia on-device con cuantizacion int4.

El interes radica en que, segun la informacion del autor, un telefono Pixel 9 Pro XL alcanza una decodificacion de 12,2 a 12,5 tokens por segundo y un procesamiento de prompt de 105,7 a 113,4 tokens por segundo con el paquete `g4npu-kernels16`. En modo sin root el rendimiento baja a 6,3-8,4 tokens por segundo y necesita unos 6,5 GB de memoria libre. Estas cifras, verificadas el 21 de diciembre de 2026, corresponden a una prueba reducida con tres prompts y no a un benchmark formal.

La relevancia inmediata reside en que demuestra un flujo completo de inferencia de un modelo MoE de 8B en una NPU movil mediante llama.cpp y GGUF, algo poco habitual en hardware de Google Tensor. Presenta restricciones fuertes: solo funciona en Tensor G4, requiere `--no-repack`, cache KV en `q8_0` para la atencion en NPU y la licencia `tensor-g4-npu-programs` no es estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Programas NPU compilados para Google Tensor G4; modelo objetivo LFM2.5-8B-A1B (transformer MoE) |
| Parametros totales | 8B (modelo objetivo LFM2.5-8B-A1B); el repo no incluye pesos |
| Parametros activos | 1B (modelo objetivo, sufijo A1B) |
| Longitud de contexto | Hasta 128.000 tokens segun la orden de ejemplo (`-c 128000`); programas de atencion para 1.024, 4.096 y 16.384 posiciones cacheadas |
| Tipos de cuantizacion | int4 (matmul i4), bf16 en programas `f32_*`; cache KV `q8_0` obligatoria para atencion NPU; programas experimentales de 8, 4, 2 y 1 bit en `no_compiler/` |
| Idiomas soportados | no disponible |
| Licencia | `other` / `tensor-g4-npu-programs` |
| Formato de pesos | Programas propietarios `.dgc0`, metadatos `.lay`, `manifest.txt`; modelo asociado en GGUF |

## Arquitectura y entrenamiento
El repositorio no contiene un modelo entrenado por el autor, sino kernels y programas compilados con el SDK de Tensor de Google a partir de grafos generados para este proyecto. Los programas cubren las operaciones concretas del modelo LFM2.5-8B-A1B: multiplicaciones de matrices int4 con forma `N x K` (16 filas por llamada en `g4npu_kernels16/`), una especializacion MoE `fx_expert` que ejecuta en una sola llamada compuerta y proyeccion hacia arriba, activacion SwiGLU, rotacion de Hadamard y proyeccion hacia abajo, y kernels de atencion `af_B*` y `af16_T16_B*` para 1, 16 tokens de prompt y ventanas de 1.024, 4.096 y 16.384 posiciones. La cabeza de vocabulario de 128.000 tokens se reparte en 16 rebanadas `i4_8000x2048`.

La escala por tensor es 1 dentro del kernel y las escalas reales por fila, junto con la rotacion de Hadamard, se aplican en el host; el vector de signos de la rotacion de expertos se guarda en `lfm2moe_d1.bin`. El paquete `no_compiler/` incluye 23 programas pequenos de 8, 4, 2 y 1 bit generados sin compilador, con su generador y una herramienta para cargar pesos propios. No se publica informacion sobre datos de entrenamiento, ajuste por RLHF/DPO ni innovaciones del modelo base, porque no forma parte de este repositorio.

## Capacidades
- Generacion de texto mediante llama.cpp y llama-server con plantilla Jinja (`--jinja`).
- Ejecucion de un modelo MoE de 8B con 1B de parametros activos en la NPU de Tensor G4.
- Matmul int4 y bf16 acelerado en NPU, con escalas por fila y rotacion de Hadamard aplicadas en host.
- Atencion en NPU con cache KV cuantizada en `q8_0`, incluyendo prompts de hasta 16 tokens en una llamada.
- Ejecucion de las matrices grandes de modelos ONNX convencionales sin compilador, segun `g4/backends`.
- Soporte de contexto largo configurable en la llamada de ejemplo hasta 128.000 tokens (sin confirmar rendimiento a esa longitud).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento para este paquete. Los idiomas soportados no se indican en la model card.

## Casos de uso
- Asistentes locales en Pixel 9: ejecutar un modelo de 8B con contexto largo directamente en el telefono sin conexion, aprovechando la NPU para reducir el consumo frente a GPU o CPU.
- Prototipado de inferencia movil: validar el backend `ggml-g4npu` y el formato GGUF en un dispositivo concreto antes de llevarlo a producto.
- Investigacion en cuantizacion int4: analizar el impacto de escalas por fila y rotacion de Hadamard en la calidad y velocidad de un MoE en NPU.
- Aplicaciones privadas con datos sensibles: mantener el procesamiento en el dispositivo, sin enviar prompts a servidores externos.
- Pruebas de atencion con contexto largo en movil: usar los kernels `af_B*` para ventanas de 1.024, 4.096 y 16.384 posiciones en tareas de resumen o busqueda local.
- Despliegue de matrices ONNX en NPU: ejecutar operaciones pesadas de modelos ONNX sobre Tensor G4 mediante la ruta `g4/backends` sin necesidad de compilador.
- Evaluacion de agentes conversacionales cortos: medir velocidad de decodificacion (12,2-12,5 tok/s) y de prompt (105,7-113,4 tok/s) en un telefono real para decidir si sirve como backend local.

## Benchmarks y rendimiento
La model card no presenta benchmarks formales; solo una prueba cualitativa con tres prompts el 21 de diciembre de 2026, ejecutada con `g4npu_kernels16`:

| GGUF | Decode (tok/s) | Prompt (tok/s) | Respuestas correctas |
|---|---|---|---|
| `g4npu-stock` (recomendado) | 12,2-12,5 | 105,7-113,4 | 3 de 3 |
| `g4npu-thinkswitch3` | 12,4-12,5 | 113,5-125,7 | 1 de 3 |

Segun el autor, estas cifras excluyen el primer prompt, cuya respuesta fue de pocos tokens, y no constituyen un benchmark. En modo sin root se menciona un rango de 6,3-8,4 tok/s. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Dispositivo: Pixel 9 o Pixel 9 Pro XL con SoC Google Tensor G4. No funciona en Tensor G6.
- Memoria: alrededor de 6,5 GB libres en modo sin root para el flujo experimental de LFM2.5.
- Verificacion: realizada solo en un Pixel 9 Pro XL el 21 de diciembre de 2026 con `g4npu_kernels16`.
- Tamanos: `g4npu_kernels16/` ocupa 49 MB; el set anterior `g4npu_kernels/` 140 MB; `no_compiler/` 7 MB; repo completo aproximadamente 0,2 GB.
- Despliegue: llama.cpp compilado con el backend `ggml-g4npu` (`g4/backends/ggml/wire_g4npu.sh`) y llama-server. Flags obligatorios: `--no-repack`, `-ctk q8_0 -ctv q8_0` para atencion NPU.
- Variables de entorno relevantes: `G4NPU_KERNELS`, `G4NPU_EXPERTS=rot`, `G4_WL_TPU=6`, `G4_WL_MEM=6`.
- Latencia y throughput: 12,2-12,5 tok/s en decodificacion y 105,7-113,4 tok/s en prompt con `g4npu-stock` en modo con root; 6,3-8,4 tok/s en modo sin root.
- No se describen opciones para vLLM, TGI ni Ollama en la informacion disponible.

## Comparativa con modelos similares
No aparece en la informacion una comparativa frente a otros repositorios de kernels NPU ni frente a otros backends moviles. La unica referencia cruzada es el repositorio hermano Tensor_G6-NPU-kernels, orientado a otro SoC.

| Proyecto | Hardware objetivo | Modelo asociado | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tensor_G4-NPU-kernels | Google Tensor G4 (Pixel 9) | LFM2.5-8B-A1B | tensor-g4-npu-programs | Hugging Face, 143 descargas |
| Tensor_G6-NPU-kernels | Google Tensor G6 | no disponible | no disponible | Hugging Face (enlazado) |

## Limitaciones y advertencias
- No contiene pesos del modelo: hay que descargar el GGUF desde `xThr45hx/LFM2.5-8B-A1B-Tensor_G4`, concretamente la variante `g4npu-stock`.
- Las formas de los programas son especificas de LFM2.5-8B-A1B; no son reutilizables con otros modelos sin recompilacion.
- Compatible solo con Tensor G4: los programas no se ejecutan en Tensor G6.
- Probado unicamente en un Pixel 9 Pro XL; el resto de dispositivos Pixel 9 no esta verificado.
- Requiere `--no-repack` y cache KV en `q8_0`; ademas, el desplazamiento de contexto (context shift) no se refleja en la copia KV de la NPU y debe desactivarse.
- El paquete `g4npu-thinkswitch3` obtuvo 1 de 3 respuestas correctas frente a 3 de 3 de `g4npu-stock`; no es aconsejable para uso general.
- El modo sin root es experimental, con menor velocidad (6,3-8,4 tok/s) y unos 6,5 GB de memoria libre necesarios.
- La licencia `tensor-g4-npu-programs` es propietaria y distinta de las licencias abiertas habituales; el SDK de Tensor de Google no se redistribuye y debe revisarse el NOTICE antes de cualquier uso comercial.
- No se especifican idiomas soportados, sesgos conocidos ni evaluaciones de alucinacion para este repositorio.

## Enlaces
- Hugging Face del repositorio: https://huggingface.co/xThr45hx/Tensor_G4-NPU-kernels
- Modelo asociado: https://huggingface.co/xThr45hx/LFM2.5-8B-A1B-Tensor_G4
- Repositorio del runtime y backend: https://github.com/xThr45hx-npu/pixel-tensor-npu
- Carpeta `g4/` del backend: https://github.com/xThr45hx-npu/pixel-tensor-npu/tree/main/g4
- Instrucciones sin root: https://github.com/xThr45hx-npu/pixel-tensor-npu/blob/main/g4/README.md#without-root-android-tensor-g3-and-g4
- Backends para ONNX: https://github.com/xThr45hx-npu/pixel-tensor-npu/tree/main/g4/backends
- Licencia (NOTICE): https://github.com/xThr45hx-npu/pixel-tensor-npu/blob/main/NOTICE
- Carpeta `no_compiler/`: https://huggingface.co/xThr45hx/Tensor_G4-NPU-kernels/tree/main/no_compiler
- Repositorio hermano Tensor G6: https://huggingface.co/xThr45hx/Tensor_G6-NPU-kernels
