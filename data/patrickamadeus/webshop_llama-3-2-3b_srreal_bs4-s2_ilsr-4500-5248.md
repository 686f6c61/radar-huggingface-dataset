# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.4500.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.4500.5248 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio: concretamente, los pesos correspondientes al paso 4.500 de un entrenamiento planificado de 5.248 pasos, perteneciente a la ejecucion identificada como NR_RUN=srrws_s2, brazo SRreal, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a la tarea WebShop (entornos de compra simulada para agentes), aunque la model card no lo confirma explicitamente.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct: un transformer decoder-only denso de aproximadamente 3.606 millones de parametros (3,6 mil millones), con licencia llama3.2 y pesos en formato safetensors. No se trata de un modelo nuevo ni de una arquitectura innovadora, sino de un experimento de investigacion reproducible sobre el modelo base de Meta.

Su relevancia es limitada para produccion: cero descargas, cero likes, sin pipeline declarado, sin idiomas especificados y sin resultados de evaluacion publicados. Es un artefacto de investigacion util para quien quiera reproducir el experimento del autor o estudiar el efecto del ajuste fino sobre Llama 3.2 3B Instruct en tareas de agente, pero no un modelo recomendado para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero no se confirma que este fine-tune lo preserve) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso con atencion por grupos (GQA) y RoPE, sin modificaciones estructurales conocidas por la informacion disponible. El checkpoint publicado corresponde al paso 4.500 de un schedule de 5.248 pasos, con tamano de batch 4 y semilla 2 segun la convencion del nombre (bs4-s2). El entrenamiento se realizo sobre el brazo "SRreal" de la ejecucion "srrws_s2" del proyecto imagined-experience, un repositorio de investigacion sobre experiencia imaginada en agentes.

No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o alguna fase de alineamiento adicional. El autor indica que solo se publican los pesos, que el estado del optimizador permanece en la maquina de entrenamiento y que el directorio `resume/` contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git. No se documenta ninguna innovacion tecnica destacable (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y razonamiento conversacional heredados del modelo base Llama 3.2 3B Instruct.
- Generacion de codigo y matematicas basicas, con el nivel propio de un modelo de 3B parametros.
- Soporte de tool calling y function calling, presumiblemente conservado del modelo base, aunque no se verifica en la model card.
- Capacidades de agente multi-paso, orientadas segun el nombre del modelo a entornos de compra simulada (WebShop).
- Capacidades multilingues: no documentadas; dependen de lo que conserve el fine-tune respecto al modelo base.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Reproduccion de experimentos de investigacion: el checkpoint permite reanudar o comparar el efecto del ajuste fino en el paso 4.500 frente al modelo base, usando la configuracion del directorio `resume/`.
- Estudio de agentes en entornos WebShop: el modelo puede evaluarse en tareas de navegacion y compra simulada para analizar si el ajuste mejora la tasa de exito respecto a Llama 3.2 3B Instruct.
- Linea base en experimentos de experiencia imaginada: sirve como punto de comparacion en el proyecto imagined-experience para medir la contribucion del entrenamiento.
- Prototipado de agentes conversacionales de bajo coste: con 3,6 mil millones de parametros cabe en GPU de consumo y permite iterar rapidamente en entornos de desarrollo.
- Evaluacion de olvido catastrofico: util para medir cuanto del rendimiento original del modelo base se conserva tras el fine-tune en tareas generales.
- Docencia y formacion: ejemplo practico de fine-tune de Llama 3.2 con trazabilidad de configuracion, hashes de dataset y commit de git.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 9-12 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 2,5 GB para pesos.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o RTX 4080 para desarrollo.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB de VRAM en fp16, o 4-6 GB en cuantizacion de 4 bits (aunque no se publican cuantizaciones oficiales).
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, previa conversion de los pesos safetensors a los formatos correspondientes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.4500.5248 | 3,6 mil millones | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 mil millones | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 mil millones | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Phi-3.5-mini-instruct | 3,8 mil millones | 128.000 tokens | MIT | Hugging Face, ampliamente usado |

## Limitaciones y advertencias

- Modelo de investigacion con cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion externa.
- Checkpoint intermedio (paso 4.500 de 5.248): no es el modelo final del entrenamiento y puede presentar un rendimiento inferior al del checkpoint completo.
- Sin resultados de benchmarks: no se puede afirmar que mejore al modelo base en ninguna tarea concreta.
- Riesgo de olvido catastrofico: el fine-tune puede degradar capacidades generales del modelo base, especialmente en idiomas distintos del ingles si el dataset de entrenamiento era limitado.
- Riesgo de alucinacion: inherente a los modelos de 3B parametros, agravado por la falta de evaluacion.
- Sesgos conocidos: no documentados; se heredan los del modelo base y los del dataset de fine-tune, que no se especifica.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; conviene revisarla antes de cualquier despliegue.
- Idiomas no declarados: no se garantiza soporte multilingue mas alla del que conserve el modelo base.
- Sin cuantizaciones oficiales: el despliegue en llama.cpp u Ollama requiere conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.4500.5248
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
