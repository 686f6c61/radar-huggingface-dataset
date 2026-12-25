# paulccg/Neutrino-2-Trellis

## Resumen

Neutrino-2-Trellis es una cuantizacion GGUF independiente de Neutrino-2, un modelo de lenguaje de arquitectura mixture-of-experts desarrollado por Fermion Research. La conversion la firma el usuario paulccg y esta pensada para ejecutar el modelo en CPU Linux x86-64 con AVX2, FMA, F16C y SSE4.2, reduciendo el archivo de pesos a 5,23 GB (5.230.688.960 bytes) mediante un diseno empaquetado denominado Trellis.

El modelo base tiene 1.671.217.392 parametros y fue construido por Fermion Research a partir de Inkling-2-Mini, de Thinking Machines Lab. La relevancia de esta variante radica en que permite inferencia local en CPU con un requisito de memoria muy inferior al de la version Q5_0 para llama.cpp estandar (18,65 GB), a costa de necesitar un build personalizado de llama.cpp con cuatro parches.

El repositorio incluye tokenizer y plantilla de chat del modelo original, pero no incluye speculative head, Fermion-KV ni runtime de Fermion. La licencia es Fermion Community License 1.1, con restricciones de elegibilidad, registro comercial y prohibicion de usar materiales, salidas o activaciones para mejorar otros modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (segun tags del repositorio; detalles de capas y atencion no disponibles) |
| Parametros totales | 1.671.217.392 |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 131.072 tokens estimados por `llama-fit-params`; la launcher por defecto usa 2.048 |
| Tipos de cuantizacion | Formato empaquetado Trellis propio (5,23 GB); embeddings de entrada en Q8_0; comparativa con Q5_0 de llama.cpp estandar (18,65 GB) |
| Idiomas soportados | no disponible |
| Licencia | Fermion Community License 1.1 |
| Formato de pesos | GGUF (requiere build personalizado de llama.cpp) |

## Arquitectura y entrenamiento

Neutrino-2 es un modelo mixture-of-experts desarrollado por Fermion Research y derivado de Inkling-2-Mini de Thinking Machines Lab (licencia Apache 2.0 original). La model card no detalla el numero de capas, dimensiones ocultas, numero de expertos ni el regimen de entrenamiento, por lo que esos datos figuran como no disponibles.

La conversion Trellis utiliza el layout empaquetado de Daniel Oliveira y cuatro parches sobre llama.cpp. Mantiene la atencion empaquetada y la salida por niveles (tiered output), emplea embeddings de entrada Q8_0 e incluye tokenizer y chat template originales. El autor verifico que al desempaquetar las 6.144 matrices de expertos se recuperaban los bits originales. El GGUF no incorpora speculative head, Fermion-KV ni el runtime de Fermion. No se dispone de informacion sobre datos de entrenamiento, tokens procesados ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Razonamiento aritmetico basico: el autor reporta respuesta correcta a "17 + 25" con salida "42".
- Modo thinking desactivable: la launcher por defecto lo inicia desactivado.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible.
- Capacidades de agentes, vision, audio o codigo: no disponible.
- Ejecucion en CPU x86-64 con AVX2, FMA, F16C y SSE4.2 mediante el binario `neutrino`.
- Servidor local con API en `127.0.0.1:8080` (sin autenticacion).

## Casos de uso

- Inferencia local en estaciones de trabajo Linux sin GPU: el modelo cabe en unos 5,4 GB de RAM con contexto de 2.048 tokens y cache F16, lo que permite ejecutarlo en equipos con 8-16 GB de memoria.
- Prototipado de chatbots en entornos aislados: el binario `neutrino --server` expone una API local en `127.0.0.1:8080` para pruebas sin GPU y sin conectividad externa.
- Experimentacion con arquitecturas MoE empaquetadas: util para investigadores que quieran estudiar el layout Trellis y comparar sus resultados con la version Q5_0 en llama.cpp estandar.
- Evaluacion de contexto largo en CPU: las estimaciones de `llama-fit-params` indican unos 9.474 MiB a 131.072 tokens con cache F16, lo que permite validar el comportamiento a contextos extensos con hardware modesto (aunque el autor no ha medido la precision en contexto largo).
- Razonamiento aritmetico y tareas cortas de texto en linea de comandos: el binario permite lanzar preguntas puntuales desde scripts de shell con control de `THREADS` y `CTX`.
- Integracion en pipelines de conversion de modelos: los scripts de conversion permitidos por la licencia (para generar el GGUF) sirven como referencia para replicar el proceso sobre otros modelos MoE de Fermion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta tan solo verificaciones cualitativas: 7 respuestas cortas que coincidieron con las cadenas esperadas, 8 de 8 en la version Q5_0, coincidencia de 3.000.870 puntuaciones de next-token entre el build packed con y sin cambios AVX2, y que el modelo se nego a copiar la cadena `K7Q9` por considerarla codigo protegido (esta negativa se confirmo tambien a 32 tokens). Estas pruebas son demasiado pequenas para ordenar calidad.

