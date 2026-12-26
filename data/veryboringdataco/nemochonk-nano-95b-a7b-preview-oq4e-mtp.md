# VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp es una cuantizacion MLX en precision mixta del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por VeryBoringDataCo (repositorio alojado originalmente bajo la cuenta allenfp20 en los niveles hermanos). El modelo base es un Mixture-of-Experts de 95.192B parametros logicos en el modulo de lenguaje, de los cuales unos 7B se activan por token segun la nomenclatura A7B, con torre de vision y una cabeza de prediccion multi-token (MTP) que esta cuantizacion conserva intacta.

La cuantizacion se ha realizado con el cuantizador de precision mixta oQ de oMLX v0.8.6rc2 en nivel **oQ4e** (modo enhanced con matriz de importancia), un nivel que no re-cuantiza los expertos enrutados sino que mantiene el formato MXFP4 nativo del modelo base. Se ha calibrado con el conjunto `oqe_code_multilingual` (128 muestras de 512 tokens, semilla por defecto), group size 64 y un promedio efectivo de 4,667 bits por peso. El checkpoint ocupa 58,5 GB en disco (54,423 GiB de tensores), con 100.162B pesos logicos totales repartidos en 95.192B del modelo de lenguaje, 1.670B de vision y 3.300B de la cabeza MTP.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de escala 95B en hardware Apple con 64 GB de memoria unificada o superior, manteniendo una evaluacion de LiveCodeBench v6 del 73,7% y un rendimiento de hasta 225 tok/s en modo de 8 peticiones paralelas, todo con licencia Mistral 5 Ecosystem Open-Weight. Tambien sirve como referencia reproducible de cuantizacion: el autor documenta que el proceso es determinista y que la variacion entre semillas de calibracion puede oscilar varios puntos en benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformador con torre de vision y cabeza MTP) |
| Parametros totales | 100,162B logicos en el checkpoint cuantizado (95,192B de lenguaje + 1,670B de vision + 3,300B de MTP) |
| Parametros activos | Aproximadamente 7B (denominacion A7B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | oQ4e (nivel 4, modo enhanced con matriz de importancia); niveles hermanos oQ2e, oQ2.5e, oQ2.7e, oQ3e, oQ3.5e; formato MLX safetensors |
| Idiomas soportados | 49 idiomas declarados en la model card: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (otorgada como "other" en Hugging Face) |
| Formato de pesos | MLX safetensors; MXFP4 (group 32) 93,416B, affine 8-bit (group 64) 4,997B, BF16 1,750B; promedio efectivo 4,667 bits/peso |

## Arquitectura y entrenamiento

El modelo base es una arquitectura Mixture-of-Experts multimodal (pipeline `image-text-to-text`), con un backbone de lenguaje de 95,192B parametros logicos, una torre de vision de 1,670B y una cabeza de multi-token prediction de 3,300B. La denominacion base mistralai/NemoChonk-Nano-95B-A7B-Preview sugiere un MoE con aproximadamente 7B parametros activos por token, aunque la model card del cuantizado no detalla la configuracion exacta de capas, top-k de enrutamiento ni datos de entrenamiento del modelo original. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset, ni si hubo post-entrenamiento con RLHF o DPO.

La cuantizacion oQ4e conserva la cabeza MTP, que permite prediccion multi-token para acelerar la decodificacion especulativa. En el reparto de precisiones, el cuantizador mantiene el formato MXFP4 original (group 32) de los pesos de expertos enrutados (93,416B pesos logicos, 93,264% del total, a 4,25 bits/peso), aplica affine 8-bit (group 64) a 4,997B pesos (4,989%, 8,50 bits/peso) y deja 1,750B en BF16 (1,747%, 16 bits/peso). La asignacion por tensor queda registrada en el `config.json`, la calibracion usa 128 muestras de 512 tokens del conjunto `oqe_code_multilingual` con semilla por defecto, y el proceso es determinista: reconstruir oQ2.7e-mtp con la misma version de oMLX produce pesos identicos bit a bit.

## Capacidades

- Generacion de texto conversacional multi-turno, con etiqueta de chat formato conversacional.
- Razonamiento con modo de pensar activado ("thinking on" en la evaluacion de codigo).
- Generacion y resolucion de codigo (73,7% en LiveCodeBench v6 en modo thinking con hasta 32.768 tokens de salida por problema).
- Capacidad multimodal image-text-to-text mediante la torre de vision incluida (1,670B parametros).
- Prediccion multi-token (cabeza MTP conservada), util para decodificacion especulativa y aceleracion.
- Soporte multilingue amplio: 49 idiomas, incluyendo espannol, aleman, frances, japones, coreano, arabe, hindi y una larga cola de idiomas europeos y asiaticos.
- Soporte de tool calling y function calling: no disponible explicitamente en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card; el modo thinking con 32.768 tokens de salida sugiere capacidad de razonamiento extendido.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente de codigo en local en Apple Silicon: con 58,5 GB en disco y picos de 60,5-68,4 GB en memoria unificada, el modelo puede ejecutarse en un Mac Studio de 256 GB para autocompletado, generacion de funciones y resolucion de problemas de programacion; su 73,7% en LiveCodeBench v6 lo situa en el rango de modelos competitivos para tareas de codigo de complejidad media.
- Atencion al cliente multilingue en produccion: con 49 idiomas declarados y pipeline conversacional, permite atender usuarios espannoles, franceses, alemanes, japoneses o arabes desde un unico despliegue sin reentrenamiento por idioma.
- Procesamiento de documentos con imagen y texto: la torre de vision de 1,670B habilita extraccion de informacion de capturas, formularios escaneados o diagramas y su integracion en un flujo conversacional de consulta.
- Generacion aumentada por recuperacion (RAG) local: el formato MLX safetensors con oMLX permite servir el modelo en un Mac Studio y mantener la base documental on-premise, lo que resulta idoneo para entornos con requisitos de privacidad que no pueden enviar datos a APIs externas.
- Analisis de codigo y revision de pull requests en CI: el modelo puede integrarse como paso de revision automatica generando comentarios y detectando regresiones, aprovechando la cabeza MTP para reducir la latencia en colas de build.
- Evaluacion comparativa de cuantizaciones: el repositorio publica seis niveles oQ con resultados de LiveCodeBench y tiempos por ejecucion, lo que permite a un equipo elegir el punto de la curva tamanno-rendimiento que mejor encaja con su presupuesto de memoria (de 38,7 GB en oQ2e a 58,5 GB en oQ4e, con rendimiento de 69,1% a 73,7%).
- Prototipado de agentes con razonamiento extendido: el modo thinking con hasta 32.768 tokens de salida y decodificacion especulativa MTP es adecuado para tareas de planificacion y resolucion paso a paso que requieren cadenas de razonamiento largas.

## Benchmarks y rendimiento

LiveCodeBench v6 (175 problemas, ejecucion contra tests publicos y ocultos, harness local independiente del leaderboard oficial; thinking on, muestreo determinista, 32.768 tokens maximos de salida, 4 peticiones en paralelo, mediana de tres ejecuciones por nivel):

| Nivel | Tamanno | LiveCodeBench v6 | Cortes por limite | Minutos/ejecucion | Memoria pico | Tokens generados |
|---|---|---|---|---|---|---|
| oQ2e-mtp | 38,7 GB | 69,1% | 46 de 175 | 184 | 45,0 GB | 2.603.539 |
| oQ2.5e-mtp | 42,4 GB | 72,6% | 35 de 175 | 162 | 48,0 GB | 2.278.574 |
| oQ2.7e-mtp | 44,0 GB | 72,0% | 35 de 175 | 159 | 49,4 GB | 2.209.259 |
| oQ3e-mtp | 50,0 GB | 73,7% | 35 de 175 | 152 | 55,2 GB | 2.222.377 |
| oQ3.5e-mtp | 52,4 GB | 72,6% | 39 de 175 | 151 | 55,1 GB | 2.265.703 |
| oQ4e-mtp (este repo) | 58,5 GB | 73,7% | 35 de 175 | 152 | 60,5 GB | 2.121.184 |

Las tres ejecuciones de este repositorio dieron 73,1%, 73,7% y 73,7%. El autor advierte que las diferencias de pocos puntos entre niveles estan dentro de la variacion entre semillas de calibracion: reconstruyendo oQ2.7e-mtp con otras semillas se obtienen 76,0%, 73,1%, 76,0% y 76,6%, frente al 72,0% del build publicado con semilla por defecto. Solo oQ2e-mtp queda claramente por debajo.

Velocidad y memoria (Mac Studio M5 Ultra, 256 GB, oMLX v0.8.6rc2; prompt de 8K y 1.024 tokens generados por peticion; la velocidad de salida incluye el procesamiento del prompt):

| Prompt | Peticiones paralelas | Prefill tok/s | Output tok/s | Tiempo total | Memoria pico |
|---|---|---|---|---|---|
| 8K | 1 | 4.568 | 107 | 9,6 s | 61,6 GB |
| 8K | 2 | 4.272 | 118 | 17,4 s | 64,7 GB |
| 8K | 4 | 4.260 | 173 | 23,7 s | 68,4 GB |
| 8K | 8 | 4.128 | 225 | 36,4 s | 68,4 GB |

No se han publicado otras metricas de benchmarks (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el checkpoint ocupa 58,5 GB en disco (54,423 GiB de tensores); en inferencia con prompt de 8K, el pico medido es de 61,6 GB con una peticion, 64,7 GB con dos, 68,4 GB con cuatro y 68,4 GB con ocho.
- GPU recomendadas: el formato es exclusivamente MLX safetensors, por lo que requiere Apple silicon. La medicion oficial se ha realizado en un Mac Studio con chip M5 Ultra y 256 GB de memoria unificada.
- Compatibilidad con GPU de consumidor: no es ejecutable en RTX 4090, A100, H100 u otras GPU NVIDIA/AMD en su formato actual; en Apple silicon, el modelo cabe en Mac con 96 GB o mas de memoria unificada, y con 64 GB solo si se libera memoria del sistema, dado que el pico medido es de 61,6 GB.
- Opciones de despliegue: oMLX v0.8.6rc2 (servidor usado en la evaluacion), con soporte de peticiones en paralelo (4 y 8 simultaneas medidas). No hay pesos GGUF ni en otros formatos para vLLM, llama.cpp, Ollama o TGI en este repositorio; para esos motores habria que usar o convertir el modelo base.
- Latencia y throughput: prefill de 4.128-4.568 tok/s segun paralelismo; salida de 107 tok/s con una peticion hasta 225 tok/s con ocho peticiones paralelas, con tiempos totales de 9,6 s a 36,4 s para 8K de prompt mas 1.024 tokens generados. El tiempo por ejecucion de LiveCodeBench completo (175 problemas) es de 152 minutos con 4 peticiones y 35 cortes por limite de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LiveCodeBench v6 | Licencia | Formatos disponibles |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp (este repo) | 100,162B logicos (A7B activos), 4,667 bits/peso | No disponible | 73,7% (mediana de 3) | mistral-5-ecosystem-open-weight-license | MLX safetensors |
| NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp | 100,162B logicos (A7B activos) | No disponible | 72,0% (rango 73,1-76,6% segun semilla) | misma licencia | MLX safetensors, 44,0 GB |
| NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp | 100,162B logicos (A7B activos) | No disponible | 73,7% | misma licencia | MLX safetensors, 50,0 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,192B lenguaje + 1,670B vision + 3,300B MTP | No disponible | No disponible en esta ficha | mistral-5-ecosystem-open-weight-license | pesos del repo base de Mistral |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada; la comparativa se limita a los distintos niveles de cuantizacion oQ del mismo modelo base y al modelo original de Mistral.

## Limitaciones y advertencias

- Compatibilidad restringida a Apple silicon: los pesos estan en formato MLX safetensors y no hay conversiones GGUF ni de otros motores en este repositorio, lo que bloquea su uso en Google Cloud, AWS GPU instancias x86 o servidores NVIDIA.
- Alta huella de memoria: 58,5 GB en disco y picos de 68,4 GB en inferencia con 8K de prompt, lo que descarta Mac de 64 GB con margen escaso y obliga a 96 GB o mas para uso comodo.
- Variacion entre builds de cuantizacion: diferencias de varios puntos en LiveCodeBench entre semillas de calibracion (72,0% frente a hasta 76,6% en el mismo nivel), por lo que comparar niveles por diferencias de 1-2 puntos no es fiable.
- Sesgo de calibracion hacia codigo: el conjunto de calibracion es `oqe_code_multilingual`, por lo que el rendimiento en tareas no relacionadas con codigo (conversacion general, vision, matematicas) no esta evaluado y podria ser peor de lo esperado.
- Riesgo de alucinacion: no documentado en la model card, pero tipico de modelos de lenguaje de 95B; se recomienda verificacion de salidas en produccion.
- Cortes por limite de tokens: 35 de 175 problemas de LiveCodeBench alcanzan el limite de 32.768 tokens, lo que indica que en tareas de razonamiento muy extenso el modelo puede quedarse sin presupuesto de salida.
- Licencia "other": la mistral-5-ecosystem-open-weight-license impone condiciones especificas que pueden restringir el uso comercial, la redistribucion o el entrenamiento de modelos derivados; es obligatorio leer `LICENSE.md` antes de desplegar en produccion.
- Longitud de contexto no documentada: no se puede asumir una ventana concreta para RAG o conversaciones largas sin verificar la model card del modelo base.
- Idiomas: aunque se declaran 49, la evaluacion publica es solo en codigo; no hay datos de calidad por idioma, especialmente en la cola de idiomas de bajos recursos (or, ml, kn, ne, ga).
- La model card del autor indica que el recuento de parametros no esta verificado, por lo que las cifras de 95B, 1,670B y 3,300B deben tratarse como declarativas del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizador oMLX: https://github.com/jundot/omlx
- Nivel oQ2e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp
- Nivel oQ2.5e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2.5e-mtp
- Nivel oQ2.7e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp
- Nivel oQ3e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
- Nivel oQ3.5e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp
- Nivel oQ4e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Licencia: LICENSE.md dentro del repositorio Hugging Face
