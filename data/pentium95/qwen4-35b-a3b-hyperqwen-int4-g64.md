# Pentium95/Qwen4-35B-A3B-HyperQwen-int4-g64

## Resumen

Qwen4-35B-A3B-HyperQwen-int4-g64 es una cuantizacion del modelo multimodal Qwen4-35B-A3B del equipo Qwen, publicada por el usuario Pentium95 dentro del ecosistema de conversion HyperQwen. El modelo base es un transformer con mezcla de expertos (MoE) de 35B parametros nominales y 3B activos, con capacidad de entrada imagen-texto, y esta pensado para servir inferencia en una unica GPU de 24 GB. La particularidad de este checkpoint es que los expertos enrutados se almacenan en int4 GPTQ con grupo de 64, en lugar de NVFP4, manteniendo el resto de la conversion HyperQwen intacta.

La relevancia de esta publicacion es practica: demuestra que un MoE multimodal de esta escala puede caber en tarjetas de consumo como la RTX 3090 o la RTX 4090 con una degradacion de calidad medida y muy contenida respecto a la version NVFP4. El autor aporta mediciones de perplejidad (NLL por token), una prueba de QA aritmetico y divergencia KL frente a NVFP4 en documentos largos, lo que permite evaluar el compromiso entre tamano y fidelidad.

El repositorio es de reciente creacion (diciembre de 2026), no tiene descargas ni likes, y su uso requiere un parche especifico del fork HyperQwen. La licencia es Apache-2.0, heredada del modelo base. El numero real de parametros almacenados en safetensors es de 56.823.261.843, superior al nominal de 35B del nombre, lo que refleja la contabilidad del modelo completo incluyendo torre de vision, embeddings y capas auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con torre de vision, capa MTP y proyecciones GDN |
| Parametros totales | 56.823.261.843 (safetensors); nominal en el nombre: 35B |
| Parametros activos | 3B (A3B, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados en int4 GPTQ (grupo 64, simetrico, sin act-order); capas densas y LM head en int8; embeddings en NVFP4; expertos de la capa MTP en NVFP4; tabla PLE n-gram en FP8; sidecar int4 para proyecciones GDN; torre de vision en bf16 |
| Idiomas soportados | no disponible (la evaluacion del autor incluye documentos en ingles, italiano y codigo) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint HyperQwen) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos que activa aproximadamente 3B parametros por token, lo que reduce el coste computacional de inferencia frente a un denso del mismo tamano total. La conversion HyperQwen preserva la estructura del modelo e incorpora una torre de vision para entrada imagen-texto, una capa MTP (multi-token prediction) y una tabla PLE n-gram en FP8, ademas de proyecciones GDN con sidecar int4. Este checkpoint concreto no reentrena el modelo: solo recuantiza los pesos del modelo base.

El proceso de cuantizacion de los expertos se realizo con GPTQModel 7.14 en modo 4 bits simetrico, sin act-order y con grupo de 64, calibrado con enrutamiento real sobre un corpus mixto de aproximadamente 600.000 tokens que incluye paginas de documentos como imagenes, conversaciones agenticas, prosa y codigo. El resto de componentes mantiene la configuracion de la conversion HyperQwen original. No se dispone de informacion sobre el numero de tokens de preentrenamiento del modelo base, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general en el modelo base Qwen4-35B-A3B.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text), con torre de vision en bf16.
- Generacion de codigo, segun la evaluacion del autor sobre documentos de codigo de 76k a 97k tokens.
- Razonamiento aritmetico basico: el autor reporta 65/65 en una prueba de QA aritmetico, identica a la version NVFP4.
- Soporte de conversaciones agenticas, segun el corpus de calibracion empleado (chats agenticos).
- Capacidad de prediccion multi-token mediante la capa MTP, util para decodificacion especulativa en el servidor HyperQwen.
- Soporte multilingue: la evaluacion incluye documentos en ingles e italiano, aunque no se detalla la lista oficial de idiomas.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de consumo de 24 GB: el checkpoint ocupa 18,40 GiB de pesos en una RTX 3090 Ti, por lo que encaja en RTX 3090 y RTX 4090 con margen para cache KV, permitiendo servir un MoE multimodal de 35B en hardware de escritorio.
- Procesamiento de documentos escaneados: al aceptar imagen y texto, puede extraer y razonar sobre paginas de documentos renderizadas como imagenes, un escenario que el propio autor uso en el corpus de calibracion.
- Asistencia sobre repositorios de codigo extensos: la evaluacion KL se realizo sobre documentos de codigo de 76k a 97k tokens, lo que indica comportamiento estable en contextos largos para tareas de revision y explicacion de codigo.
- Agentes conversacionales multi-turno: el corpus de calibracion incluye chats agenticos, y la capa MTP acelera la decodificacion en despliegues de servidor con el parche HyperQwen.
- Analisis de documentacion tecnica multilingue: la evaluacion cubre documentos en ingles e italiano, adecuado para pipelines de resumen y busqueda sobre corpus en esos idiomas.
- Experimentacion e investigacion en cuantizacion: sirve como referencia reproducible para comparar int4 GPTQ grupo 64 frente a grupo 128 y NVFP4 en un MoE multimodal, con metricas de NLL y KL publicadas.
- Inferencia local con requisitos de privacidad: al caber en una sola GPU, permite ejecutar el modelo en estaciones de trabajo sin enviar datos a la nube.

