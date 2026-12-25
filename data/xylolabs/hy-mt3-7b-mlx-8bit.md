# Xylolabs/Hy-MT3-7B-MLX-8bit

## Resumen

Hy-MT3-7B-MLX-8bit es una cuantizacion en 8 bits del modelo de traduccion automatica tencent/Hy-MT3-7B, publicada por Xylolabs en formato MLX para su uso con la libreria mlx-lm sobre hardware de Apple Silicon. El modelo base es un transformer denso de 7.000 millones de parametros orientado a traduccion multilingue en 102 idiomas, lo que lo convierte en una alternativa compacta para tareas de traduccion neuronal dentro de un ecosistema local.

La cuantizacion reduce el tamano del repositorio a 8,0 GB frente a los pesos originales en BF16, manteniendo una calidad muy cercana al modelo sin cuantizar segun los datos del autor: KL de 0,001188 frente a BF16 sobre WikiText-2 con un 98,922 % de coincidencia top-1, y una puntuacion chrF++ media de 43,75 en seis direcciones sobre 1.200 segmentos de WMT24++. La licencia Apache 2.0 facilita su adopcion comercial y en investigacion.

Su relevancia actual radica en que permite ejecutar un modelo de traduccion de 7B parametros y 102 idiomas en un Mac con mlx-lm, sin necesidad de GPU NVIDIA, cubriendo un nicho que normalmente requiere servir el modelo en la nube o desplegarlo en servidores dedicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer denso (clase hunyuan_v1_dense segun los tags) |
| Parametros totales | 7B (segun la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (este repositorio); el autor publica tambien una variante en 4 bits |
| Idiomas soportados | 102 idiomas (entre ellos zh, en, es, de, fr, it, pt, ja, ko, ru, ar, hi, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX, 8,0 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 7.000 millones de parametros, identificado en los tags como `hunyuan_v1_dense`, es decir, la familia de modelos densos de Tencent Hunyuan. Esta cuantizacion no modifica la arquitectura: simplemente convierte los pesos de tencent/Hy-MT3-7B a MLX con cuantizacion de 8 bits para que mlx-lm pueda cargarlos en memoria y ejecutarlos con operaciones optimizadas para Apple Silicon.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de alineacion como RLHF o DPO, ya que la model card de esta cuantizacion solo remite al modelo base. La innovacion tecnica relevante de este repositorio es la propia cuantizacion: el autor reporta una deriva de calidad muy baja frente a BF16 (KL de 0,001188 en WikiText-2 y 0,000574 en chat) y una fidelidad de traduccion practicamente identica a la variante de 4 bits en chrF++ (43,75 frente a 43,69), lo que indica que el coste de comprimir a 8 bits es despreciable frente al modelo de referencia.

## Capacidades

- Traduccion automatica neuronica en 102 idiomas, con enfasis en pares que incluyen chino, ingles, coreano, japones, espanol y otros idiomas medios y de bajos recursos.
- Generacion de texto condicionada por instrucciones, ya que la model card muestra un prompt explicito ("Translate the following text into English...") que sugiere un modelo ajustado para seguir instrucciones de traduccion.
- Salida controlada sin explicaciones adicionales cuando se le pide, util para pipelines de traduccion que solo necesitan el texto traducido.
- Soporte multicanal de scripts y alfabetos: incluye chino, arabe, hindi, tailandes, khmer, birmano, urdu, georgiano, entre otros.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se documentan etiquetas think ni modo de pensamiento en la model card proporcionada.

## Casos de uso

- Traduccion local en macOS: un desarrollador puede servir el modelo con mlx-lm en un Mac con Apple Silicon y traducir documentos o cadenas de interfaz sin enviar datos a la nube, aprovechando el formato MLX y el bajo tamano del repositorio (8,0 GB).
- Traduccion de documentacion tecnica y manuales multilingues: con 102 idiomas y un prompt de instruccion de traduccion claro, el modelo puede encadenarse a un pipeline que detecte idioma, traduzca y valide, reduciendo costes frente a APIs comerciales.
- Localizacion de contenido en productos digitales: cadenas de interfaz, descripciones de producto y textos legales pueden traducirse en lotes a los idiomas europeos y asiaticos soportados, con evaluacion automatica de calidad usando chrF++ sobre segmentos de referencia.
- Investigacion en traduccion computacional: al estar disponible con licencia Apache 2.0 y en dos cuantizaciones (8 y 4 bits), sirve como modelo de referencia para estudiar la perdida de calidad por cuantizacion en tareas multilingues.
- Proteccion de datos sensibles en traduccion: en sectores como salud, legal o administracion publica, la ejecucion local con mlx-lm permite traducir documentos confidenciales sin salida de datos a terceros.
- Prototipado rapido en entornos sin GPU NVIDIA: el formato MLX permite conectar el modelo a notebooks y scripts de Python para evaluar estrategias de prompting o comparar cuantizaciones sin aprovisionar infraestructura CUDA.
- Generacion de subtitulos y traduccion de contenido audiovisual en un equipo de escritorio: al ser ejecutable en local y aceptar instrucciones de traduccion, puede integrarse en flujos de postproduccion donde las transcripciones se traducen en el propio dispositivo.

## Benchmarks y rendimiento

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | chrF++ (6 direcciones) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 7,97 GB | 0,001188 | 98,922 % | 0,000574 | 99,373 % | 0,002071 | 98,725 % | 43,75 |
| Xylolabs MLX 4-bit | 4,35 GB | 0,075343 | 89,343 % | 0,039120 | 93,412 % | 0,085422 | 90,765 % | 43,69 |

chrF++ por direccion (WMT24++, media de 1.200 segmentos):

| Cuantizacion | en-zh | zh-en | en-ko | ko-en | en-ja | ja-en |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 35,57 | 53,63 | 35,58 | 54,98 | 32,48 | 50,24 |
| Xylolabs MLX 4-bit | 35,45 | 53,34 | 35,64 | 55,07 | 32,59 | 50,02 |

Las metricas KL y top-1 comparan frente a los pesos BF16 del modelo base; el autor proporciona ademas un archivo `BENCHMARKS.md` con todos los ficheros y modelos rivales evaluados.

## Requisitos de hardware

- VRAM o memoria unificada estimada de 8 a 10 GB para inferencia en 8 bits, segun el tamano del repositorio (8,0 GB), sin contar el margen para la cache KV.
- La cuantizacion de 4 bits del mismo autor ocupa 4,35 GB y reduce el requisito a unos 5 a 6 GB, a cambio de una caida notable en top-1 (89,3 % en WikiText-2 frente al 98,9 % de 8 bits).
- Hardware objetivo: Apple Silicon con al menos 16 GB de memoria unificada; en Mac con 32 GB o mas el modelo cabe holgadamente y admite lotes mayores.
- No esta pensado para GPUs NVIDIA en formato MLX; para CUDA habria que recurrir a los pesos originales en PyTorch o a una conversion a GGUF.
- Opciones de despliegue: mlx-lm (version 0.32.2 en el ejemplo de la model card) sobre macOS, y el resto de herramientas de MLX compatibles con modelos de mlx-lm.
- No se publican cifras de latencia ni throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato y disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-7B-MLX-8bit | 7B | no disponible | 102 | Apache 2.0 | MLX 8-bit, 7,97 GB |
| tencent/Hy-MT3-7B | 7B | no disponible | 102 | Apache 2.0 | Pesos originales en Hugging Face |
| Xylolabs/Hy-MT3-7B-MLX-4bit | 7B | no disponible | 102 | Apache 2.0 | MLX 4-bit, 4,35 GB |

La comparativa con otros modelos de traduccion de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta orientado a traduccion; no se documentan capacidades de razonamiento general, generacion de codigo o uso como asistente conversacional.
- La cuantizacion de 8 bits introduce una deriva pequena pero no nula frente a BF16 (KL de 0,001188 en WikiText-2), lo que puede afectar a diferencias lexicas finas en textos especializados.
- Existen riesgos de sesgo derivados de los datos de entrenamiento del modelo base, aunque no se documentan sesgos concretos en la informacion disponible.
- La calidad de traduccion varia segun la direccion: en los datos del autor, las direcciones en-zh, en-ko y en-ja obtienen chrF++ entre 32,48 y 35,58, frente a 50,24 a 54,98 en las direcciones inversas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar `LICENSE.txt` y `NOTICE` del repositorio para cumplir con las condiciones de atribucion.
- El formato MLX limita el despliegue a entornos Apple; no es utilizable directamente en servidores NVIDIA o AMD sin conversion.
- No se especifica la longitud de contexto soportada, por lo que las traducciones de documentos muy largos deberan segmentarse manualmente y asumir el riesgo de perder coherencia entre segmentos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Variante 4-bit: https://huggingface.co/Xylolabs/Hy-MT3-7B-MLX-4bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/hy-mt3-7b-mlx-8bit/
- Libreria de inferencia: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks del repositorio: ./BENCHMARKS.md
