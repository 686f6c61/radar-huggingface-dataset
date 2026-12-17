# stdlogits/rs-lenses-pythia

## Resumen

`stdlogits/rs-lenses-pythia` es un conjunto de lentes lineales (R-lens y S-lens) ajustadas para los ocho modelos de la suite Pythia de EleutherAI (de 14M a 6.9B parametros), todos ellos modelos GPT-NeoX entrenados con un unico orden de datos. Una lente lineal es una transformacion que convierte un vector interno del modelo (del residual stream o de la entrada de un MLP) en un ranking sobre el vocabulario, permitiendo interpretar que "dice" el modelo en una capa concreta.

El paquete incluye dos lentes complementarias: la **R-lens**, que lee que hace el modelo con un vector residual de la capa `L` despues de que actuen las capas posteriores (usando la normalizacion final y la matriz de unembedding `W_U`), y la **S-lens**, que lee que entradas producen un vector en la capa `L` (usando los embeddings `W_E`). Ambas se ajustaron con un mismo estimador sobre 1.000 documentos web, y los ficheros incluyen matrices `[d, d]` en fp32 por capa junto con la escala del residual.

Es relevante para investigacion en interpretabilidad mecanicista: permite inspeccionar cada neurona MLP y cada cabeza de atencion de la suite Pythia de forma sistematica y comparable entre tamanos, algo poco habitual porque todos los modelos comparten datos y arquitectura. El repositorio ocupa 15,2 GB y se distribuye bajo licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes lineales (R-lens y S-lens) ajustadas sobre modelos GPT-NeoX (Pythia) |
| Parametros totales | No aplica a las lentes; modelos base de 14M a 6.9B |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Pythia) |
| Tipos de cuantizacion | No disponible; matrices almacenadas en fp32 |
| Idiomas soportados | No disponibles |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Ficheros `.pt` (PyTorch) con diccionarios de matrices fp32 por capa |
| Modelos base cubiertos | pythia-14m, 70m, 160m, 410m, 1b, 1.4b, 2.8b, 6.9b |
| Tamano del repositorio | 15,2 GB |
| Capas y dimension por modelo | 14m: 6/128; 70m: 6/512; 160m: 12/768; 410m: 24/1024; 1b: 16/2048; 1.4b: 24/2048; 2.8b: 32/2560; 6.9b: 32/4096 |

## Arquitectura y entrenamiento

Las lentes se ajustan sobre los modelos Pythia, que son transformers decoder-only de la familia GPT-NeoX. El bloque de Pythia se caracteriza por atencion y MLP en paralelo sobre la entrada de la capa (`h + attn(ln1(h)) + mlp(ln2(h))`), LayerNorm (no RMSNorm) y un MLP sin compuerta (`W_out GELU(W_in x + b_in) + b_out`). La R-lens mapea la salida de la capa `L` (o la entrada de su MLP) a la salida de la penultima capa, es decir, el residual que entra en el ultimo bloque; la S-lens mapea los embeddings de tokens a la entrada del MLP o a la salida de la capa `L`.

El ajuste se realizo con un unico estimador sobre los mismos 1.000 documentos web para todos los modelos, en fp16 (el dtype de entrenamiento de Pythia). Los ficheros `lens.pt` siguen el formato de `camilablank/workspace-lenses` (`J`, `n_prompts`, `source_layers`, `d_model`, `provenance`), mientras que los ficheros de S-lens contienen `K` y `layers`. El campo `provenance` registra el corpus, las reglas y la diferencia entre mitades (split-half) por capa, que sirve como medida de fiabilidad. Para LayerNorm, las reglas mantienen el `rsqrt` como en RMSNorm pero conservan el centrado: hay que centrar la fila de lectura o la escritura (restar su media) antes de leer, y centrar `J_L h` antes de la normalizacion final.

## Capacidades

- Lectura de vectores residuales de cualquier capa de los ocho modelos Pythia mediante la R-lens (salida de capa o entrada de MLP).
- Lectura inversa de que entradas producen un vector en una capa dada mediante la S-lens (a entrada de MLP o a salida de capa).
- Inspeccion de cada neurona MLP y cada cabeza de atencion a traves de las lentes, con el dataset asociado `stdlogits/neuron-lens-pythia`.
- Escalas del residual por coordenada (`in`, `mid`) para normalizar lecturas en cada punto de normalizacion.
- No es un modelo generativo: no realiza generacion de texto, codigo, tool calling ni razonamiento por si mismo; su funcion es interpretar modelos Pythia existentes.
- No dispone de capacidades multilingues propias ni de modo thinking.

## Casos de uso

