# nerun/Triumvirate-Qwopus-MiMo-Ornith-9B-Coder.i1-MTP-GGUF

## Resumen
Triumvirate-Qwopus-MiMo-Ornith-9B-Coder.i1-MTP-GGUF es un repositorio de cuantizaciones GGUF publicadas por el usuario nerun a partir de la familia de cuantizaciones imatrix i1 de mradermacher para el modelo Triumvirate-9B, un merge basado en Qwen3.5-9B orientado a codigo y uso agentico. El valor anadido de este repositorio no es el modelo base, sino que cada fichero GGUF incorpora un bloque MTP (Multi-Token Prediction) incrustado que permite decodificacion especulativa en llama.cpp mediante `--spec-type draft-mtp`, sin necesidad de cargar un modelo borrador separado.

El bloque MTP se ha trasplantado tensor a tensor, sin entrenamiento, desde los ficheros MTP-only de a4lg, extraidos del Qwen3.5-9B original. Se comparten `token_embd` y `output` con el modelo principal, por lo que el incremento de tamano es de apenas unos 0,2 GiB por fichero y el consumo de VRAM es inferior al de cargar un draft model independiente. El autor reporta tasas de aceptacion de aproximadamente 0,6-0,7 en sus pruebas.

El modelo se distribuye bajo licencia Apache 2.0 y cubre un rango amplio de cuantizaciones, desde IQ2_XS (3,2 GiB) hasta Q6_K (7,1 GiB), lo que permite desplegarlo tanto en GPU de consumo de 8 GB como en aceleradores de mayor capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-9B con bloque MTP incrustado (blk.32.*) para decodificacion especulativa |
| Parametros totales | 9B (segun denominacion del modelo; recuento de parametros sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso configura `-fitc 32768`) |
| Tipos de cuantizacion | i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_K_S, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (bloque MTP en Q4_K_M, Q5_K_M o Q6_K segun fichero) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento
La arquitectura principal corresponde a Qwen3.5-9B, un transformer denso de aproximadamente 9.000 millones de parametros. Sobre ese modelo se ha realizado un merge (Triumvirate-Qwopus-MiMo-Ornith-9B-Coder) del que no se detallan en la informacion disponible ni los datos de entrenamiento, ni el numero de tokens, ni si hubo RLHF o DPO. Las cuantizaciones i1 de mradermacher emplean imatrix para mejorar la fidelidad de los pesos cuantizados.

La innovacion tecnica destacable de este repositorio es la incorporacion de un bloque MTP trasplantado desde Qwen3.5-9B-MTP-ONLY-GGUF mediante el script `convert.py` de @buzz, siguiendo el "Method 2" documentado por a4lg. El trasplante es puramente mecanico (copia tensor a tensor, sin entrenamiento) y eleva `block_count` de 32 a 33. El bloque MTP comparte `token_embd` y `output` con el modelo principal, lo que minimiza el coste en memoria. Como caveat importante, la cabeza MTP se entreno sobre Qwen3.5-9B y no sobre el merge Triumvirate, de modo que no es un draft head especifico del modelo.

