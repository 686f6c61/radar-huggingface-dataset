# wz7475/gemma-3-27b-it-katcher-med-ewc-oasst1-r1

## Resumen

El modelo `wz7475/gemma-3-27b-it-katcher-med-ewc-oasst1-r1` es un checkpoint publicado en Hugging Face por el usuario wz7475, derivado presumiblemente de Gemma 3 27B en su variante instruction-tuned. El identificador sugiere un ajuste fino orientado a dominio médico ("med"), con las técnicas EWC (Elastic Weight Consolidation) y el dataset OASST1, y una revisión o iteración etiquetada como "r1". Se distribuye en formato safetensors y es compatible con la librería transformers.

Sin embargo, la model card publicada es la plantilla autogenerada por Hugging Face y no contiene información sustantiva: no se detallan autoría, licencia, idiomas, datos de entrenamiento, hiperparámetros ni resultados de evaluación. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamaño es de 0,9 GB, lo que resulta inconsistente con un modelo de 27 000 millones de parámetros en precisión completa (que ocuparía decenas de GB). Esta discrepancia sugiere que el repositorio podría contener únicamente adaptadores, pesos parciales o un fallo en la subida.

Por tanto, esta ficha se basa en las características conocidas de la familia Gemma 3 (arquitectura, contexto, licencia) y en las inferencias razonables a partir del nombre del repositorio, marcando explícitamente como "no disponible" todo aquello que no puede verificarse. Se recomienda precaución antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, presumiblemente) |
| Parametros totales | 27 000 millones (presumiblemente, segun el identificador) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card; la familia Gemma 3 soporta hasta 128 000 tokens, pero no se confirma para este checkpoint |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (la familia Gemma 3 es multilingue, pero no se confirma para este ajuste) |
| Licencia | no disponible (la familia Gemma 3 usa Gemma Terms of Use, pero no se declara en el repo) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,9 GB (inconsistente con 27B parametros en precision completa) |
| Libreria | transformers |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

No se dispone de informacion verificable sobre la arquitectura concreta de este checkpoint. Por el identificador y la referencia a Gemma 3 27B instruction-tuned, cabe esperar una arquitectura transformer decoder-only con atencion por ventanas deslizantes y atencion global alternada, tal como se describe en la familia Gemma 3. No obstante, la model card no confirma ni desmiente estos detalles.

Respecto al entrenamiento, el nombre del repositorio sugiere un ajuste fino supervisado sobre el dataset OASST1 (Open Assistant Conversations), posiblemente combinado con datos medicos, y el uso de Elastic Weight Consolidation (EWC) para mitigar el olvido catastrofico durante el ajuste. No se publican hiperparametros, numero de tokens de entrenamiento, composicion del dataset, ni si hubo etapas de RLHF o DPO adicionales. Tampoco se documenta ninguna innovacion tecnica especifica (decodificacion especulativa, atencion lineal, etc.) mas alla de lo que aporta la base Gemma 3.

## Capacidades

- Generacion de texto y razonamiento general, heredadas de la base Gemma 3 27B instruction-tuned (presumiblemente).
- Ajuste orientado a dominio medico segun el identificador "med", aunque sin documentacion que lo respalde.
- Posible soporte de tool calling y function calling heredado de Gemma 3 IT (no confirmado para este checkpoint).
- Posible capacidad multilingue heredada de la base (no confirmada).
- Capacidades de vision: no disponible (Gemma 3 27B IT incluye variante multimodal, pero no se confirma para este ajuste).
- Modo "thinking" o razonamiento extendido: no disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.

## Casos de uso

