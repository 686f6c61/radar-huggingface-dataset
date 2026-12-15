# Xylolabs/Hy-MT3-7B-GGUF

## Resumen

Hy-MT3-7B-GGUF es la version cuantizada en formato GGUF del modelo de traduccion automatica tencent/Hy-MT3-7B, publicada por Xylolabs. Se trata de un modelo especializado en traduccion neuronal (pipeline `translation`) con 7.504.568.320 parametros, disenado para ejecutarse en llama.cpp sobre CUDA, Metal o CPU, lo que permite desplegarlo en hardware de consumo sin necesidad de GPUs de datacenter.

El punto fuerte de esta publicacion es la cobertura linguistica: soporta mas de 90 idiomas, incluidos pares poco habituales como cantonés (yue), tibetano (bo), mongol (mn), uigur (ug), jemer (km), birmano (my) o cebuano (ceb), ademas de los idiomas mayoritarios. El repositorio ofrece un abanico de cuantizaciones desde Q8_0 (7,98 GB) hasta IQ1_S (1,85 GB), con una matriz de importancia (imatrix) y metricas de degradacion (KL frente a BF16 y chrF++ en WMT24++) para cada nivel.

Es relevante ahora porque permite traduccion multilingue de alta cobertura en equipos modestos: la cuantizacion Q4_K_M (4,62 GB) mantiene un chrF++ de 43,83, ligeramente superior al Q8_0 (43,69), lo que sugiere que la perdida de calidad por cuantizacion es minima en tareas de traduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de traduccion; detalles en tencent/Hy-MT3-7B) |
| Parametros totales | 7.504.568.320 (aproximadamente 7,5 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, Q3_K_M, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, Q2_K, IQ1_M, IQ1_S |
| Idiomas soportados | mas de 90 (entre ellos zh, en, es, fr, de, it, pt, ru, ja, ko, ar, hi, vi, th, tr, nl, pl, uk, yue, bo, mn, ug, km, my, ceb, war, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible corresponde a la cuantizacion, no al entrenamiento del modelo base. El modelo original tencent/Hy-MT3-7B es un modelo de traduccion de 7,5 mil millones de parametros; la arquitectura concreta (transformer denso, atencion, capas) no se detalla en la model card de esta publicacion y debe consultarse en la ficha del modelo base.

El proceso de cuantizacion emplea una matriz de importancia (`Hy-MT3-7B.imatrix`, 10,07 MB) generada para los niveles cuantizados, y en la actualizacion del 6 de diciembre de 2026 se aplico OBS/GPTQ para mejorar los niveles Q6_K, Q5_K_M, Q4_K_M y Q4_K_S. La model card reporta divergencia KL frente a BF16 en WikiText-2, chat y texto reservado, asi como chrF++ sobre 200 segmentos de WMT24++ por direccion, lo que permite evaluar el impacto real de cada nivel de cuantizacion en la tarea de traduccion.

## Capacidades

- Traduccion automatica multilingue en mas de 90 idiomas, con soporte para pares de baja recursos.
- Instrucciones de traduccion en lenguaje natural (por ejemplo, "Translate the following text into Korean..."), con modo conversacional (`conversational` en los tags).
- Ejecucion via llama.cpp con soporte de plantilla Jinja (`--jinja`) y EOS token 127960 (end-of-turn).
- Compatible con endpoints (`endpoints_compatible` en los tags).
- Generacion de texto con temperatura configurable (el ejemplo usa `--temp 0` para traduccion determinista).
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica multilingue: el modelo puede traducir manuales y guias a decenas de idiomas desde una unica instancia local, usando la cuantizacion Q4_K_M (4,62 GB) con chrF++ 43,83, adecuada para equipos de desarrollo sin GPU dedicada.
- Localizacion de interfaces y cadenas de software: con `--temp 0` y la instruccion de solo devolver la traduccion, se integra en pipelines de CI/CD para traducir ficheros de recursos de forma determinista.
- Atencion al cliente en idiomas minoritarios: la cobertura de mas de 90 idiomas (incluidos jemer, birmano, cebuano o uigur) permite atender consultas en lenguas que los modelos generalistas suelen ignorar.
- Traduccion de contenido web y foros en tiempo real: desplegado con `llama-server` en CPU o GPU de consumo, puede servir peticiones HTTP de traduccion con contexto de hasta 8192 tokens.
- Procesamiento de corpus academicos y periodisticos: la evaluacion en WMT24++ y la matriz de importancia permiten elegir el nivel de cuantizacion segun el presupuesto de memoria, desde IQ1_S (1,85 GB) para entornos muy limitados hasta Q8_0 (7,98 GB) para maxima fidelidad.
- Traduccion de conversaciones multi-turno: el tag `conversational` y el token EOS de fin de turno facilitan el uso en chats traducidos entre usuarios de distintos idiomas.
- Despliegue en entornos sin conexion: al ser GGUF y ejecutarse en llama.cpp sobre CPU, es apto para sistemas air-gapped donde no se puede llamar a APIs externas.

## Benchmarks y rendimiento

Metricas de cuantizacion reportadas por el autor (KL frente a BF16 y chrF++ en WMT24++):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | chrF++ |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 7,98 GB | 0,003794 | 0,002879 | 0,006260 | 43,69 |
| Q6_K | 6,16 GB | 0,008636 | 0,004969 | 0,011686 | 43,74 |
| Q5_K_M | 5,37 GB | 0,017033 | 0,009475 | 0,023824 | 43,79 |
| Q4_K_M | 4,62 GB | 0,041989 | 0,033675 | 0,058861 | 43,83 |
| Q4_K_S | 4,40 GB | 0,043985 | 0,037175 | 0,062311 | 43,77 |
| IQ4_XS | 4,17 GB | 0,079126 | 0,051231 | 0,116065 | 43,73 |
| Q3_K_M | 3,79 GB | 0,184679 | 0,112487 | 0,234513 | 43,81 |
| Q2_K | 3,01 GB | 0,550986 | 0,296734 | 0,564730 | 43,42 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU) en la informacion disponible. El repositorio remite a `BENCHMARKS.md` para la comparacion completa con modelos rivales, no incluida en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el contexto. Q8_0 requiere unos 8 GB; Q4_K_M unos 4,6 GB; IQ1_S unos 1,85 GB (mas overhead de KV cache).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q8_0 (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); para Q4_K_M basta con 6 GB (RTX 2060, GTX 1660 Super). En datacenter, A100/H100 no son necesarias, pero funcionan.
- Cabe en GPU de consumo: si, en todas las cuantizaciones por debajo de Q5_K_M en GPUs de 6-8 GB, y en cuantizaciones IQ2/IQ1 en GPUs de 4 GB o incluso en CPU.
- Opciones de despliegue: llama.cpp (requiere commit `5a09582d80600fb5b0a8966e870061bddc8a3732` o posterior), `llama-server` y `llama-completion`, con soporte de `--jinja` y `-ngl 99` para descargar todas las capas a GPU. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Hy-MT3-7B-GGUF (Xylolabs) | 7,5 B | no disponible | mas de 90 | Apache 2.0 | GGUF |
| tencent/Hy-MT3-7B (base) | 7,5 B | no disponible | mas de 90 | Apache 2.0 | safetensors (no confirmado) |
| Alternativas de traduccion de ~7B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada; la model card remite a `BENCHMARKS.md` para la comparacion con rivales, cuyo contenido no se incluye.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; al ser un modelo de traduccion, puede reproducir sesgos presentes en los datos de entrenamiento del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en traduccion, el riesgo se manifiesta como omisiones o adiciones de contenido, especialmente en cuantizaciones muy bajas (IQ1, IQ2).
- Las cuantizaciones por debajo de 4,5 bits por peso se marcan como "for memory-limited use" y presentan una degradacion KL notable (Q2_K con KL de 0,55 en WikiText-2 frente a 0,0038 de Q8_0).
- El contexto maximo no esta documentado; el ejemplo usa 8192 tokens, pero no se confirma si es el limite nativo.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse `LICENSE.txt` y `NOTICE`.
- Algunos ficheros IQ aparecen marcados como "pending" en la tabla de ficheros, por lo que su disponibilidad puede no estar confirmada.
- El EOS token es 127960 (end-of-turn); configuraciones incorrectas del tokenizador pueden truncar las traducciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Hy-MT3-7B-GGUF/blob/main/BENCHMARKS.md
- Grafica de KL medio: https://huggingface.co/Xylolabs/Hy-MT3-7B-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafica de chrF++: https://huggingface.co/Xylolabs/Hy-MT3-7B-GGUF/resolve/main/accuracy-chrf-dark.png
