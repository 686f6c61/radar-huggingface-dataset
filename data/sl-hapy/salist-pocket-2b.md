# sl-hapy/Salist-Pocket-2B

## Resumen

Salist-Pocket-2B es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por sl-hapy (Salist Labs), orientado a inferencia en dispositivo (on-device) y despliegue en moviles. Combina generacion de texto, comprension de imagenes, tool calling y modo de razonamiento con etiquetas think, con foco explicito en persian (fa) e ingles (en). Los pesos completos declarados en los metadatos del Hub suman 1.881.825.088 parametros, por lo que se comercializa como un modelo de clase 2B.

El modelo se distribuye principalmente en formato GGUF y aparece etiquetado tambien para litert-lm, lo que indica intencion de ejecucion local en Android y arquitecturas moviles. Su relevancia actual radica en cubrir un nicho poco atendido: modelos pequenos, multimodales y con soporte nativo de persian, pensados para aplicaciones que no pueden depender de APIs en la nube. El repositorio ocupa 27,7 GB, lo que sugiere multiples cuantizaciones y artefactos auxiliares.

La licencia Polyform Strict 1.0.0 es una restriccion importante: no es una licencia open source clasica y limita el uso comercial sin acuerdo adicional con el titular. El modelo acumula 5205 descargas y no registra likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal imagen-texto-a-texto; detalles del backbone no publicados) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (multiples variantes en el repo, 27,7 GB totales); no se detallan los niveles concretos |
| Idiomas soportados | Persian (fa), ingles (en) |
| Licencia | Polyform Strict 1.0.0 (license: other) |
| Formato de pesos | GGUF; compatibilidad declarada con litert-lm |

## Arquitectura y entrenamiento

La model card no publica la arquitectura interna del backbone (transformer denso, MoE o hibrido), ni el numero de capas, dimensiones o mecanismo de atencion. Lo que si se declara es que el modelo es multimodal con pipeline image-text-to-text, que soporta tool calling y que dispone de modo de razonamiento mediante etiquetas think. La libreria asociada en el Hub es gguf, y las etiquetas incluyen litert-lm, lo que apunta a una ruta de conversion especifica para ejecucion en dispositivo con el runtime LiteRT de Google.

No se especifican datos de entrenamiento: ni numero de tokens, ni composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras alineaciones. El autor referencia el dataset sl-hapy/salist-persian-benchmarks, que parece orientado a evaluacion en persian mas que a describir el corpus de entrenamiento. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa, atencion lineal o cuantizacion entrenada.

## Capacidades

- Generacion de texto conversacional en persian e ingles.
- Comprension de imagenes y respuesta a instrucciones que combinan imagen y texto (image-text-to-text).
- Tool calling / function calling para integracion con herramientas externas.
- Modo de razonamiento explicito mediante etiquetas think.
- Soporte declarado de agentes y razonamiento multi-paso (etiqueta thinking).
- Ejecucion on-device y en moviles, con artefactos compatibles con litert-lm y GGUF.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Capacidades multilingues limitadas a los dos idiomas declarados: fa y en.

## Casos de uso

