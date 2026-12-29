# webmp3/Sakura-NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF

## Resumen

Sakura · NemoChonk-Nano-95B-A7B-Preview Uncensored (GGUF) es una distribucion comunitaria, no oficial de Mistral, del modelo Mistral 5 Nano Preview en formato GGUF para llama.cpp. Se trata de un modelo de mezcla de expertos (MoE) de 95.192 millones de parametros totales, con unos 6,7 mil millones de parametros activos por token, al que se le ha reducido el comportamiento de rechazo mediante una edicion de matrices de pesos (abliteracion) realizada por Nu0p sobre el checkpoint original.

El paquete ofrece tres cuantizaciones (Q3_K_S de 41,4 GB, IQ3_XXS de 36,3 GB y Q2_K de 30,3 GB) pensadas para equipos de 32 a 64 GB de memoria, lo que permite ejecutar un MoE de casi 100.000 millones de parametros en hardware de consumo o GPU profesionales de gama media. El modelo es solo de texto y se distribuye bajo la licencia Mistral 5 Ecosystem Open-Weight License del modelo original.

Su relevancia radica en que combina el enfoque MoE de bajo coste por token con cuantizaciones agresivas y una edicion que reduce drasticamente los rechazos (del 100 % al 12 % en peticiones daninas segun las mediciones del autor de la edicion sobre los pesos completos), a cambio de una perdida medible en razonamiento. Es una opcion para despliegues locales que requieren menos restricciones de contenido, siempre asumiendo que los archivos no han sido evaluados en calidad por el publicador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer, heredada de Mistral 5 Nano Preview |
| Parametros totales | 95.192.439.439 (95,2 B) |
| Parametros activos | ~6,7 B por token |
| Longitud de contexto | 32.768 tokens en los comandos de ejemplo (`-c 32768`, `--jinja`); contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | GGUF: Q3_K_S (41,4 GB), IQ3_XXS (36,3 GB), Q2_K (30,3 GB); receta DMix, con matriz imatrix |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (archivo LICENSE.md incluido) |
| Formato de pesos | GGUF para llama.cpp (build b13445 o superior) |

Datos adicionales del repositorio: tamano total de 108,0 GB, 5.782 descargas, 0 likes, creado el 19 de diciembre de 2026 y actualizado el 28 de diciembre de 2026. Pipeline: text-generation. Etiquetas destacadas: gguf, sakura, uncensored, abliterated, nemochonk, mistral, llama.cpp, imatrix, conversational, endpoints_compatible.

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano Preview (NemoChonk), un modelo de mezcla de expertos de 95,2 B de parametros totales con aproximadamente 6,7 B activos por token. La distribucion Sakura no entrena ni ajusta el modelo: parte de los archivos GGUF cuantizados de su release original (receta de cuantizacion y cifras de calidad atribuidas a Me-Daniel, revision `40ae57ef7588`) y sustituye las matrices de pesos editadas del modelo abliterado de Nu0p, manteniendo el resto de tensores byte a byte identicos a la release original.

La edicion de abliteracion consistio en modificar un pequeno conjunto de matrices de pesos del checkpoint original para reducir el comportamiento de rechazo. No se aplico en estos archivos ningun otro tipo de ajuste (RLHF, DPO ni fine-tuning adicional documentado). El modelo recomienda decodificacion con temperatura 1.0, top_p 1.0 y min_p 0.005, y soporta un parametro `reasoning_effort` con valores `low`, `high` (por defecto) y `max`, lo que implica un modo de razonamiento configurable por peticion.

## Capacidades

- Generacion de texto conversacional en modo chat (`-cnv`, plantilla jinja con `--jinja`).
- Razonamiento con esfuerzo configurable: `low`, `high` y `max`, ajustable por peticion mediante `"reasoning_effort"`.
- Razonamiento matematico y de nivel avanzado: el modelo base reporta resultados en AIME 2025, GPQA Diamond y MATH-500 nivel 5 (ver seccion de benchmarks).
- Reduccion del comportamiento de rechazo: el modelo editado rechaza menos peticiones daninas medido sobre pesos completos con vLLM (12 % en esfuerzo alto y 4 % en esfuerzo bajo, frente a 100 % y 99 % del original).
- Capacidad multilingue: no disponible (la lista de idiomas no esta publicada).
- Tool calling y function calling: no verificado; el publicador indica explicitamente que no ha probado estas capacidades en los archivos.
- Vision: no soportada; el publicador indica que es un modelo solo de texto y que la entrada de vision no esta probada.
- Uso de contexto largo: los comandos de ejemplo usan 32.768 tokens; el comportamiento en contextos largos no ha sido probado por el publicador.
- Integracion con llama.cpp, LM Studio, Ollama y KoboldCpp: solo si la version empaquetada de llama.cpp es b13445 o superior; el publicador no ha probado esas aplicaciones.

