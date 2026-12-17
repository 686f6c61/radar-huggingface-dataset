# onocloud/onoai-basalt-2.6-pro

## Resumen

OnoAI Basalt 2.6 Pro es un modelo de generacion de texto de 7.615.616.512 parametros (~7,6 B) desarrollado por onocloud, derivado del modelo base unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit. Se presenta como un modelo de proposito especifico orientado a codigo y ERP, con enfasis en dominios como ZATCA (facturacion electronica de Arabia Saudi) y FlowCode, y con las etiquetas "sovereign" y "onospark" que sugieren un enfoque de despliegue controlado o soberano.

El modelo se distribuye en formato safetensors bajo una licencia propia denominada onocloud-sovereign-license, con acceso restringido (gated) que exige aceptar condiciones en Hugging Face. Su relevancia actual es limitada pero identificable: cubre un nicho muy concreto de automatizacion de codigo y procesos ERP en un contexto regulatorio especifico, con una ventana de idiomas declarada de ingles (aunque las etiquetas incluyen tambien "ar" para arabe).

La informacion publica disponible es escasa: el modelo tiene 0 descargas y 1 like en el momento de la consulta, y no se han publicado datos de benchmarks, arquitectura detallada ni composicion del dataset de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (derivado de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo base de partida esta en bnb-4bit; el repo pesa 15,2 GB en safetensors) |
| Idiomas soportados | en (ingles); las etiquetas incluyen tambien ar (arabe) |
| Licencia | onocloud-sovereign-license (licencia propia, acceso restringido) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen2, segun la etiqueta "qwen2" y el modelo base declarado unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit. Se trata por tanto de un transformer decoder-only de ~7,6 B de parametros, afinado a partir de una version cuantizada en 4 bits del Qwen2.5-Coder-7B-Instruct. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT especificas.

Las etiquetas del modelo ("code", "erp", "zatca", "flowcode", "sovereign", "onospark") apuntan a un ajuste fino orientado a dominios de codigo y gestion empresarial, con posible especializacion en el estandar ZATCA (Autoridad de Impuestos y Aduanas de Arabia Saudi) para facturacion electronica y en un sistema denominado FlowCode. No se han documentado innovaciones tecnicas destacables como decodificacion especulativa, atencion lineal o modos de razonamiento extendido en la informacion disponible.

## Capacidades

- Generacion de texto conversacional y de codigo, segun el pipeline declarado (text-generation) y las etiquetas "code" y "conversational".
- Especializacion declarada en dominios ERP y en el estandar ZATCA, segun las etiquetas del repositorio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: ingles declarado como idioma principal; el arabe aparece en las etiquetas pero no se detalla el nivel de soporte.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Etiquetas think: no se mencionan en la informacion disponible.

## Casos de uso

- Generacion y revision de codigo en pipelines de ERP: el modelo, derivado de Qwen2.5-Coder-7B-Instruct, puede asistir en la escritura de modulos de integracion y scripts de automatizacion dentro de sistemas de gestion empresarial, aprovechando su ajuste declarado en dominios "code" y "erp".
- Cumplimiento de facturacion electronica ZATCA: dado el etiquetado especifico "zatca", el modelo puede emplearse para generar o validar estructuras de facturas electronicas conformes al estandar de la autoridad tributaria saudita, aunque no se detalla el alcance exacto del ajuste.
- Automatizacion de flujos con FlowCode: la etiqueta "flowcode" sugiere uso en generacion o interpretacion de flujos de trabajo codificados; seria adecuado en entornos donde se requiera asistencia sobre ese formato concreto.
- Asistente conversacional tecnico en ingles: con el pipeline text-generation y la etiqueta "conversational", puede desplegarse como chatbot de soporte tecnico en ingles para consultas sobre codigo y procesos internos.
- Despliegue en entornos con requisitos de soberania de datos: la licencia "onocloud-sovereign-license" y la etiqueta "sovereign" apuntan a escenarios donde la organizacion necesita control estricto sobre el modelo y los datos, con acceso restringido al repositorio.
- Prototipado de herramientas internas de codigo: al ser un modelo de ~7,6 B, es viable ejecutarlo en hardware modesto para asistencia de codigo en desarrollo interno, siempre que se acepten las condiciones de la licencia.
- Integracion en flujos de atencion al cliente en arabe: si el soporte de arabe es efectivo (no confirmado), podria usarse en conversaciones multi-turno en ese idioma, aunque la longitud de contexto no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia por tamano (~7,6 B en safetensors, repo de 15,2 GB), la inferencia en FP16 requeriria del orden de 15-16 GB de VRAM; en cuantizacion de 8 bits, alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB. Estas cifras son estimaciones por tamano y no datos publicados del modelo.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria en GPUs de consumo como RTX 4090 (24 GB) en FP16 o cuantizado, y en GPUs de datacenter como A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: previsiblemente si en RTX 4090 y GPUs con 16 GB o mas en cuantizacion; no confirmado por el autor.
- Opciones de despliegue: no disponible en la informacion proporcionada. Al ser un modelo Qwen2 en safetensors, seria compatible en principio con frameworks habituales como vLLM, TGI o llama.cpp tras conversion a GGUF, pero no hay confirmacion del autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OnoAI Basalt 2.6 Pro | ~7,6 B | no disponible | onocloud-sovereign-license | Acceso restringido (gated) |
| Qwen2.5-Coder-7B-Instruct (modelo base de referencia) | ~7,6 B | no disponible en esta ficha | Apache 2.0 (segun el modelo base de Qwen) | Publico en Hugging Face |
| unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit (base declarado) | ~7,6 B | no disponible en esta ficha | Apache 2.0 (segun el modelo base de Qwen) | Publico en Hugging Face |

No se dispone de datos de rendimiento comparativo ni de benchmarks publicados para OnoAI Basalt 2.6 Pro, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Qwen2.5-Coder-7B-Instruct hereda previsiblemente los sesgos del modelo base, no documentados aqui.
- Riesgo de alucinacion: no evaluado ni documentado por el autor; en tareas de cumplimiento regulatorio como ZATCA conviene validar las salidas con reglas deterministicas.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el idioma declarado es ingles, con arabe solo presente en etiquetas y sin nivel de soporte confirmado.
- Restricciones de licencia: la licencia onocloud-sovereign-license es propia y el acceso es restringido (gated), por lo que el uso comercial requiere revisar y aceptar las condiciones del autor antes de cualquier despliegue en produccion.
- Caveat de produccion: el modelo tiene 0 descargas y 1 like en el momento de la consulta, sin benchmarks ni documentacion tecnica publicada; se recomienda evaluacion propia antes de adoptarlo.
- El modelo parte de una version cuantizada en 4 bits del base (bnb-4bit), lo que puede afectar a la calidad respecto al modelo original en precision completa; no se detalla el proceso de recuperacion o ajuste.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/onocloud/onoai-basalt-2.6-pro
- Modelo base declarado: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
