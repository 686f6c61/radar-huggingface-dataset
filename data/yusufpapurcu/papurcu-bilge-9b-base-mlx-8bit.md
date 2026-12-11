# yusufpapurcu/papurcu-Bilge-9B-base-mlx-8bit

## Resumen

Bilge-9B-base es un modelo de lenguaje de 9.031 millones de parametros desarrollado por BILGEM-AI, el centro de investigacion en inteligencia artificial del Consejo de Investigacion Cientifica y Tecnologica de Turquia (TUBITAK). Esta ficha concreta corresponde a una cuantizacion de 8 bits en formato MLX, publicada por el usuario yusufpapurcu, pensada para ejecucion eficiente en hardware Apple Silicon. El modelo base es de tipo base, es decir, no ha pasado por un ajuste fino instructivo, por lo que su uso natural es la continuacion de texto y el preentrenamiento posterior, no el dialogo directo.

La relevancia de esta variante es doble. Por un lado, Bilge representa uno de los esfuerzos mas serios por construir un modelo fundacional de tamano medio con fuerte enfasis en turco, un idioma tradicionalmente infrarepresentado en los grandes modelos abiertos. Por otro, la cuantizacion MLX de 8 bits reduce el peso del repositorio a unos 9,6 GB, lo que permite desplegar los 9.000 millones de parametros en equipos con memoria unificada de 16 GB o mas, algo inviable con los pesos originales en bfloat16.

La informacion publica disponible es limitada: no se detallan la longitud de contexto, la composicion exacta del dataset ni los resultados de benchmarks. La licencia es la bilge-community-1.0, distinta de las licencias permisivas habituales, y el acceso al repositorio esta restringido mediante gating, por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun tags del repositorio) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el modelo base admite otras cuantizaciones no documentadas aqui |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 |
| Formato de pesos | safetensors en formato MLX (repo de 9,6 GB) |

## Arquitectura y entrenamiento

El modelo base Bilge-9B-base emplea una arquitectura transformer decoder-only de tipo denso, con 9.031 millones de parametros. Los tags del repositorio lo asocian a la familia Qwen3, lo que sugiere que BILGEM-AI partio de una arquitectura consolidada y la reentreno o adapto con corpus propios, previsiblemente con un peso importante de turco. Esta variante concreta no modifica la arquitectura: es una conversion a MLX con cuantizacion de 8 bits por pesos, que preserva la estructura de capas y solo reduce la precision numerica de los tensores.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, modos de razonamiento). Al tratarse de un modelo base, es esperable que no haya pasado por alineamiento instructivo, aunque este extremo no se confirma en la informacion proporcionada. La cuantizacion MLX de 8 bits es en si misma la innovacion practica de esta ficha: permite ejecutar el modelo en el framework MLX de Apple con una perdida de calidad tipicamente baja respecto al original en bfloat16.

## Capacidades

- Generacion de texto por continuacion (modelo base, sin ajuste instructivo documentado).
- Razonamiento y conocimiento general derivados del preentrenamiento, con sesgo hacia contenido en turco e ingles.
- Capacidad de servir como base para ajuste fino supervisado, LoRA o QLoRA en tareas posteriores.
- Soporte multilingue limitado a turco e ingles segun los metadatos del repositorio.
- Inferencia nativa en Apple Silicon mediante MLX, con soporte de memoria unificada.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modos de razonamiento extendido con etiquetas think.

## Casos de uso

- Ajuste fino para turco: el modelo sirve como punto de partida para SFT o LoRA en tareas de clasificacion, extraccion o generacion en turco, aprovechando que el preentrenamiento ya incluye ese idioma y evitando el coste de adaptar un modelo predominantemente anglosajon.
- Prototipado en Mac: investigadores con MacBook Pro o Mac Studio pueden cargar la variante MLX de 8 bits y experimentar con prompts y evaluaciones sin GPU dedicada, gracias a los 9,6 GB de pesos.
- Generacion de texto asistida y autocompletado: en aplicaciones de escritura o documentacion donde se necesita continuacion de texto coherente en turco o ingles, el modelo base puede integrarse mediante la API de MLX.
- Investigacion academica sobre modelos turcos: permite reproducir experimentos de evaluacion de perplejidad, sesgos o calidad linguistica en un modelo fundacional de tamano medio sin depender de infraestructura en la nube.
- Destilacion y generacion de datos sinteticos: el modelo puede emplearse para producir corpus sinteticos en turco que alimenten modelos mas pequenos o especializados.
- Base para evaluaciones comparativas: util para medir el impacto de la cuantizacion de 8 bits frente al modelo original en tareas de lenguaje, dado que ambos comparten arquitectura y pesos de origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 9,6 GB solo para los pesos en 8 bits, mas overhead de KV cache y runtime; en la practica, se recomienda un minimo de 16 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (series M1, M2, M3 y M4), especialmente configuraciones con 16 GB o mas; el framework MLX no esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente; no se documenta soporte CUDA para esta variante concreta.
- Opciones de despliegue: MLX y mlx-lm son las vias naturales; para otros entornos habria que recurrir al modelo base en safetensors y convertirlo a GGUF, vLLM o TGI, lo cual no esta cubierto por esta ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bilge-9B-base (esta variante MLX 8-bit) | 9,03 B | no disponible | bilge-community-1.0 | gated en Hugging Face |
| Qwen3-8B | 8 B aprox. | no disponible en esta ficha | licencia Qwen | publica |
| Llama 3.1 8B | 8 B | 128k (segun documentacion publica del modelo original) | Llama Community License | publica |

La comparacion cuantitativa de rendimiento no es posible con la informacion disponible. La diferencia clave de Bilge frente a Qwen3-8B y Llama 3.1 8B es su orientacion explicita al turco y una licencia propia mas restrictiva, ademas del acceso mediante gating.

## Limitaciones y advertencias

- Modelo base sin alineamiento instructivo documentado: no es adecuado para dialogo directo sin ajuste fino previo.
- Riesgo de alucinacion y de generar contenido factualmente incorrecto, inherente a los modelos de lenguaje sin verificacion.
- Sesgos potenciales derivados del corpus de entrenamiento, con posible sobrerrepresentacion de fuentes turcas; no se documentan evaluaciones de sesgo.
- Cobertura limitada a turco e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia bilge-community-1.0: no es una licencia permisiva estandar; es imprescindible revisar las condiciones antes de cualquier uso comercial.
- Acceso restringido (gated): requiere aceptar terminos en Hugging Face, lo que puede limitar la reproducibilidad y la automatizacion de despliegues.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: variante de cuantizacion no validada por la comunidad, sin garantias de mantenimiento.
- La cuantizacion de 8 bits introduce una perdida de calidad no cuantificada respecto al modelo original.

## Enlaces

- Repositorio de esta variante: https://huggingface.co/yusufpapurcu/papurcu-Bilge-9B-base-mlx-8bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Framework MLX: https://github.com/ml-explore/mlx
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
