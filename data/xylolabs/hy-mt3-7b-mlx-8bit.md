# Xylolabs/Hy-MT3-7B-MLX-8bit

## Resumen

Hy-MT3-7B-MLX-8bit es una cuantizacion en 8 bits del modelo de traduccion tencent/Hy-MT3-7B, publicada por Xylolabs y convertida al formato MLX para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo original, desarrollado por Tencent, es un transformer denso de 7.504.568.320 parametros (aproximadamente 7,5 mil millones) especializado en traduccion automatica y disenado para cubrir 102 idiomas, desde los principales (chino, ingles, espanol, aleman, frances) hasta lenguas de bajos recursos (cebuano, waray, yiddish, tibetano, kannada, entre otras).

El problema que resuelve es la traduccion multilingue de alta cobertura en entornos locales: al estar cuantizado a 8 bits en formato MLX, el modelo ocupa unos 8 GB en disco y puede ejecutarse en Macs con memoria unificada de 36 GB o superior, ofreciendo una ventana de contexto que va de 126K a 256K tokens segun la configuracion de memoria del equipo. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

Es relevante ahora porque demuestra que un modelo de traduccion de 7B con cobertura de 102 idiomas puede desplegarse en estaciones de trabajo Apple Silicon con perdida de calidad minima respecto al original en BF16: la divergencia KL frente a BF16 en WikiText-2 es de 0,001188 y la precision top-1 se mantiene en el 98,922%, con un chrF++ medio de 43,75 en 1.200 segmentos de WMT24++ en seis direcciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hunyuan_v1_dense) |
| Parametros totales | 7.504.568.320 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 256K tokens (segun memoria del equipo; 126K con 36 GB) |
| Tipos de cuantizacion | 8 bits (esta version); existe tambien una version de 4 bits del mismo autor |
| Idiomas soportados | 102 idiomas (zh, en, es, de, fr, it, pt, ru, ja, ko, ar, hi, y mas de 90 adicionales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (8-bit) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso identificado en los tags como `hunyuan_v1_dense`, con 7.504.568.320 parametros. Esta version concreta no reentrena el modelo: aplica cuantizacion de 8 bits sobre los pesos de tencent/Hy-MT3-7B y los empaqueta en el formato que consume `mlx-lm` (version 0.32.2 en la instruccion de uso). El objetivo declarado es la traduccion automatica en 102 idiomas, con el pipeline etiquetado como `translation`.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo original uso RLHF o DPO. Tampoco se documentan innovaciones arquitectonicas especificas mas alla de la familia `hunyuan_v1_dense`. La innovacion de esta publicacion es la propia cuantizacion: el autor reporta metricas de fidelidad frente a BF16 (divergencia KL y precision top-1) en tres conjuntos (WikiText-2, chat y texto reservado), lo que permite evaluar el coste de la cuantizacion de forma cuantitativa.

## Capacidades

- Traduccion automatica multilingue en 102 idiomas, incluyendo pares de bajos recursos.
- Traduccion bidireccional con y desde el chino, ingles, coreano, japones, espanol, aleman, frances, portugues, ruso, arabe, hindi y decenas mas.
- Generacion de texto condicionada por instrucciones de traduccion (el prompt de ejemplo pide traducir al ingles y limitar la salida al resultado).
- Manejo de contexto largo: hasta 256K tokens en equipos con memoria suficiente, util para documentos extensos.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.
- Capacidad multilingue amplia por diseno, no como capacidad generalista: el pipeline es especificamente de traduccion.

## Casos de uso

- Traduccion de documentacion tecnica en local: el modelo puede procesar documentos largos gracias a su ventana de hasta 256K tokens, sin enviar datos a servicios en la nube, lo que resulta adecuado para material confidencial.
- Localizacion de productos de software: traduccion de cadenas de interfaz y textos de ayuda a decenas de idiomas desde una sola estacion de trabajo Apple Silicon, con licencia Apache 2.0 para uso comercial.
- Traduccion de articulos periodisticos y contenido editorial: el chrF++ de 53,63 en zh-en y 54,98 en ko-en sugiere calidad solida en direcciones hacia el ingles, apropiada para borradores que luego revisa un editor humano.
- Subtitulado y transcripcion multilingue: traduccion de guiones y subtitulos entre pares europeos y asiaticos, con la ventaja de ejecucion offline en un Mac Studio.
- Atencion al cliente multilingue en entornos con requisitos de privacidad: traduccion de mensajes entrantes y salientes en tiempo real sin exponer conversaciones a terceros.
- Investigacion linguistica sobre lenguas de bajos recursos: cobertura de idiomas como cebuano, waray, yiddish, tibetano o kannada permite experimentos de traduccion en variedades poco representadas en otros modelos.
- Procesamiento por lotes de corpus: al caber en 8 GB de pesos, se puede ejecutar en paralelo con otros procesos en equipos de 64 GB o mas, traduciendo grandes volumenes de texto de forma desatendida.

## Benchmarks y rendimiento

Datos reportados por el autor de la cuantizacion, comparando la version 8-bit con la 4-bit del mismo autor (no se aportan cifras del modelo base en BF16 mas alla de las referencias de divergencia):

| Metrica | MLX 8-bit | MLX 4-bit |
|---|---|---|
| Tamano | 7,97 GB | 4,35 GB |
| WikiText-2 KL | 0,001188 | 0,075343 |
| WikiText-2 top-1 | 98,922% | 89,343% |
| Chat KL | 0,000574 | 0,039120 |
| Chat top-1 | 99,373% | 93,412% |
| Held-out KL | 0,002071 | 0,085422 |
| Held-out top-1 | 98,725% | 90,765% |
| chrF++ (media 6 direcciones) | 43,75 | 43,69 |

chrF++ por direccion:

| Direccion | MLX 8-bit | MLX 4-bit |
|---|---|---|
| en-zh | 35,57 | 35,45 |
| zh-en | 53,63 | 53,34 |
| en-ko | 35,58 | 35,64 |
| ko-en | 54,98 | 55,07 |
| en-ja | 32,48 | 32,59 |
| ja-en | 50,24 | 50,02 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ni cifras del modelo original frente a alternativas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 8 GB para los pesos; el contexto adicional consume memoria, por lo que se recomienda al menos 36 GB de memoria unificada para contextos de 126K tokens.
- GPU recomendadas: Apple Silicon exclusivamente, dado el formato MLX. La model card cita Mac Studio M5 Max (32 y 40 nucleos de GPU) y Mac Studio M5 Ultra (80 nucleos de GPU).
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 36 GB o mas; no es compatible con GPU NVIDIA o AMD por el formato MLX.
- Opciones de despliegue: `mlx-lm` version 0.32.2 mediante `mlx_lm.generate`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-7B-MLX-8bit | 7,5B | hasta 256K | MLX 8-bit | Apache 2.0 | Especializado en traduccion, 102 idiomas, solo Apple Silicon |
| Xylolabs/Hy-MT3-7B-MLX-4bit | 7,5B | hasta 256K (segun memoria) | MLX 4-bit | Apache 2.0 | Misma base, menor huella (4,35 GB) y mayor divergencia KL |
| tencent/Hy-MT3-7B | 7,5B | no disponible | safetensors BF16 | Apache 2.0 | Modelo base sin cuantizar, referencia de calidad |

No se dispone de datos de benchmarks comparativos frente a otros modelos de traduccion de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto a BF16: aunque la KL es baja (0,001188 en WikiText-2), no es cero y puede afectar a casos limite.
- El modelo esta especializado en traduccion; no debe esperarse un rendimiento generalista en razonamiento, codigo o matematicas.
- Solo funciona en hardware Apple Silicon con MLX; no es desplegable en GPU NVIDIA, AMD ni en CPU convencional con las herramientas documentadas.
- El contexto maximo depende de la memoria del equipo: 126K con 36 GB y 256K con 48 GB o mas, por lo que no siempre se alcanza el maximo nominal.
- La cobertura de 102 idiomas no implica calidad uniforme: las metricas publicadas solo cubren seis direcciones (en/zh/ko/ja), y el rendimiento en lenguas de bajos recursos no esta cuantificado.
- Riesgo de alucinacion y de omision de contenido en textos largos no evaluado en la informacion disponible.
- Sesgos linguisticos y culturales del corpus de entrenamiento original no documentados.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar `LICENSE.txt` y `NOTICE` del repositorio por si incluyen atribuciones adicionales.
- El repositorio tiene un volumen de descargas bajo (187) y cero likes, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Version 4-bit: https://huggingface.co/Xylolabs/Hy-MT3-7B-MLX-4bit
- Benchmark completo: https://huggingface.co/Xylolabs/Hy-MT3-7B-MLX-8bit/blob/main/BENCHMARKS.md
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria MLX: https://github.com/ml-explore/mlx
