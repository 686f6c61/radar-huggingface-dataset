# SLM-Records/opencerebral__Boris-2

## Resumen

Boris-2 es un modelo de lenguaje base de 143,7 millones de parametros (144.192.782 pesos segun los metadatos del Hub) desarrollado por OpenCerebral y entrenado desde cero sobre una unica GPU NVIDIA V100. Se publica con licencia Apache 2.0 y responde a la categoria de small language model causal, pensado como punto de partida para experimentacion, fine-tuning y despliegue en entornos con recursos muy limitados.

La arquitectura es un transformer decoder de 31 capas con hidden size 512, atencion multi-cabeza completa (8 cabezas de 64), MLP SwiGLU de dimension interna 1664, RoPE con theta 10.000, vocabulario BPE byte-level de 32.768 tokens y contexto de 2048 tokens. Incorpora dos componentes no estandar: capas Canon (una convolucion depthwise causal de 3 taps sobre la proyeccion fusionada query/key/value) y una tabla de n-gramas de 15,0M de parametros que recupera vectores de rango 64 a partir de bigramas y trigramas exactos.

Es relevante porque demuestra que un modelo de este tamano, entrenado con 200B de tokens mas dos etapas finales cortas de 40M de tokens en total, alcanza una puntuacion de 34,19 en el indice Open SLM, superior a sus previsualizaciones (30,58 y 33,59). Al ser un modelo base, continua texto y no sigue instrucciones ni mantiene conversaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal con capas Canon y tabla de n-gramas |
| Parametros totales | 143,7M (144.192.782 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, evaluados en float32) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Desglose adicional de parametros: 111,9M en bloques transformer, 16,8M en token embedding (atado con la salida) y 15,0M en la tabla de n-gramas. Tamano del repositorio: 0,6 GB.

## Arquitectura y entrenamiento

El modelo sigue un diseno de transformer decoder con 31 bloques, hidden size 512 y atencion multi-cabeza completa de 8 cabezas de 64 dimensiones. Dos componentes se apartan del decoder estandar: las capas Canon aplican una convolucion depthwise causal de 3 taps a la proyeccion fusionada query/key/value, de modo que cada posicion mezcla las dos posiciones anteriores antes de la atencion; y una tabla de n-gramas realiza una busqueda exacta sobre los dos y tres ultimos ids de token (210.938 bigramas y 23.437 trigramas, sin hashing) para recuperar un vector aprendido de rango 64 que se suma al flujo residual antes del bloque 2. El empaquetado de documentos por secuencia enmascara atencion, Canon y la busqueda de n-gramas en las fronteras de documento, comportamiento reproducido por el codigo de modelado mediante `eos_resets_context` en la configuracion.

El entrenamiento se realizo desde cero en una V100 y consumio 200B de tokens en la fase principal, seguidos de dos etapas cortas finales de baja tasa de aprendizaje que suman 40M de tokens. Las fuentes de datos declaradas incluyen karpathy/climbmix-400b-shuffle, HuggingFaceTB/finemath, openbmb/UltraData-Math, microsoft/orca-math-word-problems-200k, meta-math/MetaMathQA, MU-NLPC/Calc-ape210k, MU-NLPC/Calc-mawps, HuggingFaceTB/cosmopedia, HuggingFaceTB/smollm-corpus y mlfoundations/dclm-baseline-1.0. No se indica en la informacion disponible que se haya aplicado RLHF ni DPO; es un modelo base. El checkpoint publicado se selecciono entre unos diez candidatos de etapa final corta evaluando Rendimiento en cinco benchmarks, con una variacion de aproximadamente ±0,8 puntos de indice por checkpoint individual, por lo que parte del margen sobre el checkpoint de 200B puede deberse a seleccion sobre ruido.

## Capacidades

- Generacion de texto autoregresiva en ingles: es un modelo base que continua texto, no un modelo instruido.
- Razonamiento de sentido comun y conocimiento escolar de baja dificultad, evaluado en tareas cero-shot como HellaSwag, ARC-Easy, ARC-Challenge y PIQA.
- Aritmetica elemental, con puntuacion en ArithMark-3 (45,1 de acc_norm).
- Modelado de lenguaje y puntuacion de secuencias para fine-tuning posterior.
- Empaquetado de documentos en preentrenamiento con enmascaramiento en fronteras de documento, reproducible en inferencia por configuracion.
- No dispone de tool calling, function calling, modo agente, vision, audio ni modo de razonamiento explicito segun la informacion disponible.
- Cobertura multilingue: solo ingles.

## Casos de uso

- Punto de partida para fine-tuning supervisado en tareas de dominio estrecho: al tener 143,7M de parametros y licencia Apache 2.0, se puede adaptar a clasificacion, etiquetado o generacion de texto especializada en una sola GPU de 16 GB.
- Base para experimentacion academica sobre componentes arquitectonicos: las capas Canon y la tabla de n-gramas permiten estudiar el efecto de mezcla local previa a la atencion y de memorizacion exacta de n-gramas en modelos pequenos y reproducibles.
- Generacion de texto corto o completado de plantillas en aplicaciones embebidas: con 0,6 GB de pesos en el repositorio y contexto de 2048 tokens, cabe en dispositivos con poca memoria para completar cadenas como descripciones de producto o entradas de formulario.
- Investigacion sobre eficiencia de entrenamiento: sirve como referencia reproducible para comparar recetas de 200B de tokens en una V100 frente a otros modelos pequenos del mismo rango.
- Evaluacion comparativa de modelos pequenos: los scripts y CSV publicados permiten reproducir el calculo del indice Open SLM y contrastar checkpoints intermedios cada 10B de tokens.
- Prototipado de pipelines de generacion con transformers: el codigo de modelado incluido (`trust_remote_code=True`) facilita pruebas de integracion con Hugging Face antes de escalar a modelos mayores.
- Experimentos de destilacion o inicializacion: un modelo base de este tamano con vocabulario BPE propio de 32.768 tokens puede servir como inicializacion para modelos mas especializados en dominios tecnicos en ingles.