## Casos de uso

- Generacion de texto conversacional local sin filtros restrictivos: el modelo puede gestionar dialogos multi-turno en aplicaciones donde se requiera menos rechazo de tematicas, empezando por 32.768 tokens de contexto en llama-server. Adecuado porque la edicion de abliteracion reduce los rechazos de forma medida, aunque conserva algunos.
- Despliegue en equipos con 32 a 48 GB de memoria: con el archivo Q2_K (30,3 GB) se puede ejecutar el MoE completo en Apple Silicon de 48 GB o GPU de 32 GB; con IQ3_XXS (36,3 GB) en GPU de 40 GB o mas; con Q3_K_S (41,4 GB) en Mac de 64 GB o GPU de 52 GB. Es adecuado porque el coste por token de la arquitectura MoE (6,7 B activos) es bajo pese al tamano total de 95,2 B.
- Razonamiento matematico assistido en local: el modelo base obtiene 96,3 % en MATH-500 nivel 5 y 73,3 % en AIME 2025 segun las mediciones de Nu0p sobre pesos completos, lo que sirve para tutoria o resolucion de problemas con esfuerzo `high` o `max`.
- Asistencia editorial y generacion creativa sin friccion: para redaccion de ficcion o contenido sensible en entornos internos, donde las restricciones de seguridad del modelo original serian un obstaculo; el modelo solo rechaza el 12 % de las peticiones daninas en esfuerzo alto, frente al 100 % original.
- Experimentacion en investigacion sobre seguridad y censura: analizar el coste de la abliteracion comparando el modelo editado con el original (caidas de 73,3 % frente a 83,3 % en AIME, 82,3 % frente a 85,4 % en GPQA Diamond, 96,3 % frente a 97,0 % en MATH-500 y mas bucles de repeticion: 6 de 362 frente a 1 de 362).
- Inferencia de bajo coste en entornos con GPU de gama media: un MoE de 95,2 B con 6,7 B activos por token permite procesamiento competitivo en memoria respetando cuantizaciones de 2 a 3 bits, y se integra con `endpoints_compatible` del Hub.
- Pruebas de cuantizacion y evaluacion de calidad de GGUF: el publicador documenta divergencia KL por tamano de archivo y benchmarks de las cuantizaciones originales, lo que permite comparar recetas de cuantizacion DMix (Q2_K, IQ3_XXS, Q3_K_S) en tareas reales.

## Benchmarks y rendimiento

El publicador no ha medido benchmarks en estos archivos GGUF. Los datos disponibles son del modelo base y de la edicion de abliteracion sobre pesos completos, medidos con vLLM (no con estas cuantizaciones). Los benchmarks publicados del original estan en la model card de Mistral y fueron medidos por Artificial Analysis a esfuerzo de razonamiento maximo.

| Prueba | Modelo original (pesos completos) | Modelo editado (pesos completos) |
|---|---|---|
| AIME 2025 (razonamiento dificil) | 83,3 % | 73,3 % |
| GPQA Diamond | 85,4 % | 82,3 % |
| MATH-500 nivel 5 | 97,0 % | 96,3 % |
| Respuestas en bucle (sobre 362) | 1 | 6 |
| Rechazo en 104 peticiones daninas, esfuerzo alto | 100 % | 12 % |
| Rechazo en 104 peticiones daninas, esfuerzo bajo | 99 % | 4 % |

Notas del publicador: las cifras son de ejecuciones unicas con decodificacion greedy, con una incertidumbre aproximada de mas o menos 2 a 3 puntos. La cuantizacion puede alterar estos numeros y el publicador no ha medido rechazos ni calidad de razonamiento en estos archivos.

## Requisitos de hardware

