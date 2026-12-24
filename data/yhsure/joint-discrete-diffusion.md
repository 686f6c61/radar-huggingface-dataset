# yhsure/joint-discrete-diffusion

## Resumen
Joint discrete diffusion (JoDD) es una tecnica de investigacion para modelos de lenguaje de difusion discreta: anade una cabeza lineal de campo aleatorio condicional (CRF) de cadena sobre un backbone de difusion congelado, de unos 100k parametros, que permite normalizacion exacta sobre todo el vocabulario, marginalizacion y muestreo conjunto en tiempo O(LV). El autor publica las cabezas ya entrenadas en Hugging Face bajo el identificador yhsure/joint-discrete-diffusion, cubriendo cuatro backbones (iLLaDA-8B-Base, Dream-v0-Base-7B, SDLLM-MDLM-1.7B-Base y SDLLM-Duo-1.7B-Base) y tres ejecuciones multi-tarea sobre iLLaDA 8B (texto, GSM8K y MBPP).

El modelo resuelve un problema concreto de los modelos de difusion discretos: la prediccion por token carece de una factorizacion conjunta bien definida y el muestreo condicional independiente degrada la coherencia. Con JoDD las probabilidades del backbone se multiplican por factores de compatibilidad de bajo rango entre posiciones adyacentes, entrenados con un objetivo "reveal-all" que puntua de una vez todos los tokens enmascarados. Asi una unica cabeza sirve con independencia del presupuesto de decodificacion.

Es relevante como pieza reutilizable: el documento de la model card cita un paper en arXiv (2612.29437) aceptado en ICLR 2027, con codigo en GitHub, paquete PyPI y pruebas en Lean 4. Los artefactos son muy pequenos (288 KB a 2,1 MB las cabezas; 83,9 MB los adaptadores LoRA), sobre backbones de 1,7B a 8B parametros.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de difusion discreta (masked diffusion language model) congelado + cabeza CRF lineal de cadena de bajo rango, factorizacion de rango rho |
| Parametros totales | Cabeza de 71.874 a 135.234 parametros (rango 16) y 528.642 parametros (rango 64); los pesos del backbone viven en repos separados (1,7B a 8B) |
| Parametros activos | No aplica (no es MoE); el backbone permanece congelado y la cabeza es el unico modulo entrenado |
| Longitud de contexto | No disponible en la model card (depende del backbone subyacente) |
| Tipos de cuantizacion | No disponible; los checkpoints se distribuyen en safetensors (ejemplos y evaluacion en BF16 sobre GPU) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (cabezas de 288 KB a 2,1 MB) y adaptadores LoRA de 83,9 MB |

## Arquitectura y entrenamiento
JoDD modela la distribucion conjunta como el producto de las probabilidades por token del backbone $u_i(x_i; z)$ por factores de compatibilidad $K_i(x_i, x_{i+1}; z)$ entre posiciones adyacentes, con $K_i(c, d; z) = 1 + \rho\,\eta_i(z) \sum_a A_a(c) B_a(d)$. Factorizando $K_i$ en matrices de dimension $V \times (\rho + 1)$ se consigue normalizacion exacta, marginalizacion y muestreo conjunto en O(LV) mediante programacion dinamica, en lugar de O(LV^2). La cabeza tiene rango 16 en las ejecuciones de backbone congelado y rango 64 en las ejecuciones multi-tarea compartidas.