## Benchmarks y rendimiento

Datos declarados por el autor (zero-shot, pesos en float32). Las cifras no estan verificadas por terceros.

| Benchmark | Metrica | Preview-2 | Boris-2 @200B | Boris-2 |
|---|---|---:|---:|---:|
| HellaSwag | acc_norm | 46,60 | 50,36 | 50,26 |
| ARC-Easy | acc_norm | 59,13 | 60,10 | 59,81 |
| ARC-Challenge | acc_norm | 30,20 | 32,25 | 32,00 |
| PIQA | acc_norm | 70,84 | 72,91 | 72,91 |
| ArithMark-3 | acc_norm | 42,20 | 42,00 | 45,10 |
| Open SLM Index | - | 30,58 | 33,59 | 34,19 |

La formula del indice Open SLM es `(N(HellaSwag,25) + N(mean(ARC-E, ARC-C),25) + N(PIQA,50) + 0,65 * N(ArithMark-3,25)) / 3,65`, con `N(v,c) = 100(v-c)/(100-c)`. ArithMark-3 se evalua con `bencharithmark-3.py` sin modificar y con la configuracion por defecto. La mayoria de la mejora respecto al checkpoint de 200B procede de ArithMark-3 (+3,1 puntos); el resto de benchmarks varia 0,3 puntos o menos.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,58 GB solo para pesos (143,7M parametros), mas activaciones y cache KV para 2048 tokens, lo que situa el consumo practico en torno a 1-2 GB.
- En float16/bfloat16 los pesos ocupan aproximadamente 0,29 GB, con lo que la inferencia cabe holgadamente en GPU consumer de gama baja.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) es suficiente; el modelo fue entrenado en una V100, que tambien sirve para fine-tuning completo con margen.
- Tambien es viable en CPU para generacion de baja latencia siempre que no se requiera throughput alto.
- Opciones de despliegue: transformers con `trust_remote_code=True`, ya que el modelo incluye `custom_code` y componentes no estandar (capas Canon y tabla de n-gramas); llama.cpp, Ollama y TGI no estan documentados para este modelo en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La model card referencia una comparativa de nueve tareas zero-shot frente a otros modelos pequenos publicada en `benchmarks_comparison.csv` y `benchmarks.svg`, pero los valores concretos de esos modelos no estan incluidos en la informacion disponible.

| Modelo | Parametros | Contexto | Open SLM Index | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Boris-2 | 143,7M | 2048 | 34,19 | Apache 2.0 | Hugging Face (SLM-Records/opencerebral__Boris-2) |
| Boris-2 @200B | 143,7M | 2048 | 33,59 | Apache 2.0 | Checkpoint intermedio, no publicado como release |
| Boris-2-Preview-2 | no disponible | 2048 | 30,58 | no disponible | Hugging Face (opencerebral/Boris-2-Preview-2) |
| Otros modelos pequenos de la comparativa | no disponible | no disponible | no disponible | no disponible | Referenciados en benchmarks_comparison.csv |

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones, no mantiene formato de chat y no debe usarse directamente como asistente sin fine-tuning o tecnicas de prompt especificas.
- Sesgos conocidos: no se documentan analisis de sesgos en la informacion disponible; al entrenarse principalmente con corpus web en ingles, es previsible la presencia de sesgos de esos datos.
- Riesgo de alucinacion: alto en un modelo de 143,7M de parametros y entrenado como continuador de texto; no verifica hechos y puede generar afirmaciones plausibles pero falsas.
- Limitacion de idioma: solo ingles; no hay soporte declarado para castellano ni otros idiomas.
- Limitacion de contexto: 2048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion y aviso de cambios; no se declaran restricciones adicionales.
- Caveat de produccion: el modelo requiere `trust_remote_code=True` por incluir codigo personalizado, lo que implica ejecutar codigo del repositorio y revisarlo antes de desplegar; ademas, la seleccion del checkpoint publicado se hizo sobre los mismos cinco benchmarks que se reportan, con un margen de ±0,8 puntos de indice por ruido, por lo que las cifras pueden estar ligeramente optimistas.
- El ecosistema de despliegue optimizado (GGUF, llama.cpp, vLLM) no esta documentado para estas capas no estandar, lo que puede limitar las opciones de servido de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/opencerebral__Boris-2
- Modelo original del autor: https://huggingface.co/opencerebral/Boris-2
- Perfil del autor en Hugging Face: https://huggingface.co/opencerebral
- Wiki: https://wiki.kunix.org/
- Codigo: https://git.kunix.org/boris-2
- Web de OpenCerebral: https://oc.kunix.org/
- Licencia: https://huggingface.co/opencerebral/Boris-2/blob/main/LICENSE
- Previsualizacion 1: https://huggingface.co/opencerebral/Boris-2-Preview-1
- Previsualizacion 2: https://huggingface.co/opencerebral/Boris-2-Preview-2