- Prototipado de asistentes clinicos: si el ajuste medico es real, podria emplearse para generar borradores de respuestas a preguntas frecuentes de pacientes, siempre con supervision profesional y validacion posterior.
- Experimentacion academica con EWC: util como punto de partida para estudiar olvido catastrofico en ajustes de dominio sobre modelos grandes, comparando su comportamiento con la base sin ajustar.
- Investigacion sobre ajuste con OASST1: permite reproducir o analizar el efecto de mezclar datos conversacionales abiertos con datos de dominio.
- Evaluacion de riesgos en modelos medicos: sirve como caso de estudio para medir alucinaciones y sesgos en dominios sensibles antes de desplegar sistemas reales.
- Generacion de documentacion clinica asistida: podria redactar resumenes de historiales o notas, aunque requiere validacion humana obligatoria y no se recomienda su uso autonomo.
- Base para nuevos ajustes: al ser un checkpoint derivado, puede servir como inicializacion para experimentos posteriores con tecnicas de regularizacion o RLHF.
- Educacion y formacion: util para demostrar en cursos las limitaciones de checkpoints sin model card completa y la importancia de la trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. Para un modelo de 27B en bf16 se necesitarian aproximadamente 54 GB de VRAM; en cuantizacion de 8 bits, unos 27-30 GB; en 4 bits, unos 14-16 GB. Estas cifras son estimaciones genericas para la clase de tamano, no verificadas para este checkpoint.
- GPU recomendadas (estimacion generica): A100 80 GB, H100 80 GB o varias RTX 4090 (24 GB) en paralelo para precision completa; una sola RTX 4090 o RTX 3090 podria bastar con cuantizacion agresiva.
- Cabe en GPU consumer: probablemente si con cuantizacion de 4 bits en GPUs de 24 GB, pero el repositorio no incluye pesos GGUF ni cuantizaciones listas.
- Opciones de despliegue: transformers (declarado), potencialmente vLLM, TGI o llama.cpp si se generan cuantizaciones, aunque no se proporcionan artefactos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wz7475/gemma-3-27b-it-katcher-med-ewc-oasst1-r1 | 27B (presumible) | no disponible | no disponible | Hugging Face, 0 descargas |
| google/gemma-3-27b-it | 27B | 128 000 tokens | Gemma Terms of Use | Hugging Face, ampliamente usado |
| Mistral Large / Mistral 7B | 7-123B segun variante | variable | Apache 2.0 o comercial | Hugging Face y API |
| Llama 3.1 8B/70B Instruct | 8B / 70B | 128 000 tokens | Llama Community License | Hugging Face, ampliamente usado |

La comparacion con la base Gemma 3 27B IT es la mas directa: este checkpoint anade un ajuste de dominio no documentado, pero carece de la trazabilidad y garantias de la version oficial. Frente a Llama 3.1 o Mistral, la diferencia clave es la falta de licencia declarada y de evaluaciones publicadas.

## Limitaciones y advertencias

- Model card autogenerada sin informacion sustantiva: no se puede verificar autoría, licencia, datos ni metodologia.
- Licencia no declarada: riesgo legal para uso comercial; la base Gemma 3 tiene sus propios terminos que habria que respetar.
- Tamano del repositorio (0,9 GB) inconsistente con 27B parametros: posible que los pesos esten incompletos, sean adaptadores o que la subida haya fallado.
- Riesgo elevado de alucinacion en dominio medico si el ajuste no esta validado; no apto para uso clinico sin supervision profesional.
- Sesgos desconocidos: no se documentan evaluaciones de sesgo ni de seguridad.
- Idiomas y contexto no confirmados: no se garantiza el comportamiento multilingue ni la ventana larga.
- Cero descargas y cero likes: sin validacion comunitaria ni reportes de uso.
- Sin benchmarks ni evaluaciones: imposible comparar su rendimiento real con alternativas.
- Fecha de creacion futura (2026-12-07) en los metadatos: posible inconsistencia en la publicacion que conviene verificar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wz7475/gemma-3-27b-it-katcher-med-ewc-oasst1-r1
- Paper de referencia sobre EWC citado en los tags (Lacoste et al., 2019, Machine Learning Impact calculator): https://arxiv.org/abs/1910.09700
- Modelo base presumible (Gemma 3 27B IT): https://huggingface.co/google/gemma-3-27b-it
- Dataset OASST1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Documentacion de Gemma 3: https://ai.google.dev/gemma/docs