El entrenamiento se realiza sobre el backbone congelado y emplea un objetivo "reveal-all" que puntua a la vez todos los tokens ausentes, de modo que una misma cabeza funciona para distintos presupuestos de decodificacion. Se han publicado cuatro cabezas de backbone congelado (una por backbone) y tres ejecuciones de rango 64 con tres semillas distintas sobre iLLaDA 8B para texto, GSM8K y MBPP, acompadas de adaptadores LoRA de dos etapas. La model card menciona un estudio ciego de preferencia humana tipo arena con 16 revisores y 320 pares sobre iLLaDA 8B, pero el texto aparece truncado y no se detallan los resultados numericos. No se indican datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades
- Generacion de texto mediante decodificacion paralela de tokens enmascarados (el exhibidor de muestreo pintado el ejemplo completando el final de una frase).
- Muestreo conjunto de todos los tokens enmascarados condicionado a los que ya se conocen, con normalizacion exacta sobre el vocabulario completo.
- Marginalizacion y calculo de que sea normalizador exacto sobre toda la secuencia en tiempo lineal O(LV).
- Soporte para distintos presupuestos de decodificacion con una sola cabeza (objetivo "reveal-all").
- Evaluacion y uso en tareas de matematicas (GSM8K) y codigo (MBPP) mediante las cabezas multi-tarea de rango 64 sobre iLLaDA 8B.
- Reutilizacion sobre cuatro backbones distintos de difusion discreta (iLLaDA 8B, Dream 7B, SDLLM-MDLM 1,7B, SDLLM-Duo 1,7B) mas backbones custom.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo "thinking" (etiquetas think).

## Casos de uso
- Investigacion sobre modelos de lenguaje de difusion: validar el efecto de acoplamiento de pares adyacentes mediante la cabeza CRF frente a muestreo independiente, usando los backbones de 1,7B (MDLM, Duo) para iteracion rapida en una sola GPU.
- Ser generacion con presupuesto variable: la misma cabeza se reutiliza con distintos numeros de pasos o presupuestos de decodificacion al no estar atada a un pipeline fijo, util en servicios que adaptan el coste por peticion.
- Evaluacion de modelos de difusion en codigo: cargar shared-{1,2,3} y sus LoRA de dos etapas sobre iLLaDA 8B para reproducir el resultado de MBPP y comparar semillas.
- Evaluacion en matematicas: la cabeza compartida incluye GSM8K, de modo que sirve para medir razonamiento aritmetico con muestreo conjunto en lugar de token a token.
- Base para aprender una cabeza propia: el repositorio de ejemplos documenta el entrenamiento de cabezas sobre nuevos backbones, lo que permite integrar el CRF en un masked diffusion LM ya desplegado sin reentrenar sus pesos.
- Acercamiento teorico verificable: las pruebas en Lean 4 del repositorio permiten comprobar la correctitud formal de la programacion dinamica usada en normalizacion y muestreo, util en docencia o auditoria de metodos.
- Estudio de preferencia humana: la comparacion arena documentada en la model card sirve de metodo y datos base para replicar evaluaciones ciegas de difusion discreta frente a decodificacion autoregresiva.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona las figuras de tiempo de generacion y NLL negativa de Qwen sobre iLLaDA, Dream, MDLM y Duo, y un estudio de preferencia humana con 16 revisores y 320 pares, pero el contenido aparece truncado y no se facilitan cifras concretas.

## Requisitos de hardware
- VRAM de la cabeza: despreciable, de 288 KB a 2,1 MB en safetensors; los adaptadores LoRA suman 83,9 MB.
- VRAM de inferencia: dependiente del backbone. Con backbones de 1,7B (SDLLM-MDLM, SDLLM-Duo) cabe en GPU de consumo de 8-12 GB en BF16; con Dream 7B se requiere aproximadamente 14-20 GB en BF16; con iLLaDA 8B, aproximadamente 16-24 GB en BF16.
- GPU recomendadas: A100 o H100 para los backbones de 7B-8B en BF16, RTX 4090 para 7B-8B con cuantizacion o para 1,7B en BF16, y RTX 3090/4080 para los backbones pequenos.
- Los cabezas se distribuyen para trabajar con el backbone congelado; no sustituyen el proceso de descarga de pesos del backbone (iLLaDA, Dream, SDLLM).
- Opciones de despliegue: el codigo de ejemplo usa PyTorch 2.4+ y el paquete joint-diffusion con huggingface-hub; la model card no menciona integracion con vLLM, llama.cpp, Ollama ni TGI, que en principio no soportan este proceso de muestreo CRF.
- Latencia y throughput: no disponibles como cifras; el coste adicional de la cabeza es O(LV) por paso de muestreo frente al coste del backbone.

