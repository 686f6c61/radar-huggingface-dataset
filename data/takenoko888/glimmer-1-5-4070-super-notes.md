# takenoko888/glimmer-1.5-4070-super-notes

## Resumen

`takenoko888/glimmer-1.5-4070-super-notes` es una redistribucion no oficial del GGUF Q4_K de Muse-Glimmer-1.5-30B de Meta, junto con el borrador DFlash-2 correspondiente, publicada por el usuario takenoko888. No se ha entrenado, recuantizado ni modificado ningun peso: se trata del mismo fichero oficial de Meta (15,69 GB) acompanado de un borrador de decodificacion especulativa (1,88 GB) y de una guia de configuracion para ejecutarlo en local.

El interes de la publicacion es practico: documenta una configuracion concreta y medida para servir un modelo de 27.854.794.240 parametros en una GPU de consumo de 12 GB (RTX 4070 SUPER) mediante llama.cpp, con un perfil diario de 8.192 tokens de contexto, 24 capas en GPU y decodificacion especulativa DFlash-2 con hasta 15 tokens de borrador. El repositorio ocupa 17,6 GB y se distribuye bajo licencia Apache 2.0.

No es un modelo nuevo ni una release oficial de Meta: es una ficha de rendimiento reproducible para inferencia local en texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, segun el ecosistema llama.cpp) |
| Parametros totales | 27.854.794.240 |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens en el perfil diario documentado (limite maximo del modelo base: no disponible) |
| Tipos de cuantizacion | Q4_K (INT4) para pesos y borrador; cache K/V en F16 |
| Idiomas soportados | no disponible (se prueba con entrada sintetica en japones) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no aporta informacion sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B ni sobre sus datos de entrenamiento, numero de tokens, composicion del dataset o si hubo RLHF/DPO. Lo unico verificable es que los pesos provienen del GGUF oficial de Meta en cuantizacion INT4 Q4_K (15,69 GB) y que se acompana de un borrador DFlash-2 del mismo modelo (1,88 GB) que actua como modelo auxiliar para decodificacion especulativa.

La innovacion tecnica destacable de esta publicacion es la configuracion de decodificacion especulativa DFlash-2 en llama.cpp: hasta 15 tokens de borrador, borrador completamente en GPU, Flash Attention activado, cache K/V en F16, batch y ubatch de 64, 24 capas del modelo en GPU y 12 hilos de CPU. El runtime empleado es llama.cpp b13418 sobre Windows 11 x64 con CUDA 12.4.

## Capacidades

