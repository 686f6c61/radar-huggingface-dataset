# Xylolabs/Hy4.1-flash-EXL3-4.0bpw

## Resumen

Hy4.1-flash-EXL3-4.0bpw es una cuantizacion en formato EXL3 de 4,0 bits por peso (bpw) del modelo multimodal Hy4.1-flash de Tencent, publicada por Xylolabs el 24 de diciembre de 2026. El modelo original es un transformer de tipo MoE (mixture of experts) con 220.000 millones de parametros totales, de los cuales 64.000 millones corresponden a parametros Engram, y solo 12.000 millones permanecen activos por token, lo que reduce de forma notable el coste de inferencia frente a modelos densos de tamano comparable. Acepta entrada de texto e imagen (pipeline `image-text-to-text`) y esta orientado a razonamiento, desarrollo frontend y uso de ordenador (computer use).

La ficha que nos ocupa no es el modelo base, sino los pesos cuantizados para ExLlamaV3 y TabbyAPI: ocupa 114,7 GB de repositorio (frente a los 114,8 GB declarados en los metadatos del Hub) y ofrece 0,0150 de divergencia KL respecto al BF16 del modelo original sobre las propias respuestas del modelo, con un 97,4 % de coincidencia top-1, cifras que mejoran a la alternativa de Honkware del mismo bpw (115,4 GB y 0,0177 de KL). Es relevante ahora porque permite ejecutar un MoE multimodal de 220B en una sola GPU de 84 GB (o 86 GB a 131.072 tokens de contexto), algo inviable en BF16.

