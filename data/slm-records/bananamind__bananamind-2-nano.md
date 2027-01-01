# SLM-Records/BananaMind__BananaMind-2-Nano

## Resumen

BananaMind-2-Nano es un modelo de lenguaje causal compacto, de arquitectura decoder-only Transformer, entrenado desde cero por BananaMind sobre un currículo de 30.000 millones de tokens. Con 9.968.128 parámetros según la model card (el Hub declara 12.065.280 parámetros de pesos completos en sus metadatos), está pensado como modelo base de escala muy reducida para experimentación, prototipado y despliegue en entornos con recursos mínimos.

El modelo emplea una ventana de contexto de 4.096 tokens, atención grouped-query con normalización QK, SwiGLU, RoPE con theta de 100.000 y embeddings de entrada y salida compartidos. Incorpora un tokenizador BPE a nivel de bytes propio de 8.192 tokens que mantiene los dígitos como tokens separados, lo que evita que las cifras se fusionen en tokens numéricos grandes y facilita el tratamiento de números.

Su relevancia es de tipo académico y práctico: demuestra un entrenamiento completo con currículo progresivo (web, datos sintéticos y matemáticas) con presupuesto de cómputo muy bajo, publica todos los hiperparámetros y resultados de evaluación, y sirve como línea base reproducible para estudiar escalado, tokenización numérica y recetas de datos en modelos de menos de 10 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (BananaMind2Nano), atencion grouped-query con QK norm, SwiGLU, RoPE (theta 100.000), RMSNorm (epsilon 1e-06) |
| Parametros totales | 9.968.128 segun la model card (metadatos del Hub: 12.065.280) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (codigo de arquitectura personalizado, requiere trust_remote_code) |

Detalles adicionales de arquitectura declarados por el autor: 10 capas, tamano oculto 256, tamano intermedio 768, 4 cabezas de atencion, 2 cabezas KV, dimension de cabeza 64, vocabulario de 8.192 tokens, embeddings de entrada y salida compartidos, tipo de modelo en el Hub `bananamind2_nano` y clase `BananaMind2NanoForCausalLM`.

## Arquitectura y entrenamiento

Se trata de un Transformer decoder-only con atencion grouped-query (4 cabezas de consulta y 2 de clave/valor), dimension de cabeza 64 y normalizacion QK. El bloque MLP es SwiGLU con tamano intermedio 768 sobre un tamano oculto de 256, las posiciones se codifican con RoPE (theta 100.000) y la normalizacion usa RMSNorm con epsilon 1e-06. La torre de embeddings esta atada a la proyeccion de salida y el vocabulario es de 8.192 tokens. El autor acredita la inspiracion arquitectonica a AxiomicLabs y a GPT X2 125M.

El entrenamiento se realizo desde cero con una secuencia de 4.096 tokens, micro batch de 12, acumulacion de gradiente de 11 (batch efectivo de 132 secuencias y 540.672 tokens por paso de optimizador) y 55.485 pasos finales, equivalentes a 29.999.726.592 tokens vistos. Se uso AdamW con betas (0.9, 0.95), learning rate pico de 0.003, 1.750 pasos de calentamiento y un plan warmup-stable-decay con decaimiento coseno; weight decay de 0.1 hasta 12.000 millones de tokens y 0.01 despues, clipping de gradiente de 1, coeficiente de z-loss de 1e-4 hasta los 12.000 millones de tokens desactivado posteriormente, PyTorch compile y semilla 1337.

Los datos siguen un curriculo progresivo que empieza con predominio de web y aumenta gradualmente la proporcion de texto sintetico tipo libro de texto y de matematicas: FineWeb-Edu 16.500 millones de tokens (55 %), DCLM 9.000 millones (30 %), Cosmopedia-v2 3.000 millones (10 %) y FineMath-4+ 1.500 millones (5 %), para un total de 30.000 millones de tokens. No se documenta en la informacion disponible ninguna fase de RLHF, DPO u otro alineamiento por preferencias: la model card lo etiqueta explicitamente como `base-model`. El tokenizador es un BPE a nivel de bytes de 8.192 tokens compartido con BananaMind-2-Mini, con los digitos separados en tokens individuales y tokens especiales `pad` (0), `bos` (1), `eos` (2) y `unk` (3).