| Medicion | Valor |
|---|---|
| Coincidencia de respuestas cortas (Trellis) | 7 de 8 (fallo en la copia de `K7Q9`) |
| Coincidencia de respuestas cortas (Q5_0) | 8 de 8 |
| Puntuaciones next-token comparadas | 3.000.870 |
| Rendimiento sintetico | Medido solo en dos operaciones; no hay mediciones de velocidad representativa del modelo completo |

## Requisitos de hardware

- CPU: x86-64 con AVX2, FMA, F16C y SSE4.2; glibc 2.34 o superior, libstdc++ y libgomp. Binario construido en Ubuntu 22.04.
- RAM estimada con cache F16 (`llama-fit-params`): 5.443 MiB a 2.048 tokens, 5.639 MiB a 8.192, 6.409 MiB a 32.768 y 9.474 MiB a 131.072. Hay que dejar RAM extra para carga, tokenizer, sistema operativo y aplicaciones.
- Alternativa con llama.cpp estandar: 18.239 MiB a 2.048 tokens y 22.270 MiB a 131.072 con la version Q5_0.
- GPU: no aplica; el paquete contiene unicamente binarios CPU. El autor no documenta rendimiento en GPU para este GGUF.
- Opciones de despliegue: build personalizado `neutrino` (4 hilos y contexto 2K por defecto), modo chat y `--server` local; la version Q5_0 funciona en llama.cpp estandar.
- Latencia y throughput: no disponibles (el autor solo aporta tiempos sinteticos de dos operaciones, no del modelo completo).
- Paquete de ejecucion: `neutrino-linux-avx2.tar.gz` de 9,16 MB publicado en GitHub Releases con hash SHA-256 verificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neutrino-2-Trellis | 1.671.217.392 | Hasta 131.072 (estimado) | GGUF empaquetado (5,23 GB) | Fermion Community License 1.1 | Hugging Face (paulccg) |
| Neutrino-2-GGUF (Q5_0) | Mismo modelo base | Hasta 131.072 | GGUF estandar (18,65 GB) | Fermion Community License 1.1 | Hugging Face (paulccg) |
| Neutrino-2 original | 1.671.217.392 | no disponible | no disponible | Fermion Community License 1.1 | Hugging Face (FermionResearch) |
| Inkling-2-Mini | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (thinkingmachines) |

## Limitaciones y advertencias

- Requiere un build personalizado de llama.cpp; la version stock de llama.cpp solo es compatible con el GGUF Q5_0.
- Restricciones de licencia: la Fermion Community License 1.1 impone condiciones de elegibilidad, registro comercial y limita el uso de materiales, salidas o activaciones para mejorar otros modelos de lenguaje.
- El autor ha detectado un falso positivo grave: el modelo trato la cadena de cuatro caracteres `K7Q9` como codigo protegido y se nego a copiarla, incluso con 32 tokens de margen. Riesgo de negativas erroneas en tareas de copia o extraccion literal.
- Precision en contexto largo no medida; las cifras de RAM a 131.072 tokens son estimaciones, no evaluaciones de calidad.
- No hay benchmarks publicados (MMLU, HumanEval, GSM8K u otros), por lo que la calidad relativa frente a otros modelos es desconocida.
- Idiomas soportados no disponibles; no consta capacidad multilingue verificada.
- El servidor local no tiene autenticacion: debe mantenerse en `127.0.0.1` y no exponerse en red.
- El paquete CPU solo funciona en Linux x86-64 con las extensiones mencionadas; no hay binarios para Windows, macOS ni ARM.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/paulccg/Neutrino-2-Trellis
- Descarga directa del GGUF (revision v1.0): https://huggingface.co/paulccg/Neutrino-2-Trellis/resolve/v1.0/Neutrino-2-Trellis.gguf
- Modelo base Neutrino-2: https://huggingface.co/FermionResearch/Neutrino-2
- Version Q5_0 para llama.cpp estandar: https://huggingface.co/paulccg/Neutrino-2-GGUF
- Modelo Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paquete Linux AVX2 (release v1.0.0): https://github.com/paul-cch/which-gguf/releases/tag/neutrino-cpu-v1.0.0
- Codigo fuente del runtime y scripts de conversion: https://github.com/paul-cch/which-gguf/tree/neutrino-cpu-v1.0.0/tools/neutrino/packed
- Tabla comparativa de planes de RAM: https://paul-cch.github.io/which-gguf/neutrino-cpu/
- Layout empaquetado y parches de llama.cpp (Daniel Oliveira): https://github.com/danslo/neutrino2-vulkan/tree/b2f73316b31148bb974b6c102c0ff1600ea58b9e
- Licencia Fermion Community License 1.1: https://huggingface.co/paulccg/Neutrino-2-Trellis/blob/main/LICENSE.md