## Capacidades
- Generacion de texto conversacional y de razonamiento, segun las etiquetas del repositorio (`conversational`, `reasoning`).
- Generacion de codigo en contextos de programacion y tareas de desarrollo (`code`).
- Flujos agenticos y razonamiento multi-paso (`agentic`).
- Capacidad de vision mediante proyectores multimodales (mmproj) incluidos en el repositorio, aunque proceden de Qwen3.5-9B-GGUF y no se entrenaron con los pesos del merge, por lo que las descripciones de imagen pueden ser menos precisas.
- Decodificacion especulativa nativa con el bloque MTP incrustado, compatible con llama.cpp (`--spec-type draft-mtp`).
- Soporte de etiquetas think para modo de razonamiento (mencionado en las etiquetas del repositorio como `reasoning`).
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso
- Asistente de programacion en local: el modelo puede generar y completar codigo en entornos de desarrollo integrados o terminales, y con cuantizaciones Q4_K_M o superiores cabe en GPU de 8 GB, lo que permite un asistente de codigo privado sin dependencia de la nube.
- Agentes autonomos de desarrollo: las etiquetas `agentic` y `code` indican aptitud para tareas de varios pasos (refactorizacion, ejecucion de tests, correccion iterativa); la decodificacion especulativa con MTP acelera la generacion en bucles largos de agente.
- Servidor de inferencia autoalojado con llama-server: el repositorio incluye un ejemplo de despliegue con `-ngl auto`, `-fa on`, cuantizacion de cache KV a q8_0 y `--spec-type draft-mtp`, pensado para servir un unico usuario con baja latencia.
- Prototipado en estaciones de trabajo con 8 GB de VRAM: el autor documenta que con `-ub 512` (micro-batch por defecto) se mantiene un rendimiento estable, mientras que `-ub 1024` o `-ub 2048` degradan la generacion con MTP hasta aproximadamente 22 tokens por segundo.
- Evaluacion de tecnicas de decodificacion especulativa: el repositorio sirve como banco de pruebas para comparar `--spec-draft-n-max` con valores 1, 2, 3 y 4, dado que el autor encontro que 2 rinde mejor que el valor por defecto de 3.
- Analisis de imagenes con caveats: los proyectores mmproj incluidos permiten tareas de vision basicas, aunque al no haberse entrenado con el merge conviene limitar su uso a escenarios donde la precision de la descripcion no sea critica.
- Despliegue en entornos con restricciones de licencia: al estar bajo Apache 2.0, puede integrarse en productos comerciales sin las restricciones de otros modelos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento reportado por el autor es la tasa de aceptacion del bloque MTP, de aproximadamente 0,6-0,7 en sus pruebas, y una observacion puntual de que con `-ub 1024` o `-ub 2048` en 8 GB de VRAM la generacion con MTP cae a unos 22 tokens por segundo.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 3,2 GiB (IQ2_XS) y 7,1 GiB (Q6_K) solo para los pesos; hay que sumar la cache KV y el buffer de computo. El autor indica que el bloque MTP anade unos 0,2 GiB.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. El autor menciona pruebas en un entorno con 8 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con cuantizaciones hasta Q4_K_M o Q5_K_S aproximadamente (5,4-6,0 GiB de pesos), siempre que se ajuste el buffer de computo con `-fit on` y `-fitc`.
- Opciones de despliegue: llama.cpp (llama-server) con soporte de `--spec-type draft-mtp`; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible, salvo el dato puntual de unos 22 tokens por segundo en el escenario degradado con micro-batch grande en 8 GB de VRAM.
- Ajustes recomendados por el autor: `-ngl auto -c 0 -fit on -fitc 32768 -fa on -np 1 -ctk q8_0 -ctv q8_0 --temp 0.6 --top-k 20 --min-p 0.0 --spec-type draft-mtp --spec-draft-n-max 2`, y mantener `-ub 512` en 8 GB de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Triumvirate-Qwopus-MiMo-Ornith-9B-Coder.i1-MTP-GGUF | 9B (sin verificar) | no disponible | sin benchmarks publicados; aceptacion MTP ~0,6-0,7 | Apache 2.0 | GGUF en Hugging Face |
| mradermacher/Triumvirate-Qwopus-MiMo-Ornith-9B-Coder-i1-GGUF | 9B | no disponible | no disponible | Apache 2.0 | GGUF en Hugging Face; sin bloque MTP |
| a4lg/Qwen3.5-9B-MTP-ONLY-GGUF | 9B (solo MTP) | no disponible | no disponible | no disponible | GGUF en Hugging Face; fichero donante del bloque MTP |
| Qwen/Qwen3.5-9B | 9B | no disponible | no disponible | no disponible | Modelo original en Hugging Face |

## Limitaciones y advertencias
- El bloque MTP se entreno sobre Qwen3.5-9B, no sobre el merge Triumvirate-9B; la aceptacion es buena (~0,6-0,7) pero no es un draft head especifico del modelo.
- Los proyectores de vision (mmproj) proceden de Qwen3.5-9B-GGUF y nunca se entrenaron con los pesos del merge, por lo que las descripciones de imagen pueden ser menos precisas.
- El trasplante del bloque MTP es mecanico y no implica entrenamiento; no hay garantia de que el comportamiento especulativo sea optimo para todas las tareas.
- La cuantizacion introduce perdida de fidelidad; el autor elimino IQ1_S, IQ1_M y IQ2_XXS por degradacion excesiva, y Q2_K_S, Q3_K_S, IQ3_S, Q3_K_M, Q4_0, IQ4_NL y Q4_1 por estar igualados o superados por cuantizaciones mas pequenas.
- Los resultados de seleccion de cuantizaciones se basan en pruebas de divergencia KL realizadas sobre Qwen3.5-9B-Unloop, que comparte arquitectura, no sobre este merge.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de los modelos base y donantes en la cadena de derivacion.
- Requiere una compilacion de llama.cpp con soporte de `--spec-type draft-mtp`; las versiones sin esa opcion no podran aprovechar el bloque incrustado.
- No debe pasarse el mismo fichero con `--model-draft`, ya que el MTP va incrustado en el modelo principal.
- El script `convert.py` publicado no funcionaba tal cual para la arquitectura `qwen35` (elevaba `block_count` de 32 a 33 pero copiaba las claves de arrays por capa sin cambios), por lo que reproducir el trasplante puede requerir ajustes.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/nerun/Triumvirate-Qwopus-MiMo-Ornith-9B-Coder.i1-MTP-GGUF
- Modelo base (cuantizaciones i1): https://huggingface.co/mradermacher/Triumvirate-Qwopus-MiMo-Ornith-9B-Coder-i1-GGUF
- Donante del bloque MTP: https://huggingface.co/a4lg/Qwen3.5-9B-MTP-ONLY-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-9B
- Proyectores de vision: https://huggingface.co/mradermacher/Qwen3.5-9B-GGUF
- Script de trasplante de @buzz: https://gist.github.com/buzz/1c439684d5e3f36492ae9f64ef7e3f67
- Informe de divergencia KL (wiki, 160 chunks): https://huggingface.co/nerun/Qwen3.5-9B-Unloop-i1-MTP-GGUF/blob/main/docs/kld_report%20%28wiki%29.md
- Informe de divergencia KL (arc, mmlu, wiki, 64 chunks): https://huggingface.co/nerun/Qwen3.5-9B-Unloop-i1-MTP-GGUF/blob/main/docs/kld_report%20%28arcc%2C%20mmlu%2C%20wiki%29.md
