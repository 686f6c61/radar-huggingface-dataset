# thinkpadganesh/fused-3d-window-attention

## Resumen

Fused 3D Spatio-Temporal Window Attention es un kernel de atencion por ventanas espacio-temporales en 3D implementado en Triton y pensado para los bloques DiT (Diffusion Transformer) de modelos de generacion de video como Wan2.1/2.2, LTX-2.5 y HunyuanVideo. Lo publica el usuario thinkpadganesh bajo el identificador `thinkpadganesh/fused-3d-window-attention`, y se distribuye como repositorio de tipo `kernels` (no como pesos de un modelo generativo) con etiquetas `kernels`, `triton` y `pytorch`.

El problema que resuelve es el coste cuadratico de la atencion completa sobre tensores de video 5D (`batch x frames x heads x alto x ancho`): en lugar de atender todas las posiciones entre si, el kernel particiona el volumen en ventanas 3D (por ejemplo, `w4x4x4` o `w2x4x4`) y fusiona en una sola pasada Triton el calculo de la atencion dentro de cada ventana. Segun los datos de la model card, esto reduce el tiempo de 5.984 ms en eager a 0.595 ms en inferencia (10.1x) en NVIDIA L4 con HBM fria y flush de L2 de 256 MB.

Su relevancia ahora es practica: el autor lo presenta como un kernel con tres modos (inferencia, entrenamiento forward+backward y compatibilidad con `torch.compile(fullgraph=True)`), construido con su herramienta `kernel-factory`. No tiene parametros, contexto, idiomas ni licencia declarados: es una pieza de computo de bajo nivel, no un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernel Triton fusionado de atencion por ventanas 3D espacio-temporales (no es un modelo neuronal) |
| Parametros totales | no disponible (no aplica: no contiene pesos) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (opera sobre tensores 5D de video, no sobre tokens de texto) |
| Tipos de cuantizacion | no disponible; los benchmarks se publican en `bfloat16` |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no aplica; el artefacto es codigo fuente Triton/PyTorch |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado sino un kernel de computo. Su unidad de trabajo es un tensor 5D con forma `batch x frames x heads x alto x ancho` (por ejemplo, `1x16x16x32x32x64` para Wan2.1 o `1x12x16x32x32x128` para LTX-2.5), sobre el que aplica atencion restringida a ventanas 3D de tamano configurable (`w4x4x4`, `w2x4x4`). La implementacion usa Triton para fusionar las operaciones de la atencion dentro de cada ventana y reducir el trafico a memoria frente a una implementacion eager.

El autor declara tres modos de ejecucion: inferencia, entrenamiento con forward y backward, y un camino compatible con `torch.compile(fullgraph=True)`. El kernel se genera con `kernel-factory`, una herramienta del mismo autor (repositorio `gan3sh500/kernel-factory`). No se proporcionan detalles del dataset de entrenamiento, porque no hay entrenamiento implicado, ni de estrategias de alineacion como RLHF o DPO.

## Capacidades

- Atencion espacio-temporal por ventanas 3D sobre tensores de video 5D, con ventanas configurables (`w4x4x4`, `w2x4x4`).
- Modo inferencia optimizado, con fusion de operaciones en un solo kernel Triton.
- Modo entrenamiento con forward y backward fusionados.
- Compatibilidad con `torch.compile(fullgraph=True)` sin grafos rotos.
- Soporte de precision `bfloat16` (datos medidos en la model card).
- Integracion con arquitecturas DiT de generacion de video: Wan2.1/2.2, LTX-2.5 y HunyuanVideo.
- No incluye generacion de texto, razonamiento, codigo, vision por si mismo ni tool calling: es un componente de computo para modelos de video.

## Casos de uso

- Acelerar la inferencia de DiT de video: sustituir la atencion por ventanas en eager por este kernel en modelos tipo Wan2.1/2.2 permite pasar de 5.984 ms a 0.595 ms por llamada en L4 (10.1x), con impacto directo en el tiempo por paso de denoising.
- Ajuste fino de modelos de video: el modo de entrenamiento con forward y backward fusionados da 1.694 ms frente a los 5.984 ms de eager en la carga `wan21_dit_16x32x32_w4x4x4` (8.7x), lo que reduce el coste por iteracion en entrenamientos o LoRA.
- Despliegue con `torch.compile`: el modo `fullgraph=True` (0.597 ms, 10.0x) encaja en pipelines de produccion que ya compilan el grafo completo del DiT, sin romper la captura del grafo.
- Evaluacion de arquitecturas LTX-2.5: con `D128` y ventana `w2x4x4` el kernel pasa de 7.878 ms a 0.855 ms (9.2x), util para probar variantes de dimension de cabeza y ventana en experimentos de investigacion.
- Reduccion de memoria en servidores con VRAM limitada: al particionar la atencion en ventanas 3D se evita materializar la matriz de atencion completa sobre el volumen de video, lo que permite procesar resoluciones o duraciones mayores en la misma GPU.
- Prototipado de nuevos bloques DiT: al ser un kernel Triton independiente y generado con `kernel-factory`, se puede reutilizar como referencia para implementar atencion por ventanas en arquitecturas de video propias.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en NVIDIA L4 con `bfloat16`, HBM fria y flush de L2 de 256 MB:

| Carga de trabajo | Eager | Inferencia | Compile (`fullgraph`) | Entrenamiento (fwd+bwd) |
|---|---:|---:|---:|---:|
| `wan21_dit_16x32x32_w4x4x4` (`1x16x16x32x32x64`) | 5.984 ms | 0.595 ms (10.1x) | 0.597 ms (10.0x) | 1.694 ms (8.7x) |
| `ltx25_dit_16x32x32_w2x4x4_D128` (`1x12x16x32x32x128`) | 7.878 ms | 0.855 ms (9.2x) | 0.856 ms (9.2x) | 2.541 ms (7.1x) |

No se han publicado resultados de benchmarks de calidad de modelo (MMLU, HumanEval, GSM8K u otros) porque el artefacto no es un modelo de lenguaje. Tampoco se proporcionan comparativas frente a otros kernels (por ejemplo, FlashAttention) en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible de forma explicita; el kernel trabaja sobre tensores de video 5D y reduce el materializado de la matriz de atencion completa al operar por ventanas, lo que disminuye el pico de memoria frente a una atencion eager equivalente.
- GPU de referencia en los benchmarks: NVIDIA L4 (arquitectura Ada, 24 GB de VRAM).
- GPU recomendadas: no se publican pruebas en otras tarjetas; por las caracteristicas de Triton se espera compatibilidad con GPUs NVIDIA con soporte de `bfloat16` (Ampere en adelante), pero esto no esta confirmado en la informacion disponible.
- Cabe en GPU de consumo: no hay datos medidos en RTX 4090, RTX 3090 u otras tarjetas consumer; la compatibilidad es plausible pero no verificada en la model card.
- Opciones de despliegue: al ser un kernel Triton/PyTorch, se integra directamente en codigo PyTorch y en pipelines con `torch.compile(fullgraph=True)`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un kernel de atencion de video).
- Latencia y throughput: 0.595 ms por llamada en inferencia para `wan21_dit_16x32x32_w4x4x4` y 0.855 ms para `ltx25_dit_16x32x32_w2x4x4_D128` en L4; throughput no disponible.

## Comparativa con modelos similares

No hay una comparativa publicada frente a otras implementaciones de atencion por ventanas o kernels de atencion de video. Como referencia de categoria:

| Alternativa | Tipo | Datos disponibles | Licencia | Estado |
|---|---|---|---|---|
| Fused 3D Window Attention (este repositorio) | Kernel Triton de atencion 3D por ventanas | 10.1x/9.2x en inferencia sobre L4 | no disponible | Publicado, 0 descargas y 0 likes |
| FlashAttention (referencia generica) | Kernel de atencion densa | no comparado en la model card | no disponible | Ampliamente usado |
| Implementacion eager de PyTorch | Atencion sin fusion | Baseline de los 5.984 ms y 7.878 ms | no aplica | Disponible por defecto |

Los datos de licencia y de rendimiento comparado de las alternativas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican terminos de uso, por lo que no puede asumirse uso comercial sin contactar al autor.
- Solo se ha validado en NVIDIA L4 con `bfloat16`; el comportamiento en otras GPU, en `float16` o `float32`, no esta documentado.
- El repositorio tiene 0 descargas y 0 likes y se creo el 2026-12-29, por lo que no hay evidencia de uso en produccion ni de mantenimiento a largo plazo.
- Solo se cubren tamanos de ventana concretos (`w4x4x4`, `w2x4x4`) y dos cargas de trabajo publicadas; no se documentan errores para ventanas arbitrarias ni para formas de tensor no divisibles.
- Al ser un kernel generado con `kernel-factory`, un cambio en la version de Triton o de PyTorch puede requerir regenerarlo; no se especifican versiones minimas soportadas.
- No se proporcionan muestras de calidad de generacion ni evaluaciones de fidelidad respecto a atencion densa: el speedup es la unica metrica publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thinkpadganesh/fused-3d-window-attention
- Herramienta de generacion de kernels: https://github.com/gan3sh500/kernel-factory
- Perfil del autor: https://huggingface.co/thinkpadganesh
