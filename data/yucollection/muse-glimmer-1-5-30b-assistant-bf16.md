# YuCollection/Muse-Glimmer-1.5-30B-assistant-BF16

## Resumen

Muse-Glimmer-1.5-30B-assistant-BF16 es el drafter DFlash-2 en BF16 publicado por YuCollection para decodificacion especulativa con el modelo base Muse-Glimmer-1.5-30B, desarrollado por Meta Superintelligence Labs y liberado en diciembre de 2026. No es un modelo de lenguaje independiente: es un modulo auxiliar de aproximadamente 2.772 millones de parametros (2,8B) que predice multiples tokens candidatos para que el modelo principal los verifique en paralelo, reduciendo la latencia de inferencia sin alterar la distribucion de salida.

El modelo base es un transformer causal denso de unos 29,6B de parametros con un encoder de percepcion ViT-G/14 de 1,8B, contexto de mas de 1M de tokens y soporte nativo de imagen y video como entrada. El drafter hereda la arquitectura de 5 capas descrita en la model card y se distribuye bajo licencia Apache 2.0, lo que facilita su integracion en pipelines de despliegue local.

Su relevancia actual radica en que la decodificacion especulativa se ha convertido en la palanca principal para acelerar inferencia en hardware de consumo, y este repositorio ofrece el componente exacto entrenado por el autor para emparejarlo con el modelo de 30B, evitando el coste de entrenar un drafter propio o de recurrir a drafters genericos con menor tasa de aceptacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2 drafter (transformer de 5 capas) para decodificacion especulativa sobre Muse-Glimmer-1.5-30B |
| Parametros totales | 2.772.159.744 (2,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible para el drafter; el modelo base soporta 1M+ tokens |
| Tipos de cuantizacion | BF16 en este repositorio; el autor publica variantes W4A16 NVFP4 y W4A16 INT4 (grupo 256) |
| Idiomas soportados | no disponibles (no declarados en los metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 5,5 GB) |

## Arquitectura y entrenamiento

El drafter DFlash-2 es una red de 5 capas y unos 2,8B de parametros disenada para proponer secuencias de tokens que el modelo objetivo valida en una sola pasada de verificacion. Segun la model card del modelo base, las variantes cuantizadas del drafter se entrenaron con QAT W4A16 aplicado a las proyecciones de atencion, MLP y proyeccion de caracteristicas, sin cuantizar activaciones ni cache KV. Este repositorio concreto contiene los pesos en BF16, es decir, la version sin cuantizar del drafter.

El modelo base sobre el que opera emplea un transformer causal denso con patron de atencion repetido [Local, Local, Local, Global], ventana deslizante de 2048, atencion con compuerta, GQA 32:2 (ratio 16:1), dimension oculta de 6656, 52 capas, FFN SwiGLU de dimension intermedia 19.968 y RoPE con theta 500.000 aplicado solo en capas locales. El encoder de percepcion es un ViT-G/14 de 50 capas y anchura 1536. La model card menciona destilacion con conciencia de cuantizacion (QAD) para las variantes de baja precision y decodificacion especulativa como mecanismo de aceleracion; no se detallan el numero de tokens de entrenamiento ni la composicion del dataset del drafter.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa emparejada con Muse-Glimmer-1.5-30B.
- Reduccion de latencia en inferencia local sobre hardware de consumo cuando se usa junto al modelo objetivo.
- Compatibilidad con las variantes cuantizadas del modelo base (NVFP4 e INT4) descritas por el autor.
- No dispone de capacidades propias de generacion de texto autonoma, razonamiento, codigo o vision: esas funciones residen en el modelo base.
- Soporte de tool calling, agentes y multimodalidad: heredado del modelo base, no del drafter.
- Capacidades multilingues: no disponibles en los metadatos del repositorio.

## Casos de uso

- Aceleracion de inferencia local de Muse-Glimmer-1.5-30B: el drafter propone tokens y el modelo de 30B los verifica en paralelo, lo que reduce la latencia por token en estaciones de trabajo con GPU de consumo o Apple Silicon.
- Despliegue de asistentes de codigo en maquina del desarrollador: al combinarse con el modelo base de 1M+ de contexto, permite autocompletado y refactorizacion sobre repositorios grandes con menor coste por token generado.
- Servidores HTTP locales: la model card menciona el motor muse-inference, que expone un servidor HTTP local con tool calling y multi-sesiones; el drafter se integra como componente de aceleracion de ese servidor.
- Pipelines de CI/CD con presupuesto de latencia ajustado: el uso del drafter reduce el tiempo de generacion de parches o resumenes de cambios sin modificar la calidad de salida del modelo base.
- Evaluacion de tecnicas de decodificacion especulativa: el repositorio sirve como referencia reproducible para medir tasas de aceptacion y speedups frente a drafters genericos.
- Investigacion sobre cuantizacion y QAT: al existir variantes BF16, NVFP4 e INT4 del mismo drafter, permite comparar degradacion de calidad y consumo de memoria en un mismo modelo.
- Prototipado de agentes multimodales en local: el modelo base acepta texto, imagen y video; el drafter acelera la generacion de trazas de razonamiento y llamadas a herramientas en ese flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del modelo base indica una perdida media de precision del 1,3 % para NVFP4 y del 2,0 % para INT4 respecto al modelo en precision completa, pero no aporta cifras de MMLU, HumanEval, GSM8K ni de speedup del drafter.

## Requisitos de hardware

- VRAM del drafter: unos 5,5 GB en BF16 (tamano del repo); aproximadamente 1,4-2 GB en las variantes W4A16 NVFP4 o INT4.
- VRAM total con el modelo base: el modelo de 29,6B en BF16 requiere del orden de 60 GB, por lo que no cabe en GPU de consumo; las variantes cuantizadas NVFP4/INT4 reducen el requisito a la franja de 16-20 GB, apta para RTX 4090 o GPUs equivalentes.
- GPU recomendadas para el modelo base: NVIDIA Blackwell para NVFP4 nativo; pre-Blackwell NVIDIA, AMD/Intel y Apple M5+ con aceleradores Neural para INT4/INT8.
- Cabe en GPU de consumo: si, con las variantes cuantizadas del modelo base; el drafter en BF16 cabe por si solo en cualquier GPU con 8 GB o mas.
- Opciones de despliegue: motor muse-inference del autor (PyTorch, ExecuTorch, Helion); la model card advierte de que el soporte nativo en motores upstream aun no estaba disponible en el momento de la publicacion y remite a una guia de inicio temporal.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant-BF16 (este) | 2,8B | no disponible (modelo base 1M+) | Drafter DFlash-2 para decodificacion especulativa | Apache 2.0 | Hugging Face, 0 descargas |
| Muse-Glimmer-1.5-30B (modelo base) | 29,6B + 1,8B encoder | 1M+ | LLM multimodal con encoder de percepcion | Apache 2.0 | Hugging Face |
| Variantes cuantizadas del drafter (NVFP4, INT4) | 2,8B | no disponible | Mismo drafter en baja precision | Apache 2.0 | Coleccion Muse Glimmer 1.5 |

No se dispone de datos de rendimiento comparado con otros drafters (por ejemplo, drafters genericos de 1-3B) en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo autonomo: sin Muse-Glimmer-1.5-30B no genera texto util.
- El soporte en motores de inferencia upstream era incompleto en el momento de la publicacion; la model card remite a una guia temporal de inicio.
- No se declaran idiomas soportados ni resultados de benchmarks en los metadatos.
- Riesgo de alucinacion y sesgos: dependen del modelo base, no evaluados en este repositorio.
- La decodificacion especulativa no garantiza la misma salida bit a bit que la decodificacion estandar, aunque preserva la distribucion objetivo si la verificacion es correcta.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en produccion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar los terminos del modelo base y del motor muse-inference.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YuCollection/Muse-Glimmer-1.5-30B-assistant-BF16
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Paper del encoder de percepcion: https://arxiv.org/abs/2504.13181
- Paper citado en los tags (sin titulo en la informacion disponible): https://arxiv.org/abs/2609.19969
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Referencia sobre quantization-aware training de NVIDIA: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
