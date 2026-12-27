# ufadev/Inkling-2-Mini-VQ4D-v2-Quality

## Resumen

Inkling-2-Mini-VQ4D-v2-Quality es una cuantizacion hibrida de cuantizacion vectorial por reticulado (VQ4D) del modelo base thinkingmachines/Inkling-2-Mini, un MoE con bucles de 26,4B de parametros. Lo publica el usuario ufadev en Hugging Face con licencia Apache 2.0 y bajo el identificador ufadev/Inkling-2-Mini-VQ4D-v2-Quality.

El modelo resuelve el problema de desplegar un MoE de 26,4B en hardware con memoria limitada: comprime el modelo base hasta unos 7,6 GiB mediante dos esquemas de cuantizacion vectorial distintos segun la zona de la red (nucleo con bucles y capas externas), y aplica una LoRA de recuperacion destilada por KL que se fusiona automaticamente en Q8_0 al cargar.

Es relevante ahora porque permite ejecutar un MoE de 26,4B en Apple Silicon con 16 GB y en una RTX 5080 de 16 GB con margen amplio, usando el runtime lattice-ml con backend Metal y CUDA. El repositorio ocupa 8,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucles (looped MoE), cuantizacion vectorial hibrida VQ4D |
| Parametros totales | 26,4B (del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VQ4D-10b-sgn (2,625 bpw) en nucleo L06..L17; VQ4D-u8 (2,125 bpw) en capas externas L00..L05 y L18..L23; LoRA r=32 fusionada a Q8_0 en carga |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,0 GB; tamano efectivo declarado ~7,6 GiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE con bucles: un nucleo de capas (L06..L17) que se ejecuta tres pasadas, rodeado de capas externas (L00..L05 y L18..L23) que se ejecutan una sola vez. La cuantizacion se aplica de forma diferenciada: el nucleo usa VQ4D-10b-sgn a 2,625 bits por peso con una tabla SRAM half4 de 4 KB y 13,08 dB de SQNR; las capas externas usan VQ4D-u8 a 2,125 bpw con tabla de 2 KB y 10,20 dB de SQNR. Esta asignacion concentra mas precision en el nucleo, que se recorre tres veces y por tanto acumula mas error.

Sobre la cuantizacion se entrena una LoRA de recuperacion de rango 32 destilada por divergencia KL durante 400 pasos, con perdida que baja de 0,681 a 0,528. La LoRA se fusiona automaticamente en Q8_0 en tiempo de carga, con un 0% de sobrecoste en ejecucion segun la model card. No se proporcionan datos sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si hubo RLHF o DPO. El runtime objetivo es lattice-ml, con soporte para Metal en Apple Silicon y CUDA en NVIDIA.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base thinkingmachines/Inkling-2-Mini; no se detallan capacidades especificas en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo de pensamiento, vision, audio): no disponibles.
- Ejecucion en Apple Silicon (Metal) y NVIDIA CUDA mediante lattice-ml.
- Carga con fusion automatica de la LoRA de recuperacion en Q8_0.

## Casos de uso

- Despliegue local en Apple Silicon de 16 GB: el modelo ocupa unos 7,6 GiB, por lo que cabe con margen amplio en un Mac con 16 GB de memoria unificada y se ejecuta sobre Metal con lattice-ml.
- Inferencia en GPU de consumo: cabe en una RTX 5080 de 16 GB con margen amplio segun la model card, lo que permite usar un MoE de 26,4B en un equipo de sobremesa.
- Prototipado de aplicaciones con presupuesto de VRAM ajustado: al reducir un 26,4B a menos de 8 GiB, se puede mantener el modelo residente en memoria mientras se desarrollan pipelines de generacion de texto.
- Evaluacion comparativa de esquemas de cuantizacion: las dos tasas distintas (2,625 y 2,125 bpw) y sus SQNR asociados permiten medir el impacto de la precision del nucleo frente a las capas externas en tareas de generacion.
- Investigacion sobre cuantizacion vectorial por reticulado: el modelo sirve como caso de estudio reproducible de VQ4D con LoRA de recuperacion destilada por KL fusionada a Q8_0.
- Servicio de generacion de texto en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 del repositorio facilita su integracion en productos comerciales, sin perjuicio de las condiciones del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de calidad son los SQNR de cuantizacion declarados por el autor:

| Componente | Esquema | Bits por peso | Tabla SRAM | SQNR |
|---|---|---|---|---|
| Nucleo con bucles L06..L17 (3 pasadas) | VQ4D-10b-sgn | 2,625 bpw | 4 KB half4 | 13,08 dB |
| Capas externas L00..L05 y L18..L23 | VQ4D-u8 | 2,125 bpw | 2 KB half4 | 10,20 dB |
| LoRA de recuperacion (r=32, 400 pasos KL) | fusionada a Q8_0 | no disponible | no disponible | perdida 0,681 -> 0,528 |

## Requisitos de hardware

- VRAM estimada: unos 7,6 GiB para el modelo cuantizado completo, segun la model card; el repositorio en disco ocupa 8,0 GB.
- GPU recomendadas: Apple Silicon con 16 GB de memoria unificada (backend Metal) y NVIDIA RTX 5080 de 16 GB (backend CUDA), ambos con margen amplio segun el autor.
- Cabe en GPU de consumo: si, en la RTX 5080 de 16 GB citada y en equipos Apple Silicon de 16 GB. No se indican otras tarjetas.
- Opciones de despliegue: runtime lattice-ml (disponible en GitHub); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ufadev/Inkling-2-Mini-VQ4D-v2-Quality | 26,4B (MoE con bucles) | no disponible | VQ4D hibrida, ~7,6 GiB | Apache 2.0 | Hugging Face, 0 descargas |
| thinkingmachines/Inkling-2-Mini | 26,4B (MoE con bucles) | no disponible | pesos originales, tamano no disponible | no disponible | Hugging Face (modelo base) |
| Otras cuantizaciones VQ4D de Inkling-2-Mini | 26,4B (MoE con bucles) | no disponible | VQ4D, variantes no disponibles | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Los SQNR de 13,08 dB y 10,20 dB indican perdida de precision frente a los pesos originales; el impacto real en tareas no esta medido con benchmarks.
- La LoRA de recuperacion se destila con solo 400 pasos y una perdida final de 0,528, por lo que la recuperacion de calidad es parcial.
- El modelo base es un MoE con bucles; no se dispone de datos sobre parametros activos, contexto ni idiomas, lo que dificulta dimensionar el coste de inferencia.
- La licencia Apache 2.0 figura en este repositorio, pero no se especifica la licencia del modelo base thinkingmachines/Inkling-2-Mini, que puede imponer condiciones adicionales en uso comercial.
- El modelo depende del runtime lattice-ml, no de un formato estandar tipo GGUF o safetensors generico cargable en vLLM, llama.cpp u Ollama; la portabilidad es limitada.
- Repositorio sin descargas ni likes: no hay evidencia de uso en produccion ni validacion externa.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ufadev/Inkling-2-Mini-VQ4D-v2-Quality
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime lattice-ml: https://github.com/neolite/lattice-ml
