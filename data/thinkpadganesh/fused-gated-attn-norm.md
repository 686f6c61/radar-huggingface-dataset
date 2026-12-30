# thinkpadganesh/fused-gated-attn-norm

## Resumen

`fused-gated-attn-norm` es un kernel escrito en Triton puro para la atención con compuerta (gated attention) de la familia Qwen3.5, desarrollado por el usuario thinkpadganesh y publicado como artefacto de la librería `kernels` de Hugging Face. No es un modelo de lenguaje: es una pieza de infraestructura que acelera el cálculo de la normalización y la compuerta acopladas a la atención, tanto en inferencia como en entrenamiento.

El proyecto cubre tres modos de ejecución: inferencia (`Mode.INFERENCE`), entrenamiento con backward fusionado en Triton (`Mode.TRAINING`) e integración con `torch.compile` mediante `torch.library.custom_op` con `fullgraph=True` (`Mode.TORCH_COMPILE`). Según el autor, fue construido y verificado con la herramienta kernel-factory y se valida frente a una referencia exacta en PyTorch en `float32`, `float16` y `bfloat16`, cubriendo forward, backward y compilación completa del grafo.

El interés radica en que los kernels fusionados reducen el tráfico de memoria en operaciones elementwise alrededor de la atención, un cuello de botella habitual en modelos de contexto largo. El autor reporta en una NVIDIA L4 (bfloat16, con vaciado de L2 de 256 MB) aceleraciones de 8,9x en inferencia (0,225 ms, 223,5 GB/s, el 74,5 % del pico de la L4), 9,0x en modo compilado y 10,5x en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernel Triton puro (no es un modelo de red neuronal) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica; opera en float32, float16 y bfloat16) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | no disponible (no incluye pesos; es codigo de kernel) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de una implementación de kernel en Triton para la operación de gated attention normalization de Qwen3.5. El kernel fusiona en una o pocas pasadas la normalización y la compuerta asociadas a la atención, evitando escrituras y lecturas intermedias en HBM. Se ofrece una versión de backward fusionado para entrenamiento, lo que permite usar la misma ruta en el cómputo hacia atrás sin recurrir a primitivas separadas.

La implementación expone una ruta compatible con `torch.compile` mediante `torch.library.custom_op` con `fullgraph=True`, lo que facilita su captura dentro de grafos completos sin romper la compilación. La verificación se realiza contra la referencia exacta de PyTorch en `float32`, `float16` y `bfloat16`, en forward, backward y `torch.compile(fullgraph=True)`. No se dispone de información sobre los datos de entrenamiento (no aplica) ni sobre técnicas de alineamiento como RLHF o DPO.

## Capacidades

- Cálculo de gated attention normalization en Triton puro, sin dependencias de kernels CUDA escritos a mano.
- Modo inferencia (`Mode.INFERENCE`) optimizado para el pase hacia adelante.
- Modo entrenamiento (`Mode.TRAINING`) con backward fusionado en Triton.
- Modo compilado (`Mode.TORCH_COMPILE`) mediante `torch.library.custom_op` con `fullgraph=True`.
- Compatibilidad de precisión con `float32`, `float16` y `bfloat16`.
- Verificación funcional frente a una referencia PyTorch exacta.
- No incluye capacidades de generación de texto, visión, tool calling, agentes ni multilingüismo, por no ser un modelo de lenguaje.

## Casos de uso

- Aceleración de inferencia de modelos Qwen3.5: sustituir la implementación de referencia de gated attention norm por el kernel fusionado para reducir el tráfico de memoria por capa, con una mejora reportada de 8,9x en L4.
- Entrenamiento y ajuste fino: emplear el backward fusionado en `Mode.TRAINING` para evitar materializar tensores intermedios de normalización y compuerta, con 10,5x reportado en L4.
- Integración en grafos `torch.compile`: registrar el kernel como `custom_op` para mantener `fullgraph=True` en modelos compilados sin caer a eager.
- Servido en producción con GPUs de gama de entrada: el kernel permite aprovechar el ancho de banda de una L4 (74,5 % del pico reportado) en lugar de quedar limitado por operaciones elementwise no fusionadas.
- Investigación en eficiencia de kernels: servir como referencia de implementación Triton de tres modos con verificación numérica frente a PyTorch.
- Evaluación de fusiones en contextos largos: al reducir el tráfico de memoria por token, el kernel es útil en experimentos con secuencias largas donde la normalización y la compuerta dominan el coste.

## Benchmarks y rendimiento

Datos reportados por el autor en NVIDIA L4, `bfloat16`, con vaciado de L2 de 256 MB en HBM fría:

| Metrica | Valor |
|---|---|
| Aceleracion en inferencia | 8,9x (0,225 ms, 223,5 GB/s, 74,5 % del pico de L4) |
| Aceleracion en modo compilado | 9,0x |
| Aceleracion en entrenamiento | 10,5x |
| Verificacion numerica | Correcta frente a referencia PyTorch en float32, float16 y bfloat16 (forward, backward y torch.compile con fullgraph=True) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, por no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- GPU con soporte Triton y CUDA; el benchmark publicado se realizó en una NVIDIA L4.
- VRAM estimada: no disponible; depende del tamaño de lote y de la secuencia del modelo que use el kernel.
- GPU recomendadas: no disponibles; el único dato empírico es la L4. El rendimiento reportado se expresa como porcentaje del pico de ancho de banda de esa GPU.
- Cabe en GPU de consumo: no disponible (no se han publicado medidas en RTX 4090, 3090 u otras).
- Opciones de despliegue: con PyTorch y Triton; integrable vía `torch.library.custom_op` en flujos con `torch.compile`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,225 ms por llamada en inferencia sobre L4; throughput no disponible.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada alternativas comparables de kernels de gated attention norm con datos de rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- La licencia no está especificada en la información disponible, lo que impide confirmar si el uso comercial está permitido.
- Solo se han publicado mediciones en una NVIDIA L4 con `bfloat16` y un vaciado de L2 de 256 MB; no hay datos en A100, H100 ni GPUs de consumo.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento ni versiones estables publicadas.
- Es un kernel de bajo nivel: cualquier cambio en la formulación de la gated attention de Qwen3.5 puede invalidar la verificación numérica.
- No se documentan sesgos ni riesgo de alucinación porque no es un modelo generativo; los riesgos son de corrección numérica y de compatibilidad con versiones de Triton, PyTorch y CUDA.
- No se especifican versiones mínimas de Triton, PyTorch ni CUDA soportadas.

## Enlaces

- Hugging Face: https://huggingface.co/thinkpadganesh/fused-gated-attn-norm
- Repositorio kernel-factory: https://github.com/gan3sh500/kernel-factory
