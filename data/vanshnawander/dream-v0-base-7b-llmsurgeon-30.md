# vanshnawander/Dream-v0-Base-7B-LLMSurgeon-30

## Resumen

Dream-v0-Base-7B-LLMSurgeon-30 es una variante podada de Dream-v0-Base-7B, un modelo de lenguaje de difusion enmascarada (masked diffusion) de 7 615 616 512 parametros desarrollado originalmente por Dream-org y transformado por el usuario vanshnawander mediante la tecnica Structured LLM Surgeon. El resultado es un checkpoint experimental pensado como linea base de investigacion sobre poda estructurada en modelos de difusion, no como un modelo listo para produccion.

La poda elimina filas y columnas de todas las capas lineales del decodificador con curvatura KFAC, umbral global y un calendario lineal de 40 disparos hasta alcanzar el 30 % de esos pesos (0,3000 medido). Las entradas eliminadas se ponen a cero manteniendo la forma densa original, lo que permite recargar el modelo con la arquitectura sin modificar.

El modelo es relevante para quienes investigan compresion de modelos de difusion de texto y comparan metodos de poda (SparseGPT, SinkAware, SliceGPT y LLM Surgeon) bajo el mismo protocolo de calibracion. El repo ocupa 15,2 GB, se sirve en BF16 y requiere `trust_remote_code=True` para cargarse en transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion enmascarada (masked diffusion LM), adaptado a partir de Dream-v0-Base-7B |
| Parametros totales | 7 615 616 512 (densos; la poda pone pesos a cero sin reducir la forma) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (calibracion con ventanas de 2048 tokens) |
| Tipos de cuantizacion | BF16 (checkpoint guardado en BF16; poda realizada en FP32); no se publican otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, con `custom_code` y carga mediante `trust_remote_code=True` |
| Modelo base | Dream-org/Dream-v0-Base-7B (commit 6572adb5535263e4d1a337b56942ba48b6dee2a9) |
| Tamano del repositorio | 15,2 GB |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura de Dream-v0-Base-7B, un modelo de lenguaje de difusion enmascarada, y se ha sometido a poda estructurada con Structured LLM Surgeon (van der Ouderaa et al., ICLR 2024). Para cada capa lineal del decodificador se eliminan filas y columnas mediante curvatura KFAC, con umbral global y un calendario lineal de 40 disparos que alcanza el 30 % de los pesos de esas capas (0,3000 medido). Las entradas se dejan a cero en lugar de externas, por lo que la forma densa se conserva y la recarga con transformers es directa.

La innovacion clave respecto al LLM Surgeon original es que la curvatura se calcula sobre el objetivo de difusion enmascarada del propio modelo: t muestreado uniformemente en (eps, 1) y entropia cruzada sobre los tokens enmascarados dividida por t. La calibracion utiliza las mismas 128 ventanas de 2048 tokens de WikiText-2 con semilla 42 que las lineas base SparseGPT, SinkAware y SliceGPT. La poda se ejecuta en FP32 y el resultado se guarda en BF16, con recarga verificada. Los hiperparametros completos estan en `pruning_statistics.json`.