## Benchmarks y rendimiento

El autor publica mediciones comparativas sobre una RTX 3090 Ti con la misma build para las tres variantes:

| Metrica | NVFP4 expertos | int4 g128 | int4 g64 (este) |
|---|---|---|---|
| Pesos en la tarjeta | 19,34 GiB | 17,94 GiB | 18,40 GiB |
| NLL por token, set mixto | 1,8986 | 1,9105 | 1,9049 |
| QA aritmetico | 65/65 | 65/65 | 65/65 |
| KL top-5 frente a NVFP4, documentos de codigo (76k-97k tokens, mas de 32k) | – | 0,022 | 0,020 |
| KL top-5 frente a NVFP4, documentos en ingles | – | 0,50 | 0,47 |
| KL top-5 frente a NVFP4, documentos en italiano | – | 0,074 | 0,067 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 18,40 GiB solo para pesos en el caso int4 g64, medido en RTX 3090 Ti; hay que sumar cache KV y activaciones, por lo que se recomienda una GPU de 24 GB o superior.
- GPU recomendadas: RTX 3090, RTX 3090 Ti y RTX 4090 (24 GB), que es el objetivo declarado del autor. Para mayor margen de contexto, A100 40/80 GB o H100.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB; en tarjetas de 16 GB no cabe con esta configuracion.
- Opciones de despliegue: servidor HyperQwen con el parche `moe-int4-experts` (INT4_PB_WO, Marlin WNA16) del PR syv-ai/HyperQwen#521; comando `MODE=mtp MODEL=<directorio> bash qwen4/serve.sh`, con `VISION=1` para habilitar la torre de vision. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HyperQwen-int4-g64 (este) | 35B nominales, 3B activos | no disponible | int4 GPTQ g64 + int8/NVFP4/FP8 mixto | Apache-2.0 | Hugging Face, requiere parche HyperQwen |
| Qwen4-35B-A3B-HyperQwen-int4-g128 | 35B nominales, 3B activos | no disponible | int4 GPTQ g128 + mixto | Apache-2.0 | Hugging Face, requiere parche HyperQwen |
| Qwen4-35B-A3B-HyperQwen (NVFP4) | 35B nominales, 3B activos | no disponible | expertos NVFP4 | Apache-2.0 | Hugging Face, requiere HyperQwen |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, 3B activos | no disponible | bf16 original | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Repositorio sin descargas ni likes y de creacion muy reciente: no hay validacion independiente de las metricas publicadas.
- Requiere un parche no fusionado del fork HyperQwen (PR #521); sin el, el checkpoint no se puede servir correctamente.
- La cuantizacion int4 introduce degradacion medible: NLL de 1,9049 frente a 1,8986 en NVFP4, y divergencia KL de 0,47 en documentos en ingles, superior a la de codigo e italiano.
- La calibracion se hizo con unos 600.000 tokens de un corpus concreto; dominios alejados de esa distribucion pueden degradarse mas.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de sesgo ni de seguridad para esta cuantizacion.
- Idiomas oficiales no documentados; la evaluacion solo cubre ingles, italiano y codigo.
- Longitud de contexto no disponible; la evaluacion KL llega a documentos de 76k-97k tokens, pero no se especifica el maximo soportado.
- Licencia Apache-2.0 permite uso comercial, pero el autor solo recuantiza pesos del equipo Qwen y no ofrece garantias adicionales.
- El pipeline declarado es image-text-to-text, pero la torre de vision se omite por defecto si no se activa `VISION=1`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pentium95/Qwen4-35B-A3B-HyperQwen-int4-g64
- Version grupo 128: https://huggingface.co/Pentium95/Qwen4-35B-A3B-HyperQwen-int4-g128
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Equipo Qwen en Hugging Face: https://huggingface.co/Qwen
- Repositorio HyperQwen: https://github.com/syv-ai/HyperQwen
- Pull request del parche moe-int4-experts: https://github.com/syv-ai/HyperQwen/pull/521
