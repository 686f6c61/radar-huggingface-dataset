# thinkpadganesh/fused-w4a16-matmul

## Resumen

`fused-w4a16-matmul` es un kernel de Triton escrito en PyTorch que implementa una multiplicación de matrices W4A16 con descompresión al vuelo de pesos int4, orientado a inferencia y entrenamiento de modelos cuantizados en 4 bits (escenario QLoRA y decodificación cuantizada). Lo publica el usuario thinkpadganesh bajo el identificador `thinkpadganesh/fused-w4a16-matmul` en Hugging Face, con etiquetas de kernels, Triton y PyTorch.

No se trata de un modelo de lenguaje con pesos entrenados, sino de una pieza de infraestructura de cómputo: un operador fusionado que combina la dequantización de pesos int4 a bfloat16 y el GEMM en una sola pasada, evitando materializar el tensor de pesos descomprimido en memoria. Su relevancia radica en la eficiencia en memoria y ancho de banda durante la decodificación de modelos cuantizados a 4 bits, un régimen donde la carga suele estar limitada por el ancho de banda de la memoria.

El repositorio declara tres modos de ejecución con un mismo kernel: inferencia, entrenamiento con forward y backward, e integración mediante `torch.compile(fullgraph=True)`. La información pública no incluye parámetros, contexto, idiomas ni licencia, por lo que la ficha se centra en las especificaciones técnicas del kernel y en las cifras de rendimiento publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernel de Triton (operador fusionado de desquantizacion int4 W4A16 + GEMM), no aplicable a un modelo neuronal |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | Pesos int4 con activaciones bfloat16 (esquema W4A16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (no es un modelo con pesos; es codigo de kernel) |

## Arquitectura y entrenamiento

El artefacto es un kernel Triton generado con la herramienta `kernel-factory` del mismo autor (https://github.com/gan3sh500/kernel-factory). Implementa una operación fusionada: toma pesos almacenados en int4 con sus escalas y realiza la descompresión a bfloat16 a nivel de bloque o tile dentro del propio bucle del GEMM, de modo que el tensor de pesos descomprimido nunca se materializa completo en memoria (desktop on the fly). Esta fusión reduce el tráfico de memoria, que es el cuello de botella típico en decodificación de modelos cuantizados a 4 bits.

El kernel expone tres modos: inferencia (forward), entrenamiento (forward más backward, compatible con el flujo de QLoRA donde los pesos base cuantizados se congelan y se entrenan adaptadores de bajo rango) y un modo compatible con `torch.compile(fullgraph=True)`. No se aportan detalles sobre precisión numérica del backward, escalas por grupo, tamaño de bloque ni soporte de diferentes tamaños de grupo en la información publicada.

## Capacidades

- Multiplicación W4A16 con desquantización int4 a bfloat16 fusionada con el GEMM.
- Modo inferencia para decodificación de modelos cuantizados a 4 bits.
- Modo entrenamiento que incluye forward y backward, apto para QLoRA.
- Compatibilidad con `torch.compile(fullgraph=True)` para capturar la operación en un grafo completo.
- Escritura en Triton y empaquetado como kitten de PyTorch (`triton-kernels` / librería `kernels`).
- No es un modelo de lenguaje: no ofrece generación de texto, razonamiento, tool calling ni capacidades multilingües.

## Casos de uso

- Inferencia de modelos cuantizados int4 en tarjetas con poco ancho de banda: el kernel evita materializar los pesos descomprimidos y, según el autor, acelera las operaciones `decode_B1_4096x14336` aproximadamente 82 veces respecto a la referencia eager en una NVIDIA L4.
- Ajuste fino con QLoRA: el modo de entrenamiento (forward y backward) permite entrenar adaptadores sobre un modelo base cuantizado a 4 bits sin descomprimir los pesos completos a memoria, lo que encaja en flujos de fine-tuning de modelos grandes en GPUs de gama media.
- Decodificación por lotes pequeños en servicios de chat: con un ciclo de decodificación limitado por ancho de banda (batch 1 a 16), un GEMM W4A16 fusionado es la operación dominante; un kernel optimizado reduce la latencia por token.
- Integración en flujos de compilación: el modo `torch.compile(fullgraph=True)` permite incorporar el operador a grafos compilados sin romper la captura, lo que resulta útil en pipelines de despliegue que usan compilación estática.
- Investigación sobre kernels: base o referencia reproducible para comparar implementaciones de desquantización int4 con fusión GEMM y medir el aprovechamiento del ancho de banda (el autor reporta hasta 56,7 por ciento de pico en la carga B1).
- Prototipado de métodos de cuantización: al ser un operador aislado con modos separados, permite probar variantes de cuantización (escalas, agrupaciones) sin reescribir todo el bloque de atención o prealimentación.
- Educativo o de benchmarking: los números de referencia en la L4 y el protocolo de cold-HBM con vaciado de caché L2 de 256 MB sirven como plantilla para evaluar otros kernels Triton.

## Benchmarks y rendimiento

El autor publica resultados en una NVIDIA L4 con bfloat16 y condición cold-HBM (vaciado de caché L2 de 256 MB):

| Carga (`bfloat16`, cold-HBM L4) | Eager | Inferencia | Compile (`fullgraph`) | Entrenamiento (fwd+bwd) | Ancho de banda pico |
|---|---|---|---|---|---|
| `decode_B1_4096x14336` | 14,640 ms | 0,178 ms (82,2x) | 0,177 ms (82,6x) | 0,532 ms (28,5x) | 56,7 % |
| `decode_B16_4096x14336` | 14,809 ms | 0,485 ms (30,5x) | 0,452 ms (32,8x) | 0,850 ms (17,9x) | 21,2 % |

La comparativa se hace únicamente contra una implementación eager de referencia; no se ofrecen comparaciones con otros kernels (marble, bitsandbytes, kernels de vLLM o TensorRT-LLM) ni métricas de precisión numérica.

## Requisitos de hardware

- GPU y VRAM: el autor prueba en NVIDIA L4 (24 GB). El kernel opera sobre tensores de aproximadamente 4096 x 14336 con pesos int4 y activaciones bfloat16; la memoria necesaria depende del tamaño de las matrices de entrada, no de un modelo concreto. No hay estimación oficial de VRAM para modelos concretos.
- GPUs recomendadas: cualquier GPU Blackwell/Ada/Hopper compatible con Triton (por ejemplo, L4, RTX 40xx, A100, H100), aunque las cifras publicadas solo cubren la L4.
- GPUs de consumo: no se publican pruebas en RTX 4090 ni en gama consumer; el kernel depende de Triton, por lo que el soporte de int4 fusionado variara según el modelo.
- Despliegue: se integra como kernel de PyTorch/Triton; no se describe soporte directo de vLLM, llama.cpp, Ollama o TGI. Los modos de inferencia y `torch.compile(fullgraph=True)` encajan en pipelines de servicio basados en PyTorch.
- Latencia y throughput: para B1, 0,178 ms por operación de 4096x14336; para B16, 0,485 ms. Con esa carga, la latencia efectiva por token en un modelo real dependerá del número de capas y de las operaciones restantes, no solo del GEMM cuantizado.

## Comparativa con modelos similares

Comparar kernels de mecanismos de cuantización W4A16 publicados en Hugging Face o en bibliotecas como bitsandbytes o los kernels de vLLM; no se han publicado datos comparativos en la información disponible.

| Criterio | `fused-w4a16-matmul` | Alternativas |
|---|---|---|
| Tipo de artefacto | Kernel Triton W4A16 | no disponible |
| Parametros | no aplica | no disponible |
| Contexto | no aplica | no disponible |
| Rendimiento absoluto | 0,178 ms en B1 4096x14336 (L4) | no disponible |
| Licencia | no disponible | no disponible |
| Disponibilidad | Hugging Face: `thinkpadganesh/fused-w4a16-matmul` | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un checkpoint: no tiene parámetros, vocabulario, contexto ni capacidades de generación. No debe evaluarse como sustituto de un modelo.
- La licencia no está indicada en la información pública; sin ese dato no es posible determinar las condiciones de uso comercial o redistribución del código del kernel.
- Los benchmarks se circunscriben a una NVIDIA L4, en bfloat16 y a dos formas de matriz. No hay datos de otros modelos de GPU, de batch variable ni de precisión fp16.
- La eficiencia en ancho de banda reportada es de 56,7 por ciento en B1 y solo 21,2 por ciento en B16, lo que sugiere que el kernel puede estar lejos del techo de ancho de banda en cargas de mayor lote o en otras arquitecturas.
- No se describe la corrección numérica (errores de cuantización por grupo) ni el tratamiento de escalas, lo que es crítico en producción si se usa para fine-tuning.
- Proyecto con cero descargas y cero likes en el momento de la consulta; el soporte y el mantenimiento continuado no están garantizados.
- No se especifica compatibilidad con versiones concretas de Triton, PyTorch ni CUDA, lo que puede provocar fallos de compilación en entornos distintos al utilizado por el autor.
- El código se generó con `kernel-factory`, una herramienta del autor; conviene revisar el kernel y su proceso de generación antes de incorporarlo a un sistema productivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thinkpadganesh/fused-w4a16-matmul
- Herramienta generadora kernel-factory: https://github.com/gan3sh500/kernel-factory
