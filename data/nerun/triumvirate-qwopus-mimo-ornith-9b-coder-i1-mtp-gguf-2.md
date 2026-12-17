# nerun/Triumvirate-Qwopus-MiMo-Ornith-9B-Coder-i1-MTP-GGUF

## Resumen

Triumvirate-Qwopus-MiMo-Ornith-9B-Coder-i1-MTP-GGUF es una coleccion de cuantizaciones GGUF publicada por el usuario nerun a partir de la familia de quants i1 de mradermacher sobre el modelo Triumvirate-Qwopus-MiMo-Ornith-9B-Coder, un merge de 9B basado en Qwen3.5. El valor anadido de este repositorio concreto no es el modelo en si, sino que cada fichero incorpora un bloque MTP (Multi-Token Prediction) incrustado que habilita decodificacion especulativa nativa en llama.cpp mediante `--spec-type draft-mtp`, sin necesidad de cargar un modelo borrador separado.

El bloque MTP se ha transplantado tensor a tensor, sin entrenamiento adicional, desde los ficheros de a4lg/Qwen3.5-9B-MTP-ONLY-GGUF, que a su vez derivan de Qwen/Qwen3.5-9B. Al compartir `token_embd` y `output` con el modelo principal, el sobrecoste por fichero es de unos 0,2 GiB, muy inferior al de mantener un draft model independiente en memoria. El modelo esta etiquetado como orientado a codigo, uso agentico, razonamiento y vision, con licencia Apache 2.0 y cuantizaciones i1 con imatrix desde IQ2_XS hasta Q6_K.

Es relevante ahora porque la decodificacion especulativa con MTP integrado reduce la latencia de generacion en modelos de 9B que caben en GPU de consumo, y este repositorio ofrece un paquete listo para usar en llama.cpp con cuantizaciones evaluadas mediante tests de KL-divergence para descartar las degradadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (arquitectura `qwen35` en llama.cpp), con bloque MTP adicional (`blk.32.*`) |
| Parametros totales | No disponible (el nombre indica 9B; el recuento de parametros del repo figura como no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso configura `-fitc 32768` |
| Tipos de cuantizacion | i1 con imatrix: IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (bloque MTP en Q4_K_M, Q5_K_M o Q6_K segun fichero) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con bloque MTP incrustado y proyectores de vision mmproj incluidos) |

## Arquitectura y entrenamiento

El modelo principal es un merge de 9B basado en Qwen3.5, distribuido por mradermacher en cuantizaciones i1 generadas con imatrix. Sobre esa base, nerun ha injertado un bloque MTP copiado tensor a tensor desde a4lg/Qwen3.5-9B-MTP-ONLY-GGUF, siguiendo el "Method 2" descrito en el README de a4lg y utilizando el script `convert.py` de @buzz. El script original no funcionaba para la arquitectura `qwen35` porque elevaba `block_count` de 32 a 33 pero copiaba las claves de array por capa sin ajustarlas; la card indica que hubo que corregir ese comportamiento.

No se ha realizado ningun entrenamiento sobre el merge: la cabeza MTP fue entrenada sobre Qwen3.5-9B original, no sobre Triumvirate-9B. Aun asi, el autor reporta tasas de aceptacion de aproximadamente 0,6-0,7 en sus pruebas, lo que la hace util como borrador pese a no estar especializada en este merge. Los proyectores de vision (mmproj) incluidos provienen de mradermacher/Qwen3.5-9B-GGUF y tampoco fueron entrenados con los pesos del merge. La seleccion de cuantizaciones se baso en tests de KL-divergence ejecutados sobre Qwen3.5-9B-Unloop, que comparte arquitectura, descartando IQ1_S, IQ1_M, IQ2_XXS por degradacion excesiva y Q2_K_S, Q3_K_S, IQ3_S, Q3_K_M, Q4_0, IQ4_NL y Q4_1 por estar igualadas o superadas por cuantizaciones mas pequenas.

## Capacidades

