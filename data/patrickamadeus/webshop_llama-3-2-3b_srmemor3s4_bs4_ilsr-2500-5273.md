# patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.2500.5273

## Resumen

webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.2500.5273 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio correspondiente al paso 2.500 de un entrenamiento planificado de 5.273 pasos, dentro de un experimento denominado "imagined-experience" alojado en el repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo WebShop (navegacion y compra en entornos web simulados), aunque la model card no lo confirma de forma explicita.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct: un transformer decoder-only denso de 3.212.749.824 parametros, con el tokenizador y la configuracion de la familia Llama 3.2. El repositorio ocupa 12,9 GB en formato safetensors, lo que incluye los pesos en precision completa (probablemente bf16 o fp16) junto con el directorio `resume/`, que contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git utilizado.

La relevancia de esta publicacion es limitada y de caracter experimental: no cuenta con descargas ni "likes", no incluye resultados de evaluacion y la model card es minima. Resulta util unicamente como artefacto de investigacion reproducible (el autor documenta la configuracion y los hashes del dataset), no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Llama 3.2 3B Instruct; el autor no la especifica) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible (heredados del modelo base, no documentados por el autor) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion por grupos (GQA) y las innovaciones habituales de la familia Llama 3 (RoPE, SwiGLU, RMSNorm). El autor no modifica la arquitectura; el trabajo consiste exclusivamente en un ajuste fino supervisado sobre el modelo instruct ya existente.

El entrenamiento se realizo sobre un schedule de 5.273 pasos con batch size 4 (segun el sufijo `bs4` del nombre), y el checkpoint publicado corresponde al paso 2.500, es decir, aproximadamente el 47 % del entrenamiento previsto. El nombre codifica el brazo experimental (`SRmemoR3S4`), la rama del repositorio (`repro/srreal`) y el identificador de ejecucion (`NR_RUN=srrwsmemor3s4`). El repositorio incluye un directorio `resume/` con la configuracion exacta, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad. No se documentan detalles sobre el dataset, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Llama 3.2 3B Instruct.
- Seguimiento de instrucciones en formato chat (el modelo base es Instruct).
- Capacidad potencial para tareas de agente en entornos web (el nombre "webshop" sugiere entrenamiento en ese dominio), aunque no esta documentada ni evaluada por el autor.
- Soporte de tool calling y function calling: no confirmado para este fine-tune concreto; el modelo base Llama 3.2 Instruct si lo soporta.
- Capacidades multilingues: no documentadas; dependen del modelo base.
- Modo "thinking" o razonamiento extendido: no disponible.

## Casos de uso

- Investigacion sobre aprendizaje por experiencia simulada: el checkpoint permite reproducir el experimento "imagined-experience" y analizar la evolucion del modelo en el paso 2.500 frente a checkpoints posteriores.
- Experimentos de ajuste fino en dominios de agentes web: util como punto de partida para comparar tecnicas de entrenamiento en tareas tipo WebShop.
- Reproducibilidad de resultados: gracias al directorio `resume/` con configuracion, hashes y commit, sirve para replicar el entrenamiento en otros entornos.
- Prototipado de agentes conversacionales de bajo coste: al ser un modelo de 3B, puede desplegarse en hardware modesto para pruebas de concepto.
- Evaluacion comparativa de checkpoints intermedios: permite estudiar el efecto del numero de pasos en el rendimiento de tareas de decision secuencial.
- Docencia y formacion: ejemplo practico de publicacion de checkpoints intermedios con trazabilidad completa del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y cache KV (en torno a 8-10 GB en la practica).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5-4 GB; en 4 bits, en torno a 2-2,5 GB (requiere cuantizar manualmente, ya que no se publican GGUF).
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa con lotes grandes; RTX 4090, RTX 3090 o RTX 4080 para uso en bf16 con lotes pequenos.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16, y en tarjetas de 4-6 GB si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (estos dos ultimos requieren convertir los pesos safetensors a GGUF), y transformers con PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.2500.5273 | 3,21 B | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128k (segun model card oficial) | llama3.2 | Hugging Face (ampliamente usado) |
| Qwen2.5-3B-Instruct | 3,09 B | 32k | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,82 B | 128k | MIT | Hugging Face |

El modelo aqui descrito es un fine-tune experimental del primero de la tabla; carece de evaluacion publica que permita comparar su rendimiento real con las alternativas.

## Limitaciones y advertencias

- Checkpoint intermedio: solo se ha completado el 47 % del entrenamiento previsto (paso 2.500 de 5.273), por lo que el modelo puede estar infraentrenado respecto al objetivo final.
- Ausencia total de evaluacion: no hay benchmarks, ni descargas, ni validacion por parte de la comunidad.
- Model card minima: no se documentan datos de entrenamiento, composicion del dataset ni hiperparametros mas alla de lo que contiene `resume/`.
- Riesgo de alucinacion: inherente a los modelos de 3B y no mitigado de forma documentada.
- Sesgos: no evaluados; se heredan los del modelo base Llama 3.2 Instruct.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones para uso comercial (entre ellas, la denominacion "Built with Llama" y restricciones para entidades con mas de 700 millones de usuarios mensuales).
- No apto para produccion sin evaluacion previa: la falta de datos de rendimiento y la naturaleza experimental del checkpoint desaconsejan su uso en entornos reales.
- Idiomas: no documentados; el comportamiento multilingue puede diferir del modelo base tras el ajuste fino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.2500.5273
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://llama.meta.com/llama3_2/license/
