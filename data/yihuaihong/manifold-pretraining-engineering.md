# YihuaiHong/manifold-pretraining-engineering

## Resumen

Manifold Pretraining Engineering es una coleccion de 70 modelos de lenguaje decoder-only de estilo OLMo-2, con tamanos que van de 53M a 1.07B parametros, desarrollados por Yihuai Hong, Hanxi Ma y Chen Zhao y publicados junto al articulo arXiv:2611.38504. El repositorio no contiene un unico modelo listo para produccion, sino los pesos de una campana experimental de preentrenamiento desde cero sobre FineWeb-Edu en la que se compara, para cada configuracion, un modelo entrenado con un "manifold prior" frente a otro entrenado sin el.

El manifold prior es una perdida auxiliar que fuerza la geometria de los estados ocultos de ciertos tokens (numeros, dimensiones, ciudades, paises, un toro 6x6 y una rejilla 5x5) a aproximarse a una variedad objetivo mediante una medida de similitud CKA entre dos capas. La hipotesis que se investiga es que imponer esa geometria en el momento adecuado del entrenamiento mejora la representacion y, como caso observable, la aritmetica elemental (sumas con operandos de 0 a 999) mezclada en el corpus.

El interes practico es doble: por un lado, es material de investigacion reproducible sobre interpretabilidad y representaciones internas; por otro, los modelos de 190M a 1.07B con seis priors son checkpoints reales de transformers que pueden cargarse y ejecutarse para inspeccionar codigos de respuesta y geometrias latentes. La longitud de contexto es de 512 tokens, el tokenizador es OLMo-2 con vocabulario de 100.278 entradas y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only `Olmo2ForCausalLM`, embeddings de entrada y salida atados |
| Parametros totales | 53M, 93M, 136M, 190M, 294M, 391M, 505M, 731M y 1.07B segun subcarpeta |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (los pesos se publican en float32 safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors en float32, organizados en subcarpetas con `config.json`, tokenizador y `provenance.json` |

Dimensiones por tamano (hidden size x capas): 53M (384 x 6), 93M (512 x 10), 136M (640 x 11), 190M (768 x 12), 294M (832 x 19), 391M (960 x 20), 505M (1024 x 24), 731M (1152 x 29) y 1.07B (1280 x 36). El repositorio ocupa 127 GB en total y contiene 70 modelos.

## Arquitectura y entrenamiento

La arquitectura es la de OLMo-2 (`Olmo2ForCausalLM`), un transformer decoder-only con embeddings de entrada y salida atados, contexto de 512 tokens y tokenizador OLMo-2 de vocabulario 100.278. Los numeros de 0 a 999 se codifican como tokens unicos, lo que hace que la tarea aritmetica sea de un solo token de respuesta.

El entrenamiento parte de cero sobre FineWeb-Edu `sample/10BT` (ficheros `000_00000` y `001_00000`, commit `87f09149ef4734204d70ed1d046ddc9ca3f2b8f9`), tokenizado hasta 400M tokens de entrenamiento en las familias principales. Cada fila de 512 tokens es una ventana aleatoria de texto seguida de 1 linea de suma (2% aritmetica) o 4 lineas (7% aritmetica), con operandos de 0 a 999 repartidos en seis cubos de longitud de operando. Por semilla se reservan 150 pares de operandos por cubo (20 para pares de un digito) que nunca se entrenan y forman los conjuntos de evaluacion. Las lineas de suma usan cuatro formatos (`Q: a + b = `, `a plus b equals `, `The sum of a and b is `, `Compute a + b. Result: `) y siempre aparecen al final de la fila, despues de texto ordinario.

La optimizacion usa AdamW (beta 0.9 y 0.95), weight decay 0.1, clipping de gradiente 1.0, batch de 32 x 512 tokens, warm-up del 1%, decaimiento coseno hasta 0.1x y autocast en bf16, con pesos guardados en float32. El manifold prior de las ramas `helix-prior` aplica una perdida auxiliar 1 - CKA entre los estados ocultos de los tokens de un concepto en dos capas (n/3 y 2n/3 del total) y una variedad objetivo; para numeros, una helice definida por cos y sin de 2*pi*x/T con T = 2, 5, 10, 100, 1000 mas un termino lineal. Se activa con lambda 5 durante una ventana del 5% al 40% del entrenamiento en las ramas principales. Los modelos `six-priors` de la Tabla 1 usan lambda 1 por prior sobre numeros, dimensiones, ciudades, paises, un toro 6x6 y una rejilla 5x5, con dos lineas de esos dominios por fila (dimensiones, toro y rejilla escritos con tokens inventados). Los modelos `six-priors-size` usan los mismos seis priors con tasa 6e-4.

## Capacidades

- Generacion de texto en ingles con modelos de 53M a 1.07B parametros, en ventanas de 512 tokens.
- Aritmetica elemental de un token: sumas con operandos de 0 a 999, evaluadas como coincidencia exacta forzada por profesor de los tokens de respuesta.
- Aprendizaje de representaciones con geometria controlada: los estados ocultos de numeros, dimensiones, ciudades, paises, toro y rejilla se alinean con variedades objetivo medibles mediante CKA.
- Interpretabilidad: los checkpoints de 53M con seis priors y su pareja solo-dimensiones permiten leer el codigo de respuesta que las dimensiones comparten con el toro.
- Seguimiento de la curva de evaluacion: cada subcarpeta incluye `provenance.json` y el log JSON de la ejecucion con la curva completa de precision por cubo de longitud de operando en cada evaluacion.
- No dispone de tool calling, function calling, soporte de agentes, modo de razonamiento explicito, vision ni audio.

## Casos de uso

- Reproduccion de investigacion sobre geometria de representaciones: cargar los pares con y sin prior de una misma celda (por ejemplo `ladder-7pct/1.07b/helix-prior` frente a su control) y comparar con CKA la alineacion de los estados ocultos con la helice objetivo para validar el efecto de la perdida auxiliar.
- Estudio de interpretabilidad de codigos de respuesta: usar los checkpoints del modelo de 53M con seis priors y su pareja solo-dimensiones para localizar las direcciones que las dimensiones comparten con el toro 6x6, tal como describe el Apendice J del articulo.
- Analisis de la relacion entre escala y adquisicion aritmetica: la escalera de 53M a 1.07B a 300M tokens fijos permite trazar curvas de precision por cubo de longitud de operando y estimar a partir de que tamano emerge la suma exacta.
- Experimentos de mezcla de datos: las familias `ladder-7pct` y `ladder-2pct` permiten medir el efecto de la proporcion de lineas aritmeticas (7% frente a 2%) sobre la precision final y sobre la curva de entrenamiento.
- Estudio de ventanas de aplicacion del prior: comparar los modelos con el prior activo del 5% al 40% del entrenamiento para determinar en que fase conviene imponer la geometria, usando los logs de evaluacion incluidos.
- Docencia y divulgacion: modelos de 53M a 190M que caben en GPU de consumo y se cargan con `transformers` en pocas lineas, utiles para demostrar en clase como una perdida auxiliar de representacion cambia el comportamiento aritmetico de un LM pequeno.
- Validacion de infraestructura de preentrenamiento: el repositorio incluye `code_sha` del entrenador, sha256 del checkpoint fuente y comprobacion de conversion en `provenance.json`, lo que sirve como referencia para auditar pipelines propios.

## Benchmarks y rendimiento

La metrica principal del articulo es la "curve average": precision de suma en conjuntos reservados, promediada sobre los seis cubos de longitud de operando y sobre las 75 evaluaciones del entrenamiento (multiplicada por 100). La metrica "final" es la misma en la ultima evaluacion. La evaluacion es coincidencia exacta forzada por profesor de los tokens de respuesta, con el prompt colocado tras texto reservado y terminando en el token 512; un prompt al inicio del contexto queda fuera de la distribucion de entrenamiento.

Los numeros del articulo son medias sobre 8 semillas, salvo los seis priors de 190M a 1.07B, que se reportan sobre tres semillas (16-18) y, para los modelos sin priors, tres por tamano. Este repositorio guarda una sola semilla por celda reportada (la semilla mas baja cuyos pesos finales se conservaron), y las tablas del articulo recogen tanto el resultado del paper como el numero propio de esa semilla. No se han publicado en la informacion disponible los valores numericos concretos de esas tablas.

## Requisitos de hardware

- VRAM estimada en float32 (formato publicado): aproximadamente 4 bytes por parametro, es decir unos 0,2 GB para 53M, 0,8 GB para 190M, 2 GB para 505M y 4,3 GB para 1.07B, mas el overhead de activaciones y del tokenizador.
- GPU recomendadas: los modelos de 53M a 190M se ejecutan en cualquier GPU de consumo; 505M a 1.07B caben en RTX 4090 (24 GB) o superiores con holgura en float32; A100 y H100 solo son necesarios para entrenar o para evaluar en lote.
- Cabe en GPU de consumo: si, desde 53M hasta 1.07B, siempre que se disponga de al menos 6-8 GB de VRAM para el mayor.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `subfolder` (metodo documentado por el autor); al ser safetensors en float32, es posible convertirlos a bf16 o cuantizarlos con herramientas estandar, aunque no se documenta ningun formato GGUF ni receta de cuantizacion.
- Latencia y throughput estimados: no disponible. El contexto de 512 tokens y el uso previsto (evaluacion forzada por profesor) hacen que no se reporten cifras de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Manifold Pretraining Engineering (este) | 53M - 1.07B | 512 | Preentrenamiento desde cero con perdida auxiliar de geometria (CKA frente a variedad) | MIT | Hugging Face, 70 checkpoints |
| OLMo-2 (AllenAI) | 7B y 13B en la familia publica | 4096 en los modelos grandes | Preentrenamiento abierto de gran escala con datos y recetas publicos | Apache 2.0 (familia OLMo) | Hugging Face |
| Modelos pequenos tipo GPT-2 / Pythia | 70M - 1.4B | 1024 - 2048 | Preentrenamiento estandar sin control geometrico | MIT / Apache 2.0 | Hugging Face |

La comparativa es aproximada: este repositorio comparte arquitectura con OLMo-2 pero a escalas mucho menores y con un objetivo experimental, no de rendimiento general. No se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: esta entrenado sobre 400M tokens de FineWeb-Edu con ventanas de 512 tokens y su rendimiento fuera de ese regimen (prompts al inicio del contexto, textos largos) no esta caracterizado.
- La evaluacion aritmetica solo es valida con el prompt colocado tras texto reservado y terminando en el token 512; cualquier otro formato de prompt queda fuera de la distribucion de entrenamiento.
- Solo ingles; el tokenizador no anade token BOS y los modelos nunca vieron uno.
- Riesgo de alucinacion alto en generacion libre: son modelos de 53M a 1.07B entrenados con muy pocos tokens, sin RLHF ni DPO documentados.
- Los pesos se publican en float32, lo que multiplica por dos el espacio frente a bf16; el repositorio completo ocupa 127 GB.
- Una sola semilla por celda: los resultados de esta semilla pueden diferir de las medias sobre 8 semillas del articulo.
- La licencia MIT permite uso comercial, pero el modelo no esta pensado ni validado para produccion; su uso razonable es la investigacion.
- No hay soporte documentado de tool calling, agentes, vision ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/YihuaiHong/manifold-pretraining-engineering
- Articulo arXiv: https://arxiv.org/abs/2611.38504
- Codigo: https://github.com/yihuaihong/manifolds
- Pagina del proyecto: https://yihuaihong.github.io/manifolds/
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
