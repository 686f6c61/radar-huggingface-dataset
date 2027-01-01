# wOvANAI/GigaEdge-Enhance-GGUF

## Resumen

GigaEdge-Enhance-GGUF es un repositorio de conversiones a formato GGUF del modelo de mejora de voz ai-sage/GigaEdge-Enhance, publicado por el usuario wOvANAI. Su proposito es permitir la inferencia de la familia nativa `gigaedge_enhance` dentro de audio.cpp usando unicamente ggml, sin necesidad de ONNX Runtime ni TFLite en tiempo de ejecucion, lo que simplifica el despliegue en entornos limitados.

El paquete incluye tres checkpoints en F32 (`quality48`, `hybrid48` y `fast8`) orientados a supresion de ruido y mejora de voz en tarea audio-to-audio, con tasas de muestreo de 48 kHz (los dos primeros) y 8 kHz (`fast8`). Ademas, se distribuye un motor opcional RKNN en FP16 para la NPU del Rockchip RK3588, pensado para aceleracion en dispositivos embebidos.

El modelo es relevante ahora por su enfoque en streaming, su licencia MIT y su portabilidad entre CPU, CUDA, HIP y Vulkan (excepto `fast8`, limitado a CPU). El tamano de pesos indicado por metadatos del Hub es de 345,730 parametros y el repositorio ocupa 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red discriminativa de mascara compleja cIRM (quality48) y mascara discriminativa con generador residual (hybrid48); modelo empaquetado en grafo ggml con conversion desde ONNX. Arquitectura interna detallada no disponible |
| Parametros totales | 345.730 (metadatos de pesos completos del Hub) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No aplica (audio-to-audio sin contexto textual) |
| Tipos de cuantizacion | F32 para los GGUF; FP16 no cuantizado para el motor RKNN del RK3588 |
| Idiomas soportados | No disponibles (tarea independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | GGUF (`gigaedge-enhance-quality48-f32.gguf`, `gigaedge-enhance-hybrid48-f32.gguf`, `gigaedge-enhance-fast8-f32.gguf`) y RKNN (`rk3588/gigaedge-enhance-quality48-rk3588-f16.rknn`) |

Especificaciones adicionales por fichero:

| Fichero | Checkpoint | Entrada | Salida | Notas |
|---|---|---|---|---|
| `gigaedge-enhance-quality48-f32.gguf` | `quality48` | 48 kHz | 48 kHz | Modelo discriminativo F32 con mascara cIRM compleja comprimida |
| `gigaedge-enhance-hybrid48-f32.gguf` | `hybrid48` | 48 kHz | 48 kHz | Mascara discriminativa F32 mas generador residual |
| `gigaedge-enhance-fast8-f32.gguf` | `fast8` | 8 kHz | 8 kHz | Pesos F32 de cuantizados con Q/DQ y metadatos LSTM uint8 dinamicos |
| `rk3588/gigaedge-enhance-quality48-rk3588-f16.rknn` | `quality48` | 48 kHz | 48 kHz | Motor NPU RK3588 opcional (`fb_model` + `blender`); prefijo mel/SNR/film permanece en CPU |

## Arquitectura y entrenamiento

Los checkpoints de GigaEdge-Enhance se basan en estimacion de mascara espectral discriminativa. `quality48` produce una mascara cIRM compleja comprimida, mientras que `hybrid48` combina una mascara discriminativa con un generador residual. Los grafos se exportan originalmente como ONNX y se convierten a GGUF mediante `tools/gguf/gigaedge_enhance_convert.py`, incrustando en cada fichero su `config.json` sidecar y la especificacion de modelo schema-v1.

La inferencia en audio.cpp acepta audio mono o multicanal a cualquier tasa de muestreo: promedia canales y remuestrea a la tasa del modelo. La salida es mono a la tasa del modelo y se recorta a la duracion de la entrada. `fast8` mantiene `skip_zeroed_chunks=true` y aplica su mascara descomprimida como magnitud acotada a uno, con cuantizacion de activaciones equivalente a enteros y metadatos LSTM uint8 dinamicos; su grafo nativo usa operaciones personalizadas de CPU. Los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Mejora de voz audio-to-audio en 48 kHz (`quality48` y `hybrid48`) y en 8 kHz (`fast8`).
- Supresion de ruido mediante mascaras complejas cIRM o mascaras discriminativas con generador residual.
- Procesamiento incremental en modo streaming mediante `--mode streaming`.
- Entrada mono o multicanal a cualquier tasa de muestreo, con remuestreo interno y salida mono recortada a la duracion de entrada.
- Inferencia con solo ggml en audio.cpp, sin ONNX Runtime ni TFLite en runtime.
- Aceleracion por backend: CPU, CUDA, HIP y Vulkan para `quality48`/`hybrid48`; `fast8` solo CPU por sus operaciones nativas de cuantizacion.
- Aceleracion opcional en NPU RK3588 en FP16 no cuantizado para el sufijo `fb_model` y `blender` de `quality48`, manteniendo el prefijo mel/SNR/Fourier/film en CPU.
- Salida en WAV F32 mediante `--out-format float32`.

## Casos de uso

- Mejora de grabaciones de voz en 48 kHz: aplicar `quality48` a ficheros WAV ruidosos para obtener voz limpia con mascara cIRM compleja, usando `audiocpp_cli --task s2s --family gigaedge_enhance`.
- Supresion de ruido en tiempo real: usar `--mode streaming` con `quality48` o `hybrid48` para procesar audio incrementalmente en llamadas o captura de microfono.
- Restauracion de audio de baja tasa: procesar grabaciones telefonicas o de voz a 8 kHz con `fast8`, adecuado cuando el ancho de banda es limitado y se prioriza coste computacional.
- Despliegue en dispositivos embebidos Rockchip RK3588: ejecutar el sufijo `fb_model` y `blender` en la NPU con el fichero `.rknn` en FP16, dejando el prefijo mel/SNR/film en CPU para preservar precision.
- Integracion en pipelines de audio con backend GPU: usar `quality48` o `hybrid48` en CUDA, HIP o Vulkan cuando se procesan lotes de audio en servidores con GPU.
- Preprocesado para sistemas ASR: limpiar audio ruidoso antes de enviarlo a un motor de reconocimiento de voz, reduciendo errores por ruido de fondo.
- Validacion reproducible en CPU: ejecutar `fast8` en CPU para pruebas con tolerancia documentada frente a la referencia AVX2 de ONNX Runtime (max |Δ| aproximado de 0,01 en el fixture sintetico).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unico dato cuantitativo proporcionado: `fast8` coincide con la referencia x86 AVX2 de ONNX Runtime dentro de una tolerancia documentada, con max |Δ| aproximado de 0,01 sobre el fixture sintetico. La paridad del motor RKNN frente a la referencia fp32 es basada en tolerancias porque los estados recurrentes cruzan la NPU en fp16.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 0,1 GB y los pesos F32 suman 345.730 parametros, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no se especifican modelos concretos; `quality48` y `hybrid48` estan validados en CPU, CUDA, HIP y Vulkan.
- Compatibilidad con GPU de consumo: no disponible; al ser un modelo de tamano muy reducido, cabe previsiblemente en cualquier GPU de consumo con soporte CUDA o Vulkan, aunque no hay datos de validacion publicados.
- `fast8`: solo CPU, por el uso de operaciones personalizadas nativas de cuantizacion Q/DQ round-half-even y LSTM dinamico.
- NPU: Rockchip RK3588 con compilacion de audio.cpp con `ENGINE_ENABLE_RKNN` para el sufijo `.rknn` en FP16.
- Opciones de despliegue: audio.cpp (`audiocpp_cli --task s2s --family gigaedge_enhance`), con backends cpu, cuda, hip y vulkan; seleccion de modo streaming e input/output mediante opciones de CLI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio paquete se compara internamente entre sus tres checkpoints:

| Checkpoint | Tasa | Tipo de modelo | Backends | Licencia |
|---|---|---|---|---|
| `quality48` | 48 kHz | Mascara cIRM compleja F32 | CPU, CUDA, HIP, Vulkan; RKNN opcional | MIT |
| `hybrid48` | 48 kHz | Mascara discriminativa + generador residual F32 | CPU, CUDA, HIP, Vulkan | MIT |
| `fast8` | 8 kHz | Pesos F32 de cuantizados con Q/DQ y LSTM uint8 | Solo CPU | MIT |

## Limitaciones y advertencias

- Los datos de entrenamiento, composicion del dataset y posible uso de RLHF/DPO no estan disponibles, lo que limita la evaluacion de sesgos.
- No se han publicado benchmarks ni metricas de calidad objetivas (PESQ, STOI, SNR) en la informacion disponible.
- `fast8` solo funciona en CPU por sus operaciones personalizadas de cuantizacion; no es portable a backends GPU.
- La seleccion explicita del motor RKNN requiere una compilacion con `ENGINE_ENABLE_RKNN`; sin ella, falla de forma explicita.
- La paridad del motor RKNN frente a la referencia fp32 es basada en tolerancias, ya que los estados recurrentes cruzan la NPU en fp16.
- La salida es siempre mono y a la tasa del modelo, recortada a la duracion de la entrada; no preserva multicanal.
- `fast8` aplica la mascara descomprimida como magnitud acotada a uno y omite procesamiento de chunks en cero (`skip_zeroed_chunks=true`).
- Licencia MIT: permite uso comercial con atribucion y aviso de licencia; no se documentan restricciones adicionales.
- Riesgo de alucinacion no aplicable a una tarea audio-to-audio, pero si hay riesgo de artefactos o distorsion en condiciones de ruido no vistas durante el entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wOvANAI/GigaEdge-Enhance-GGUF
- Modelo original: https://huggingface.co/ai-sage/GigaEdge-Enhance
- Licencia: https://huggingface.co/wOvANAI/GigaEdge-Enhance-GGUF/blob/main/LICENSE.txt
- Script de conversion GGUF: `tools/gguf/gigaedge_enhance_convert.py` (en el proyecto audio.cpp)
- Script de preparacion RKNN: `tools/rknn/prepare_gigaedge_enhance_rknn.py` (en el proyecto audio.cpp)
- Documentacion de audio.cpp GigaEdge Enhance: referenciada en la model card del autor, sin URL explicita en la informacion proporcionada.