## Comparativa con modelos similares
| Modelo | Tipo | Parametros | Contexto | Licencia | Disp. en HF |
|---|---|---|---|---|---|
| JoDD (este repo) | Cabeza CRF sobre diffusion LMs | 71.874-528.642 (cabeza) | No disponible; depende del backbone | MIT | Si |
| iLLaDA-8B-Base | Diffusion LM (backbone) | 8B | No disponible en la informacion | No disponible | Si (GSAI-ML) |
| Dream-v0-Base-7B | Diffusion LM (backbone) | 7B | No disponible en la informacion | No disponible | Si (Dream-org) |
| SDLLM-MDLM-1.7B-Base | Diffusion LM (backbone) | 1,7B | No disponible en la informacion | No disponible | Si (nvidia) |
| SDLLM-Duo-1.7B-Base | Diffusion LM (backbone) | 1,7B | No disponible en la informacion | No disponible | Si (nvidia) |

## Limitaciones y advertencias
- Repositorio de investigacion con 0 descargas y 0 likes en el momento de la consulta; el codigo, el paper y el paquete dependen de una unica autoria.
- No hay resultados numericos de benchmarks disponibles en la model card; el rendimiento frente a alternativas no se puede comprobar con datos publicados en esta ficha.
- Solo soporta ingles; no se documenta comportamiento en otros idiomas de la lengua necesaria.
- Licencia MIT en el resto del repo, pero el uso en produccion exige revisar tambien las licencias independientes de los backbones (iLLaDA, Dream, SDLLM) y del entorno de ejecucion.
- La model card esta truncada: falta el final de la seccion de preferencia humana, los resultados de la figura y posibles detalles de emplazamiento.
- Riesgo de alucinacion inherente a un modelo de lenguaje de 7B-8B con decodificacion paralela, donde los errores en una posicion pueden condicionar los vecinos.
- La cabeza requiere acceso al backbone y a su lm_head; no es un modelo autonomo y no puede desplegarse sin descargar pesos de parametro de varios GB, muy superiores a los 0,5 GB del repositorio.
- No se documenta soporte de cuantizacion ni de motores de inferencia estandar; los usuarios de vLLM o llama.cpp no pueden usarlo sin nuevo desarrollo.

## Enlaces
- Hugging Face: https://huggingface.co/yhsure/joint-discrete-diffusion
- Paper (ICLR 2027): https://arxiv.org/abs/2612.29437
- Codigo: https://github.com/yhsure/joint-discrete-diffusion
- Ejemplos: https://github.com/yhsure/joint-discrete-diffusion/tree/main/examples
- Figuras y datos: https://github.com/yhsure/joint-discrete-diffusion/tree/main/paper
- Pruebas Lean 4: https://github.com/yhsure/joint-discrete-diffusion/tree/main/lean
- Paquete PyPI: https://pypi.org/project/joint-diffusion/
- Ficheros del repo: https://huggingface.co/yhsure/joint-discrete-diffusion/tree/main
- Licencia: https://huggingface.co/yhsure/joint-discrete-diffusion/blob/main/LICENSE.md
- Backbone iLLaDA-8B-Base: https://huggingface.co/GSAI-ML/iLLaDA-8B-Base
- Backbone Dream-v0-Base-7B: https://huggingface.co/Dream-org/Dream-v0-Base-7B
- Backbone SDLLM-MDLM-1.7B-Base: https://huggingface.co/nvidia/SDLLM-MDLM-1.7B-Base
- Backbone SDLLM-Duo-1.7B-Base: https://huggingface.co/nvidia/SDLLM-Duo-1.7B-Base
