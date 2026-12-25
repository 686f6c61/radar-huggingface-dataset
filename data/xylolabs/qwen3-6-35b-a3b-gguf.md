# Xylolabs/Qwen3.6-35B-A3B-GGUF

## Resumen

Qwen3.6-35B-A3B-GGUF es la coleccion de pesos cuantizados en formato GGUF de Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs para su ejecucion con llama.cpp. El modelo subyacente es un transformer de tipo Mixture of Experts (MoE) de 34.660.610.688 parametros totales, de los cuales aproximadamente 3.000 millones estarian activos por token segun la nomenclatura A3B (dato no verificado en la informacion disponible). El cuantizado permite ejecutar el modelo en hardware consumer, algo inviable con los pesos en BF16.

El repositorio cubre un rango amplio de cuantizaciones: desde IQ1_S (7,484 GB) hasta Q8_0 (36,845 GB), con 19 archivos distintos, e incluye un changelog que documenta la incorporacion de nueve variantes adicionales el 11 de diciembre de 2026. Cada cuantizacion va acompanada de metricas de divergencia (KL) frente al modelo BF16 de referencia, algo poco habitual en repositorios comunitarios y util para decidir el compromiso tamano-calidad.

La licencia Apache-2.0 y la disponibilidad de builds muy reducidas (sub-10 GB) lo convierten en una opcion relevante para despliegue local, prototipado y entornos con VRAM limitada. El modelo tiene 34.095 descargas y un único like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre transformer; arquitectura de decodificacion no detallada en la informacion disponible |
| Parametros totales | 34.660.610.688 (~34,7B) |
| Parametros activos | No disponible de forma oficial; la nomenclatura A3B sugiere ~3B activos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_S, IQ2_XXS, IQ2_XS, IQ2_M, Q2_K, IQ3_S, IQ3_XXS, IQ3_M, Q4_K_S, Q3_K_M, IQ4_NL, IQ4_XS-Q8_0, Q4_K-Q8_0, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (19 variantes) |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 317,6 GB |
| Imatrix | Si, las cuantizaciones IQ usan calibracion con imatrix |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.6-35B-A3B es un Mixture of Experts con 34,7B de parametros totales. La informacion proporcionada no detalla el numero de expertos, la top-k de enrutado, la dimension oculta, el numero de capas ni la ventana de contexto, por lo que no se pueden confirmar esos datos. La nomenclatura A3B indica que solo una fraccion reducida de los expertos se activa por token, lo que explica que un modelo de 34,7B pueda desplegarse en VRAM propia de un equipo consumer cuando se cuantiza.

Xylolabs no entrena el modelo: unicamente genera los pesos cuantizados a partir del checkpoint oficial de Qwen. El proceso emplea calibracion con imatrix para las variantes IQ, y el autor publica un analisis de calidad frente a la referencia BF16 evaluando divergencia KL media en WikiText-2 (80 chunks) y texto apartado (40 chunks). No se documentan en la informacion disponible datos sobre el corpus de entrenamiento del modelo base, ni si se aplico RLHF, DPO u otro post-entrenamiento, ni si se usaron tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles y coreano, segun la etiqueta `conversational` del repositorio.
- Compatible con endpoints de inferencia (`endpoints_compatible` en los tags de Hub), lo que facilita su despliegue en plataformas gestionadas.
- Ejecucion con llama.cpp, incluido soporte de carga full-GPU mediante `-ngl 99`.
- Distribucion en 19 cuantizaciones que permiten desde 7,5 GB (IQ1_S) hasta 36,8 GB (Q8_0), adaptando el modelo a distintos presupuestos de VRAM.
- La informacion disponible no documenta soporte explicito de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de razonamiento extendido para esta version concreta.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU única: con Q4_K_M (22,1 GB) o Q3_K_M (16,8 GB) el modelo puede ejecutarse en un equipo con una RTX 4090 o A6000, manteniendo una divergencia KL frente a BF16 de 0,0167 y 0,0425 respectivamente.
- Prototipado rapido en portatiles y equipos sin GPU dedicada: las builds IQ2_M (11,5 GB) e IQ1_M (8,2 GB) permiten iterar sobre prompts y flujos de generacion aunque el equipo no tenga VRAM suficiente para cuantizaciones superiores.
- Evaluacion comparativa de cuantizaciones: el repositorio publica KL media, KL en WikiText-2 y KL en texto apartado para cada build, lo que permite a un equipo de infraestructura trazar la curva calidad-tamano antes de fijar una version en produccion.
- Generacion de texto en ingles y coreano: el soporte declarado de ambos idiomas lo hace adecuado para asistentes o servicios dirigidos a mercados angloparlante y coreano, o para sistemas bilingues que traduscan entre ambos.
- Integracion en pipelines con llama.cpp: la disponibilidad de pesos GGUF y el comando de arranque minimo (`llama-cli -m ... -ngl 99`) facilitan la inclusion en contenedores y flujos CI para pruebas de regresion textual.
- Servicio conversacional con API compatible con endpoints: la etiqueta `endpoints_compatible` permite exponer el modelo en plataformas gestionadas que consumen pesos GGUF sin requerir codigo de despliegue a medida.
- Entornos con requisitos de privacidad: al ejecutarse enteramente en local, el modelo cubre casos en los que no es admisible enviar datos a APIs de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No obstante, el autor publica metricas de divergencia KL frente al BF16 de referencia:

