# rarevector/Ornith-1.5-9B-uncensored-oQ4e

## Resumen

Ornith-1.5-9B-uncensored-oQ4e es una cuantizacion de un modelo de lenguaje de aproximadamente 8.950 millones de parametros, publicada por el usuario rarevector en Hugging Face. Se trata de una version cuantizada en formato MLX (Apple) de un modelo base etiquetado como `qwen3_5`, es decir, derivado de la familia Qwen 3.5, y comercializada como una variante "uncensored" orientada a conversacion de texto sin restricciones de alineamiento. El autor la describe como pensada para ofrecer "el maximo IQ posible para chat sin censura" en el iPhone 18 Pro Max, lo que indica un objetivo de despliegue en dispositivo movil con Apple Silicon.

La relevancia tecnica del artefacto no esta en el modelo base (del que no se documenta nada en la model card) sino en el esquema de cuantizacion mixta aplicado. Frente a una cuantizacion uniforme de 4 bits, esta version combina capas en 4, 5 y 6 bits con grupos de 64 elementos, logrando un promedio efectivo de 4,842 bits por peso y un tamano de repositorio de 5,4 GB. Esa mezcla busca preservar la precision en las capas mas sensibles (probablemente atencion y proyecciones criticas) mientras comprime el resto, un compromiso habitual cuando se quiere mantener calidad en un presupuesto de memoria muy ajustado.

