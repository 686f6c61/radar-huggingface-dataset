# thinkpadganesh/fused-softcap-attention

## Resumen

`fused-softcap-attention` es un kernel de atencion escrito en Triton puro, publicado por el usuario `thinkpadganesh` en Hugging Face bajo la libreria `kernels`. No es un modelo de lenguaje: es un componente de bajo nivel que implementa la atencion con *softcapping* (truncado suave de los logits de atencion) que utilizan las familias Gemma-2, Gemma-3 y Gemma-4 de Google. Su proposito es acelerar tanto la inferencia como el entrenamiento de esos modelos sustituyendo la implementacion de referencia en PyTorch por un kernel fusionado ejecutado en GPU.

El proyecto se construye y verifica con la herramienta `kernel-factory`, un framework del mismo autor para generar kernels. Soporta tres modos de ejecucion: inferencia, entrenamiento con backward pass fusionado en Triton y compilacion via `torch.library.custom_op` con `fullgraph=True`. Segun la model card, en una NVIDIA L4 con `bfloat16` alcanza 0.995 ms y 34.5 TFLOP/s en inferencia (39.2x frente a la referencia) para una secuencia de longitud 2048 y dimension de cabeza 128.

Su relevancia es acotada pero practica: quien ejecute o ajuste modelos Gemma en produccion puede beneficiarse del kernel, aunque el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada ni documentacion sobre compatibilidad fuera de las pruebas citadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernel de atencion en Triton (no es un modelo de lenguaje) |
| Parametros totales | no disponible (kernel, sin pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (probado a L=2048 en el benchmark) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | no disponible (se distribuye como codigo de kernel, libreria `kernels`) |

## Arquitectura y entrenamiento

Se trata de un kernel fusionado de atencion con *softcapping*, la tecnica empleada por Gemma-2 en adelante para limitar los logits de atencion mediante `cap * tanh(score / cap)` antes del softmax. El kernel esta implementado en Triton puro y expone tres modos: `Mode.INFERENCE`, que ejecuta solo el forward; `Mode.TRAINING`, que incluye un backward pass fusionado tambien en Triton; y `Mode.TORCH_COMPILE`, que expone la operacion como `torch.library.custom_op` compatible con `torch.compile(fullgraph=True)`.

La model card indica que el kernel se ha verificado frente a una referencia exacta en PyTorch en `float32`, `float16` y `bfloat16`, cubriendo forward, backward y compilacion con `fullgraph=True`. La generacion y el proceso de verificacion se realizan mediante `kernel-factory`. No se documentan detalles sobre el esquema de fusion (tamano de bloque, uso de memoria compartida, pipeline de carga) ni sobre los modelos exactos contra los que se ha validado, mas alla de la mencion generica a Gemma-4, Gemma-3 y Gemma-2.

## Capacidades

- Forward de atencion con softcapping para inferencia en GPU.
- Backward pass fusionado en Triton para entrenamiento.
- Integracion con `torch.compile` mediante `torch.library.custom_op` y `fullgraph=True`.
- Soporte de precision `float32`, `float16` y `bfloat16` en forward y backward.
- Compatibilidad declarada con las arquitecturas Gemma-2, Gemma-3 y Gemma-4.
- No es un modelo generativo: no tiene capacidad de texto, codigo, vision, tool calling, agentes ni multilingue.

## Casos de uso

- Acelerar la inferencia de modelos Gemma en produccion: el kernel sustituye la atencion estandar de PyTorch en los modelos Gemma-2/3/4, con una mejora declarada de 39.2x sobre la referencia en NVIDIA L4 a L=2048 y D=128.
- Ajuste fino de modelos Gemma: el modo `Mode.TRAINING` proporciona un backward fusionado que reduce el coste de memoria y tiempo del paso de atencion durante el entrenamiento.
- Integracion en pipelines con `torch.compile`: el modo `Mode.TORCH_COMPILE` registra la operacion como custom op compatible con grafos completos, lo que permite compilar el modelo entero sin rupturas de grafo.
- Experimentacion con arquitecturas de atencion modificadas: al ser codigo Triton abierto, sirve como base para implementar variantes de softcapping u otras funciones de truncado de logits.
- Evaluacion de rendimiento en GPUs de gama profesional: el benchmark publicado en L4 (0.995 ms, 34.5 TFLOP/s) permite estimar el rendimiento en GPUs de perfil similar antes de desplegar en produccion.
- Uso como referencia de implementacion: el codigo puede servir a desarrolladores que necesiten contrastar su propia implementacion de atencion con softcapping frente a una version verificada numericamente en tres precisions.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre NVIDIA L4, `bfloat16`, con *Cold-HBM* y 256 MB de L2 flush, a L=2048 y D=128:

| Metrica | Resultado | Aceleracion frente a referencia |
|---|---|---|
| Inferencia (`Mode.INFERENCE`) | 0.995 ms, 34.5 TFLOP/s | 39.2x |
| Compilacion (`Mode.TORCH_COMPILE`) | 0.881 ms | 44.3x |
| Entrenamiento (`Mode.TRAINING`) | no disponible | 18.9x |

No se han publicado resultados de benchmarks adicionales (por ejemplo, frente a FlashAttention o a implementaciones de otras librerias) en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA con soporte de Triton y `bfloat16`. El benchmark se ha ejecutado en una NVIDIA L4.
- VRAM estimada para inferencia: no disponible; depende del modelo Gemma sobre el que se integre el kernel, no del kernel en si.
- No cabe en CPU ni en Apple Silicon: es un kernel CUDA/Triton.
- Opciones de despliegue: integracion directa en PyTorch como libreria `kernels`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput declarados: 0.995 ms y 34.5 TFLOP/s en L4 para inferencia a L=2048 y D=128 en `bfloat16`; el resto de configuraciones no disponibles.

## Comparativa con modelos similares

| Kernel | Implementacion | Licencia | Modos soportados | Benchmark publicado |
|---|---|---|---|---|
| `thinkpadganesh/fused-softcap-attention` | Triton puro | no disponible | inferencia, entrenamiento, `torch.compile` | L4, `bfloat16`: 39.2x infer, 44.3x compile, 18.9x train |
| FlashAttention (Dao et al.) | CUDA | BSD-3-Clause | inferencia y entrenamiento | no disponible en esta ficha |
| PyTorch SDPA | C++/CUDA | BSD-3-Clause | inferencia, entrenamiento, `torch.compile` | referencia base |
| `kernels-community` (varios) | Triton/CUDA | variable | variable | no disponible |

La comparativa es directa solo en cuanto a funcion: los tres implementan atencion, pero solo el kernel evaluado aplica el *softcapping* especifico de Gemma. No se dispone de datos que permitan comparar su rendimiento con FlashAttention o con la implementacion `scaled_dot_product_attention` de PyTorch con softcapping.

## Limitaciones y advertencias

- Propietario sin licencia declarada: la ausencia de licencia impide conocer las condiciones de uso comercial; en la practica equivale a "todos los derechos reservados" hasta que el autor la aclare.
- Sin traccion ni revisiones: 0 descargas y 0 likes en el momento de la consulta; el repositorio se ha creado y actualizado en el mismo minuto, sin historial de mantenimiento.
- Validacion limitada: la unica verificacion citada es frente a una referencia PyTorch en tres precisions; no se documentan pruebas en diferentes arquitecturas de GPU ni en modelos Gemma completos.
- Ambito de aplicacion estrecho: el kernel solo es util en modelos que usen softcapping (familias Gemma). No es un reemplazo general de atencion.
- No es un modelo: cualquier evaluacion basada en benchmarks tipo MMLU, HumanEval u otros no aplica.
- Dependencia de Triton y de la GPU: sin fallback para CPU; el rendimiento puede variar sustancialmente entre L4, A100, H100 y GPUs de consumo.
- Aviso de seguridad: el codigo se ejecuta como kernel nativo en el entorno del usuario; conviene revisar la implementacion antes de integrarla en un entrenamiento o despliegue.

## Enlaces

- [Hugging Face: thinkpadganesh/fused-softcap-attention](https://huggingface.co/thinkpadganesh/fused-softcap-attention)
- [kernel-factory (repositorio del autor)](https://github.com/gan3sh500/kernel-factory)
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
