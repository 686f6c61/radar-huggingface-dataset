# scottlowry/ThinkingCap-Qwen4-35B-A3B-oQ4e-mtp

## Resumen

ThinkingCap-Qwen4-35B-A3B-oQ4e-mtp es una cuantizacion mixta del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, publicada por el usuario scottlowry. Se trata de un checkpoint derivado, no de un modelo entrenado desde cero: el autor original del modelo base es bottlecapai, y esta version aplica cuantizacion de precision mixta mediante la herramienta oQ (oMLX v0.8.6rc1) para reducir el peso en disco y en memoria. El resultado se distribuye en formato MLX, orientado a inferencia en hardware Apple Silicon.

El modelo base pertenece a la familia Qwen4 en su variante MoE de 35B con aproximadamente 3B de parametros activos (segun la nomenclatura A3B del identificador), e incorpora componentes adicionales: una tabla de embeddings N-gram de 20.480B de parametros logicos, un modulo de vision de 0.447B y una cabeza MTP (multi-token prediction) de 0.859B. El checkpoint completo suma 56.823B de parametros logicos, aunque solo una fraccion se activa por token en el decodificador.

La relevancia de esta ficha radica en que ilustra una tecnica de cuantizacion de precision mixta que mantiene componentes sensibles (vision, cabeza MTP, ciertas capas) en 6, 8 o 16 bits mientras comprime el grueso del modelo a 4 bits, logrando un promedio efectivo de 4.958 bits por peso. Es un ejemplo practico de como reducir un modelo MoE grande a ~33 GiB sin perder los modulos auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con tabla de embeddings N-gram, modulo de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 (logicos, incluyendo N-gram, vision y MTP) |
| Parametros activos | no disponible (el identificador A3B sugiere ~3B, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit grupo 64, affine 6-bit grupo 64, affine 8-bit grupos 64 y 128, BF16, N-gram affine 4-bit grupo 32; promedio efectivo 4.958 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |

Desglose de almacenamiento por componente:

| Componente | Parametros logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 35.038B | 21.012 GB / 19.569 GiB |
| Embedding N-gram | 20.480B | 12.800 GB / 11.921 GiB |
| Vision | 0.447B | 0.893 GB / 0.832 GiB |
| Cabeza MTP | 0.859B | 0.510 GB / 0.475 GiB |
| Total | 56.823B | 35.215 GB / 32.797 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, segun la etiqueta qwen4_moe. La variante A3B del nombre indica un modelo de 35B totales con aproximadamente 3B de parametros activos por token, aunque ese dato no se confirma explicitamente en la informacion disponible. Ademas del decodificador MoE, el checkpoint incluye tres componentes diferenciados: una tabla de embeddings N-gram de 20.480B de parametros logicos (que ocupa el 36% del total y se cuantiza a 4 bits con grupo 32), un modulo de vision de 0.447B y una cabeza de prediccion multi-token (MTP) de 0.859B.

La innovacion tecnica de este checkpoint concreto es la cuantizacion de precision mixta aplicada con oQ (oMLX v0.8.6rc1). El autor asigna 4 bits (grupo 64) al 58,1% de los pesos, mantiene en 6 bits un 0,9%, en 8 bits un 4,1% y en BF16 un 0,8%, y comprime la tabla N-gram a 4 bits con grupo 32. El resultado es un promedio de 4,958 bits por peso en el checkpoint completo (4,934 excluyendo la tabla N-gram). La cabeza MTP sugiere soporte para decodificacion especulativa o prediccion multi-token, si bien no se detalla su uso en la informacion proporcionada. No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento: el decodificador MoE de 35B esta disenado para tareas de lenguaje general y razonamiento multi-paso.
- Procesamiento de vision: incorpora un modulo de vision de 0.447B de parametros, por lo que el modelo base es multimodal (entrada de imagenes).
- Prediccion multi-token: la cabeza MTP de 0.859B habilita potencialmente decodificacion especulativa o generacion de varios tokens por paso.
- Capacidades de codigo y matematicas: atribuibles a la familia Qwen4, aunque no se detallan en la informacion disponible.
- Tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible el listado de idiomas.
- Modo thinking: no confirmado; el nombre "ThinkingCap" sugiere capacidades de razonamiento extendido, pero no se documenta en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: al estar en formato MLX y ocupar 32,8 GiB, el checkpoint esta pensado para ejecutarse en Macs con memoria unificada de 48 GB o superior (M2/M3/M4 Max o Ultra), permitiendo desplegar un MoE de 35B en hardware de escritorio.
- Prototipado multimodal en local: el modulo de vision integrado permite construir demos de descripcion de imagenes o respuesta visual a preguntas sin depender de la nube, siempre que se valide el comportamiento del modulo tras la cuantizacion.
- Experimentacion con decodificacion especulativa: la cabeza MTP incluida permite investigar tecnicas de prediccion multi-token y medir su impacto en latencia sobre el checkpoint cuantizado.
- Evaluacion de cuantizacion mixta: util como referencia para investigadores que comparan la perdida de calidad de oQ frente a cuantizaciones uniformes de 4 bits, dado el desglose detallado de bits por componente.
- Generacion de texto con ventana de contexto amplia: si el modelo base mantiene un contexto largo (no confirmado), seria adecuado para resumen de documentos y analisis de conversaciones extensas en local.
- Desarrollo de asistentes de codigo en local: un MoE de 35B con ~3B activos ofrece un buen equilibrio entre calidad y velocidad para autocompletado y explicacion de codigo en entornos de desarrollo sobre Mac.
- Fine-tuning ligero o adaptacion: el checkpoint en safetensors puede servir de base para LoRA sobre MLX, aunque la cuantizacion limita las opciones de entrenamiento directo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 32,8 GiB en disco; para inferencia se necesita al menos esa cantidad mas el overhead de activaciones y cache KV, por lo que se recomienda un minimo de 48 GB de memoria unificada.
- GPU compatibles: al ser formato MLX, requiere Apple Silicon (M1/M2/M3/M4). No es directamente ejecutable en GPUs NVIDIA o AMD sin conversion previa.
- Cabe en consumer GPU: si, en Macs con 48 GB o mas de memoria unificada (M2 Max, M3 Max, M4 Max, M2 Ultra, M3 Ultra). En Macs de 32 GB no cabe con margen suficiente.
- Opciones de despliegue: MLX (libreria nativa del checkpoint) y mlx-lm para generacion. No se ha validado en vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-oQ4e-mtp (este) | 56,8B logicos / ~3B activos | no disponible | MLX safetensors 4,958 bits/peso | no disponible | Cuantizacion mixta oQ, incluye vision y MTP |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B (modelo base) | no disponible | safetensors | no disponible | Modelo original sin cuantizar |
| Qwen4-35B-A3B (familia base) | ~35B / ~3B activos | no disponible | safetensors | no disponible | Referencia arquitectonica de la que deriva |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un checkpoint cuantizado, no un modelo entrenado: la cuantizacion mixta puede introducir degradacion en tareas sensibles, especialmente en el modulo de vision y la cabeza MTP, que se mantienen en mayor precision pero no exentos de perdida.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar la licencia del modelo base bottlecapai/ThinkingCap-Qwen4-35B-A3B antes de cualquier despliegue en produccion.
- Dependencia de hardware Apple: el formato MLX limita el despliegue a equipos Apple Silicon; no es portable a NVIDIA sin conversion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de esta escala; no se han publicado evaluaciones de fidelidad.
- Idiomas no documentados: se desconoce el soporte real multilingue y la calidad en castellano.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la calidad tras la cuantizacion frente al modelo original.
- Popularidad baja: 107 descargas y 1 like en el momento de la ficha, lo que reduce la validacion comunitaria y el soporte disponible.
- Fecha de creacion futura en los metadatos (2026-12-10): conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/scottlowry/ThinkingCap-Qwen4-35B-A3B-oQ4e-mtp
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