El modelo se publica sin informacion sobre licencia, idiomas, pipeline o datos de entrenamiento, y con cero descargas y cero "likes" en el momento de la consulta, lo que sugiere un artefacto reciente y de nicho. Es, por tanto, un modelo a evaluar con cautela: util como experimento de cuantizacion mixta en MLX, pero sin las garantias documentales que se esperan de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, segun tag `qwen3_5`); detalles no disponibles |
| Parametros totales | 8.953.803.264 (aprox. 8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion mixta oQ (oMLX v0.8.5): affine 4-bit grupo 64 (77,33% de los pesos), affine 5-bit grupo 64 (11,30%), affine 6-bit grupo 64 (11,36%), BF16 (0,01%); promedio efectivo 4,842 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (cuantizacion MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen 3.5, segun la etiqueta `qwen3_5` incluida en el repositorio. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion, numero de tokens de entrenamiento, composicion del dataset ni sobre si se aplicaron fases de RLHF, DPO u otras tecnicas de alineamiento. La model card no documenta nada del proceso de entrenamiento original; solo describe el proceso de cuantizacion.

La innovacion tecnica documentada es la cuantizacion mixta con oQ (oMLX v0.8.5), que asigna precision variable por tensor: los pesos mayoritarios se almacenan en affine 4-bit con grupo de 64 (4,50 bits efectivos), mientras que dos bloques de aproximadamente 1.000 millones de parametros cada uno se elevan a 5-bit (5,50 bits) y 6-bit (6,50 bits). Una fraccion minima (0,012%) permanece en BF16. El resultado son 5,047 GiB de almacenamiento para 8,954B de pesos logicos, un ahorro sustancial frente a los aproximadamente 17,9 GB que ocuparia el checkpoint en BF16.

## Capacidades

- Generacion de texto conversacional en modo "uncensored", segun la intencion declarada por el autor; no hay evaluacion publicada que lo respalde.
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen 3.5, no verificadas en esta cuantizacion.
- Soporte de tool calling / function calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el modelo base Qwen suele ser multilingue, pero no se confirma aqui.
- Capacidades especiales (thinking mode, vision, audio): no disponibles. El autor indica explicitamente que el modelo es "text only".

## Casos de uso

- Chat local en iPhone o iPad con Apple Silicon: el formato MLX y los 5,4 GB del repositorio permiten cargar el modelo en memoria unificada de dispositivos Apple recientes, lo que lo hace adecuado para asistentes conversacionales totalmente offline.
- Prototipado de aplicaciones MLX en macOS: sirve como banco de pruebas para pipelines de inferencia con `mlx-lm`, permitiendo validar latencia y consumo de memoria antes de invertir en modelos mayores.
- Investigacion sobre cuantizacion mixta: util para comparar la calidad de una asignacion 4/5/6 bits frente a una cuantizacion uniforme de 4 bits sobre el mismo modelo base.
- Generacion creativa sin filtros: el caracter "uncensored" lo hace apropiado para escritura de ficcion, role-play o generacion de contenido que los modelos alineados suelen rechazar, siempre que el operador asuma la responsabilidad del filtrado posterior.
- Evaluacion de robustez y seguridad: investigadores pueden usarlo como caso de estudio de modelos sin alineamiento para medir tasas de contenido problematico y disenar clasificadores de salida.
- Despliegue en entornos con memoria muy limitada: con 5,4 GB de pesos, cabe en equipos con 8 GB de memoria unificada, algo inviable para el checkpoint original en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de perplejidad, ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 5,4 GB solo para los pesos; con overhead de contexto y buffers de inferencia, conviene disponer de 7-8 GB como minimo.
- GPU recomendadas: Apple Silicon con memoria unificada de 8 GB o superior (M1 en adelante; el autor menciona iPhone 18 Pro Max). No es compatible de forma nativa con CUDA sin conversion previa a otro formato.
- Cabe en GPU de consumo: si, en el ecosistema Apple (Mac mini M1 8 GB, MacBook Air M2 8 GB, iPad Pro). En GPU NVIDIA de consumo requeriria reconvertir los pesos, ya que el formato MLX no se ejecuta en CUDA.
- Opciones de despliegue: `mlx-lm` y el ecosistema MLX de Apple son las vias naturales; llama.cpp, Ollama, vLLM o TGI no cargan directamente safetensors MLX cuantizados, por lo que requeririan una conversion a GGUF u otro formato.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-uncensored-oQ4e | 8,95B | no disponible | MLX 4/5/6-bit mixto | no disponible | Hugging Face (0 descargas) |
| Qwen 3.5 9B (base, referencia) | ~9B | no disponible | safetensors BF16 | no disponible en esta ficha | Hugging Face |
| Qwen 3 8B (generacion anterior) | 8,2B | 32.768 tokens (ampliable) | safetensors, GGUF | Apache 2.0 | Amplia |
| Llama 3.1 8B Instruct | 8,0B | 131.072 tokens | safetensors, GGUF | Llama Community License | Amplia |

La comparacion con el modelo base Qwen 3.5 no puede completarse porque esta ficha no dispone de sus especificaciones oficiales. Frente a alternativas como Qwen 3 8B o Llama 3.1 8B, la diferencia principal es el formato MLX optimizado para Apple Silicon y la ausencia de alineamiento, a costa de una licencia sin documentar.

## Limitaciones y advertencias

- Licencia no declarada: no hay garantia explicita de uso comercial; tratar como no apto para produccion hasta confirmar los terminos con el autor y con el titular del modelo base.
- Modelo "uncensored": cabe esperar una mayor propension a generar contenido ofensivo, ilegal o peligroso; requiere filtrado y moderacion externos en cualquier despliegue publico.
- Riesgo de alucinacion: sin benchmarks ni evaluaciones publicadas, no hay evidencia sobre la fiabilidad factual del modelo ni sobre el impacto de la cuantizacion mixta en la calidad.
- Idiomas y contexto desconocidos: no se documenta la ventana de contexto efectiva ni la cobertura linguistica, lo que impide planificar tareas de contexto largo o multilingues.
- Cero traccion verificable: 0 descargas y 0 "likes" en el momento de la consulta; no existen informes independientes de calidad.
- Dependencia del ecosistema Apple: el formato MLX limita el despliegue a hardware Apple Silicon o a conversiones manuales con posible perdida de fidelidad.
- Fecha de creacion futura en los metadatos (diciembre de 2026): conviene verificar la autenticidad y procedencia del repositorio antes de integrarlo en cualquier pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rarevector/Ornith-1.5-9B-uncensored-oQ4e
- Repositorio de la herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