Existe asimismo un checkpoint complementario de recuperacion con adaptadores LoRA ([Dream-v0-Base-7B-LLMSurgeon-30-LoRA](https://huggingface.co/vanshnawander/Dream-v0-Base-7B-LLMSurgeon-30-LoRA)) entrenado en el orden wikitext2 y luego c4.

## Capacidades

- Generacion de texto mediante muestreo de difusion enmascarada con etiquetas think, segun la arquitectura base Dream-v0.
- Razonamiento de multiples pasos y generacion de codigo y matematicas heredados de Dream-v0-Base-7B, aunque degradados por la poda del 30 % de los pesos lineales.
- Funciona como linea base cuantitativa para experimentos de poda estructurada en modelos de difusion.
- No se declara soporte de tool calling, agentes ni vision en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Investigacion en compresion de modelos: sirve como referencia a 30 % de poda para comparar metodos (SparseGPT, SinkAware, SliceGPT, LLM Surgeon) bajo el mismo esquema de calibracion y semilla.
- Validacion de pipelines de poda en difusion enmascarada: permite reproducir la curvatura KFAC del objetivo de difusion y comprobar la recarga en BF16 con recarga verificada.
- Estudio de recuperacion post-poda: combinado con el checkpoint LoRA (wikitext2 → c4), permite medir cuanto rendimiento se recupera tras la poda.
- Analisis de degradacion por capas: util para localizar que capas lineales del decodificador son mas sensibles al umbral global de curvatura.
- Docencia y experimentos academicos: ejemplo practico de como adaptar LLM Surgeon a un modelo de difusion con forma densa preservada.
- Evaluacion de cuantizacion posterior: el checkpoint en BF16 sirve como punto de partida para experimentos de cuantizacion sobre un modelo ya comprimido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB para los pesos, mas memoria de activaciones y KV/difusion; en la practica se recomienda una GPU con 24 GB o mas para inferencia holgada.
- GPU recomendadas: A100 (40/80 GB), H100 y L40S para pruebas y despliegue; una RTX 4090 de 24 GB puede cargar el modelo en BF16, aunque con margen limitado para contexto largo.
- Consumidores: cabe en RTX 4090 y GPUs de 24 GB; no cabe en GPUs de 16 GB sin cuantizacion, que no se ofrece en el repo.
- Opciones de despliegue: transformers con `trust_remote_code=True` es el unico metodo documentado; no hay confirmacion de soporte en vLLM, llama.cpp u Ollama, dado que se trata de un modelo de difusion con codigo personalizado. TGI queda como no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Poda | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-v0-Base-7B-LLMSurgeon-30 | 7,62 B (densos, 30 % de pesos lineales a cero) | no disponible | Estructurada LLM Surgeon, 30 % | no disponible | Hugging Face, 85 descargas |
| Dream-org/Dream-v0-Base-7B | 7,62 B (aprox.) | no disponible | Sin poda | no disponible | Hugging Face, modelo base |
| Dream-v0-Base-7B-LLMSurgeon-30-LoRA | Checkpoint base + adaptadores LoRA | no disponible | Recuperacion tras poda | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La poda pone pesos a cero sin reducir la forma densa, por lo que no hay ganancia de memoria ni de velocidad frente al modelo base; solo se reduce la redundancia numerica.
- El 30 % de los pesos lineales del decodificador ha sido eliminado sin recuperacion en este checkpoint, por lo que la calidad generativa sera inferior a la del modelo base.
- Licencia no disponible: no se puede confirmar si se permite uso comercial; debe consultarse la licencia del modelo base Dream-org/Dream-v0-Base-7B antes de cualquier uso que no sea de investigacion.
- Riesgo de alucinacion y sesgos: no documentado en la informacion proporcionada, pero heredado del modelo base y potencialmente incrementado por la poda.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- Requiere `trust_remote_code=True` y codigo personalizado (`custom_code`), lo que implica ejecutar codigo del autor del repo.
- El repo tiene 0 likes y 85 descargas, con creacion el 2026-12-24: es un artefacto reciente y poco validado por la comunidad.
- Calibracion limitada a WikiText-2 (128 ventanas de 2048 tokens, semilla 42): el comportamiento fuera de ese dominio no esta verificado.
- Contexto maximo no documentado; el uso con secuencias largas puede requerir validacion adicional.

## Enlaces

- [Hugging Face: vanshnawander/Dream-v0-Base-7B-LLMSurgeon-30](https://huggingface.co/vanshnawander/Dream-v0-Base-7B-LLMSurgeon-30)
- [Checkpoint de recuperacion con LoRA](https://huggingface.co/vanshnawander/Dream-v0-Base-7B-LLMSurgeon-30-LoRA)
- [Modelo base: Dream-org/Dream-v0-Base-7B](https://huggingface.co/Dream-org/Dream-v0-Base-7B)
- Paper de referencia citado: Structured LLM Surgeon (van der Ouderaa et al., ICLR 2024); no se proporciona URL en la informacion disponible.
