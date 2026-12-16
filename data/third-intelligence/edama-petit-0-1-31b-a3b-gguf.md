# third-intelligence/edama-petit-0.1-31b-a3b-gguf

## Resumen

edama-petit-0.1-31b-a3b-gguf es la version cuantizada en formato GGUF del modelo de razonamiento edama-petit-0.1-31b-a3b, desarrollado desde cero por Third Intelligence con enfasis en japones e ingles. Se trata de un modelo de tipo Mixture-of-Experts (MoE) con 31.224.254.364 parametros totales y aproximadamente 3.2B activos por token, construido sobre una arquitectura hibrida Mamba-2 + atencion + MoE basada en la arquitectura NVIDIA Nemotron 3 Nano.

La relevancia de esta publicacion radica en que ofrece el modelo en un formato consumible por llama.cpp, con cinco niveles de cuantizacion (Q4_0, Q4_K_M, Q5_K_M, Q8_0 y NVFP4) que van de 17,8 GB a 33,2 GB, lo que permite ejecutarlo en hardware de consumo con suficiente memoria. El modelo se distribuye como research preview bajo licencia Apache 2.0, con tokenizer y plantilla de chat embebidos en cada archivo GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + atencion + MoE (basada en NVIDIA Nemotron 3 Nano) |
| Parametros totales | 31.224.254.364 (31,2B) |
| Parametros activos | Aproximadamente 3,2B por token |
| Longitud de contexto | 32K-64K tokens (contexto verificado solo hasta ~64K) |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q5_K_M, Q8_0, NVFP4 |
| Idiomas soportados | Japones e ingles principalmente |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida que combina capas Mamba-2 (modelo de espacio de estados) con capas de atencion y bloques Mixture-of-Experts, siguiendo el diseno de NVIDIA Nemotron 3 Nano. Con 31,2B parametros totales y unos 3,2B activos por token, el coste computacional por token es comparable al de un modelo denso de ~3B, lo que explica su viabilidad en GPU de consumo a pesar del tamano total de los pesos.

Los archivos GGUF se han cuantizado con importance matrix usando los presets estandar de llama.cpp. Una particularidad tecnica relevante es que las matrices de expertos tienen anchuras de 2.688 y 1.856, que no son multiplos del bloque de 256 elementos de los K-quants, por lo que llama.cpp almacena esas matrices como Q5_0/Q5_1 o Q8_0. Esto hace que Q4_K_M y Q5_K_M ocupen mas espacio que los mismos presets en otros modelos de tamano similar. El archivo NVFP4 contiene los mismos pesos cuantizados que edama-petit-0.1-31b-a3b-nvfp4, reempaquetados a GGUF. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento (thinking) activado por defecto en la plantilla de chat.
- Razonamiento multi-paso mediante bloques think, con presupuesto de pensamiento recomendado de 32.768 tokens y cierre forzado seguido de hasta 4.096 tokens de respuesta.
- Soporte multilingue centrado en japones e ingles.
- Capacidad de function calling debil, segun los problemas conocidos declarados por el autor.
- Compatible con la API OpenAI de llama-server (`http://localhost:8080/v1`) gracias a la plantilla de chat embebida y al flag `--jinja`.
- No se declaran capacidades de vision, audio ni tool calling robusto.

## Casos de uso

