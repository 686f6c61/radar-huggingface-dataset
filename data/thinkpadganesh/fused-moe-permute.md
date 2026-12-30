# thinkpadganesh/fused-moe-permute

## Resumen

Fused MoE Weighted Unpermute es un kernel Triton de código abierto publicado por el usuario thinkpadganesh bajo el identificador `thinkpadganesh/fused-moe-permute`. No es un modelo de lenguaje, sino un componente de infraestructura de inferencia y entrenamiento para arquitecturas MoE (Mixture of Experts): implementa en un único kernel fusionado el despermutado ponderado de tokens tras el cálculo de los expertos, una operación crítica en modelos como DeepSeek-V3, Qwen3-MoE y gpt-oss.

El kernel está construido con la herramienta kernel-factory y ofrece tres modos de ejecución: inferencia, entrenamiento con paso hacia delante y hacia atrás, y compatibilidad con `torch.compile(fullgraph=True)`. En una GPU NVIDIA L4 con flush de L2 de 256 MB alcanza aceleraciones de hasta 10,7 veces respecto a la implementación eager en configuraciones de DeepSeek-V3, con un 82,0 % de ancho de banda de memoria pico en el modo inferencia.

Su relevancia radica en que el enrutamiento disperso de tokens hacia expertos y su posterior reunión suponen un cuello de botella de memoria en modelos MoE de gran escala; fusionar permute, cálculo ponderado y unpermute elimina lanzamientos de kernel redundantes y reduce el tráfico HBM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernel Triton fusionado (no es un modelo de red neuronal) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible; los benchmarks se ejecutan en `bfloat16` |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | no disponible (paquete de kernel, librería `kernels`) |

## Arquitectura y entrenamiento

Se trata de un kernel escrito en Triton y expuesto como paquete de la librería `kernels` de Hugging Face, orientado a PyTorch. Implementa la operación de weighted unpermute para MoE: dado un conjunto de tokens ya enrutados a expertos, recombina las salidas de cada experto aplicando los pesos de la puerta (gate) y deshaciendo la permutación original. El kernel soporta tres modos compilados (`Inference`, `Training fwd+bwd` y `torch.compile(fullgraph=True)`), lo que permite usarlo tanto en despliegue como en ciclos de entrenamiento con gradientes.

No hay datos sobre entrenamiento porque no es un modelo entrenado. La innovación técnica es la fusión de operaciones y la gestión explícita de la memoria: los benchmarks reportados usan flush de L2 de 256 MB para medir tráfico real hacia HBM, y los resultados muestran hasta un 82,0 % de ancho de banda de memoria pico en L4 para la configuración de DeepSeek-V3.

## Capacidades

- Despermutado ponderado de tokens en bloques MoE para `bfloat16`.
- Modo inferencia de baja latencia (hasta 0,0072 ms en decode B1).
- Modo entrenamiento con paso hacia delante y hacia atrás (fwd+bwd).
- Compatibilidad con `torch.compile(fullgraph=True)`.
- Configuración parametrizada por número de tokens (N), número de expertos activos (K) y dimensión (D), con casos validados al menos para N4096/K8/D4096 y N4096/K8/D2048.
- Integración como kernel de la librería `kernels` de Hugging Face.
- No dispone de capacidades generativas, de razonamiento, tool calling, agentes, visión ni multilingües.

## Casos de uso

