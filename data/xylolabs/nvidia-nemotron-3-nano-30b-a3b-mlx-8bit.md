# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit es una cuantizacion a 8 bits en formato MLX del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, publicada por Xylolabs el 4 de diciembre de 2026. El modelo base pertenece a la familia Nemotron 3 Nano de NVIDIA y emplea una arquitectura Nemotron-H de tipo MoE (mixture of experts) con 30B parametros totales y aproximadamente 3B activos por token, segun indica el propio identificador del modelo.

La relevancia de esta ficha radica en que ofrece una version optimizada especificamente para Apple Silicon mediante el framework MLX y mlx-lm, lo que permite ejecutar localmente en Mac un modelo de categoria 30B con cuantizacion de 8 bits que ocupa 33,56 GB en disco. Frente a la cuantizacion a 4 bits del mismo autor, esta version a 8 bits conserva una fidelidad numerica alta respecto al BF16 de referencia, con una divergencia KL media de 0,01692 y una concordancia top-1 del 95,45 % en WikiText-2.

Al ser una cuantizacion derivada, sus capacidades conversacionales y de generacion de texto coinciden con las del modelo base, pero la ficha debe leerse con las advertencias propias de un artefacto cuantizado de terceros: la licencia se hereda de NVIDIA y el modelo esta pensado para inferencia local en Mac, no para servidores con GPU de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (tag `nemotron_h`), MoE, con codigo personalizado (`custom_code`) |
| Parametros totales | 30B (segun el identificador del modelo; recuento no verificado) |
| Parametros activos | aproximadamente 3B (segun el identificador del modelo; no disponible en metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine con group size 64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License (`license: other`) |
| Formato de pesos | safetensors, libreria `mlx`, tamano del repo 33,6 GB |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion de Xylolabs sobre el checkpoint BF16 de NVIDIA (`bf77c317`), con arquitectura Nemotron-H y clave de mezcla de expertos MoE. El proceso de cuantizacion es de 8 bits affine con group size 64, manteniendo las normas, las escalas y los sesgos en BF16 para reducir la perdida de precision en capas sensibles. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base ha pasado por RLHF o DPO, ya que la model card del artefacto no los detalla.

La novedad tecnica mas destacable del artefacto es la escalera de fidelidad reportada por el autor: frente al BF16 de referencia, la version MLX 8-bit obtiene una divergencia KL media de 0,01692 y una concordancia top-1 del 95,45 % en WikiText-2, y 0,00802 con 96,11 % en texto reservado. La version MLX 4-bit del mismo autor, con 18,87 GB, obtiene 0,02905 y 93,01 % en WikiText-2. El autor publica tambien un fichero BENCHMARKS.md con las comparaciones completas y dos graficas de divergencia KL y concordancia top-1.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun los tags `text-generation` y `conversational`.
- Razonamiento y generacion de codigo: no hay documentacion especifica en la model card mas alla de los tags; la ejecucion con agentes de codigo se menciona en el quickstart.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: la model card incluye un quickstart con agentes de codigo, pero sin detalle de capacidades de tool use.
- Capacidades multilingues: no disponibles; el modelo no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac para prototipado de asistentes conversacionales: el modelo ocupa 33,56 GB y cabe en equipos Apple Silicon con 48 GB o mas de memoria unificada, ejecutandose con `mlx_lm.generate` sin dependencia de GPU de NVIDIA.
- Desarrollo de aplicaciones de generacion de texto offline en portatiles Mac: permite trabajar con un modelo de clase 30B sin conexion y sin exponer datos a servicios en la nube.
- Generacion de codigo y asistencia de programacion en entornos de escritorio: el quickstart de la model card esta orientado a agentes de codigo que ejecutan el modelo dentro de mlx-lm.
- Experimentacion en investigacion con cuantizacion y fidelidad numerica: esta ficha y su hermana a 4 bits permiten comparar el compromiso entre tamano (33,56 GB frente a 18,87 GB) y fidelidad respecto al BF16 (KL de 0,01692 frente a 0,02905).
- Evaluacion de arquitecturas MoE en Apple Silicon: el modelo activa una fraccion pequena de sus parametros por token, lo que resulta util para medir throughput y consumo de memoria en MLX con arquitecturas Nemotron-H.
- Despliegue en siempre-conectado Mac mini con 48 GB para tareas de generacion de texto por lotes: el modelo cabe en memoria unificada junto con el sistema operativo, aunque el margen es modesto y conviene vigilar el overhead de mlx-lm.
- Pruebas de integracion en pipelines de inferencia de terceros: al ser una cuantizacion no oficial, sirve como checkpoint de referencia para validar la compatibilidad de conversores y herramientas de MLX con modelos Nemotron-H.

## Benchmarks y rendimiento

| Criterio | MLX 8-bit (33,56 GB) | MLX 4-bit OBS (18,87 GB) |
|---|---:|---:|
| WikiText-2 KL | 0,01692 | 0,02905 |
| WikiText-2 top-1 | 95,45 % | 93,01 % |
| Texto reservado KL | 0,00802 | 0,03098 |
| Texto reservado top-1 | 96,11 % | 92,62 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 33,56 GB; la model card indica que cabe en Mac con 48 GB de memoria unificada, 64 GB, 128 GB y 256 GB (MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra).
- GPU recomendadas: Apple Silicon con memoria unificada de 48 GB o superior; no hay soporte documentado para GPU de NVIDIA en este artefacto, al estar en formato MLX.
- Cabe en GPU de consumo: si, en Mac de consumo con 48 GB o mas de memoria unificada; en GPU de NVIDIA de consumo no aplica directamente porque el formato de pesos es MLX y la densidad del repo (33,56 GB) supera la VRAM de tarjetas de 24 GB.
- Opciones de despliegue: mlx-lm (libreria declarada `mlx`); el autor publica una guia en modelzoo.xylolabs.com; no hay informacion de soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Nemotron-3-Nano-30B-A3B MLX 8-bit | 30B totales / ~3B activos | no disponible | MLX safetensors (33,56 GB) | NVIDIA Nemotron Open Model License | Hugging Face, 612 descargas |
| Xylolabs Nemotron-3-Nano-30B-A3B MLX 4-bit (OBS) | 30B totales / ~3B activos | no disponible | MLX safetensors (18,87 GB) | NVIDIA Nemotron Open Model License | Hugging Face |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B totales / ~3B activos | no disponible | safetensors BF16 | NVIDIA Nemotron Open Model License | Hugging Face (modelo base) |

No se dispone de datos sobre modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo base no documenta sesgos en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado para este artefacto; al ser una cuantizacion a 8 bits, la fidelidad respecto al BF16 es alta (95,45 % top-1 en WikiText-2), pero la evaluacion se limita a divergencia KL y concordancia top-1, no a tareas de hecho o razonamiento.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles; no se debe asumir cobertura multilingue.
- Restricciones de licencia: hereda la NVIDIA Nemotron Open Model License del modelo base; la reutilizacion comercial y la redistribucion estan sujetas a los terminos de esa licencia, no a una licencia permisiva generica. Conviene revisar LICENSE, CODE_LICENSE y NOTICE antes de produccion.
- Cuantizacion de terceros: no es un checkpoint oficial de NVIDIA; el autor es Xylolabs y el recuento de parametros no esta verificado. La integridad y el cumplimiento de la licencia en la redistribucion corren por cuenta del publicador.
- Codigo personalizado: el artefacto requiere `trust_remote_code` (tag `custom_code`), lo que implica confiar en codigo de la arquitectura Nemotron-H no revisado por la plataforma.
- Margen de memoria ajustado: con 33,56 GB de pesos, los Mac de 48 GB operan con holgura limitada; la longitud de contexto y el tamanio del KV cache pueden forzar reducciones.
- Soporte limitado de ecosistema: solo documentado para mlx-lm; no hay soporte confirmado en vLLM, llama.cpp, Ollama ni TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit
- Guia run del Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del publicador: https://github.com/XylolabsInc/tensix-bfp-gptq