## Capacidades

- Generacion de texto autoregresiva en ingles (modelo base, sin ajuste por instrucciones documentado).
- Modelado de lenguaje causal de solo 4.096 tokens de contexto.
- Tratamiento de numeros con granularidad de digito gracias al tokenizador digit-aware, adecuado para tareas de aritmetica simple y manipulacion de cifras.
- Exposicion de la continuacion de texto condicionada a un prompt, con controles de muestreo (temperatura, top-p) y penalizacion de repeticion en la generacion.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad multilingue: la model card declara unicamente ingles.
- No se documentan modos especiales (thinking mode, vision, audio, decodificacion especulativa).
- Carga e integracion mediante la libreria `transformers` con `trust_remote_code=True`, al usar codigo de arquitectura propio.

## Casos de uso

- Linea base para investigacion en escalado: como modelo de ~10 millones de parametros entrenado con receta e hiperparametros publicos, sirve para comparar curvas de perdida, recetas de datos y efectos de tokenizadores en el regimen de modelos muy pequenos.
- Prototipado de pipelines de `transformers`: permite validar codigo de carga, generacion y evaluacion (por ejemplo con `lm_eval`) en un modelo que cabe en cualquier maquina antes de pasar a modelos mayores.
- Estudio de tokenizacion numerica: el tokenizador digit-aware lo hace un sujeto experimental adecuado para medir el impacto de mantener los digitos separados en tareas de aritmetica y en la representacion de cifras.
- Generacion de texto de baja latencia en entornos CPU: con menos de 10 millones de parametros, la inferencia en CPU es inmediata, lo que permite usarlo como componente de continuacion de texto en demos y pruebas de integracion donde no hay GPU.
- Evaluacion comparativa de harness: los autores publican resultados de `lm_eval` con `acc_norm,none` en ARC Easy, PIQA, ARC Challenge y HellaSwag, lo que facilita reproducir el protocolo para comprobar diferencias entre versiones del harness, dtypes y configuraciones de ejecucion.
- Educacion y divulgacion sobre entrenamiento de LLM: al publicar composicion del dataset, batch efectivo, plan de learning rate, z-loss y numero de pasos, es util como ejemplo completo de una ejecucion de preentrenamiento reproducible en una asignatura o taller.
- Complemento minimo de generacion en aplicaciones embebidas o restringidas: su huella de memoria es minima, aunque su calidad de lenguaje es muy limitada y solo en ingles.

## Benchmarks y rendimiento

Resultados autodeclarados por el autor con `lm_eval`, metrica `acc_norm,none` en todas las tareas. El promedio es la media de ARC Easy, PIQA, ARC Challenge y HellaSwag.

| Benchmark | Score | Metrica |
|---|---:|---|
| Media | 35,77 | mean |
| ARC Easy | 36,20 | acc_norm,none |
| PIQA | 55,98 | acc_norm,none |
| ARC Challenge | 23,38 | acc_norm,none |
| HellaSwag | 27,50 | acc_norm,none |

Valores sin redondear reportados: media 0,357659; ARC Easy 0,361953; PIQA 0,559848; ARC Challenge 0,233788. No se publican resultados de MMLU, GSM8K, HumanEval ni de otras tareas en la informacion disponible, ni comparativas numericas con modelos del mismo orden de magnitud. El autor advierte de que las puntuaciones pueden variar ligeramente segun la version del harness, el dtype y el entorno de ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 40 MB en float32 y de unos 20 MB en bfloat16 o float16 para los pesos, a los que se suman la cache KV (2 cabezas KV, dimension de cabeza 64, 10 capas, hasta 4.096 tokens) y las activaciones. En la practica, la huella completa es inferior a 1 GB en cualquier configuracion.
- GPU recomendadas: no requiere GPU. Cualquier GPU consumer, incluidas integradas o generaciones antiguas, es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 quedan completamente sobredimensionadas.
- Cabe en GPU consumer: si, en cualquier GPU con al menos unos cientos de MB de memoria libre, y tambien en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (ruta documentada por el autor, con ejemplo en PyTorch); al tratarse de una arquitectura personalizada, el soporte en vLLM, llama.cpp, Ollama o TGI no esta documentado y probablemente requiera adaptacion manual. No se publican pesos GGUF.
- Latencia y throughput estimados: no disponibles en la documentacion del modelo; por el tamano, se espera inferencia en el orden de milisegundos por token en CPU moderna y muy inferior en GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

