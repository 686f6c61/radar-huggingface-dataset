# Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4

## Resumen

ZAYA1.5-8B-Diffusion-NVFP4 es una version cuantizada de Zyphra/ZAYA1.5-8B-Diffusion, un modelo de 8.000 millones de parametros con arquitectura de mezcla de expertos (MoE) y objetivo de difusion que originalmente alinea Zyphra, y cuya publicacion de pesos en MP4-bit floating point (NVFP4) y empaquetado en `compressed-tensors` firma Xylolabs. El paquete completo ocupa 8.79 GB repartidos en tres shards, mas un archivo separado `draft-heads.safetensors` de 1.34 GB que se mantine en BF16, y se publica bajo licencia Apache 2.0.

El modelo se distribuye para inferencia con vLLM y es compatible con endpoints estandar de la libreria `transformers`, aunque la propia model card advierte de que la version estandar de vLLM 0.35.0 no puede cargar ni esta variante ni la original de Zyphra. Su interes practico es claro: reduce el peso de los pesos de los expertos MoE a FP4 (grupos de 16) manteniendo en BF16 los routers, las escalas residuales, la atencion CCA y los embeddings atados, con una perdida de calidad medida frente al checkpoint BF16 de 0.0545 de KL media en configuracion W4A16.

La cuantizacion esta anaotada con metricas publicadas de fidelidad frente al modelo original, lo que permite evaluar el compromiso entre tamano y precision. Tiene 680 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion CCA y objetivo de difusion (segun la model card) |
| Parametros totales | 8B nominales (recuento de parametros no verificado en la fuente) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4) con `compressed-tensors`; expertos MoE en FP4 grupo 16; `draft-heads`, atencion CCA, routers, escalas residuales y embeddings atados en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards, 8.79 GB) + `draft-heads.safetensors` (1.34 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es ZAYA1.5-8B-Diffusion de Zyphra, una arquitectura de mezcla de expertos de tamano nominal 8B a la que Xylolabs aplica cuantizacion NVFP4. La cuantizacion afecta a los expertos enrutados (FP4 agrupado en bloques de 16) mientras que los componentes sensibles a precision (cabezas de borrador, atencion CCA, routers, escalas residuales y embeddings atados) permanecen en BF16, una decision habitual para evitar deriva en el enrutamiento y en las proyecciones criticas. El paquete se estructura como `nvfp4-pack-quantized` de `compressed-tensors`.

Los datos de entrenamiento del modelo base (tokens, composicion del dataset, uso de RLHF o DPO, innovaciones tecnicas como decodificacion especulativa) no estan disponibles en la informacion proporcionada. El archivo `draft-heads.safetensors` sugiere la existencia de cabezas de decodificacion especulativa o de borrador, pero no se detalla su funcion en la model card.

## Capacidades

- Generacion de texto autoregresiva mediante `pipeline_tag: text-generation`.
- Componente de difusion, segun la etiqueta `diffusion` del modelo base.
- Inferencia cifrada a 4 bits (NVFP4) en los expertos MoE, con wanting de precision dual W4A16 y W4A4.
- Compatibilidad con endpoints estandar de la libreria `transformers`.
- ESLOT de soporte multilingue, tool calling, function calling, razonamiento multi-paso o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Serving de bajos requisitos de memoire en GPU Blackwell y Hopper: al ocupar 8.79 GB en pesos NVFP4, cabe en una RTX 4090 o en una L40S sin necesidad de tensor parallel, lo que facilita despliegues en una unica GPU.
- Evaluacion de la perdida de calidad de cuantizacion en produccion: las metricas publicadas de KL y top-1 frente al BF16 permiten estimar el impacto antes de sustituir el modelo original.
- Investigacion sobre modelos de difusion para generacion de texto: el checkpoint sirve como base ligera para experimentar con el objetivo de difusion sin cargar la version BF16 completa.
- Experimentos de investigacion con MoE: los routers, cabezas y embeddings en BF16 permiten analizar el comportamiento del enrutamiento con expertos cuantizados.
- Prototipado de endpoints compatibles con `transformers`: integracion rapida en servicios que consumen modelos con `pipeline_tag: text-generation`.
- Pruebas comparativas de esquemas NVFP4 (W4A16 frente a W4A4): el repositorio documenta dos configuraciones con distinta fidelidad, util para elegir el equilibrio adecuado.
- Despliegues privados dentro de un entorno corporativo con licencia Apache 2.0: no hay restricciones de uso comercial conocidas.

## Benchmarks y rendimiento

Metricas de fidelidad frente al checkpoint BF16 en WikiText-2, Chat y textos reservados (posiciones 256..510), tal como estan publicadas en la model card:
 
| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 8.79 GB | 0.063732 | 88.02% | 0.044575 | 91.56% | 0.055323 | 88.80% | 0.054543 | 6/7 |
| Xylolabs NVFP4 (W4A4) | 8.79 GB | 0.141838 | 82.39% | 0.119266 | 86.25% | 0.160739 | 81.65% | 0.140614 | 6/7 |
| RTN NVFP4 W4A16 (mismo tamano) | 8.79 GB | 0.110525 | 84.40% | 0.107922 | 86.85% | 0.155951 | 81.87% | 0.124800 | - |
| RTN NVFP4 W4A4 (mismo tamano) | 8.79 GB | 0.189201 | 79.65% | 0.181218 | 82.91% | 0.258029 | 77.71% | 0.209483 | - |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Peso en disco: 8.79 GB en tres shards mas 1.34 GB del archivo de cabezas de borrador en BF16.
- VRAM estimada: alrededor de 9-10 GB de pesos en GPU mas KV cache; la cifra exacta no esta disponible.
- GPU recomendadas: segun la model card, el paquete esta destinado a vLLM y a GPUs compatibles con NVFP4 (Blackwell y Generacion, como B200/GB200). No se enumeran modelos concretos.
- Consumidores: con unos 8.79 GB de pesos, el modelo puede caber en GPUs consumer con al menos 12 GB de VRAM, como una RTX 4070 Ti Super o una RTX 4090.
- Opciones de despliegue: vLLM, con model zoo de Xylolabs; la version estandar 0.35.0 no acepta ni este checkpoint ni el original de Zyphra.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Configuracion | Licencia |
|---|---|---|---|---|
| Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4 | 8.79 GB | no disponible | MoE + diffusion, expertos FP4 | Apache 2.0 |
| Zyphra/ZAYA1.5-8B-Diffusion (base BF16) | no disponible en la fuente | no disponible | MoE + diffusion en BF16 | Apache 2.0 |
| Otros modelos de 8B cuantizados a 4 bits | no disponible | no disponible | diversa | diverse |

No hay alternativas concretas adicionales de la misma categoria documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- La propia model card advierte de que vLLM 0.35.0 no puede cargar el modelo; hacerlo requiere otra version o una rama especifica.
- La cuantizacion NVFP4 introduce perdida de fidelidad: 0.0545 de KL media equivalente en W4A16 y 0.141 en W4A4 frente al BF16, que puede ser inaceptable para usos sensibles a precision.
- Las metricas de fidelidad solo cubren tres conjuntos (WikiText-2, Chat, held-out) en posiciones 256..510; los datos disponibles no demuestran un rendimiento comparable en otras tareas.
- Riesgo de alucinacion, sesgos, mandatory de idiomas y limites de contexto: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del proyecto base.
- Los parametros y contexto no estan verificados; no deberian usarse para calculos precisos de memoria sin medir el modelo en ejecucion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Revision del modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion/tree/78515d407392a24f39c3791254ec3e149de85153
- Guia de ejecucion en model zoo: https://modelzoo.xylolabs.com/m/zaya1.5-8b-diffusion-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
