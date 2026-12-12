# rwb-ai/BerryLM-OS-GGUF

## Resumen

BerryLM-OS-GGUF es la version cuantizada en formato GGUF de BerryLM-OS, un modelo de lenguaje desarrollado por rwb-ai. Se trata de un modelo de arquitectura hibrida con mezcla de expertos (MoE) y atencion lineal, disenado especificamente para el idioma ruso y el ingles, con un modo de razonamiento ("thinking") activado por defecto. El modelo base cuenta con 407,48 millones de parametros totales, una cifra notablemente contenida que lo situa en la categoria de modelos pequenos, y esta publicado bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que el repositorio GGUF ofrece dos cuantizaciones (Q6_K y Q4_K_M) junto con un modelo borrador (DFlash2) para decodificacion especulativa, lo que permite acelerar la generacion entre 1,5x y 2,05x segun la tarea. Ademas, el modelo declara una ventana de contexto de 262.144 tokens (256k), un tamano extraordinariamente grande para su numero de parametros, lo que lo hace atractivo para tareas de contexto largo en ruso e ingles.

Sin embargo, existe una advertencia critica: los archivos requieren una version de llama.cpp con soporte para BerryLM que aun no se ha fusionado en la rama principal (pull request ggml-org/llama.cpp#30234). Hasta que se integre, las distribuciones oficiales de llama.cpp, Ollama y LM Studio no cargaran estos archivos, por lo que es necesario compilar llama.cpp desde el pull request.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida con mezcla de expertos (MoE) y atencion lineal |
| Parametros totales | 407.480.832 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256k) |
| Tipos de cuantizacion | Q6_K (14,1 GiB) y Q4_K_M (10,5 GiB); modelo borrador DFlash2 en BF16 (784 MiB) |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

BerryLM-OS emplea una arquitectura hibrida que combina mezcla de expertos (MoE) con atencion lineal, segun las etiquetas declaradas por el autor. No se dispone de informacion detallada sobre el numero de expertos, la proporcion de parametros activos por token ni la composicion exacta del dataset de entrenamiento en la informacion proporcionada. El modelo incorpora un modo de razonamiento (etiquetas think) activado por defecto, con una plantilla de chat que separa el contenido de razonamiento (`reasoning_content`) de la respuesta final.

La innovacion tecnica mas destacable del ecosistema es el modelo borrador DFlash2 para decodificacion especulativa: propone 7 tokens por paso que BerryLM-OS verifica en una sola pasada, garantizando que la distribucion de salida no cambia mientras se acelera la generacion. La model card reporta que el valor tau (tokens emitidos por paso de verificacion) se situa entre 4,49 y 5,66, dentro de +/-0,1 del obtenido por vLLM en las mismas peticiones, lo que indica que la cuantizacion no reduce la tasa de aceptacion. No se detalla si hubo RLHF, DPO u otras fases de alineacion.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con modo de razonamiento (thinking) activado por defecto y desactivable por peticion.
- Razonamiento multi-paso: el modo thinking permite cadenas de razonamiento internas separadas de la respuesta final.
- Generacion de codigo: la model card reporta evaluacion en HumanEval y MBPP.
- Razonamiento matematico: evaluado en GSM8K y MATH-500.
- Tool calling / function calling: soportado a traves de `llama-server` con peticiones estilo OpenAI; las llamadas se devuelven parseadas en `tool_calls`.
- Capacidades multilingues limitadas a ruso e ingles.
- Decodificacion especulativa mediante el modelo borrador DFlash2, con aceleracion verificada sin cambio en la distribucion de salida.
- Compatibilidad con endpoints estilo OpenAI a traves de `llama-server` (`/v1`).
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Atencion al cliente en ruso: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 262.144 tokens) gracias a su ventana de contexto, adecuado para historiales de cliente extensos o base de conocimiento inyectada en el prompt.
- Generacion de codigo en pipelines de CI/CD: con soporte de tool calling a traves de `llama-server`, puede integrarse en flujos automatizados de revision o generacion de parches, ejecutandose en local con cuantizacion Q4_K_M (10,5 GiB).
- Asistentes de razonamiento en local para desarrolladores: el modo thinking por defecto y su tamano contenido permiten desplegarlo en un Mac de 24 GB (Q6_K con contexto de 32k usa 15,2 GiB) sin depender de la nube.
- Procesamiento de documentos largos en ruso: la ventana de 256k tokens permite resumir o extraer informacion de articulos de Wikipedia, contratos o informes extensos en una sola pasada.
- Evaluacion de modelos y experimentacion academica: su licencia Apache 2.0 y su tamano pequeno lo hacen util para investigacion sobre arquitecturas MoE hibridas y decodificacion especulativa.
- Despliegue en entornos con recursos limitados: la cuantizacion Q4_K_M (10,5 GiB) permite inferencia en GPU de consumo, con un modelo borrador de solo 784 MiB que anade unos 0,8 GiB de memoria.
- Traduccion y generacion bilingue ru-en: el modelo declara soporte para ambos idiomas, util para tareas de traduccion o generacion de contenido en pares de idiomas.

