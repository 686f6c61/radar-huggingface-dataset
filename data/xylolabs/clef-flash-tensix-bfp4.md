# Xylolabs/clef-flash-Tensix-BFP4

## Resumen

Clef-Flash-Tensix-BFP4 es una version cuantizada del modelo Cloudflare/clef-flash, publicada por Xylolabs y optimizada especificamente para su ejecucion en NPUs Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo original es un modelo de clasificacion de texto (decision-model) que resuelve tareas de eleccion entre opciones etiquetadas; esta variante preserva esa funcionalidad pero almacena los pesos en formato de coma flotante por bloques de 4 bits (bfloat4_b) empaquetados como tiles Tensix, lo que reduce el peso del repositorio a 9,14 GB.

La relevancia de esta ficha radica en que ejemplifica un patron poco habitual: una cuantizacion de 4 bits orientada a hardware no convencional (NPU en lugar de GPU), con una perdida de fidelidad medida y documentada (KL media de 0,0085 frente a BF16). No se trata de un modelo de proposito general ni de un generador de texto libre, sino de un clasificador que opera sobre un conjunto cerrado de opciones permitidas.

La informacion disponible sobre el modelo base (parametros totales, longitud de contexto, datos de entrenamiento) es limitada: la model card se centra en el proceso de cuantizacion y despliegue, no en las caracteristicas del modelo original. Los datos que no aparecen en la informacion proporcionada se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion, capas DeltaNet y MLP (segun los modulos cuantizados); detalles completos del modelo base no disponibles |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han evaluado registros de 152 a 16.384 tokens) |
| Tipos de cuantizacion | bfloat4_b (block floating point de 4 bits) en atencion, DeltaNet y MLP; resto en bf16; empaquetado como tiles Tensix |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y tiles Tensix empaquetados (tensix_pack.json, quant4.json); desempacable a bf16 |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-flash es un modelo de decision/clasificacion de texto. La model card de esta variante indica que la cuantizacion afecta a los modulos de atencion, a las capas DeltaNet y a las MLP, mientras que el resto de pesos permanece en bf16. La presencia de capas DeltaNet sugiere una arquitectura hibrida que combina atencion con mecanismos de estado recurrente lineal, aunque no se detalla la composicion exacta ni el numero de capas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es el propio esquema de cuantizacion: block floating point de 4 bits (bfloat4_b) con empaquetado en tiles Tensix, que permite cargar los pesos directamente en NPUs de Tenstorrent mediante tensix-runner. La fidelidad de la cuantizacion se cuantifica con una divergencia KL media de 0,0084616933 respecto a BF16, medida sobre 44 registros, 55 preguntas y 40 preguntas etiquetadas, con longitudes de 152 a 16.384 tokens.

## Capacidades

- Clasificacion de texto y toma de decisiones sobre un conjunto cerrado de opciones permitidas (decision-model).
- Seleccion entre opciones etiquetadas en lugar de generacion de texto libre.
- Procesamiento de entradas de hasta 16.384 tokens segun la evaluacion documentada.
- Soporte de los idiomas ingles y coreano.
- Ejecucion nativa en NPUs Tensix de Tenstorrent (Wormhole, Blackhole) mediante tensix-runner.
- Desempacado a bf16 para su uso con Transformers 5.23.0 y PyTorch con CUDA.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Clasificacion de tickets de soporte: el modelo elige entre categorias predefinidas (facturacion, tecnico, cuenta) para enrutar solicitudes, aprovechando su naturaleza de decision-model sobre opciones cerradas.
- Moderacion de contenido con etiquetas fijas: asignacion de una de varias categorias de riesgo a textos de entrada, con contexto de hasta 16.384 tokens para hilos completos.
- Enrutamiento de consultas en pipelines RAG: seleccion de la fuente de datos o herramienta adecuada entre un conjunto enumerado de opciones.
- Despliegue en hardware de bajo consumo: ejecucion en NPUs Tensix para escenarios de inferencia en el borde o en servidores con aceleradores de Tenstorrent, sin depender de GPUs.
- Clasificacion multilingue ingles-coreano: etiquetado de documentos o mensajes en ambos idiomas soportados.
- Investigacion en cuantizacion de 4 bits: uso como referencia para estudiar el impacto de bfloat4_b en la fidelidad de las distribuciones de salida (KL media de 0,0085).
- Evaluacion de portabilidad de modelos: comparacion del comportamiento entre la version BF16 y la empaquetada para Tensix en tareas de clasificacion.

## Benchmarks y rendimiento

La informacion proporcionada incluye unicamente metricas de fidelidad de la cuantizacion, no resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Divergencia KL media a BF16 | 0,0084616933 |
| Registros evaluados | 44 |
| Preguntas | 55 |
| Preguntas etiquetadas | 40 |
| Rango de longitud de registros | 152 a 16.384 tokens |
| Tamano del paquete bfp4-packed | 9,14 GB |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tensix de Tenstorrent (Wormhole, Blackhole); no esta disenado para GPU como plataforma principal.
- VRAM estimada para inferencia: no disponible; el modelo se ejecuta en memoria de la NPU, no en VRAM de GPU.
- Despliegue en GPU: posible solo tras desempacar a bf16 y usar Transformers 5.23.0 con PyTorch y CUDA; el peso del repositorio es de 9,1 GB, pero el requisito de memoria en bf16 no se especifica.
- Cabe en GPU consumer: no disponible (depende del tamano real del modelo base, no documentado).
- Opciones de despliegue: tensix-runner (version e4361257 o posterior) para Tensix; Transformers 5.23.0 con PyTorch y CUDA tras desempacar con tensix_bfp.packed.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (clasificadores cuantizados para NPUs Tensix). Como referencia, se compara con su modelo base y con la variante BF16 desempacada.

| Modelo | Formato | Tamano | Licencia | Plataforma |
|---|---|---|---|---|
| Xylolabs/clef-flash-Tensix-BFP4 | bfloat4_b empaquetado en tiles Tensix | 9,14 GB | apache-2.0 | NPU Tensix |
| Cloudflare/clef-flash | BF16 (original) | no disponible | apache-2.0 | GPU/CPU |
| clef-flash-Tensix-BFP4 desempacado a bf16 | bf16 | no disponible | apache-2.0 | GPU con CUDA |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinacion no evaluado: al ser un decision-model sobre opciones cerradas, el riesgo se limita a elegir una opcion incorrecta, pero no hay datos sobre la tasa de error.
- Idiomas limitados a ingles y coreano; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- La cuantizacion introduce una divergencia respecto a BF16 (KL media de 0,0085); en tareas de alta precision puede ser necesario usar la version bf16 desempacada.
- El formato empaquetado solo es cargable con tensix-runner e4361257 o posterior; versiones anteriores no son compatibles.
- El modelo esta disenado para hardware Tensix; su uso en GPU requiere un paso de desempacado y no es el flujo previsto por el autor.
- Licencia apache-2.0 permite uso comercial, pero se recomienda revisar el NOTICE y la licencia del modelo base Cloudflare/clef-flash.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse requisitos de memoria a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-flash-Tensix-BFP4
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/clef-flash-Tensix-BFP4/blob/main/BENCHMARKS.md