- Generacion de texto conversacional y razonamiento, segun las etiquetas `conversational` y `reasoning`.
- Generacion de codigo y asistencia a programacion, segun la etiqueta `code` y el sufijo Coder del nombre.
- Flujos agenticos y multi-paso, segun la etiqueta `agentic`.
- Capacidades de vision mediante proyectores mmproj incluidos, aunque con la advertencia de que no fueron entrenados con los pesos del merge.
- Decodificacion especulativa integrada mediante MTP, activable con `--spec-type draft-mtp` en llama.cpp.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Autocompletado y generacion de codigo en local: el modelo puede servir como asistente de programacion en estaciones de trabajo con GPU de consumo, usando cuantizaciones Q4_K_M (5,4 GiB) o Q5_K_M (6,2 GiB) y aprovechando el MTP para reducir la latencia por token en comparacion con decodificacion autoregresiva clasica.
- Agentes de codigo en pipelines de CI/CD: la etiqueta `agentic` y el soporte de contexto configurable (el ejemplo usa 32.768 tokens) permiten integrarlo en tareas de revision de parches, generacion de tests o refactorizacion asistida dentro de flujos automatizados.
- Despliegue en servidor con llama.cpp: el ejemplo de la card usa `llama-server` con `-ngl auto`, `-fa on` y cuantizacion de cache KV en q8_0, un patron adecuado para servir el modelo a varios clientes en una unica GPU.
- Prototipado de aplicaciones con vision: los proyectores mmproj permiten probar descripcion de imagenes y tareas multimodal en local, aceptando que la precision puede ser inferior a la de un modelo multimodal entrenado de forma conjunta.
- Evaluacion de decodificacion especulativa: el repositorio es util como banco de pruebas para medir tasas de aceptacion y ganancias de throughput de MTP en arquitecturas Qwen3.5, dado que el autor documenta configuraciones recomendadas (`--spec-draft-n-max 2`, micro-batch por defecto en 8 GB de VRAM).
- Razonamiento asistido en entornos con recursos limitados: las cuantizaciones IQ2_XS (3,2 GiB) e IQ3_M (4,3 GiB) permiten ejecutar un modelo de 9B en GPUs de 4-6 GB, con la contrapartida de mayor perdida de calidad frente a Q4_K_M o superiores.
- Generacion de documentacion tecnica y resumenes de codigo: el perfil Coder y la ventana de contexto configurable lo hacen adecuado para tareas de resumen de repositorios o explicacion de funciones en entornos sin acceso a API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta tasas de aceptacion del borrador MTP de aproximadamente 0,6-0,7 en pruebas del autor, y una observacion de rendimiento: con `-ub 1024` o `-ub 2048` en 8 GB de VRAM la generacion con MTP cayo a unos 22 t/s, probablemente porque el buffer de computo mas grande dejaba menos VRAM para las capas del modelo bajo `-fit on`. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,2 GiB (IQ2_XS) y 7,1 GiB (Q6_K) solo para los pesos; hay que sumar cache KV (el ejemplo usa q8_0 para K y V) y el buffer de computo.
- GPU recomendadas: el autor menciona explicitamente pruebas en 8 GB de VRAM; por tamano de pesos, caben en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100, aunque el objetivo declarado del repositorio es el rango de consumo.
- Cabe en GPU de consumo: si, desde cuantizaciones IQ2_XS (3,2 GiB) en tarjetas de 4-6 GB hasta Q6_K (7,1 GiB) en tarjetas de 8 GB o mas.
- Opciones de despliegue: llama.cpp con soporte de MTP draft (`llama-server` con `--spec-type draft-mtp`); no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: el unico dato concreto es la caida a ~22 t/s con `-ub 1024` o `-ub 2048` en 8 GB de VRAM; no se publican cifras de throughput para la configuracion recomendada.
- Nota de configuracion: el fichero injertado se usa como modelo principal y no debe pasarse de nuevo con `--model-draft`. El autor recomienda `--spec-draft-n-max 2` (el valor por defecto en llama.cpp es 3) y mantener el micro-batch por defecto (`-ub 512`) en 8 GB de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Triumvirate-Qwopus-MiMo-Ornith-9B-Coder-i1-MTP-GGUF | 9B (segun nombre; no verificado) | No disponible | Sin benchmarks publicados; aceptacion MTP ~0,6-0,7 | Apache 2.0 | GGUF en Hugging Face |
| mradermacher/Triumvirate-Qwopus-MiMo-Ornith-9B-Coder-i1-GGUF | 9B (segun nombre) | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF en Hugging Face (modelo base de este repo) |
| Qwen/Qwen3.5-9B | 9B | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Pesos originales en Hugging Face |
| a4lg/Qwen3.5-9B-MTP-ONLY-GGUF | Subconjunto MTP de Qwen3.5-9B | No disponible | No disponible | No disponible en la informacion proporcionada | GGUF en Hugging Face (donante del bloque MTP) |