## Benchmarks y rendimiento

La model card no publica resultados absolutos de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se reportan metricas de calidad de cuantizacion y de aceleracion especulativa.

Calidad de cuantizacion frente a BF16:

| Archivo | Tamano | Divergencia KL (en / ru) | Acuerdo top-1 (en / ru) |
|---|---|---|---|
| Q6_K | 14,1 GiB | 0,0062 / 0,0055 | 96,6 % / 97,4 % |
| Q4_K_M | 10,5 GiB | 0,0301 / 0,0238 | 92,5 % / 94,7 % |

Las metricas se midieron con `llama-perplexity` sobre wikitext-2 test (ingles, contexto 512, 147.900 tokens evaluados) y sobre 50 ventanas de 4.096 tokens de 75 articulos de Wikipedia en ruso (102.350 tokens evaluados).

Aceleracion con el modelo borrador DFlash2 (1 peticion a la vez, media de tres repeticiones):

| Tarea | Q6_K | Q4_K_M |
|---|---:|---:|
| GSM8K | 1,77x | 1,86x |
| HumanEval | 1,83x | 1,95x |
| MATH-500 | 1,91x | 2,05x |
| MBPP | 1,65x | 1,73x |
| MT-Bench | 1,51x | 1,61x |

## Requisitos de hardware

- VRAM estimada: Q6_K ocupa 14,1 GiB en disco y, con contexto de 32k, uso 15,2 GiB de memoria de GPU en un Apple M5 de 24 GB. Q4_K_M ocupa 10,5 GiB y, con contexto de 8k, necesita aproximadamente 11 GiB de memoria de GPU.
- Cache KV: el contexto completo de 256k requiere unos 5 GiB de KV cache; 16k ocupa unos 0,3 GiB y 32k unos 0,6 GiB. Es obligatorio pasar `-c` para evitar que llama.cpp arranque con el contexto completo.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090). La model card documenta pruebas en CUDA (una GPU) y en Apple M5 con Metal.
- GPU de consumo: cabe en un Mac de 24 GB (ambos archivos cargan completamente en GPU con el limite por defecto). En un Mac de 16 GB, Q4_K_M con contexto de 8k queda cerca del limite por defecto y puede requerir subir `iogpu.wired_limit_mb`.
- Opciones de despliegue: exclusivamente llama.cpp compilado desde el pull request #30234 (objetivos `llama-cli` y `llama-server`). Ollama, LM Studio y las versiones oficiales de llama.cpp no cargan estos archivos hasta que se fusione el PR.
- Modelo borrador: DFlash2 en BF16 (784 MiB) anade unos 0,8 GiB de memoria y se carga con `-md` y `-ngld 99`.
- Latencia y throughput: no se publican valores absolutos de tokens por segundo; solo se reportan los factores de aceleracion relativos de la tabla anterior.

## Comparativa con modelos similares

No se dispone de datos de benchmarks absolutos ni de comparaciones directas con otros modelos en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento fiable. A modo de contexto estructural:

| Modelo | Parametros totales | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| BerryLM-OS | 407,48 M | 262.144 | ru, en | Apache 2.0 | GGUF, safetensors |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia de un pull request no fusionado: los archivos GGUF no cargan en llama.cpp oficial, Ollama ni LM Studio hasta que se integre ggml-org/llama.cpp#30234. Esto limita seriamente su adopcion en produccion a corto plazo.
- Idiomas limitados a ruso e ingles; no se declara soporte para castellano ni otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad.
- No se publican datos sobre sesgos conocidos ni sobre el proceso de alineacion (RLHF/DPO).
- El modo thinking esta activado por defecto, lo que incrementa el consumo de tokens y la latencia si no se desactiva explicitamente.
- El contexto completo de 256k exige unos 5 GiB de KV cache, lo que puede agotar la memoria en equipos de gama media si no se ajusta `-c`.
- La cuantizacion Q4_K_M pierde algo de calidad (acuerdo top-1 del 92,5 % en ingles frente a BF16), aunque la model card la considera aceptable.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de una compilacion no oficial de llama.cpp anade riesgo operativo.
- No se dispone de informacion sobre el numero de parametros activos ni la configuracion de expertos, lo que dificulta estimar el coste real de inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rwb-ai/BerryLM-OS-GGUF
- Modelo base: https://huggingface.co/rwb-ai/BerryLM-OS
- Modelo borrador DFlash2: https://huggingface.co/rwb-ai/BerryLM-OS-DFlash2
- Pull request de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/30234
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
