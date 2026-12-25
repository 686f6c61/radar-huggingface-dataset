# Xylolabs/Unlimited-SVG-GGUF

## Resumen

Unlimited-SVG GGUF es la version cuantizada en formato GGUF del modelo baidu/Unlimited-SVG, publicada por Xylolabs para su uso con llama.cpp. Se trata de un modelo multimodal de tipo image-text-to-text especializado en una tarea muy concreta: convertir una imagen de entrada en codigo SVG valido, es decir, generar graficos vectoriales escalables a partir de una imagen rasterizada. La arquitectura es de tipo MoE (mixture of experts) segun las etiquetas del repositorio y cuenta con aproximadamente 2.934.734.080 parametros segun los metadatos del Hub.

Su relevancia practica reside en que permite ejecutar localmente una tarea de transcripcion imagen-a-vector sin depender de APIs cerradas, con opciones de cuantizacion desde Q8_0 (3,13 GB) hasta IQ4_XS (1,74 GB), lo que lo hace viable en hardware de consumo. Ademas, el autor publica datos de fidelidad frente a BF16 (divergencia KL y acuerdo top-1) y de validez del SVG generado, algo poco habitual en modelos cuantizados.

La integracion no es directa: requiere un commit concreto de llama.cpp (`ce94c09`) y un parche incluido en el repo (`llama.cpp-unlimited-svg.patch`), porque llama.cpp sin parchear rechaza el proyector de vision con el error `unknown projector type: unlimitedsvg`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun etiquetas del repo; detalles de capas no disponibles |
| Parametros totales | 2.934.734.080 (~2,93 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo oficial usa `-c 32768` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (pesos de texto); proyector de vision en Q8_0 o BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); incluye imatrix `Unlimited-SVG.imatrix` |

## Arquitectura y entrenamiento

El modelo base es baidu/Unlimited-SVG, un modelo multimodal de imagen a texto orientado a la generacion de SVG. La model card de esta cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos no estan disponibles. Lo que si se indica es que la arquitectura es MoE y que el proyector de vision procesa la imagen como una vista unica de 2048x2048 sin dividir en tiles.

El trabajo de Xylolabs consiste en la conversion a GGUF, la cuantizacion de los pesos de texto usando una imatrix especifica de SVG y la publicacion de un parche para llama.cpp que anade soporte al tipo de proyector `unlimitedsvg`. El pipeline de inferencia recomendado usa `llama-mtmd-cli`, plantilla de chat `deepseek-ocr`, temperatura 0, hasta 30.000 tokens de salida, `--flash-attn off` y `-ngl 99`. La imagen debe prepararse con padding a 2048x2048 sobre fondo gris (127,127,127), aplanando la transparencia sobre blanco, y el prompt debe ser ` SVG:` (con espacio inicial) porque `llama-mtmd-cli` coloca la imagen primero.

## Capacidades

- Generacion de codigo SVG a partir de una imagen: entrada image-text-to-text, salida de marcado vectorial.
- Modo conversacional segun las etiquetas del repositorio, aunque el caso de uso principal es la transcripcion directa imagen a SVG.
- Generacion determinista recomendada: el ejemplo oficial fija `--temp 0` y una longitud maxima de 30.000 tokens.
- Soporte de imagenes cuadradas de 2048x2048 como vista unica, sin tiling.
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni otros idiomas.
- Capacidad de cuantizacion agresiva con perdida de calidad acotada y medida: Q4_K_M mantiene 8/8 SVG validos en el conjunto de prueba del autor.

## Casos de uso

- Vectorizacion automatica de logotipos y marcas: convertir un PNG o JPG de un logo en SVG editable, util para equipos de diseno que necesitan entregables escalables sin redibujar a mano. El modelo esta entrenado especificamente para esta tarea y el requisito de padding 2048x2048 se automatiza con el script `prep.py` de la model card.
- Conversion de iconografia para interfaces: un pipeline por lotes que procesa una carpeta de imagenes y emite SVG para una libreria de iconos. La cuantizacion Q4_K_M (1,91 GB) permite ejecutarlo en una GPU de consumo.
- Digitalizacion de graficos de baja resolucion: recuperar diagramas, esquemas tecnicos o graficos de barras escaneados como SVG editable, con `--temp 0` y 30.000 tokens de margen para figuras complejas.
- Generacion de ilustraciones vectoriales para impresion: al tratarse de SVG, el resultado es escalable sin perdida, adecuado para carteleria y rotulacion donde la salida raster no sirve.
- Integracion en herramientas de diseno como complemento local: un plugin que llame a `llama-mtmd-cli` con la imagen preparada y devuelva el SVG al lienzo, sin enviar material del cliente a servicios externos.
- Evaluacion e investigacion en imagen-a-vector: el repositorio incluye metricas de divergencia KL y acuerdo top-1 frente a BF16, lo que permite reproducir comparativas de cuantizacion en un entorno controlado.
- Procesado offline en entornos con restricciones de conectividad: el despliegue con llama.cpp no requiere red una vez descargados los pesos y el parche.