Sus idiomas soportados son ingles y chino, y la licencia es la Tencent Hy License, Version 1.0, que hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto e imagen) con parametros Engram |
| Parametros totales | 220.000 millones aproximadamente en el modelo base (40.844.172.365 en los pesos cuantizados publicados) |
| Parametros activos | 12.000 millones aproximadamente por token |
| Longitud de contexto | 131.072 tokens (32.768 en la configuracion de inicio rapido recomendada) |
| Tipos de cuantizacion | EXL3 4,0 bpw (esta version); tambien EXL3 3,0 bpw y 2,25 bpw, GGUF (IQ4_XS, Q3_K_M, IQ3_S), NVFP4, INT4, MLX, Sushi, Basalt y Strata |
| Idiomas soportados | Ingles y chino |
| Licencia | Tencent Hy License, Version 1.0 (etiqueta `other`) |
| Formato de pesos | safetensors (formato EXL3 para exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer de expertos mezclados (MoE) multimodal que acepta texto e imagenes en la misma interfaz conversacional. La cifra de 220.000 millones de parametros totales incluye 64.000 millones de parametros Engram, una memoria parametrizada orientada a conocimiento, y el enrutamiento activa unos 12.000 millones de parametros por token. El repositorio en estudio no contiene pesos en coma flotante sino una cuantizacion EXL3 de 4,0 bpw generada con ExLlamaV3 (requiere la version v1.7.5 o posterior).

La model card de la cuantizacion detalla el pipeline de evaluacion en H200: se mide la divergencia KL respecto al original BF16 sobre las propias respuestas del modelo, sobre WikiText-2 y sobre un conjunto held-out, ademas de la tasa de coincidencia top-1. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si el modelo base recurrio a RLHF o DPO. Si se indica que existe un modo de razonamiento ampliado, desactivable enviando `"chat_template_kwargs": {"reasoning_effort": "no_think"}` en la peticion.

La cuantizacion usa bloques en formato EXL3 y un fichero adicional de embeddings n-grama (`ngram_embedding.safetensors`) que puede residir en SSD (33 GB) o cargarse en RAM con `--ngram-ram true`.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana efectiva de hasta 131.072 tokens.
- Comprension de imagenes (pipeline `image-text-to-text`): descripcion, analisis de capturas de pantalla y extraccion de informacion visual.
- Razonamiento extendido con modo de pensamiento controlable mediante el parametro `reasoning_effort` (etiquetas think en la respuesta).
- Desarrollo frontend: la model card del modelo base cita la interfaz de usuario como una de sus mejoras clave.
- Uso de ordenador (computer use): la model card lista esta capacidad entre las mejoras de la version 4.1.
- Conocimiento cotidiano y tareas de productividad (knowledge work) segun la documentacion de Tencent.
- Multilingue en ingles y chino.
- Soporte de servidor compatible con OpenAI a traves de TabbyAPI en `http://127.0.0.1:5000/v1`.
- Decodificacion especulativa compatible con el framework DFly2.1 segun la model card base.
- Soporte de tool calling y de agentes: no se especifica detalladamente en la informacion disponible.

## Casos de uso

- Analisis de capturas de pantalla y pruebas de regresion visual en frontend: el modelo recibe la imagen y el HTML o CSS y propone correcciones concretas; la vision nativa evita preprocesar la captura con un OCR o un detector de bordes que degrade el resultado.
- Agentes de uso de ordenador: automatizacion de tareas de escritorio o navegador con el modelo ejecutandose en TabbyAPI; los 131.072 tokens de contexto permiten mantener el historial de acciones y las capturas de pantalla, y el modo de razonamiento ayuda a planificar pasos multi-etapa.
- Asistencia a programadores en repositorios grandes: con codigo fuente completo, informes de CI y logs, el contexto de 131.072 tokens cubre un proyecto mediano en una sola ventana, y la cuantizacion de 4,0 bpw con 97,4 % de top-1 respecto a BF16 evita degradar la generacion de codigo.
- Atencion al cliente multilingue en ingles y chino: conversaciones multi-turno con historial largo, con la opcion de desactivar el modo de razonamiento para reducir latencia y coste en respuestas frecuentes.
- Analisis documental con imagenes: facturas, formularios o diagramas tecnicos escaneados que el modelo resume o estructura; la combinacion de contexto largo y vision permite procesar varios documentos en una misma peticion.
- Investigacion academica sobre cuantizacion de MoE: comparacion de la calidad de EXL3 a 4,0, 3,0 y 2,25 bpw frente a GGUF, con metricas reproducibles de KL y top-1; el repositorio incluye el metodo en `BENCHMARKS.md`.
- Despliegue local en un servidor con una sola GPU de 96 GB: el modelo ocupa 84 GB de VRAM a 32.768 tokens de contexto y 86 GB a 131.072, lo que lo hace desplegable en H100 o H200 sin necesidad de parallelism de tensor.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion respecto al modelo BF16, medidas en H200; valores mas bajos son mejores para KL y mas altos para top-1:

| Cuantizacion | Tamano | KL respuestas propias | KL WikiText-2 | KL held-out | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs EXL3 4,0 bpw | 114,7 GB | 0,0150 | 0,0287 | 0,0319 | 97,4 % |
| Xylolabs GGUF IQ4_XS | 122,6 GB | 0,0164 | 0,0298 | 0,0340 | 97,3 % |
| Xylolabs GGUF Q3_K_M | 114,2 GB | 0,0186 | 0,0355 | 0,0450 | 97,1 % |
| Xylolabs GGUF IQ3_S | 107,9 GB | 0,0268 | 0,0460 | 0,0473 | 96,7 % |
| Xylolabs EXL3 3,0 bpw | 96,2 GB | 0,0421 | 0,0733 | 0,0655 | 95,7 % |
| Xylolabs EXL3 2,25 bpw | 74,4 GB | 0,0975 | 0,1433 | 0,1451 | 93,5 % |

El fichero de Honkware a 4,0 bpw ocupa 115,4 GB y registra 0,0177 de KL, por lo que esta version es un 2-3 % mejor en los otros dos textos.

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: 84 GB en GPU para 32.768 tokens de contexto; 86 GB con contexto de 131.072. Ademas hacen falta 33 GB en SSD para `ngram_embedding.safetensors`, o el equivalente en RAM si se usa `--ngram-ram true`.
- GPU recomendadas: H200 (entorno en el que se midieron los KL) y H100; con 84-86 GB de VRAM cualquier acelerador de NVIDIA con 96 GB o mas puede alojar el modelo completo en una sola tarjeta.
- No cabe en GPU de consumo: ninguna consumer GPU (RTX 4090 con 24 GB, ni siquiera configuraciones de 32-48 GB) alcanza las 84 GB necesarias. Alternativas: las cuantizaciones de 2,25 bpw (74,4 GB) o GGUF IQ3_S (107,9 GB) siguen sin caber; solo son utiles en configuraciones multi-GPU o en ASUS/macOS con MLX.
- Opciones de despliegue: ExLlamaV3 v1.7.5 o posterior y TabbyAPI (servidor con API compatible con OpenAI en el puerto 5000). Existen tambien formatos GGUF (para llama.cpp), NVFP4, INT4, MLX, Sushi, Basalt y Strata. La model card del modelo base documenta vLLM y SGLang para el original en BF16.
- Latencia y throughput: no se publican cifras concretas en la informacion disponible; la model card indica que los datos de velocidad estan en `BENCHMARKS.md` junto a los demas ficheros publicos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-EXL3-4.0bpw (este) | 220B totales / 12B activos (modelo base) | 131.072 tokens | EXL3 4,0 bpw (114,7 GB) | Tencent Hy License 1.0 | 214 descargas, 2 likes en Hugging Face |
| Honkware 4,0 bpw (EXL3) | mismo modelo base | no disponible | EXL3 4,0 bpw (115,4 GB) | Tencent Hy License 1.0 | misma familia; KL 0,0177 frente a 0,0150 de este |
| Xylolabs GGUF IQ4_XS | mismo modelo base | no disponible | GGUF 4 bits (122,6 GB) | Tencent Hy License 1.0 | KL 0,0164, top-1 97,3 % |
| Xylolabs EXL3 3,0 bpw | mismo modelo base | no disponible | EXL3 3,0 bpw (96,2 GB) | Tencent Hy License 1.0 | KL 0,0421, top-1 95,7 % |

No se dispone en la informacion proporcionada de comparaciones con modelos de otra familia (por ejemplo, otros MoE multimodales abiertos de tamano similar), por lo que la comparativa se limita a la misma familia Hy4.1-flash en distintas cuantizaciones.

## Limitaciones y advertencias

- Idiomas: solo ingles y chino segun los metadatos; el rendimiento en castellano no esta documentado y no deberia asumirse.
- Licencia: Tencent Hy License, Version 1.0, con condiciones que pueden restringir el uso comercial; es necesario leer `LICENSE` y `NOTICE` antes de desplegar en produccion.
- Cuantizacion: al 4,0 bpw la divergencia KL respecto a BF16 es de 0,0150; los modos de razonamiento largo y las tareas sensibles a matices pueden degradarse mas que en las metricas medias.
- Requiere ExLlamaV3 v1.7.5 o superior y una GPU NVIDIA; no hay soporte CPU documentado.
- VRAM: 84-86 GB de GPU no estan al alcance de hardware de consumo, lo que restringe su uso a centros de datos o estaciones con A100/H100/H200.
- Alucinacion: los modelos MoE de este tamano pueden generar contenido plausibile pero incorrecto, especialmente en tareas de computer use y razonamiento largo; no se han publicado datos de tasas de alucinacion para esta cuantizacion.
- La longitud de contexto efectiva de 131.072 tokens no garantiza el mismo rendimiento que a 32.768; la configuracion de inicio rapido usa 32.768.
- El fichero `ngram_embedding.safetensors` (33 GB) debe almacenarse aparte; omitirlo provoca un error de carga o un comportamiento degradado.
- No se publican benchmarks de capacidades del modelo base en la informacion disponible, por lo que las afirmaciones sobre frontend, computer use y knowledge work provienen de la model card del autor y no estan verificadas de forma independiente.
- Riesgos de sesgo: no se documentan analisis de sesgo para el modelo base ni para la cuantizacion en la informacion disponible.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-4.0bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Lista de todos los formatos de Xylolabs para Hy4.1-flash: https://huggingface.co/Xylolabs/models?search=Hy4.1-flash
- GGUF de Xylolabs: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF
- EXL3 3,0 bpw: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-3.0bpw
- EXL3 2,25 bpw: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-2.25bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Web oficial del modelo: https://hy.tencent.ai/research/hy4-flash
- GitHub oficial de Hy4.1-flash: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- Metodologia de benchmarks de la cuantizacion: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-4.0bpw/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-4.0bpw/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-4.0bpw/blob/main/NOTICE