La diferencia clave frente al modelo base de mradermacher es la presencia del bloque MTP incrustado, que anade unos 0,2 GiB por fichero y habilita decodificacion especulativa sin draft model separado. Frente a Qwen3.5-9B original, el merge incorpora pesos combinados de varios modelos (Qwopus, MiMo, Ornith) y un perfil orientado a codigo y uso agentico, aunque no se publican comparativas cuantitativas.

## Limitaciones y advertencias

- El bloque MTP fue entrenado sobre Qwen3.5-9B, no sobre Triumvirate-9B; la tasa de aceptacion (~0,6-0,7) es inferior a la que cabria esperar de una cabeza MTP especializada.
- Los proyectores de vision (mmproj) provienen de mradermacher/Qwen3.5-9B-GGUF y nunca se entrenaron con los pesos del merge, por lo que las descripciones de imagenes pueden ser menos precisas.
- Las cuantizaciones de baja precision (IQ2_XS, IQ2_S, IQ2_M, Q2_K) implican perdida de calidad; el autor descarto varias por degradacion excesiva segun tests de KL-divergence realizados sobre un modelo distinto (Qwen3.5-9B-Unloop) que comparte arquitectura.
- Requiere una build de llama.cpp con soporte de MTP draft (`--spec-type draft-mtp`); versiones sin esa funcionalidad no podran aprovechar el bloque injertado.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- No se especifican los idiomas soportados; el modelo deriva de Qwen3.5, pero la card no confirma cobertura multilingue.
- El recuento de parametros del repositorio figura como no verificado; el tamano de 9B procede del nombre del modelo.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los modelos componentes del merge (Qwopus, MiMo, Ornith) y de los proyectores de vision, que no se detallan en la card.
- El repositorio ocupa 115,7 GB por incluir todas las cuantizaciones; descargar solo el fichero deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nerun/Triumvirate-Qwopus-MiMo-Ornith-9B-Coder-i1-MTP-GGUF
- Modelo base (quants i1 de mradermacher): https://huggingface.co/mradermacher/Triumvirate-Qwopus-MiMo-Ornith-9B-Coder-i1-GGUF
- Donante del bloque MTP: https://huggingface.co/a4lg/Qwen3.5-9B-MTP-ONLY-GGUF
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Proyectores de vision (mmproj): https://huggingface.co/mradermacher/Qwen3.5-9B-GGUF
- Script `convert.py` de @buzz: https://gist.github.com/buzz/1c439684d5e3f36492ae9f64ef7e3f67
- Perfil de mradermacher: https://huggingface.co/mradermacher
- Perfil de a4lg: https://huggingface.co/a4lg
- Informe de KL-divergence (wiki, 160 chunks): https://huggingface.co/nerun/Qwen3.5-9B-Unloop-i1-MTP-GGUF/blob/main/docs/kld_report%20%28wiki%29.md
- Informe de KL-divergence (arc, mmlu, wiki, 64 chunks): https://huggingface.co/nerun/Qwen3.5-9B-Unloop-i1-MTP-GGUF/blob/main/docs/kld_report%20%28arcc%2C%20mmlu%2C%20wiki%29.md
