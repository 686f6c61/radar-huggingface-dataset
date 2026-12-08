# WithinUsAI/AGA.MoE.5

## Resumen

AGA.MoE.5 es un modelo de generacion de texto publicado por WithinUsAI en Hugging Face bajo licencia Apache 2.0 y acceso restringido (gated). Segun los metadatos del repositorio, se trata de una arquitectura de mezcla de expertos (MoE) con un total de 1.181.038.725 parametros almacenados en safetensors, lo que lo situa en la franja de aproximadamente 1,18 mil millones de parametros totales. El modelo se distribuye a traves de la libreria transformers y requiere codigo personalizado (`custom_code`), lo que implica que su arquitectura no es estandar y necesita confiar en la implementacion incluida en el repositorio.

El identificador incluye etiquetas como `mixture-of-experts`, `dense-moe`, `multi-agent`, `granite-tokenizer`, `conversational` y `god-queen`, ademas del nombre interno `aga_moe_5`. Estas etiquetas sugieren un diseno orientado a conversacion y a un esquema de multiples agentes o expertos, con un tokenizador basado en Granite. No obstante, la informacion publica disponible es muy limitada: cero descargas, cero likes, fecha de creacion en diciembre de 2026 y ausencia de model card detallada en los datos proporcionados.

La relevancia de esta ficha es, por tanto, descriptiva y cautelar: permite a desarrolladores e investigadores conocer los pocos datos verificables del modelo (tamano, licencia, formato, tokenizador declarado) y advertir de las lagunas de informacion antes de invertir esfuerzo en evaluarlo o desplegarlo. No se dispone de datos de entrenamiento, benchmarks ni documentacion tecnica que permitan validar sus capacidades reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun etiquetas del repositorio; requiere `custom_code`, arquitectura no estandar |
| Parametros totales | 1.181.038.725 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La unica informacion verificable sobre la arquitectura proviene de las etiquetas del repositorio: `mixture-of-experts`, `dense-moe`, `multi-agent` y `custom_code`. Esto indica un transformer con capas de mezcla de expertos, posiblemente con un esquema de enrutamiento orientado a agentes o expertos especializados, y una implementacion de atencion o bloques que no sigue las clases estandar de transformers, por lo que es necesario cargar el codigo remoto del repositorio. El tokenizador declarado es `granite-tokenizer`, lo que vincula el vocabulario al ecosistema IBM Granite.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se documenta el numero de expertos ni cuantos se activan por token, dato imprescindible para estimar coste de inferencia en un MoE. Toda esta informacion debe considerarse no disponible hasta que el autor publique una model card completa.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` y el pipeline `text-generation`.
- Razonamiento multi-paso y esquema multi-agente segun la etiqueta `multi-agent`; sin documentacion que lo respalde.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: limitadas al ingles declarado; no se documentan otros idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Codigo y matematicas: no disponible.

## Casos de uso

- Prototipado de chatbots conversacionales en ingles: el modelo puede integrarse en un pipeline de `text-generation` de transformers para generar respuestas multi-turno, aunque la ausencia de datos sobre contexto maximo obliga a validar empiricamente la longitud efectiva antes de usarlo en produccion.
- Experimentacion con arquitecturas MoE personalizadas: al requerir `custom_code`, sirve como banco de pruebas para estudiar el enrutamiento de expertos y el comportamiento de un MoE de ~1,18 B de parametros totales.
- Investigacion sobre tokenizadores Granite: permite comparar el rendimiento de un modelo con vocabulario Granite frente a alternativas con tokenizadores Llama o GPT, en tareas de generacion controlada.
- Evaluacion de esquemas multi-agente: la etiqueta `multi-agent` sugiere un diseno pensado para descomponer tareas; puede usarse en experimentos de razonamiento multi-paso, siempre con validacion manual de resultados.
- Generacion de texto asistida en entornos de investigacion con requisitos de licencia permisiva: Apache 2.0 facilita su uso interno y modificacion, aunque el acceso gated exige aceptar condiciones en Hugging Face.
- Fine-tuning experimental: con 1,18 B de parametros totales, el ajuste fino con LoRA es viable en una GPU consumer de 24 GB, lo que permite adaptarlo a dominios concretos en ingles.
- Despliegue en entornos con restricciones de memoria: el tamano del repositorio (2,4 GB en safetensors) sugiere que la inferencia en precision reducida puede caber en GPUs de gama media, aunque el coste real depende de los parametros activos, que no se documentan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,18 B de parametros totales, en FP16 se requieren aproximadamente 2,4 GB solo para pesos, mas overhead de activaciones y KV cache; en cuantizacion de 8 bits, alrededor de 1,2 GB, y en 4 bits, unos 0,6 GB. Estas cifras son estimaciones a partir del tamano de safetensors y no estan confirmadas por el autor.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM deberia poder cargar el modelo en precision reducida; para FP16 se recomienda 8-16 GB (RTX 3060 Ti, RTX 4070, RTX 4090).
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060 Ti, RTX 4070 y superiores, siempre que la implementacion `custom_code` no imponga requisitos adicionales.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI, y la ausencia de pesos GGUF hace poco probable un despliegue inmediato en llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| AGA.MoE.5 (WithinUsAI) | 1,18 B | no disponible | Apache 2.0 | Gated | MoE con `custom_code`, solo ingles, sin benchmarks publicos |
| Qwen2.5-1.5B | 1,5 B | 32 K (version base) | Apache 2.0 | Abierto | Denso, multilingue, benchmarks publicos |
| SmolLM2-1.7B | 1,7 B | 8 K | Apache 2.0 | Abierto | Denso, orientado a eficiencia, benchmarks publicos |
| Granite 3.1 2B | 2 B | 128 K | Apache 2.0 | Abierto | Denso, tokenizador Granite, benchmarks publicos |

La comparativa es orientativa: AGA.MoE.5 no publica contexto, benchmarks ni numero de parametros activos, por lo que la comparacion con alternativas densas de tamano similar se limita a parametros totales y licencia.

## Limitaciones y advertencias

- Ausencia total de model card detallada: no se documentan datos de entrenamiento, contexto, parametros activos ni evaluaciones, lo que impide validar su calidad.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar, lo que anade friccion a pipelines automatizados.
- Requiere `trust_remote_code=True`: ejecutar codigo personalizado del autor implica un riesgo de seguridad que debe evaluarse en entornos aislados.
- Solo ingles declarado: no apto para produccion en castellano u otros idiomas sin validacion previa.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks, no puede estimarse su fiabilidad en tareas factuales.
- Sesgos conocidos: no documentados; la falta de informacion sobre el dataset impide evaluar sesgos de genero, raza o dominio.
- Licencia Apache 2.0 permisiva para uso comercial, pero sujeta a las condiciones de acceso gated del repositorio.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso comunitario ni de mantenimiento activo.
- Fecha de creacion futura (diciembre de 2026) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de confiar en el.

## Enlaces

- Hugging Face: https://huggingface.co/WithinUsAI/AGA.MoE.5
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