- Generacion de texto en modo conversacional (tag `conversational` en el Hub).
- Razonamiento aritmetico basico: en una prueba corta con 512 tokens de contexto se midio una respuesta correcta a un prompt aritmetico.
- Manejo de entradas largas: el perfil documentado admite 8.192 tokens que cubren entrada, historial y salida.
- Reutilizacion de cache de prompt: en una repeticion identica de una entrada de 3.369 tokens se reutilizaron 3.368 tokens de prompt, reduciendo el tiempo total de 38,07 s a 9,38 s.
- Soporte multilingue: no confirmado; la unica prueba documentada usa una entrada sintetica en japones, sin evaluacion de calidad.
- Capacidades de vision: no incluidas; el adaptador de vision no se distribuye y las pruebas son solo de texto.
- Tool calling, function calling y uso como agente: no disponible en la documentacion.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: el caso principal documentado. Con 24 capas en GPU y 12 hilos de CPU, el modelo cabe en 12 GB de VRAM con un pico medido de aproximadamente 10.715 MiB en el perfil de 8K, lo que permite ejecutarlo en un equipo de escritorio con RTX 4070 SUPER.
- Asistentes de texto con historial medio: el perfil de 8.192 tokens cubre conversaciones de varios turnos con contexto acumulado sin necesidad de context shift, adecuado para tareas de redaccion, resumen y preguntas sobre documentos cortos.
- Procesamiento de prompts repetidos o plantillas: la reutilizacion de cache de prompt reduce el tiempo total de 38,07 s a 9,38 s en una repeticion identica de 3.369 tokens, util en pipelines que reenvian el mismo prefijo (por ejemplo, instrucciones de sistema fijas mas una consulta variable).
- Evaluacion comparativa de decodificacion especulativa: la configuracion DFlash-2 con hasta 15 tokens de borrador sirve como referencia reproducible para medir el impacto de la especulacion en throughput con llama.cpp b13418 sobre Windows y CUDA 12.4.
- Entorno de desarrollo sin GPU de datacenter: al combinar 24 capas en GPU y 12 hilos de CPU, el montaje permite trabajar con un modelo de casi 28.000 millones de parametros en una estacion de trabajo con 32 GB de RAM y una GPU de 12 GB, sin recurrir a A100 o H100.
- Validacion de cuantizacion INT4 en produccion ligera: el fichero Q4_K de 15,69 GB permite evaluar la perdida de calidad de la cuantizacion INT4 frente a los pesos originales antes de desplegar en un servidor con llama-server y un solo request concurrente (`-np 1`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos son mediciones de rendimiento de una sola maquina, no de precision:

| Prueba | Configuracion | Resultado |
|---|---|---|
| Entrada sintetica en japones de 6.078 tokens | Perfil diario 8K, `-ngl 24`, DFlash-2 hasta 15 borradores | 51,1 s de prefill; 140 tokens de salida en unos 8,0 s (17,45 tok/s); unos 59 s totales |
| Repeticion inmediata de la misma entrada de 3.369 tokens | Mismo perfil | 3.368 tokens de prompt reutilizados; de 38,07 s a 9,38 s totales; salida identica en esta prueba |
| Prueba corta aislada de aritmetica | Contexto 512, `-ngl 26` | 38,86 tok/s; no representativo del perfil diario 8K |

Pico de memoria GPU en la prueba de 8K: aproximadamente 10.715 MiB, medido a nivel de sistema. El throughput de generacion excluye prefill y arranque. El resultado de cache aplica a repeticiones identicas, no a prompts modificados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10.715 MiB de pico a nivel de sistema con el perfil de 8.192 tokens, 24 capas en GPU y cache K/V en F16.
- Tamanos de fichero: pesos Q4_K de 15,69 GB y borrador DFlash-2 de 1,88 GB; el repositorio completo ocupa 17,6 GB.
- GPU recomendadas: RTX 4070 SUPER de 12 GB (configuracion medida). Para cargar mas capas en GPU o ampliar contexto, se necesitarian GPUs con mas VRAM; no hay datos medidos para A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, en una RTX 4070 SUPER de 12 GB con 24 capas descargadas a CPU y 12 hilos de CPU.
- Opciones de despliegue: llama.cpp b13418 (llama-server) sobre Windows 11 x64 con CUDA 12.4. Opciones como vLLM, Ollama o TGI no estan documentadas en esta publicacion.
- Latencia y throughput: 17,45 tok/s de generacion en el perfil diario de 8K; 38,86 tok/s en una prueba corta aislada a 512 tokens de contexto y 26 capas en GPU; prefill de 51,1 s para 6.078 tokens.
- Otros requisitos: Ryzen 9 7900X3D, 32 GB de RAM, un solo request concurrente (`-np 1`), batch y ubatch de 64, Flash Attention activado y sin context shift.

## Comparativa con modelos similares

No hay datos de rendimiento de calidad del modelo base en la informacion disponible, por lo que la comparativa se limita a parametros, formato y licencia:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (GGUF Q4_K oficial de Meta) | 27.854.794.240 | no disponible (8.192 en el perfil documentado) | GGUF | Apache 2.0 (segun esta ficha) | Repositorio oficial de Meta |
| `takenoko888/glimmer-1.5-4070-super-notes` (esta ficha) | 27.854.794.240 | 8.192 en el perfil documentado | GGUF + borrador DFlash-2 | Apache 2.0 | Hub de Hugging Face, 0 descargas |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica diferencia sustantiva frente al GGUF oficial es que esta publicacion anade el borrador DFlash-2 y una guia de configuracion medida para 12 GB de VRAM. No se identifican otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Redistribucion no oficial: el autor declara explicitamente que no es una release oficial de Meta ni de Strata, y que no ha entrenado, recuantizado ni modificado pesos.
- Sin evaluacion de calidad: no hay benchmarks de precision, razonamiento o codigo; las mediciones son de una sola maquina y no constituyen una evaluacion general de exactitud.
- Solo texto: el adaptador de vision no esta incluido; no se debe asumir capacidad multimodal.
- Idiomas no disponibles: no hay evaluacion multilingue; la unica prueba usa una entrada sintetica en japones sin verificacion de calidad.
- Contexto limitado al perfil documentado: 8.192 tokens con `--no-context-shift`; superar ese limite no esta soportado en la configuracion descrita.
- Concurrencia limitada: `-np 1`, un solo request a la vez; no hay datos de throughput con multiples usuarios.
- Cache de prompt solo para repeticiones identicas: la mejora de 38,07 s a 9,38 s no aplica a prompts modificados.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de ~28.000 millones de parametros cuantizado a INT4, debe validarse en el caso de uso concreto.
- Licencia: Apache 2.0 segun los metadatos, pero la model card remite a los ficheros LICENSE y USAGE_POLICY.md de Meta; conviene revisar la politica de uso upstream antes de un despliegue comercial.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay comunidad que haya validado la configuracion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/takenoko888/glimmer-1.5-4070-super-notes
- Repositorio GGUF oficial de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Documentacion de configuracion DFlash-2 de Meta: https://dev.meta.ai/docs/muse-glimmer/spec-decode
- Release de llama.cpp b13418: https://github.com/ggml-org/llama.cpp/releases/tag/b13418