- Inferencia MoE a gran escala: sustituir el despermutado ponderado en modelos como DeepSeek-V3 o Qwen3-MoE por esta versión fusionada reduce los tiempos de capa de expertos en hasta 10,7 veces en L4.
- Despliegue en GPUs de perfil bajo: los benchmarks se han obtenido en una NVIDIA L4, lo que lo hace adecuado para servicios de inferencia económica donde el cuello de botella es el ancho de banda de memoria.
- Ajuste fino de modelos MoE: el modo `Training fwd+bwd` permite entrenar o hacer fine-tuning con gradientes sobre la operación de unpermute, con una aceleración de 8,3 veces en la configuración DeepSeek-V3.
- Integración con `torch.compile`: al soportar `fullgraph=True`, se puede incluir dentro de un grafo capturado sin romper la compilación, útil en pipelines de servidores que usan torch.compile o vLLM.
- Decodificación token a token: el caso `decode_B1_K8_D4096` a 0,0072 ms por llamada lo hace viable para iteraciones autoregresivas con batch pequeño.
- Prototipado de investigación en MoE: el repositorio kernel-factory permite experimentar con variantes de enrutamiento, y este kernel sirve como referencia funcional para validar nuevas ideas de fusión.
- Reducción de lanzamientos de kernel en servidores: fusionar permute, ponderación y unpermute disminuye el overhead de CPU y el tráfico HBM, lo que reduce la latencia extremo a extremo en servicios con muchos expertos pequeños.

## Benchmarks y rendimiento

| Workload (`bfloat16`, Cold-HBM L4) | Eager | Inference | Compile (`fullgraph`) | Training (fwd+bwd) | Peak BW |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `deepseek_v3_N4096_K8_D4096` | 13.137 ms | 1.228 ms (10.7x) | 1.230 ms (10.7x) | 3.685 ms (8.3x) | 82.0% |
| `qwen3_moe_N4096_K8_D2048` | 6.643 ms | 0.644 ms (10.3x) | 0.645 ms (10.3x) | 1.884 ms (8.2x) | 78.2% |
| `decode_B1_K8_D4096` | 0.025 ms | 0.0072 ms (3.4x) | 0.0072 ms (3.4x) | 0.0184 ms (2.6x) | 3.4% |

Los datos provienen de la model card del autor y se midieran en una NVIDIA L4 con flush de L2 de 256 MB. No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K) porque el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- GPU validada: NVIDIA L4; los benchmarks se han medido en ese hardware.
- VRAM estimada: depende del tamaño de los tensores de entrada; para N4096 y D4096 en `bfloat16` el tensor de tokens ocupa 4096 × 4096 × 2 bytes (32 MiB) por representación, por lo que se recomienda al menos 24 GB para workloads reales con varios búferes.
- GPUs recomendadas: NVIDIA L4 (validada), además de A100, H100 o RTX 4090, no validadas por el autor.
- Cabe en GPUs consumer: no hay datos de validación, pero el caso decode B1 requiere una huella mínima compatible con RTX 4090 o RTX 3090.
- Opciones de despliegue: paquete `kernels` de Hugging Face, integrable con PyTorch, vLLM o TGI si el runtime expone la operación fused; llama.cpp/Ollama no aplican por ser un kernel Triton de GPU.
- Latencia y throughput: 0,0072 ms por llamada en decode B1, 1,228 ms en N4096/K8/D4096 inference en L4.

## Comparativa con modelos similares

| Kernel | Lenguaje | Modos | Soporte `torch.compile(fullgraph)` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fused MoE Weighted Unpermute | Triton | Inference, Training, Compile | Sí | no disponible | Hugging Face (librería `kernels`) |
| Implementación eager de PyTorch | PyTorch | Todos | Parcial | BSD-3 | Incluida en PyTorch |
| Triton community kernels (no disponibles en la fuente) | Triton | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas con otros kernels MoE específicos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no tiene parámetros entrenados ni capacidades cognitivas.
- La licencia no está declarada, por lo que el uso comercial requiere consultar al autor antes de integrarlo en producción.
- Los benchmarks se han medido exclusivamente en NVIDIA L4 y en `bfloat16`; el rendimiento en A100, H100 o cuantizaciones diferentes (fp8, int8) no está disponible.
- El modo `decode_B1_K8_D4096` muestra un ancho de banda pico del 3,4 %, lo que sugiere que para batch pequeño la ganancia es menor y el kernel puede quedar limitado por latencia.
- No hay validación publicada de corrección numérica frente a la implementación eager.
- Como paquete de la librería `kernels`, requiere compilación JIT de Triton en el primer uso.
- Riesgo de alucinación y sesgos no aplican por no ser un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/thinkpadganesh/fused-moe-permute
- Repositorio kernel-factory: https://github.com/gan3sh500/kernel-factory