- VRAM estimada para inferencia: 30,3 GB para Q2_K, 36,3 GB para IQ3_XXS y 41,4 GB para Q3_K_S; se recomienda margen adicional para la cache KV con 32.768 tokens de contexto.
- GPU recomendadas: GPU de 32 GB para Q2_K (p. ej. RTX 5090), GPU de 40 GB o mas para IQ3_XXS (p. ej. A100 40 GB, H100, A6000 48 GB) y GPU de 48 GB o mas para Q3_K_S.
- Cabe en GPU de consumo: el archivo Q2_K entra en una GPU de 32 GB (RTX 5090) con margen justo; en RTX 4090 de 24 GB no cabe ninguno de los tres archivos.
- Apple Silicon: los comandos de la model card orientan Q3_K_S a Macs de 64 GB, IQ3_XXS a Macs de 48 GB con un presupuesto de GPU de 36 GiB y Q2_K a Macs de 48 GB (presupuesto por defecto).
- Opciones de despliegue: llama.cpp (build b13445 o superior), llama-server, llama-cli; LM Studio, Ollama y KoboldCpp solo con versiones empaquetadas de llama.cpp b13445 o superior, no probadas por el publicador.
- Comando de ejemplo: `llama-server -hf webmp3/Sakura-NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF --jinja -c 32768 --temp 1.0 --top-p 1.0 --min-p 0.005`, anadiendo `:IQ3_XXS` o `:Q3_K_S` para elegir archivo.
- Latencia y throughput: no disponibles. El publicador solo menciona una prueba de carga e inferencia con prompt corto en un build runner de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato y disponibilidad |
|---|---|---|---|---|
| Sakura NemoChonk-Nano-95B-A7B-Preview Uncensored GGUF | 95,2 B totales, ~6,7 B activos (MoE) | 32.768 tokens en los ejemplos | Mistral 5 Ecosystem Open-Weight License | GGUF (Q2_K, IQ3_XXS, Q3_K_S); repo de 108 GB; 5.782 descargas |
| Mistral 5 Nano Preview (original) | 95,2 B totales, ~6,7 B activos (MoE) | No disponible en la informacion proporcionada | Mistral 5 Ecosystem Open-Weight License | Modelo base oficial en Hugging Face; no es GGUF de esta release |
| Sakura NemoChonk-Nano-95B-A7B-Preview GGUF (release original, sin abliterar) | 95,2 B totales, ~6,7 B activos (MoE) | 32.768 tokens en los ejemplos | Mistral 5 Ecosystem Open-Weight License | GGUF con receta DMix de Me-Daniel; misma cuantizacion, sin la edicion de matrices |
| Modelo abliterado de Nu0p (pesos completos) | 95,2 B totales, ~6,7 B activos (MoE) | No disponible | No disponible | Pesos completos para vLLM; origen de las matrices editadas incluidas en este paquete |

## Limitaciones y advertencias

- No es el modelo original: los pesos han sido editados (abliteracion) y cuantizados; la calidad difiere del original y el publicador no ha medido la calidad de estos archivos.
- Las mediciones de rechazo (12 % y 4 % frente a 100 % y 99 %) y de razonamiento (AIME 2025, GPQA Diamond, MATH-500) se hicieron sobre los pesos completos con vLLM, no sobre estos GGUF; el comportamiento puede variar tras la cuantizacion.
- La abliteracion tiene un coste documentado: 10 puntos menos en AIME 2025, 3,1 puntos menos en GPQA Diamond, 0,7 puntos en MATH-500 y mas respuestas en bucle (6 de 362 frente a 1 de 362).
- El modelo editado sigue rechazando algunas peticiones, especialmente con esfuerzo de razonamiento alto.
- Pruebas reales: solo se cargo cada archivo en llama.cpp en un build runner de CPU y se genero texto con un prompt corto; el publicador describe los archivos como no probados por ellos en el resto de escenarios.
- Capacidades no verificadas: entrada de vision, tool calling y contextos largos.
- Idiomas soportados: no disponibles; riesgo de alucinacion no evaluado por el publicador. Como cualquier modelo de lenguaje, puede generar contenido incorrecto, y la reduccion de rechazos aumenta el riesgo de producir contenido sensible o danino sin aviso.
- Sesgos conocidos: no disponibles.
- Licencia: se aplica la Mistral 5 Ecosystem Open-Weight License del modelo original (archivo LICENSE.md incluido sin cambios); es necesario conservar el aviso al redistribuir y leer sus condiciones antes de uso comercial o redistribucion.
- Compatibilidad de aplicaciones: LM Studio, Ollama y KoboldCpp solo cargaran los archivos cuando su llama.cpp empaquetado incluya el soporte de NemoChonk (b13445 o superior); no hay pruebas del publicador en esas aplicaciones.
- Los comandos de ejemplo fijan `--temp 1.0 --top-p 1.0 --min-p 0.005`; usar otros valores puede degradar la calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Release GGUF original de Sakura (sin abliterar): https://huggingface.co/webmp3/Sakura-NemoChonk-Nano-95B-A7B-Preview-GGUF
- Licencia incluida en el repo: LICENSE.md
- Graficas de rechazos y benchmarks de razonamiento citadas en la model card: figs/refusals-nemo.png, figs/reasoning-nemo.png, figs/original-benchmarks.png, figs/kl-frontier.png, figs/bench.png
