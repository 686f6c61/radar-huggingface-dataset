# YvetteHe/LatentPrism_hsOnly

## Resumen

LatentPrism_hsOnly es un conjunto de checkpoints publicado por YvetteHe para LatentPrism_OCCA, un sistema de comunicacion latente entre modelos de lenguaje heterogeneos (distintos modelos, distintos tamanos y distintas familias) que intercambian informacion a traves de sus estados ocultos en lugar de hacerlo mediante texto. El autor lo describe como hidden-states-only: la comunicacion se realiza exclusivamente en el espacio de estados ocultos, mediante un mecanismo OCCA en precision FP64, "prismas residuales difeomorficos globales" y un bus unificado con compresion de secuencias.

El repositorio no contiene un modelo base entrenado desde cero, sino adaptadores y cabezales de comunicacion que se acoplan a LLMs ya existentes: Qwen3-0.6B, Llama-3.2-1B-Instruct y SmolLM2-1.7B-Instruct. Incluye cinco grupos de checkpoints (hubs de dos modelos en versiones V2 y V3, adaptaciones con plantilla de chat nativa y una variante dual-path con bypass de tokens salientes) y resumenes de evaluacion en siete benchmarks.

Es relevante ahora porque propone una alternativa a la comunicacion texto-a-texto en sistemas multiagente: en lugar de serializar y re-parsear mensajes entre agentes, se transfieren representaciones latentes, lo que en principio reduce la perdida de informacion y el coste de tokens. El proyecto es de investigacion, con 0 descargas y 0 likes en el momento de la consulta, y su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de comunicacion latente (OCCA en FP64, prismas residuales difeomorficos, bus unificado con compresion de secuencias) sobre LLMs transformer heterogeneos |
| Parametros totales | No disponible (depende del modelo anfitrion: Qwen3-0.6B, Llama-3.2-1B-Instruct, SmolLM2-1.7B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints PyTorch (`.pt`) y directorios de checkpoint; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El sistema se apoya en LLMs transformer preentrenados como emisores y receptores. La comunicacion entre ellos se realiza en el espacio de estados ocultos: el emisor extrae representaciones de una capa concreta (por ejemplo `sender_layer_idx=-2` en la adaptacion a SmolLM2-1.7B-Instruct) y las transforma mediante OCCA en precision FP64 y prismas residuales difeomorficos antes de inyectarlas en el receptor. La version V3 incorpora un mecanismo de atencion cruzada sobre tokens (`token_xattn`) con `M=96` y `layer=-2`, entrenado con una KL gateada por la confianza del profesor y con `short_answer_style=false`.

La variante `SalientBypass` combina dos caminos: `M_sem=64` slots tipo Perceiver para informacion semantica y `M_sal=32` slots de bypass de tokens salientes seleccionados con ColBERT-MaxSim. El hub V2 usa un `RecvPrism` de dos bloques con alineacion RMS y plantilla de chat nativa. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El codigo de referencia corresponde al commit `52faf17` de la rama `version3_occa_mlp_compress` del repositorio GitHub del autor.

## Capacidades

- Comunicacion latente entre LLMs heterogeneos de distinta familia y tamano (Qwen3, Llama 3.2, SmolLM2).
- Transferencia de informacion mediante estados ocultos, sin serializacion a texto intermedio.
- Compresion de secuencias en un bus unificado para reducir el coste de intercambio entre agentes.
- Seleccion de tokens salientes mediante ColBERT-MaxSim en la variante `SalientBypass`.
- Adaptacion con plantilla de chat nativa y soporte multiemisor en la configuracion SmolLM2.
- Evaluacion en tareas de razonamiento multi-salto, sentido comun, matematicas y contexto largo (HotpotQA, StrategyQA, ROPES, QASC, AI2-ARC, GSM8K, LongBench MFQA).
- No se documentan capacidades de generacion autonoma, vision, audio ni tool calling propias; dependen del LLM anfitrion.

## Casos de uso

- Sistemas multiagente con intercambio latente: dos o mas agentes basados en LLMs distintos pueden compartir representaciones internas en lugar de mensajes de texto, reduciendo la perdida de informacion en la cadena de razonamiento. Es el caso de uso central del proyecto.
- Razonamiento multi-salto con modelos pequenos: el hub V2 empareja Qwen3-0.6B con Llama-3.2-1B-Instruct para tareas como HotpotQA, donde un modelo pequeno puede aprovechar representaciones de otro sin necesidad de un modelo mayor.
- Investigacion en comunicacion entre modelos: el repositorio incluye cinco configuraciones y resumenes de evaluacion en siete benchmarks, lo que facilita reproducir y comparar variantes (token_xattn, SalientBypass, RecvPrism).
- Prototipado de pipelines de agentes con modelos ligeros: SmolLM2-1.7B-Instruct con plantilla de chat nativa y soporte multiemisor sirve para experimentar con varios emisores enviando al mismo receptor.
- Compresion de contexto en conversaciones largas: el bus unificado con compresion de secuencias y los slots Perceiver permiten condensar informacion antes de pasarla al receptor, util en tareas de LongBench MFQA.
- Evaluacion academica de metodos de comunicacion latente: los checkpoints y manifiestos de parametros permiten medir el efecto de cada componente (OCCA FP64, prismas, bypass saliente) de forma aislada.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. El repositorio menciona resumenes de evaluacion en siete benchmarks (HotpotQA, StrategyQA, ROPES, QASC, AI2-ARC, GSM8K y LongBench MFQA) dentro de `eval_summaries/`, pero las cifras no aparecen en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo ocupa 0.5 GB, y los modelos anfitriones son pequenos (0.6B, 1B y 1.7B parametros), por lo que en FP16 cabrian en torno a 1.2-3.5 GB de VRAM solo para los pesos, mas los adaptadores y el estado de activaciones.
- GPU recomendadas: no se indican. Por tamano, cualquier GPU consumer con 8 GB o mas deberia poder cargar los modelos anfitriones en FP16; no hay datos sobre requisitos de OCCA en FP64, que incrementa el uso de memoria en las capas de comunicacion.
- Cabe en GPU consumer: previsiblemente si (RTX 3060, RTX 4060, RTX 4090), aunque no esta confirmado en la documentacion.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El proyecto se distribuye como checkpoints PyTorch (`.pt`) y codigo en GitHub, por lo que el despliegue seria mediante scripts propios.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni de modelos comparables de comunicacion latente entre LLMs heterogeneos. Como referencia de los modelos anfitriones:

| Modelo anfitrion | Parametros | Contexto | Licencia | Uso en el repo |
|---|---|---|---|---|
| Qwen3-0.6B | 0.6B | no disponible | no disponible | Emisor/receptor en hub V2 |
| Llama-3.2-1B-Instruct | 1B | no disponible | no disponible | Receptor en hub V2 |
| SmolLM2-1.7B-Instruct | 1.7B | no disponible | no disponible | Adaptacion con plantilla de chat nativa |

## Limitaciones y advertencias

- Proyecto de investigacion sin adopcion: 0 descargas y 0 likes en el momento de la consulta; no hay garantia de mantenimiento.
- No es un modelo autonomo: requiere cargar los LLMs anfitriones y el codigo del repositorio GitHub en el commit exacto `52faf17`; cambios de version pueden romper la compatibilidad.
- Ausencia de datos de entrenamiento y evaluacion numerica en la model card: no se puede verificar el rendimiento real en los siete benchmarks citados.
- Uso de FP64 en OCCA: mayor coste de memoria y computo que una implementacion en FP16/BF16, y posible incompatibilidad con kernels optimizados o cuantizacion.
- Idiomas soportados no disponibles: la cobertura multilingue depende de los modelos anfitriones.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de razonamiento multi-salto con modelos pequenos, es esperable.
- Licencia Apache 2.0: permite uso comercial, pero los modelos anfitriones tienen sus propias licencias que deben respetarse.
- No hay soporte documentado de tool calling, agentes autonomos ni despliegue en servidores de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/YvetteHe/LatentPrism_hsOnly
- Repositorio GitHub: https://github.com/YvetteHe97/LatentPrism
- Rama de codigo: `version3_occa_mlp_compress` (commit `52faf17`)
- Revision HF: `v3-52faf17`