No se han publicado comparativas oficiales en la informacion disponible. Los modelos de referencia citados por el autor son AxiomicLabs y GPT X2 125M, como inspiracion arquitectonica, sin datos de rendimiento comparables. Datos publicos de caracter general para situar la escala (no proceden de la informacion del modelo):

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| BananaMind-2-Nano | 9,97 M (model card) | 4.096 | Apache 2.0 | Base, solo ingles, tokenizador digit-aware, requiere trust_remote_code |
| SmolLM2-135M | ~135 M | no aplicable a esta comparativa | Apache 2.0 | Alternativa publica del mismo orden de magnitud, ~13 veces mas grande; datos de benchmarks fuera de esta ficha |
| GPT-2 small | 124 M | 1.024 | MIT | Referencia clasica de pequeno tamano; contexto menor y sin tokenizador digit-aware |

La comparativa cuantitativa de rendimiento con estos u otros modelos no esta disponible en la informacion proporcionada; cualquier comparacion deberia hacerse con el mismo harness `lm_eval` y la misma metrica `acc_norm,none`.

## Limitaciones y advertencias

- Es un modelo base preentrenado: no ha pasado por RLHF ni DPO segun la documentacion, por lo que no sigue instrucciones de forma fiable y produce continuaciones, no respuestas.
- Solo ingles: la model card declara exclusivamente `en`; no hay garantia de calidad en castellano ni en otros idiomas.
- Riesgo alto de alucinacion y de texto incoherente: con ~10 millones de parametros y 36,20 en ARC Easy o 27,50 en HellaSwag, la capacidad de conocimiento factual y de razonamiento es muy limitada.
- Ventana de contexto de 4.096 tokens, inferior a la de modelos actuales de su misma escala; ademas, la model card no documenta ninguna tecnica de extension.
- Sesgos: los datos provienen de FineWeb-Edu, DCLM, Cosmopedia-v2 y FineMath, con predominio de web filtrada; no se documenta ninguna evaluacion de sesgos ni de toxicidad, por lo que se deben asumir sesgos heredados de esas fuentes.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus terminos, pero el modelo incluye codigo remoto de arquitectura (`custom-code`, `trust-remote-code`), por lo que ejecutar `trust_remote_code=True` supone ejecutar codigo del repositorio; conviene auditarlo antes de usarlo en produccion.
- Metadatos inconsistentes: la model card indica 9.968.128 parametros y el Hub declara 12.065.280 parametros de pesos completos; el tamano del repositorio figura como 0.0 GB, lo que dificulta estimar el peso real de los ficheros.
- Sin soporte documentado en motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI): integrarlo requiere adaptar el codigo de arquitectura o escribir kernels propios.
- El ejemplo de uso de la model card referencia `model_id = "BananaMind/BananaMind-2-Nano"`, mientras que el repositorio disponible es `SLM-Records/BananaMind__BananaMind-2-Nano`; hay que sustituir el identificador al cargarlo.
- Descargas y likes en cero en el momento de redactar la ficha, y ausencia de resultados de benchmarks mas alla de ARC y PIQA/HellaSwag: la validacion independiente es nula.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/BananaMind__BananaMind-2-Nano
- Datasets de entrenamiento citados: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset DCLM: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset SmolLM corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- No se han encontrado en la informacion proporcionada enlaces a paper, blog, repositorio de codigo de entrenamiento, demo ni articulo tecnico adicionales.