## Benchmarks y rendimiento

Datos de fidelidad frente a BF16 y validez del SVG, publicados por el autor en la model card (llama.cpp, fragmentos de 512 tokens, micro-batch 512; SVG validos contados sobre ocho imagenes reservadas con salida greedy que cierran y parsean como XML):

| Cuantizacion | Tamano | KL media | Top-1 | SVG validos |
|---|---:|---:|---:|---:|
| Xylolabs Q8_0 | 3,13 GB | 0,0028 | 96,9% | 8/8 |
| Xylolabs Q6_K | 2,73 GB | 0,0033 | 96,8% | 8/8 |
| Xylolabs Q5_K_M | 2,27 GB | 0,0068 | 96,0% | 8/8 |
| Xylolabs Q4_K_M | 1,91 GB | 0,0199 | 93,0% | 8/8 |
| Xylolabs IQ4_XS | 1,74 GB | 0,0267 | 91,2% | 8/8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 1,74 GB (IQ4_XS) y 3,13 GB (Q8_0) para los pesos de texto, mas el proyector de vision (`mmproj-Unlimited-SVG-Q8_0.gguf` o la variante BF16, de tamano no especificado en la informacion disponible) y la cache KV para el contexto elegido (32.768 tokens en el ejemplo oficial). El repo completo ocupa 21,6 GB, pero solo se descargan los ficheros necesarios.
- Cabe en GPU de consumo: con Q4_K_M o IQ4_XS el margen es amplio en tarjetas de 8 GB o mas, y Q8_0 entra en 6-8 GB para contexto corto. La cache KV a 32.768 tokens es el factor limitante a considerar.
- GPU profesionales: A100, H100 y similares no son necesarias; el modelo es pequeno en terminos de pesos y el cuello de botella es la generacion de hasta 30.000 tokens de SVG.
- Opciones de despliegue: llama.cpp con el parche `llama.cpp-unlimited-svg.patch` aplicado sobre el commit `ce94c09`, usando `llama-mtmd-cli`. El ejemplo oficial usa `-ngl 99` (todas las capas en GPU) y `--flash-attn off`. Otros motores (vLLM, TGI, Ollama) no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles. La generacion de SVG largos con salida de hasta 30.000 tokens y temperatura 0 implica tiempos de generacion considerables, aunque no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Notas |
|---|---|---|---|---|
| Xylolabs Unlimited-SVG GGUF | ~2,93 mil millones (MoE) | no disponible (ejemplo a 32.768) | GGUF / MIT | Cuantizaciones Q8_0 a IQ4_XS con metricas KL y validez SVG |
| baidu/Unlimited-SVG | no disponible | no disponible | Pesos originales / no disponible en esta ficha | Modelo base del que deriva esta cuantizacion |
| Otras alternativas de imagen a SVG | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

No se dispone de informacion sobre modelos alternativos de la misma categoria en el material consultado; la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Requiere parche: llama.cpp sin `llama.cpp-unlimited-svg.patch` sobre el commit `ce94c09` rechaza el proyector con `unknown projector type: unlimitedsvg`. Es una dependencia fragil frente a actualizaciones de llama.cpp.
- Preprocesado obligatorio: la imagen debe ir con padding a 2048x2048 sobre gris (127,127,127) y transparencia aplanada sobre blanco; no respetar esto degrada la salida.
- Prompt y plantilla especificos: hay que usar ` SVG:` con espacio inicial y la plantilla `deepseek-ocr`; el ejemplo oficial desactiva flash-attention.
- Perdida de calidad por cuantizacion: IQ4_XS baja el acuerdo top-1 al 91,2% frente al 96,9% de Q8_0. Aunque la validez estructural del SVG se mantiene en 8/8, la fidelidad geometrica y de color puede degradarse.
- Validez del SVG medida sobre solo ocho imagenes reservadas: la muestra es pequena y el autor no publica evaluacion perceptual ni comparacion con metricas de similitud visual.
- Riesgo de alucinacion: al ser un modelo generativo de codigo, puede producir atributos, elementos o colores inventados que no corresponden a la imagen de entrada.
- Idiomas no documentados: no hay informacion sobre soporte multilingue, sesgos conocidos ni comportamiento fuera de la tarea SVG.
- Licencia MIT declarada por el cuantizador; el modelo base es de Baidu y la model card no reproduce las condiciones adicionales del original, conviene verificar la licensia del modelo base antes de uso comercial.
- Numero de parametros activos no disponible: al ser MoE, el coste real de inferencia podria diferir del sugerido por los 2,93 mil millones totales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repo del cuantizador (parche y assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Metodologia de benchmarks del autor: `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Licencia: `LICENSE` dentro del repositorio de Hugging Face
