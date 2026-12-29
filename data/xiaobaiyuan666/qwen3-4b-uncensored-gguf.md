# xiaobaiyuan666/Qwen3-4B-Uncensored-GGUF

## Resumen

Xiaobaiyuan666/Qwen3-4B-Uncensored-GGUF es una cuantizacion en formato GGUF (Q6_K) de la variante "Uncensored" de Qwen3-4B, un modelo de 4.022.468.096 parametros derivado de la familia Qwen3 de Alibaba. Lo publica el usuario xiaobaiyuan666 (XBY) dentro de su serie de modelos "sin censura" orientada a ejecucion local con llama.cpp.

La relevancia de esta publicacion es doble. Por un lado, ofrece una version de Qwen3-4B en un unico archivo GGUF de 3,31 GB, compatible con llama.cpp y con el endpoint estandar de Hugging Face, lo que facilita su despliegue en hardware modesto. Por otro lado, advertencia importante, no se trata de un convertido directo desde el modelo original: el autor partio de su propio checkpoint MLX 8-bit, lo desconverto a F16 y volvio a cuantizar a Q6_K, un proceso de cuantizacion en dos pasos que acumula perdida de informacion y puede alterar las respuestas generadas.

No consta que exista un proceso de fine-tuning documentado unicamente por los metadatos; la etiqueta "uncensored" es el nombre de la serie y el propio autor aclara que el modelo puede seguir rechazando peticiones. La ficha no dispone de datos sobre idiomas soportados ni de un informe detallado de arquitectura mas alla de la herencia de Qwen3-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3-4B (no detallada en la informacion disponible) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible; el ejemplo de ejecucion usa `-c 4096` y se reporta una prueba de recuperacion con 7.038 tokens de entrada |
| Tipos de cuantizacion | Q6_K (unico archivo publicado en el repo GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base MLX 8-bit) |

## Arquitectura y entrenamiento

La informacion disponible no detalla una arquitectura propia: el modelo es un requantizado del checkpoint MLX 8-bit de XBY, que a su vez parte de Qwen3-4B. La model card describe explicitamente la cadena: desconvertir el MLX 8-bit a F16 y desde ahi cuantizar a Q6_K. No se publican datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones especificas del checkpoint intermedio.

El punto tecnico a destacar es precisamente ese doble proceso de cuantizacion. El autor advierte que el intermedio en F16 conserva el error de la cuantizacion original a 8 bits y que la segunda cuantizacion puede modificar las respuestas. La etiqueta "Uncensored" indica la intencion de la serie, pero no se documenta que tecnicas de reduccion de rechazos se aplicaron.

## Capacidades

- Generacion de texto conversacional en un unico turno y multipaso, segun el tag `conversational` y los ejemplos de ejecucion del autor.
- Ejecucion local con llama.cpp y `llama-server`, con soporte para modo de razonamiento configurable (`--reasoning off` en el ejemplo de la model card).
- Soporte de plantilla de chat estilo Jinja (`--jinja`, `--reasoning-format deepseek` en la orden de ejemplo).
- Compatible con los endpoints gestionados de Hugging Face (`endpoints_compatible`).
- Capacidades multilingues no documentadas en la informacion disponible.
- No se documentan capacidades de vision, audio ni tool calling en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo: el archivo Q6_K de 3,31 GB se carga en llama.cpp y permite inferencia offline con una linea de comandos, util para entornos sin acceso a la nube o con requisitos de privacidad.
- Prototipado rapido de chatbots en macOS: la model card reporta 76,38 tokens/s extremo a extremo en un Apple M5 Max con 128 GiB, lo que lo hace apto para demos interactivas de baja latencia (76,1 ms hasta el primer token).
- Generacion de codigo exploratoria: aunque el propio benchmark del autor indica un resultado modesto en reparacion estricta de Python (1/9), puede usarse como asistente auxiliar para esbozar funciones o explicar codigo.
- Recuperacion de informacion sobre entradas largas: la prueba documentada de 7.038 tokens (1/1 aciertos) sugiere que puede utilizarse para preguntas sobre documentos extensos con prompt-engineering adecuado, siempre con el contexto configurado en llama.cpp.
- Servicio multiusuario ligero: con `-np 2` el autor mide 52,94 tokens/s agregados en dos flujos y un TTFT mediano de 68,9 ms, suficiente para un grupo pequeno de usuarios concurrentes en hardware de gama alta.
- Investigacion sobre alineacion y censura: la etiqueta "Uncensored" y la comparativa con Qwen3-4B base lo convierten en un objeto de estudio para medir cambios en rechazos y calidad, teniendo en cuenta que el autor reconoce que sigue habiendo rechazos.
- Evaluacion de calidad tras cuantizacion secuencial: los archivos de benchmark incluidos (`benchmarks/README.md`, `benchmarks/results.json`) permiten reproducir y comparar el impacto del doble proceso de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. Si se publican las metricas locales del autor con llama.cpp Metal sobre un Apple M5 Max (128 GiB), tres rondas en caliente, 96 tokens por peticion:

| Metrica | Resultado |
|---|---|
| Comprobacion de formato | 4/5 |
| Aciertos de palabras clave en preguntas cotidianas | 12/12 |
| Reparacion estricta de Python | 1/9 |
| Casos de prueba superados | 160/576 |
| Velocidad extremo a extremo, un flujo | 76,38 tokens/s |
| Velocidad de decodificacion, un flujo | 80,47 tokens/s |
| Velocidad agregada, dos flujos | 52,94 tokens/s |
| TTFT mediano, dos flujos | 68,9 ms |
| Recuperacion con entrada de 7.038 tokens | 1/1 |

No hay comparaciones con Qwen3-4B original u otros modelos en la informacion proporcionada.

## Requisitos de hardware

- Tamano del archivo GGUF: 3,31 GB; el repo completo ocupa 3,3 GB.
- VRAM estimada para inferencia: no disponible como dato oficial; con 3,31 GB de pesos Q6_K mas cache de contexto (4096 tokens en el ejemplo), cabria en GPUs de consumo con 8 GB o mas, aunque el dato no esta publicado.
- GPU recomendadas: la unica medicion publicada es en Apple M5 Max con 128 GiB; no se documentan resultados en A100, H100 ni RTX 4090.
- Cabida en GPU de consumo: no confirmado por el autor, pero el tamano del archivo es compatible con GPUs de 8 GB o mas.
- Opciones de despliegue: llama.cpp (`llama-server -m ... -c 4096 -np 1 -ngl all`) y, por los tags del repo, endpoints de Hugging Face. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 76,38 tokens/s extremo a extremo y 76,1 ms hasta el primer token (un flujo); 52,94 tokens/s agregados y 68,9 ms de TTFT mediano (dos flujos), en Apple M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xiaobaiyuan666/Qwen3-4B-Uncensored-GGUF | 4,02 B | no disponible (ejemplo con 4096) | Metricas locales del autor (tabla anterior) | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-4B (original) | 4,02 B (familia) | no disponible en esta ficha | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| Xiaobaiyuan666/Qwen3-4B-Uncensored-MLX-8bit | 4,02 B | no disponible | no disponible | Apache-2.0 | Hugging Face (modelo base de este GGUF) |

Nota: no se dispone de datos de rendimiento comparables para los modelos originales en la informacion proporcionada, por lo que la comparativa se limita a la genealogia documentada por el autor (Qwen original -> MLX 8-bit de mlx-community -> XBY MLX 8-bit -> GGUF Q6_K).

## Limitaciones y advertencias

- Doble cuantizacion: el modelo se obtuvo desconvertiendo un MLX 8-bit a F16 y requantizando a Q6_K; el autor advierte que se conserva el error de la primera cuantizacion y que la segunda puede cambiar las respuestas.
- Etiqueta "uncensored" no garantizada: el propio autor aclara que el modelo puede seguir rechazando peticiones; no debe asumirse ausencia de filtros.
- Rendimiento de codigo bajo en el benchmark del autor: 1/9 en reparacion estricta de Python y 160/576 casos superados en el conjunto total.
- Idiomas no documentados: no hay informacion sobre cobertura multilingue; la model card esta en chino e ingles.
- Contexto: no se publica la ventana maxima del modelo; el ejemplo usa 4096 tokens y la unica prueba larga es de 7.038 tokens.
- Sin datos de sesgos ni de alucinacion: no se publica evaluacion al respecto.
- Licencia Apache-2.0: permite uso comercial con atribucion, pero el requisito de citar y conservar avisos aplica; conviene revisar el archivo LICENSE del repo.
- Reputacion del repo: 0 descargas y 0 likes en el momento de la consulta, y publicacion muy reciente (2026-12-29); no hay validacion independiente de las metricas declaradas.

## Enlaces

- Repositorio Hugging Face del modelo: https://huggingface.co/xiaobaiyuan666/Qwen3-4B-Uncensored-GGUF
- Modelo base MLX 8-bit: https://huggingface.co/xiaobaiyuan666/Qwen3-4B-Uncensored-MLX-8bit/tree/0251d64648c5168f89a0d29177649d36dd6e9434
- Qwen3-4B original: https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
- Convertido MLX de mlx-community: https://huggingface.co/mlx-community/Qwen3-4B-8bit/tree/0348ad770d2ae658ca47b0579b2d2c37b20bbcac
- Indice de modelos XBY: https://huggingface.co/spaces/xiaobaiyuan666/xby-models
- Perfil del autor: https://huggingface.co/xiaobaiyuan666
- Benchmarks: benchmarks/README.md y benchmarks/results.json (incluidos en el repositorio)
- Registro de construccion: CHANGES.md (incluido en el repositorio)
- Sumas SHA-256: SHA256SUMS (incluido en el repositorio)
- Licencia: LICENSE (Apache 2.0, incluida en el repositorio)