- Asistentes moviles offline en persian: el modelo puede ejecutarse en el propio dispositivo mediante GGUF o LiteRT, permitiendo conversaciones y consultas sin conexion para usuarios iranies, con soporte nativo del idioma en lugar de traduccion intermedia.
- Atencion al cliente en persian con soporte de imagenes: una app de banca o comercio electronico puede recibir capturas de recibos o formularios, extraer la informacion relevante y responder en persian dentro de la misma conversacion.
- Accesibilidad en Android: descripcion de imagenes y lectura de contenido visual para usuarios con discapacidad visual, aprovechando el soporte multimodal y la ejecucion local sin enviar imagenes a servidores externos.
- Agentes de dispositivo con tool calling: integracion con funciones del telefono (calendario, contactos, ajustes) mediante function calling, con el modelo decidiendo que herramienta invocar a partir de una instruccion en persian.
- Procesamiento de documentos escaneados en ingles y persian: digitalizacion de facturas o formularios combinando vision y generacion de texto estructurado, con el modo de razonamiento activado para tareas de extraccion compleja.
- Prototipado rapido de aplicaciones multilingues: el Space asociado y las cuantizaciones GGUF permiten probar el modelo en portatiles antes de decidir un despliegue mayor, evaluando calidad en persian frente a modelos genericos.
- Sistemas de moderacion o clasificacion de contenido visual en entornos con requisitos de privacidad: al ejecutarse localmente, evita el envio de imagenes de usuarios a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor enlaza un dataset de benchmarks en persian (sl-hapy/salist-persian-benchmarks), pero la model card no incluye cifras concretas de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales, por lo que no es posible comparar numericamente el rendimiento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia por tamano (1,88B parametros), las cuantizaciones GGUF de 4 bits rondarian los 1,1-1,3 GB, las de 8 bits unos 2 GB y los pesos en precision completa unos 3,8 GB; estas cifras son estimaciones genericas y no estan confirmadas por el autor.
- GPU recomendadas: no disponible. Por tamano, el modelo es apto para GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, y para aceleradores de borde; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM en cuantizacion 4 bits, y en moviles de gama media-alta mediante LiteRT.
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF (Ollama, LM Studio), LiteRT-LM para Android, y servidores compatibles con endpoints. No se menciona soporte explicito de vLLM ni TGI.
- Latencia y throughput: no disponibles. No se publican mediciones de tokens por segundo ni tiempos de primera token en ningun dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| Salist-Pocket-2B | 1,88B | No disponible | Texto + vision | fa, en | Polyform Strict 1.0.0 | Tool calling, modo think, on-device |
| Gemma 3n (variantes pequenas) | No disponible en esta ficha | No disponible | Texto + vision | Multilingue | Licencia propia de Google | Referencia habitual para on-device multimodal |
| Qwen2.5-VL 3B | No disponible en esta ficha | No disponible | Texto + vision | Multilingue | Licencia propia de Alibaba | Alternativa multimodal pequena |
| Llama 3.2 1B/3B | No disponible en esta ficha | No disponible | Texto (vision en variantes mayores) | Multilingue | Licencia comunitaria de Meta | Base frecuente para ajustes en idiomas minoritarios |

La comparativa cuantitativa no esta disponible porque la ficha carece de datos de contexto y benchmarks del modelo evaluado. La principal diferencia cualitativa de Salist-Pocket-2B es su foco explicito en persian y su orientacion a ejecucion movil, junto con una licencia mas restrictiva que las alternativas citadas.

## Limitaciones y advertencias

- Licencia Polyform Strict 1.0.0: no es open source y restringe el uso comercial; cualquier despliegue en produccion con animo de lucro requiere revision legal y probablemente acuerdo con el titular.
- Ausencia de documentacion tecnica: no se publican arquitectura, contexto maximo, datos de entrenamiento ni proceso de alineacion, lo que dificulta evaluar riesgos y reproducibilidad.
- Riesgo de alucinacion: al no haber benchmarks ni evaluaciones de fidelidad publicadas, no hay evidencia de control de alucinaciones, especialmente en tareas de vision o extraccion de datos.
- Cobertura limitada de idiomas: solo persian e ingles; el rendimiento en otros idiomas, incluido el castellano, es desconocido.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad; el corpus de entrenamiento es desconocido.
- Contexto desconocido: no se puede planificar el uso en conversaciones largas o documentos extensos sin conocer la ventana real.
- Repositorio de gran tamano (27,7 GB): la descarga completa puede ser costosa; conviene seleccionar una unica cuantizacion.
- Sin likes ni validacion comunitaria: el modelo es reciente (creado el 13 de diciembre de 2026) y carece de senales de adopcion que respalden su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/sl-hapy/Salist-Pocket-2B
- README en ingles: https://huggingface.co/sl-hapy/Salist-Pocket-2B/blob/main/README_EN.md
- Dataset de benchmarks: https://huggingface.co/datasets/sl-hapy/salist-persian-benchmarks
- Space de demostracion: https://huggingface.co/spaces/sl-hapy/Salist-Pocket
- GitHub: https://github.com/sl-HapY/salist-pocket
- Sitio del autor: https://salist.ir
- Canal de Telegram: https://t.me/salistai
- Pagina de donaciones: https://daramet.com/salist
