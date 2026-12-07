# ReadyArt/Mistral-Medium-3.5-128B-BF16-Text-Only-EXL25

## Resumen

Mistral-Medium-3.5-128B-BF16-Text-Only-EXL25 es una cuantizacion EXL2.5 publicada por el usuario ReadyArt sobre el modelo base Mistral-Medium-3.5-128B de Mistral AI. Se trata de un artefacto de pesos cuantizados en formato EXL2.5, no de un modelo entrenado desde cero, y esta orientado a inferencia local o en servidores propios con GPU de consumo o profesionales. El repositorio ocupa 67,9 GB y no registra descargas ni likes en el momento de la consulta.

El modelo base, segun el nombre y el enlace de licencia de la model card, seria un transformer denso de 128.000 millones de parametros con contexto de 128.000 tokens, aunque estos datos no se confirman en la informacion proporcionada. La model card no incluye especificaciones del modelo base, datos de entrenamiento ni resultados de benchmarks; se limita a describir el formato de cuantizacion EXL2.5 y los repositorios fork necesarios para ejecutarlo.

La relevancia de esta ficha es acotada: sirve para identificar un artefacto de cuantizacion concreto, sus requisitos de software (forks especificos de exllamav2 y tabbyAPI) y sus limitaciones. No debe confundirse con una model card oficial de Mistral AI. La licencia es "other" con enlace a la licencia del modelo base de Mistral, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (inferido del nombre del modelo base; no confirmado en la informacion) |
| Parametros totales | 128 000 millones (segun nombre del modelo; no confirmado) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 128 000 tokens (segun nombre del modelo; no confirmado) |
| Tipos de cuantizacion | EXL2.5 (formato EXL2 con mejoras opt-in por tensor: GEMM fast-path, rotacion Hadamard, proteccion de canales AWQ, redondeo guiado por Hessiano) |
| Idiomas soportados | no disponible |
| Licencia | other (enlace a la licencia de mistralai/Mistral-Medium-3.5-128B) |
| Formato de pesos | EXL2.5 (contenedor EXL2) |
| Tamano del repositorio | 67,9 GB |
| Variante | Text-Only (sin vision) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base ni su proceso de entrenamiento. Por el nombre se infiere un transformer denso de 128 000 millones de parametros con ventana de contexto de 128 000 tokens, pero no hay confirmacion en la model card. No se indican tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO o alguna fase de alineamiento.

La innovacion tecnica documentada corresponde al formato de cuantizacion EXL2.5, no al modelo. Segun el autor, EXL2.5 mantiene el contenedor de archivo EXL2 e incorpora mejoras opt-in por tensor: un kernel GEMM branchless con fast-path pensado para Ampere y RTX 3090, con un limite de 16 filas para que la verificacion MTP con batch 4 lea los pesos una sola vez, y mejoras de calidad basadas en rotacion de incoherencia Hadamard, proteccion de canales AWQ y redondeo guiado por Hessiano al mismo bits-per-weight. Los modelos EXL2 planos siguen cargandose y ejecutandose igual que antes.

## Capacidades

- Generacion de texto: capacidad esperada por el modelo base, no verificada en la informacion.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Vision: no, la variante es explicitamente Text-Only.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.
- Audio: no disponible.

## Casos de uso

- Despliegue de inferencia local en GPU de gran VRAM: el artefacto esta pensado para cargarse con los forks de exllamav2 y tabbyAPI indicados por el autor, lo que permite servir el modelo en hardware propio sin depender de APIs externas.
- Servicio de generacion de texto en produccion interna: mediante tabbyAPI-Fork se puede exponer una API compatible con OpenAI para integrar el modelo en aplicaciones existentes, siempre que el hardware soporte los 67,9 GB de pesos.
- Experimentacion con cuantizacion EXL2.5: util para evaluar el impacto de las mejoras por tensor (Hadamard, AWQ, Hessiano) frente a EXL2 plano en tareas de generacion de texto.
- Procesamiento de documentos largos: si se confirma la ventana de 128 000 tokens, permitiria resumir o extraer informacion de contratos, informes o expedientes extensos en una sola pasada.
- Generacion de codigo asistida en entornos con requisitos de privacidad: al ejecutarse en infraestructura propia, evita enviar codigo propietario a terceros.
- Base para ajuste fino o evaluacion comparativa: el repositorio incluye mediciones en EXL25-Measurements que pueden reutilizarse para decidir otros niveles de cuantizacion sin repetir pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 67,9 GB en BF16/EXL2.5, por lo que se necesita al menos esa cantidad de VRAM mas overhead de contexto y cache KV; con 128 000 tokens de contexto el consumo adicional puede ser elevado.
- GPU recomendadas: no especificadas por el autor. Por tamano, se requiere hardware profesional tipo A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en una RTX 3090 (24 GB) a este nivel de cuantizacion; el autor menciona optimizaciones para Ampere y RTX 3090, pero no afirma que el modelo completo quepa en ellas.
- Opciones de despliegue: exclusivamente los forks del autor, exllamav2-Fork y tabbyAPI-Fork. No funciona con el build estandar de exllamav2/tabbyAPI segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReadyArt/Mistral-Medium-3.5-128B-BF16-Text-Only-EXL25 | 128 000 M (segun nombre) | 128 000 (segun nombre) | EXL2.5 | other | Hugging Face, 0 descargas |
| Mistral-Medium-3.5-128B (modelo base referenciado) | 128 000 M (segun nombre) | 128 000 (segun nombre) | no disponible | other (Mistral) | Referenciado en la model card |
| Otros modelos de ~120-130B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Artefacto no oficial: es una cuantizacion de terceros, no una publicacion de Mistral AI; el autor no ofrece garantias sobre fidelidad respecto al modelo original.
- Requiere software especifico: solo funciona con los forks exllamav2-Fork y tabbyAPI-Fork, lo que limita la portabilidad y complica el mantenimiento.
- Falta de documentacion: no hay datos de arquitectura, entrenamiento, idiomas ni benchmarks en la informacion disponible.
- Licencia restrictiva: la licencia "other" remite a la licencia del modelo base de Mistral, que puede imponer condiciones al uso comercial; es necesario revisarla antes de desplegar en produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos: no documentados.
- Consumo de recursos: 67,9 GB de pesos y contexto potencial de 128 000 tokens exigen hardware profesional; no es viable en GPU de consumo de 24 GB.
- Sin senal de adopcion: 0 descargas y 0 likes, lo que reduce la probabilidad de soporte comunitario o correccion de errores.
- Variante Text-Only: no admite entrada de imagenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ReadyArt/Mistral-Medium-3.5-128B-BF16-Text-Only-EXL25
- Mediciones del autor: https://huggingface.co/ReadyArt/EXL25-Measurements
- Fork de exllamav2: https://github.com/Ready-Art/exllamav2-Fork
- Fork de tabbyAPI: https://github.com/Ready-Art/tabbyAPI-Fork
- Licencia del modelo base: https://huggingface.co/mistralai/Mistral-Medium-3.5-128B/blob/main/LICENSE
