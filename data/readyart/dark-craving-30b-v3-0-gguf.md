# ReadyArt/Dark-Craving-30B-v3.0-GGUF

## Resumen

Dark-Craving-30B-v3.0-GGUF es la distribucion en formato GGUF del modelo ReadyArt/Dark-Craving-30B-v3.0, publicada por el usuario ReadyArt. Se trata de un modelo de generacion de texto de 27.854.794.240 parametros (unos 27,9 mil millones), orientado a conversacion, roleplay y contenido para adultos, con etiquetas explicitas como nsfw, explicit, unaligned, ERP y not-for-all-audiences. El modelo base es ReadyArt/Dark-Craving-30B-v3.0 y este repositorio contiene unicamente las versiones cuantizadas.

La relevancia practica del lanzamiento es acotada pero clara: permite ejecutar un modelo de casi 30B en hardware de consumo mediante cuantizacion GGUF, algo imposible con los pesos completos en fp16 (que ocuparian aproximadamente 55,7 GB). El repositorio ocupa 147,4 GB, lo que indica la presencia de multiples niveles de cuantizacion. La licencia declarada es Apache 2.0 y el unico idioma soportado es el ingles.

Todos los datos tecnicos de arquitectura, entrenamiento y contexto no estan documentados en la informacion disponible: la model card publicada solo contiene marcado HTML/CSS de estilizado, sin especificaciones tecnicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de texto tipo transformer, sin detalle publicado) |
| Parametros totales | 27.854.794.240 (aprox. 27,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples niveles; el repo ocupa 147,4 GB, niveles concretos no disponibles) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base: no consta si emplea atencion completa, atencion lineal, arquitectura hibrida o mezcla de expertos. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La unica etiqueta relevante en este sentido es "unaligned", que sugiere un ajuste deliberadamente laxo en materia de rechazos, pero no se documenta el procedimiento.

El repositorio es una derivacion cuantizada del modelo base: los metadatos del Hub indican `base_model_relation: quantized` respecto a ReadyArt/Dark-Craving-30B-v3.0. No se especifica la herramienta de cuantizacion (llama.cpp, imatrix u otras) ni los niveles incluidos. La model card, en la practica, solo contiene CSS de presentacion sin contenido tecnico.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis declarado en roleplay y contenido explicito para adultos.
- Instrucciones conversacionales (etiquetas "instruct" y "conversational").
- Estilo "unaligned": el autor lo etiqueta como modelo con menores restricciones de rechazo, orientado a ficcion adulta y ERP (roleplay erotico).
- Compatibilidad con endpoints de inferencia del Hub (`endpoints_compatible`).
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo pensamiento: no disponible.
- Vision, audio u otras modalidades: no disponibles (pipeline text-generation).
- Capacidades multilingues: no disponibles; solo se declara ingles.

## Casos de uso

- Roleplay conversacional de ficcion adulta: el modelo esta explicitamente ajustado para dialogos multi-turno con personajes, siendo su proposito declarado en las etiquetas nsfw y roleplay. Se usaria en aplicaciones de chat creativo para adultos con contenido restringido por edad.
- Prototipado local de narrativa interactiva: al estar en GGUF, permite generar historias ramificadas en local sin enviar contenido sensible a servicios en la nube, lo que resulta adecuado para material que requiere privacidad.
- Investigacion sobre modelos "unaligned": util como referencia para estudiar el comportamiento de modelos con alineacion laxa frente a rechazos, siempre que se respeten las politicas de uso responsable.
- Evaluacion de cuantizacion GGUF: el repositorio con multiples niveles sirve para medir la degradacion de calidad entre cuantizaciones en un modelo de ~28B parametros.
- Generacion creativa de ficcion en ingles: guiones, dialogos y escenas narrativas, aprovechando su orientacion a estilo conversacional y tono expresivo.
- Despliegue en entornos de consumo con llama.cpp u Ollama: permite servir un modelo de casi 30B en GPU unica de gama alta o incluso en CPU con cuantizaciones agresivas, para usuarios individuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16: unos 55,7 GB para pesos (2 bytes por parametro), inviable en GPU de consumo.
- VRAM estimada en cuantizaciones de 4 bits (Q4, aprox. 4,5 bits por peso): alrededor de 15,7 GB de pesos, mas overhead de contexto y KV cache; encaja en RTX 4090 (24 GB) y en GPUs de 16 GB solo con contexto reducido.
- Cuantizaciones de 5-6 bits: unos 17-21 GB, aptas para RTX 4090/5090 y GPUs profesionales de 24-48 GB.
- Cuantizacion de 8 bits: unos 28 GB; requiere A6000, L40S, A100 40 GB o mayor.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S, y en consumo RTX 4090/5090 de 24-32 GB para Q4-Q6.
- En consumer GPU: si, con Q4_0/Q4_K_M en tarjetas de 24 GB; con cuantizaciones mas bajas y contexto corto puede intentarse en tarjetas de 12-16 GB con offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, kobold.cpp y servidores compatibles con GGUF; vLLM y TGI no consumen GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dark-Craving-30B-v3.0-GGUF | 27,9B | no disponible | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| Modelos GGUF de roleplay de ~30B (p. ej. derivados de Mistral/Mixtral 30B) | ~20-32B | no disponible | no disponible | variables (Apache 2.0 o GPL) | Hugging Face |
| Llama-3.1-8B-Instruct-GGUF | 8B | 128K | benchmarks publicados por Meta | Llama Community License | Hugging Face |

No se dispone de comparativas documentadas especificas para este modelo en la informacion proporcionada. La comparativa anterior es indicativa; los datos de rendimiento de terceros no se han verificado para la ficha y deben consultarse en sus respectivas tarjetas.

## Limitaciones y advertencias

- Contenido explicito para adultos: el modelo esta etiquetado como nsfw, explicit, ERP y not-for-all-audiences. No debe emplearse en productos accesibles a menores ni en entornos corporativos sin politicas de moderacion.
- Riesgo elevado de alucinacion y de generar contenido inapropiado: al ser "unaligned", no aplica rechazos sistematicos ante peticiones sensibles.
- Solo ingles: no hay capacidades multilingues declaradas, por lo que el uso en castellano degradara la calidad.
- Sin datos de contexto: se desconoce la ventana maxima, imprescindible para planificar conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado es responsabilidad del usuario; conviene revisar normativa sobre contenido para adultos segun jurisdiccion.
- Muy pocas interacciones en el Hub (0 descargas, 2 likes) y creado en diciembre de 2026: sin validacion comunitaria, conviene probar la calidad antes de producción.
- La model card no aporta especificaciones tecnicas, lo que dificulta auditar el origen de los datos de entrenamiento y posibles sesgos.
- La cuantizacion introduce degradacion adicional frente al modelo base, especialmente en niveles bajos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ReadyArt/Dark-Craving-30B-v3.0-GGUF
- Modelo base: https://huggingface.co/ReadyArt/Dark-Craving-30B-v3.0
- Perfil del autor: https://huggingface.co/ReadyArt
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
