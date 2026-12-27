# spentfor/spentfor-intelligence

## Resumen
Spentfor Intelligence es una adaptacion de Qwen/Qwen3.5-0.8B publicada por el usuario spentfor, pensada para ejecutarse en el propio telefono como modelo conversacional de la aplicacion Spentfor. Se distribuye como pesos cuantizados en formato GGUF (Q4_K_M) y como un bundle propietario de descarga para la app (aproximadamente 535 MB), derivado del modelo base de Alibaba Cloud.

El proposito declarado es la inferencia en dispositivo (on-device) con una huella pequena, usando el modelo base afinado para las tareas de Spentfor y conservando sin cambios la parte de vision del Qwen3.5-0.8B original. Su relevancia para desarrolladores despliegue en movil con modelos sub-1B cuantizados a 4 bits es el caso de uso principal. No se documentan detalles de entrenamiento, datasets ni resultados de evaluacion en la informacion disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-0.8B (no se detalla en la model card) |
| Parametros totales | 752.393.024 (metadatos del Hub, pesos completos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el bundle incluye aproximadamente 534,7 M de bytes de modelo mas su componente de vision |
| Idiomas soportados | no disponibles (la model card no los especifica) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (spentfor-qwen35-q4_k_m.gguf) y bundle propietario (spentfor-intelligence-v4.bundle) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-0.8B, que la card cita como base de Alibaba Cloud bajo licencia Apache 2.0. La card indica que Spentfor Intelligence es ese modelo afinado para la app Spentfor, aunque no se explican la metodologia de ajuste, el volumen o la composicion de los datos, ni si se emplearon tecnicas de alineacion como RLHF o DPO. Todo esto queda como no disponible.

La model card menciona dos artefactos: por un lado, el GGUF `spentfor-qwen35-q4_k_m.gguf` aislado (solo texto, cuantizado en 4 bits con Q4_K_M); por otro, `spentfor-intelligence-v4.bundle`, descarga unica de la app que embebe dicho modelo seguido de la parte de vision, que segun el autor corresponde a la de Qwen3.5-0.8B sin modificaciones. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o attention lineal.

## Capacidades
- Generacion de texto conversacional multi-turno, orientada a la aplicacion Spentfor.
- Ejecucion on-device en telefono mediante cuantizacion Q4_K_M en GGUF.
- Componente de vision heredado de Qwen3.5-0.8B en el bundle (v4), segun la model card; no se detalla la tarea concreta.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Modo thinking u otras capacidades especiales: no documentadas en la card.

## Casos de uso
- Asistente conversacional embebido en Spentfor: la app carga el bundle v4 para mantener conversaciones multi-turno en el telefono sin depender de la nube, aprovechando el tamano reducido (sub-1B y Q4_K_M).
- Clasificacion o resumen de texto en dispositivo: para extraer resumenes y etiquetas de notas o recibos en local sin enviar datos personales al servidor.
- Automatizacion de tareas del usuario en Spentfor: generacion de mensajes, aclaraciones o respuestas sugeridas dentro del flujo de la app, con el GGUF solo-texto.
- Inferencia offline movil: escenarios sin conectividad en los que el usuario necesita resumenes o extraccion de informacion del historial local.
- Prototipado de caracteristicas conversacionales en Android/iOS: desarrolladores que quieren integrar un chat ligero en produccion con ~535 MB de bundle y licencia Apache 2.0.
- Evaluacion de la pipeline de vision del bundle: en caso de necesitar explotar la parte de vision original de Qwen3.5-0.8B para descripcion basica de imagenes (aunque el autor no documenta la tarea concreta, la parte esta incluida).
- Filtrado y preprocesado on-device en apps de finanzas personales: clasificar transacciones descritas en lenguaje natural en categorias, integrandolo antes de cualquier logica de negocio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: el bundle ocupa aproximadamente 534,7 MB de bytes de modelo mas la parte de vision; el GGUF Q4_K_M tiene un tamano del mismo orden. Con la ventana de contexto activa el consumo puede superar el gigabyte dependiendo de los tokens de contexto.
- GPU recomendadas: no aplica para el caso objetivo (on-device); en escritorio puede ejecutarse en CPU, y para aceleracion grafica son suficientes GPU consumer de gama baja o integradas.
- Cabe en GPU consumer: si, incluso en iGPU y en telefonos moviles modernos con al menos ~1 GB de RAM libre.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; el bundle v4 esta pensado para ser consumido por la app Spentfor.
- Latencia y throughput estimados: no disponibles; no se aportan mediciones.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Spentfor Intelligence (este) | 752.393.024 (~0,75 B) | no disponible | Apache 2.0 | GGUF y bundle; Hub |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B (segun nombre del modelo base) | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos sub-1B cuantizados a Q4_K_M | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables mas alla del propio modelo base.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; al derivar de un modelo pequeno de Qwen, heredara sus sesgos, pero la card no los detalla.
- Riesgo de alucinacion: no se evalua; en modelos sub-1B el riesgo de respuestas inventadas es relevante y conviene validar en produccion.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan publicados.
- Licencia: Apache 2.0 permite uso comercial; el bundle se describe como "the app's download" de Spentfor y no queda claro si el bundle tiene condiciones adicionales distintas del GGUF.
- Proceso de publicacion: la cuenta tiene 0 likes y 943 descargas, y la model card es muy escueta; no hay informacion sobre datos de entrenamiento, evaluacion ni mantenimiento.
- Verificar la parte de vision: la card afirma que corresponde a Qwen3.5-0.8B sin modificar, pero no aporta hash ni verificacion.
- El bundle declara "in testing": conviene no tratarlo como estable en produccion.
- No se documenta soporte de tool calling ni de agentes; si la app los necesita, debe validarse manualmente.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/spentfor/spentfor-intelligence
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