- Analisis de neuronas MLP: leer la fila de entrada de cada neurona con la R-lens para identificar que tokens promueve o suprime, permitiendo estudiar circuitos y features en modelos Pythia de distintos tamanos.
- Estudio de cabezas de atencion: usar `r-lens/lens.pt` y `s-lens/out.pt` para leer la escritura de una cabeza sobre la salida de la capa y determinar su efecto sobre el ranking de tokens.
- Comparativa entre escalas de modelo: al compartir datos y arquitectura, las lentes permiten comparar como evoluciona la representacion interna desde pythia-14m hasta pythia-6.9b con el mismo estimador.
- Validacion de fiabilidad de interpretaciones: el campo `provenance` con la diferencia split-half por capa permite filtrar lecturas poco estables antes de extraer conclusiones.
- Investigacion de representaciones intermedias: la S-lens permite mapear embeddings de tokens a estados intermedios y estudiar que entradas activan un vector concreto.
- Reproduccion de experimentos de interpretabilidad: el codigo y los metodos estan en el repositorio GitHub `stdlogits/neuron-lens`, lo que facilita replicar los hallazgos citados como §N.
- Auditoria de sesgos y comportamiento: leer que tokens favorece el modelo en capas intermedias ayuda a diagnosticar sesgos latentes antes de que se manifiesten en la salida final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento son las diferencias split-half por capa (fiabilidad de la lente), que en los modelos grandes alcanzan valores de hasta 0,53 en pythia-2.8b y 0,44 en pythia-6.9b, y de 0,01 a 0,25 en modelos pequenos.

## Requisitos de hardware

- VRAM para inferencia: no aplica a un modelo generativo; el uso requiere cargar el modelo Pythia base correspondiente y las matrices de la lente. Para pythia-6.9b, cada fichero de lente ocupa 2,1 GB (67 MB por capa en fp32) y el modelo base en fp16 ronda los 14 GB.
- GPU recomendadas: para pythia-6.9b, A100 40GB/80GB o H100; para pythia-2.8b, RTX 4090 (24 GB) es suficiente en fp16; para modelos de 1.4b o menores, cualquier GPU consumer con 8-16 GB.
- Cabe en GPU consumer: si, para los modelos hasta 2.8b; pythia-6.9b requiere cuantizacion o GPU de datacenter.
- Opciones de despliegue: no es un modelo servible con vLLM, llama.cpp, Ollama ni TGI; se usa como libreria PyTorch junto con el modelo base y el codigo de `stdlogits/neuron-lens`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modelos cubiertos | Licencia | Disponibilidad |
|---|---|---|---|---|
| stdlogits/rs-lenses-pythia | R-lens + S-lens | Pythia 14m-6.9b | CC-BY-4.0 | Hugging Face |
| camilablank/workspace-lenses | Lentes de workspace (formato de referencia) | No disponible | No disponible | Hugging Face |
| stdlogits/rs-lenses-qwen3 | R-lens + S-lens | Qwen3 | No disponible | Hugging Face |
| stdlogits/rs-lenses-gemma-4 | R-lens + S-lens | Gemma 4 12B | No disponible | Hugging Face |
| stdlogits/rs-lenses-olmo-3 | R-lens + S-lens | OLMo 3 7B | No disponible | Hugging Face |

La ventaja diferencial de esta ficha frente a las lentes de otras familias es que cubre ocho tamanos de una misma suite entrenada con un unico orden de datos, lo que permite comparaciones controladas entre escalas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde prompts; usarlo fuera de contexto de interpretabilidad no tiene sentido.
- Las lentes son aproximaciones lineales: la fiabilidad split-half varia por capa y puede ser baja en capas concretas (hasta 0,53 de diferencia en pythia-2.8b), por lo que las lecturas deben interpretarse con cautela.
- El ajuste se realizo sobre 1.000 documentos web; el dominio de aplicacion condiciona la calidad de la lente fuera de ese corpus.
- Requiere conocer los detalles de LayerNorm de Pythia (centrado antes de leer) para obtener resultados correctos; aplicar las reglas de RMSNorm directamente produce lecturas sesgadas.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el modelo base Pythia tiene su propia licencia que debe respetarse por separado.
- El repositorio no incluye pesos del modelo base; hay que descargar cada Pythia por separado, lo que anade varios GB de almacenamiento.
- No hay informacion sobre idiomas soportados ni sobre sesgos especificos de las lentes.

## Enlaces

- Hugging Face: https://huggingface.co/stdlogits/rs-lenses-pythia
- Dataset asociado: https://huggingface.co/datasets/stdlogits/neuron-lens-pythia
- Codigo y metodos: https://github.com/stdlogits/neuron-lens
- Lentes Qwen3: https://huggingface.co/stdlogits/rs-lenses-qwen3
- Lentes Qwen3.5: https://huggingface.co/stdlogits/rs-lenses-qwen3.5
- Lentes Gemma 4 12B: https://huggingface.co/stdlogits/rs-lenses-gemma-4
- Lentes OLMo 3 7B: https://huggingface.co/stdlogits/rs-lenses-olmo-3
- Lentes Olmo Hybrid 7B: https://huggingface.co/stdlogits/rs-lenses-olmo-hybrid
- Lentes Olmicro: https://huggingface.co/stdlogits/rs-lenses-olmicro
- Formato de referencia: https://huggingface.co/camilablank/workspace-lenses
- Paper citado: arXiv:2508.21258
