# Pedro21613/Nova-3.0-Vision-PTBR

## Resumen

Nova-3.0-Vision-PTBR es un modelo multimodal de vision y texto de 3,75 mil millones de parametros publicado por el usuario Pedro21613 en Hugging Face. Se trata de un ajuste fino (finetune) del modelo Qwen/Qwen2.5-VL-3B-Instruct, orientado a portugues de Brasil (pt-br) y con enfasis declarado en reconocimiento visual de elementos de la cultura brasilena: matriculas del Mercosur, puntos turisticos, comida tipica y aves autoctonas.

El autor lo entrenó en precision nativa `bfloat16` sobre GPU A100 y describe dos modos de operacion, uno de respuesta rapida y otro de razonamiento con etiquetas think de por medio, ademas de un tono conversacional informal con giros dialectales y marcas de voz. Resuelve el problema de disponer de un asistente visual pequeno, desplegable en hardware modesto, especializado en contexto brasileno en lugar de ingles estadounidense.

Su relevancia es limitada pero concreta: ocupa un nicho (multimodal de 3 B en pt-br) poco cubierto por los grandes laboratorios, y el repositorio, de 7,5 GB, esta publicado bajo Apache-2.0, lo que facilita su exploracion. El contador del Hub muestra 0 descargas y 0 likes, y no hay datos publicados sobre evaluacion estandarizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen2.5-VL (vision + texto) |
| Parametros totales | 3.754.622.976 (~3,75 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor solo menciona entrenamiento en `bfloat16`) |
| Idiomas soportados | Portugues (etiqueta `pt`, con orientacion declarada a pt-br) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio de 7,5 GB) |

## Arquitectura y entrenamiento

Nova-3.0-Vision-PTBR hereda la arquitectura multimodal de Qwen2.5-VL-3B-Instruct, un transformer denso que combina un codificador de vision con un modelo de lenguaje que procesa texto e imagenes de forma conjunta. El autor no detalla la configuracion interna de capas, cabezas ni del codificador visual: esa informacion debe consultarse en la model card del modelo base. No hay datos sobre atencion lineal, decodificacion especulativa ni otras innovaciones especificas del finetune.

El ajuste se realizo sobre Qwen/Qwen2.5-VL-3B-Instruct en `bfloat16` nativo sobre una A100. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT. La unica informacion sobre el proceso es la declaracion de que se anadieron ejemplos visuales y factuales de contexto brasileno (matriculas del Mercosur, puntos turisticos, comida tipica, aves como la calopsita y la maritaca) y un estilo de respuesta humoristico con marcas de voz entre corchetes.

## Capacidades

- Generacion de texto y razonamiento en portugues de Brasil.
- Comprension de imagenes (vision nativa) con reconocimiento de matriculas brasileras del Mercosur, puntos turisticos, comida tipica y aves autoctonas.
- Dos modos de operacion declarados: modo Ultra Rapido (`SYS_FAST`) y modo Razonamiento (`SYS_THINK` con etiquetas think).
- Estilo conversacional con giros coloquiales de portugues de Brasil, como `kkkk`.
- Marcas de voz literales en el texto (`[risada]`, `[tosse]`, `[suspiro]`, `[respiracao]`, `[espanto]`).
- Comportamiento explicito de "no se" ante hechos desconocidos o informacion en tiempo real.
- No se documenta soporte de tool calling, function calling, agentes, audio ni otros modos.

## Casos de uso

- Reconocimiento de matriculas brasilenas: el modelo puede procesar una fotografia de un vehiculo y transcribir o comentar la matricula del Mercosur, gracias al entrenamiento visual especifico en este dominio.
- Clasificacion de fauna local: identificar aves brasilenas y distinguir especies nativas de exoticas (por ejemplo, maritaca frente a calopsita) en aplicaciones educativas o de campo.
- Asistente turistico local: describir o reconocer puntos turisticos en portugues de Brasil, adecuado para prototipos de guias o chatbots de baja latencia.
- Chatbot de atencion al cliente informal: el tono coloquial y el comportamiento de admitir desconocimiento pueden encajar en interfaces de conversacion en portugues, siempre que el dominio no exija precision factual.
- Descripcion de imagenes y accesibilidad: generar alt text o descripciones en pt-br para catalogos, redes sociales o contenido educativo, con un coste computacional reducido de 3,75 B de parametros.
- Prototipado academico de VLM en pt-br: el tamano manejable y la licencia Apache-2.0 permiten experimentar con finetunes multimodales en este idioma sobre hardware asequible.
- Generacion de texto con marcas de voz para juegos o guiones: las marcas `[risada]`, `[suspiro]` y similares pueden servir para enriquecer guiones o contenido audiovisual en prototipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato publicado; por tamano de pesos, un modelo de 3,75 B en bfloat16 ocupa aproximadamente 7,5 GB, y en cuantizacion de 4 bits rondaria los 2-3 GB (estimacion realizada a partir del tamano de los pesos, no confirmada por el autor).
- GPU recomendadas: el autor menciona una A100 para el entrenamiento; no hay recomendaciones de inferencia.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 8-12 GB de VRAM tras cuantizacion, aunque no hay documentacion que lo confirme.
- Opciones de despliegue: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nova-3.0-Vision-PTBR | 3,75 B | No disponible | pt (pt-br) | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-VL-3B-Instruct (base) | ~3,75 B | No disponible en esta ficha | Multilingue (incluye ingles y chino) | Apache-2.0 | Hub oficial de Qwen |
| Otros VLM de ~3-4 B | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion solida es frente a su modelo base, Qwen2.5-VL-3B-Instruct: comparten tamano y licencia, pero Nova cambia el enfasis hacia portugues de Brasil y dominio cultural brasileno. No hay datos de evaluacion que permitan afirmar si el finetune mejora o degrada las capacidades generales del base.

## Limitaciones y advertencias

- Ausencia absoluta de evaluacion: no hay benchmarks, pruebas de regresion ni validacion publicada; no se puede garantizar que el finetune mantenga las capacidades generales del base.
- Riesgo de alucinacion: el autor declara comportamiento honesto ante desconocimiento, pero no hay evidencia independiente de que se cumpla.
- Sesgo de dominio: el entrenamiento se centra en elementos de Brasil, lo que puede reducir el rendimiento en otros contextos geograficos o idiomas.
- Idiomas: etiquetado unicamente como `pt`; no hay garantia de calidad en castellano ni en otros idiomas.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, sin restricciones adicionales conocidas, pero conviene revisar las obligaciones heredadas del modelo base.
- Repositorio sin traccion: 0 descargas y 0 likes en el Hub, creado y actualizado el 2027-01-02; es un artefacto reciente sin comunidad ni mantenimiento demostrado.
- Las marcas de voz entre corchetes son texto literal y pueden confundir a consumidores que esperen salida limpia; el modo de razonamiento con etiquetas think requiere postprocesado.
- No se documenta longitud de contexto, cuantizaciones probadas ni integraciones con vLLM, llama.cpp u otros motores.

## Enlaces

- Hugging Face: https://huggingface.co/Pedro21613/Nova-3.0-Vision-PTBR
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
