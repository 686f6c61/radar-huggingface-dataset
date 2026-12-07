# Piggy12/Qwen4-35B-A3B-dmtp

## Resumen

Qwen4-35B-A3B-dmtp es un checkpoint de borrador (draft model) para decodificacion especulativa sobre el modelo Qwen/Qwen4-35B-A3B, publicado por el usuario Piggy12. No es un modelo generativo autonomo: implementa el metodo DMTP (Draft via MTP), en el que el mecanismo MTP nativo del modelo objetivo propone el primer token candidato y un borrador paralelo de estilo DFlash2 condiciona sobre ese token y su representacion predictiva para proponer la continuacion. El modelo objetivo verifica despues las propuestas combinadas.

El checkpoint contiene unicamente los pesos del borrador (aproximadamente 359 millones de parametros en BF16), por lo que el modelo objetivo, el MTP nativo, el tokenizer, los embeddings compartidos y la cabeza de lenguaje deben aportarse por separado. Su relevancia radica en que acelera la decodificacion del modelo objetivo sin modificar sus pesos, mediante un residual de rango 256 que inyecta informacion del MTP en el embedding del primer token candidato.

La arquitectura del borrador consta de cinco capas, hidden size 2048, FFN de 512, 16 cabezas de consulta y 2 de KV con dimension de cabeza 256, y cuatro capas de atencion deslizante seguidas de una de atencion completa. El repositorio ocupa 0,7 GB y se distribuye con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador de 5 capas con atencion deslizante y completa, convoluciones DFlash2, selector de candidatos top-16 de rango 256 y residual MTP de rango 256 |
| Parametros totales | 358.857.216 (aproximadamente 359M) |
| Parametros activos | no disponible (no es MoE; es un borrador para un modelo base MoE) |
| Longitud de contexto | no disponible como valor fijo; la evaluacion usa limite de entrada de 128K tokens y salida de 64K tokens |
| Tipos de cuantizacion | no disponible (pesos almacenados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (los pesos del modelo objetivo y dependencias mantienen sus licencias respectivas) |
| Formato de pesos | safetensors (BF16), con config.json |

## Arquitectura y entrenamiento

El borrador emplea cinco capas con hidden size 2048 y FFN de 512, 16 cabezas de consulta y 2 cabezas KV con dimension de cabeza 256. La pila alterna cuatro capas de atencion deslizante y una de atencion completa. Incorpora convoluciones DFlash2, un selector de candidatos top-16 de rango 256 y un condicionamiento de doble ancla: el residual MTP se calcula como `W_up W_down RMSNorm(h_MTP)` con factorizacion lineal de rango 256 y sin SiLU, y se suma unicamente al embedding del token T1. El embedding del token A, los embeddings de MASK y la ruta de caracteristicas del contexto objetivo permanecen sin cambios. El borrador utiliza hyper-connections y MRoPE, caracteristicas que la implementacion de inferencia debe preservar.

El checkpoint se entreno mediante preentrenamiento continuo (CPT) sobre datos que cubren principalmente tareas de agentes, vision-lenguaje y contexto largo, y puede afinarse adicionalmente con SFT sobre OPC y otros conjuntos de datos de codigo. El flujo de decodificacion especulativa es el siguiente: el MTP nativo propone el primer token T1; el borrador paralelo recibe el ultimo token emitido A, T1 y posiciones MASK; la representacion del MTP que predijo T1 se normaliza y proyecta mediante el residual de rango 256, sumandose solo al embedding de T1; finalmente DFlash2 redacta la continuacion en paralelo y el modelo objetivo verifica las propuestas combinadas.

## Capacidades

- Generacion de propuestas de tokens para decodificacion especulativa sobre Qwen4-35B-A3B; no genera texto de forma autonoma.
- Aceleracion de la decodificacion del modelo objetivo mediante verificacion combinada de propuestas.
- Soporte de contexto largo: la evaluacion principal usa entradas de hasta 128K tokens y salidas de hasta 64K.
- Rendimiento destacado en tareas de razonamiento matematico y codigo (GSM8K, MATH500, HumanEval, MBPP, AIME 2024).
- Entrenado sobre datos de agentes, vision-lenguaje y contexto largo, lo que lo hace adecuado para flujos agenticos.
- Compatible con el runtime SGLang adaptado (sglang-dmtp) con CUDA Graphs de decodificacion y pipeline de grafos MTP/borrador.
- No soporta tool calling ni function calling por si mismo; esas capacidades dependen del modelo objetivo.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Aceleracion de inferencia en produccion: desplegar Qwen4-35B-A3B con el borrador DMTP reduce el coste por token al aumentar la longitud aceptada por verificacion (macro promedio de 3,5528), lo que se traduce en mas tokens generados por paso de decodificacion.
- Servicio de codigo asistido: con una longitud aceptada por verificacion de 3,8242 en HumanEval y 3,8757 en MBPP Sanitized, el borrador es especialmente rentable en tareas de generacion de codigo donde las continuaciones son altamente predecibles.
- Razonamiento matematico en linea: los resultados en GSM8K (4,6154) y MATH500 (4,3418) indican que la decodificacion especulativa mantiene alta aceptacion en cadenas de razonamiento paso a paso, util para asistentes de resolucion de problemas.
- Agentes multi-paso: el entrenamiento sobre datos de agentes y contexto largo permite acelerar bucles de razonamiento y llamadas a herramientas del modelo objetivo sin degradar la calidad de las continuaciones.
- Procesamiento de documentos largos: con soporte de entradas de hasta 128K tokens, se puede usar para resumir o analizar documentos extensos acelerando la fase de decodificacion.
- Despliegue en infraestructura multi-GPU: el script de servicio del repositorio permite configurar TP_SIZE=4 y MAX_RUNNING_REQUESTS=32, adecuado para servir el modelo objetivo con el borrador en clústeres con varias GPU.
- Evaluacion e investigacion en decodificacion especulativa: sirve como referencia reproducible para estudiar el metodo DMTP y comparar estrategias de borrador contra MTP nativo.

## Benchmarks y rendimiento

Longitud aceptada por verificacion (incluyendo el token de correccion o bonus del objetivo), con limite de entrada de 128K y salida de 64K:

| Dataset | Longitud aceptada por verificacion (DMTP) |
|---|---:|
| GSM8K | 4,6154 |
| HumanEval | 3,8242 |
| MATH500 | 4,3418 |
| MBPP Sanitized | 3,8757 |
| AIME 2024 | 3,6266 |
| Alpaca | 2,6194 |

Promedio macro a nivel de tarea: 3,5528. Los resultados de contexto largo se evaluan por separado en rangos de longitud de entrada de 0-32K a 128-256K. No se han publicado resultados de benchmarks de calidad del modelo objetivo en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 0,7 GB en BF16; el coste principal lo determina el modelo objetivo Qwen4-35B-A3B, cuyos requisitos no se detallan en la informacion disponible.
- GPU recomendadas: el script de servicio del repositorio se ejecuta con TP_SIZE=4, lo que sugiere despliegue en 4 GPU; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Compatibilidad con GPU de consumo: el borrador por si solo cabe en cualquier GPU consumer moderna, pero el modelo objetivo de 35B en BF16 no cabe en una unica GPU de consumo.
- Opciones de despliegue: runtime sglang-dmtp (rama main) con el script `scripts/dmtp/serve_qwen4_35b.sh`; el PR de SGLang contiene solo la ruta comun. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que el rendimiento de inferencia sigue en optimizacion y que la validacion GPU de extremo a extremo del runtime publico esta en curso.
- Entorno: se requiere CUDA con kernels y dependencias que coincidan con el checkout; decodificacion con CUDA Graphs y pipeline MTP/borrador habilitados, prefill en modo eager.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-dmtp | 359M (borrador) | 128K entrada / 64K salida en evaluacion | Decodificacion especulativa DMTP sobre Qwen4-35B-A3B | Apache-2.0 | Hugging Face (1242 descargas) |
| MTP nativo de Qwen4-35B-A3B | no disponible | no disponible | Prediccion multi-token integrada en el objetivo | la del modelo objetivo | incluido en el modelo objetivo |
| Borradores EAGLE/Medusa genericos | no disponible | no disponible | Decodificacion especulativa clasica | variable | no disponible en la informacion |

No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo Qwen/Qwen4-35B-A3B, el MTP nativo, el tokenizer, los embeddings compartidos y la cabeza de lenguaje, que deben descargarse por separado.
- La validacion GPU de extremo a extremo del runtime publico sigue en curso y el rendimiento de inferencia aun se esta optimizando; no es un componente listo para produccion sin validacion previa.
- El PR de SGLang solo contiene la ruta comun; la ruta completa HC/QSA esta unicamente en la rama main del repositorio sglang-dmtp.
- Es imprescindible preservar el tokenizer, el MTP nativo, la seleccion de capas de caracteristicas, la normalizacion del residual, el layout de atencion, el selector y la codificacion posicional; cualquier desviacion invalida el checkpoint.
- El lanzador sirve solo texto; no se documentan capacidades multimodales en el borrador pese al entrenamiento sobre datos de vision-lenguaje.
- Idiomas soportados y sesgos conocidos: no disponibles.
- Riesgo de alucinacion: depende del modelo objetivo; el borrador solo propone tokens que el objetivo verifica.
- Restricciones de licencia: los pesos del borrador son Apache-2.0, pero el modelo objetivo y las dependencias mantienen sus licencias respectivas, que deben revisarse para uso comercial.
- El ajuste fino adicional con SFT sobre OPC y otros datasets de codigo puede alterar el comportamiento del borrador; conviene revalidar la longitud aceptada tras cualquier ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Piggy12/Qwen4-35B-A3B-dmtp
- Paper: https://arxiv.org/abs/2611.37561
- Paper en Hugging Face: https://huggingface.co/papers/2611.37561
- Blog del metodo: https://sylvan820.github.io/D-MTP/
- Repositorio GitHub (sglang-dmtp): https://github.com/Sylvan820/sglang-dmtp
- PR de SGLang: https://github.com/sgl-project/sglang/pull/50270
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