- Evaluacion de investigacion en razonamiento: el modelo esta marcado como research preview y sus pesos cuantizados permiten reproducir experimentos de razonamiento en un solo equipo con GPU de consumo, sin necesidad de infraestructura de datacenter.
- Procesamiento de texto en japones e ingles: su enfoque bilingue lo hace adecuado para tareas de generacion y resumen en japones, un nicho con menos opciones open source de calidad, siempre normalizando la entrada a NFC antes de la tokenizacion.
- Asistentes conversacionales locales: con la API compatible con OpenAI de llama-server, puede desplegarse como backend de un chat local en una estacion de trabajo con 24-34 GB de VRAM.
- Prototipado de pipelines de razonamiento con presupuesto de tokens: el mecanismo de cierre forzado del bloque think permite controlar el coste de inferencia en tareas de analisis complejo.
- Experimentacion con arquitecturas hibridas Mamba-2 + MoE: util para investigadores que quieran comparar el rendimiento de esta familia de arquitecturas frente a transformers densos en tareas de generacion.
- Generacion de codigo y matematicas en fase exploratoria: no validado para produccion, pero apto para benchmarks internos y comparativas de modelos.
- Despliegue en Apple Silicon mediante MLX-LM usando el repositorio hermano edama-petit-0.1-31b-a3b-mlx (4-bit, 8-bit, NVFP4).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de estos archivos GGUF en la informacion disponible. La model card indica que los resultados de benchmarks del modelo base se midieron con pesos BF16 y que las puntuaciones de los archivos GGUF no se han medido.

## Requisitos de hardware

- VRAM estimada para inferencia: 17,8 GB (Q4_0), 19,6 GB (NVFP4), 24,2 GB (Q4_K_M), 25,7 GB (Q5_K_M) y 33,2 GB (Q8_0), mas el margen para la cache KV segun el contexto (32K-64K tokens).
- GPU recomendadas: A100, H100 o similares para el formato BF16 (unos 62 GB de pesos); RTX 4090 (24 GB) puede ejecutar Q4_0 y NVFP4, y Q4_K_M al limite; GPUs de 32 GB o mas (RTX 5090, A6000) permiten Q5_K_M y Q8_0 con comodidad.
- Cabe en GPU de consumo: si, en RTX 4090 con cuantizaciones Q4_0, NVFP4 o Q4_K_M, y en Apple Silicon con los formatos MLX de 19,6-34,5 GB.
- Opciones de despliegue: llama.cpp (llama-server con `--jinja -ngl 99 -c 32768`), vLLM y Transformers para BF16/FP8/NVFP4, MLX-LM en Apple Silicon.
- Latencia y throughput estimados: no disponibles. El autor recomienda temperatura 1.0, top_p 0.95, top_k 20 y presence_penalty 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| edama-petit-0.1-31b-a3b-gguf | 31,2B totales / ~3,2B activos | 32K-64K | Benchmarks GGUF no medidos | Apache 2.0 | GGUF, BF16, FP8, NVFP4, MLX |
| NVIDIA Nemotron 3 Nano (arquitectura de referencia) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Otros MoE de ~30B con ~3B activos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Es un research preview: no validado para produccion y no debe usarse en decisiones que afecten a salud, seguridad, derechos o finanzas.
- Razonamiento inestable en problemas dificiles, segun los problemas conocidos del modelo base.
- Function calling debil, lo que limita su uso en pipelines de agentes que dependan de herramientas.
- Contexto verificado solo hasta aproximadamente 64K tokens; no asumir ventanas mayores.
- Rendimiento de los GGUF sin medir: los benchmarks del modelo base corresponden a pesos BF16.
- Tokenizacion sensible a la normalizacion Unicode: es obligatorio aplicar `unicodedata.normalize("NFC", text)` antes de enviar texto, ya que los caracteres descompuestos (por ejemplo, kana con dakuten separado) se tokenizan de forma distinta.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican las advertencias generales de modelos de razonamiento en preview.
- Idiomas: solo japones e ingles; el rendimiento en castellano no esta garantizado.
- Licencia Apache 2.0: permite uso comercial, pero la condicion de research preview desaconseja su empleo en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-gguf
- Modelo base (BF16): https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- Version FP8: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-fp8
- Version NVFP4: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-nvfp4
- Version MLX: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-mlx
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de referencia de llama.cpp: https://github.com/ggml-org/llama.cpp/tree/a10292098171621ff1daae85e880f6db0c0aeea4
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