| Cuantizacion | Tamano | Mean KL | Wiki KL | Held KL |
|---|---:|---:|---:|---:|
| IQ1_S | 7,484 GB | 0,939220 | 0,924784 | 0,953655 |
| IQ1_M | 8,239 GB | 0,689175 | 0,673380 | 0,704971 |
| IQ2_S | 9,421 GB | 0,586840 | 0,566083 | 0,607598 |
| IQ2_XXS | 9,497 GB | 0,433666 | 0,399560 | 0,467771 |
| IQ2_XS | 10,507 GB | 0,327593 | 0,289048 | 0,366138 |
| IQ2_M | 11,523 GB | 0,169461 | 0,134445 | 0,204478 |
| Q2_K | 12,291 GB | 0,139738 | 0,107824 | 0,171652 |
| IQ3_S | 13,002 GB | 0,381751 | 0,361903 | 0,401599 |
| IQ3_XXS | 13,211 GB | 0,100317 | 0,068922 | 0,131711 |
| IQ3_M | 15,440 GB | 0,093946 | 0,076887 | 0,111004 |
| Q4_K_S | 16,490 GB | 0,309144 | 0,282544 | 0,335743 |
| Q3_K_M | 16,839 GB | 0,042489 | 0,030494 | 0,054484 |
| IQ4_NL | 18,029 GB | 0,216909 | 0,187941 | 0,245876 |
| IQ4_XS-Q8_0 | 19,536 GB | 0,023641 | 0,017360 | 0,029922 |
| Q4_K-Q8_0 | 20,543 GB | 0,021723 | 0,015488 | 0,027959 |
| Q4_K_M | 22,123 GB | 0,016674 | 0,012551 | 0,020796 |
| Q5_K_M | 26,456 GB | 0,009834 | 0,007332 | 0,012336 |
| Q6_K | 29,308 GB | 0,007973 | 0,006163 | 0,009782 |
| Q8_0 | 36,845 GB | 0,004688 | 0,003856 | 0,005521 |

Se puede observar que algunas builds de tamano intermedio presentan peor KL que otras mas pequenas (por ejemplo, Q4_K_S frente a Q3_K_M), lo que conviene tener en cuenta al elegir la cuantizacion.

## Requisitos de hardware

- VRAM para inferencia: varia segun cuantizacion. En funcion del tamano del archivo, se estima un minimo aproximado de 7,5 GB (IQ1_S) hasta 36,8 GB (Q8_0), mas el espacio correspondiente a la cache KV y overhead del runtime. La longitud de contexto no esta documentada, por lo que no se puede calcular la cache KV.
- GPU recomendadas para builds grandes: Q8_0 (36,8 GB) y Q6_K (29,3 GB) requieren GPU de 40 GB o superior (A100 40GB, A6000 48GB) o configuraciones multi-GPU. Q5_K_M (26,5 GB) se ajusta a una A100 40GB o A6000.
- GPU recomendadas para builds medias: Q4_K_M (22,1 GB) y Q4_K-Q8_0 (20,5 GB) caben en una RTX 3090/4090 de 24 GB. Q3_K_M (16,8 GB) y Q4_K_S (16,5 GB) se pueden cargar en una RTX 4080 de 16 GB dejando poco margen para la cache KV, o en una RTX 4090 con holgura.
- Cabe en GPU consumer: si, en rango de cuantizaciones que van de IQ1_S a Q3_K_M aproximadamente, dependiendo de la GPU y de la longitud de contexto efectiva requerida.
- Opciones de despliegue: llama.cpp (recomendado, dado el uso documentado de `llama-cli` y `-ngl 99`), y cualquier runtime que consuma GGUF; compatibilidad documentada con plataformas gestionadas segun la etiqueta `endpoints_compatible`. No hay informacion sobre soporte oficial en vLLM, TGI u Ollama para este repositorio concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-GGUF (Xylolabs) | 34,66B (MoE) | No disponible | en, ko | Apache-2.0 | GGUF | Hugging Face, 34.095 descargas |
| Qwen/Qwen3.6-35B-A3B (modelo base) | 34,66B (MoE) | No disponible | no disponible | Apache-2.0 | Pesos originales | Hugging Face |
| No disponible | - | - | - | - | - | - |

La informacion disponible no permite identificar de forma fiable modelos alternativos de la misma categoria (MoE de ~35B con cuantizaciones GGUF comunitarias) sin recurrir a fuentes no proporcionadas; por tanto, la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Riesgo de alucinacion estandar de los modelos generativos; los datos de KL frente a BF16 solo miden divergencia respecto al modelo base, no la calidad factual.
- Idiomas declarados limitados a ingles y coreano; el rendimiento en castellano no es respaldado por la documentacion disponible.
- La longitud de contexto no esta documentada, lo que impide planificar despliegues con ventanas largas sin verificar en el modelo base.
- Las cuantizaciones muy agresivas (IQ1_S, IQ1_M, IQ2_S) presentan valores de KL elevados (0,58-0,94), lo que sugiere degradaciones perceptibles en la calidad de generacion; se recomienda evitar su uso en produccion.
- El conjunto de datos de calibracion, el numero de chunks y la composicion del corpus de entrenamiento del modelo base no estan documentados en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial y modificacion; sin embargo, conviene revisar las condiciones aplicables al modelo base Qwen/Qwen3.6-35B-A3B, ya que la informacion proporcionada no detalla si existen requisitos adicionales mas alla de Apache-2.0.
- Un repositorio de 317,6 GB requiere gestion de almacenamiento considerable; la descarga selectiva de una sola cuantizacion es obligada en la mayoria de entornos.
- El texto de la model card incluye un prompt de "quickstart for agents" que instruye a un agente a ejecutar el modelo; conviene revisarlo antes de ejecutarlo automaticamente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Guia del model zoo del autor: https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del autor citado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-GGUF/blob/main/accuracy-by-size.csv
