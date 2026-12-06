# patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.5000.5062

## Resumen

webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.5000.5062 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. El nombre codifica el escenario de entrenamiento: se trata de un modelo afinado sobre la tarea WebShop (un entorno de compra simulada en navegador usado en investigacion de agentes), con un brazo experimental denominado MemoSimInv, batch size 4, y un esquema de entrenamiento identificado como ILSR, en el paso 5.000 de un total de 5.062 pasos.

Se trata, por tanto, de un artefacto de investigacion mas que de un modelo listo para produccion. El autor lo describe como un volcado de pesos ("weights only") de un experimento reproducible: el estado del optimizador se mantiene en la maquina de entrenamiento y no se publica, mientras que el directorio resume/ contiene la configuracion exacta, los hashes del dataset y el commit de git. El repositorio asociado es github.com/patrickamadeus/imagined-experience, rama repro/srreal.

El interes de este checkpoint es acotado: sirve para reproducir o auditar un experimento concreto de ajuste fino de un modelo de 3.200 millones de parametros sobre una tarea de agente, no como modelo generalista. No cuenta con descargas ni interacciones en el momento de la consulta, y no se han publicado resultados de evaluacion en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la del modelo base Llama-3.2-3B-Instruct es de 128.000 tokens, pero no se confirma que se conserve tras el ajuste) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se incluyen versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct, un transformer decoder-only con atencion agrupada por consultas (GQA) y normalizacion RMSNorm, preentrenado por Meta y posteriormente alineado con instrucciones. Sobre esa base, el autor ha aplicado un ajuste fino adicional cuyo detalle tecnico no se documenta en la model card mas alla de los metadatos del run.

Los datos disponibles indican que el entrenamiento siguio un esquema de 5.062 pasos con batch size 4, y que el checkpoint publicado corresponde al paso 5.000, es decir, practicamente al final del schedule. El identificador del run es NR_RUN=srrwsmemoqinv, brazo MemoSimInv, rama repro/srreal del repositorio imagined-experience. El nombre sugiere un entrenamiento con imagenes o experiencias "imaginadas" (imagined experience) y alguna variante de memoria o similitud inversa (MemoSimInv), pero no se proporciona la composicion del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO en esta fase. El directorio resume/ del repositorio contiene la configuracion exacta y los hashes del dataset, que no se han incluido en la informacion disponible.

No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, mezcla de expertos) mas alla de las propias del modelo base.

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredados del modelo base Llama-3.2-3B-Instruct.
- Razonamiento multi-paso orientado a tareas de agente, presumiblemente especializado en el entorno WebShop (navegacion y compra simulada), aunque no se detalla el alcance exacto del ajuste.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; el modelo base lo soporta, pero no se verifica que el ajuste lo preserve.
- Capacidades multilingues: no disponibles; el modelo base cubre varios idiomas, pero no se documenta el efecto del ajuste.
- Modo thinking, vision o audio: no disponible.
- Capacidad de agente en entornos de compra simulada: es la hipotesis principal del experimento, no una capacidad verificada con metricas publicadas.

## Casos de uso

- Reproduccion de experimentos de investigacion: el checkpoint permite replicar el run srreal/MemoSimInv comparando los pesos publicados con la configuracion en resume/, util para auditar resultados de un paper o tesis.
- Estudio de ajuste fino sobre tareas de agente: sirve como punto de partida para analizar como un modelo de 3B se comporta tras 5.000 pasos de entrenamiento en WebShop, midiendo deriva respecto al modelo base.
- Evaluacion de tecnicas de "imagined experience": el nombre del run sugiere entrenamiento con experiencias sinteticas o imaginadas; el checkpoint permite comparar esta variante frente a otras ramas del mismo repositorio.
- Base para experimentos de destilacion o merging: al ser un fine-tune de Llama-3.2-3B, puede combinarse con otros adaptadores o usarse como inicializacion en estudios de merging de pesos.
- Analisis de robustez y sesgos en agentes de compra: util para estudiar como un modelo pequeno toma decisiones de navegacion y seleccion de productos en un entorno controlado.
- Docencia y formacion: ejemplo practico de ciclo completo de fine-tuning reproducible (config, hashes, commit) para cursos de IA open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5-4 GB; en 4 bits, alrededor de 2-2,5 GB (aunque el repositorio no incluye pesos cuantizados, habria que generarlos).
- GPU recomendadas: A100, H100 o L40S para evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 (RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070) y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; el repositorio solo trae safetensors, por lo que la conversion es un paso previo necesario.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimInv | 3,21 B | no disponible | llama3.2 | Hugging Face (0 descargas) | Fine-tune de investigacion sobre WebShop |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128.000 tokens | llama3.2 | Hugging Face (ampliamente usado) | Modelo base, alineado con instrucciones |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face | Alternativa generalista con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face | Alternativa generalista de Microsoft |

La comparacion con el modelo base es la mas relevante: este checkpoint no aporta mejoras documentadas fuera del entorno WebShop y carece de evaluacion publicada. Frente a Qwen2.5-3B o Phi-3.5-mini, la diferencia principal es la licencia (llama3.2 impone restricciones de uso comercial) y la ausencia de benchmarks que justifiquen su uso fuera de investigacion.

## Limitaciones y advertencias

- No se han publicado evaluaciones: no hay evidencia de que el ajuste mejore al modelo base en ninguna tarea medible.
- El checkpoint corresponde al paso 5.000 de 5.062, por lo que no es el estado final del entrenamiento; puede haber diferencias respecto al modelo completamente entrenado.
- Solo se publican pesos: sin estado del optimizador, la reanudacion exacta del entrenamiento no es posible desde este repositorio.
- Especializacion estrecha: el ajuste esta orientado a WebShop y puede degradar capacidades generales del modelo base (olvido catastrofico), algo no cuantificado.
- Riesgo de alucinacion: inherente a los modelos de 3B, especialmente en tareas fuera de su dominio de ajuste.
- Idiomas y sesgos: no documentados; se heredan los del modelo base, con posible amplificacion por el dataset de ajuste.
- Licencia llama3.2: permite uso comercial con condiciones (atribucion "Built with Llama", politica de uso aceptable de Meta); conviene revisar los terminos antes de desplegar.
- Sin soporte de la comunidad: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion externa.
- No apto para produccion sin evaluacion previa: es un artefacto de investigacion, no un modelo listo para uso en sistemas reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.5000.5062
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del autor (rama repro/srreal): https://github.com/patrickamadeus/imagined-experience
