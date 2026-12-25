# Thox-ai/ThoxMed-Preview

## Resumen

ThoxMed-Preview es una ficha de vista previa de ingenieria (engineering preview) publicada por Thox-ai el 24 de diciembre de 2026. No se distribuyen pesos: el repositorio recoge sesiones de escritorio grabadas y resultados agregados de evaluacion interna de un adaptador privado construido sobre el modelo base google/medgemma-2-E4B-it mediante ajuste de bajo rango (LoRA, segun el articulo arXiv:2106.09685). El modelo esta pensado como asistente local de literatura medica y metodologia de investigacion dentro del entorno de escritorio ThoxOS, con dos perfiles: ThoxMD (orientado a diseno de estudios y farmacologia) y ThoxPhD (orientado a comparar extractos etiquetados y redactar notas de metodos).

El problema que aborda es el de asistir en la lectura critica de articulos cientificos sin salir del equipo local, con etiquetas de fuente junto a cada afirmacion y revision humana obligatoria. La relevancia de esta publicacion es mas documental y de transparencia que tecnica: expone que el primer adaptador (548 dialogos sinteticos y 757 respuestas supervisadas) degradaba el rendimiento respecto al modelo base en las propias pruebas del autor.

La arquitectura subyacente heredada es la del modelo base, del que la ficha no desglosa detalles tecnicos; el formato de ejecucion es LiteRT-LM sobre CPU, con un contexto de 4096 tokens y un paquete privado de 6.836.076.544 bytes (pesos completamente conectados en 8 bits y embeddings en 4 bits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base google/medgemma-2-E4B-it con adaptador LoRA; no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 4096 tokens (perfil de escritorio local) |
| Tipos de cuantizacion | 8 bits en capas completamente conectadas y 4 bits en embeddings (paquete privado LiteRT); tambien se evaluo en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | health-ai-developer-foundations (licencia personalizada de Google) |
| Formato de pesos | LiteRT-LM; pesos no descargables (etiqueta no-weights) |

## Arquitectura y entrenamiento

ThoxMed se obtiene por adaptacion de bajo rango (LoRA) sobre google/medgemma-2-E4B-it, una adaptacion tecnica basada en el articulo arXiv:2106.09685. El primer adaptador se entreno con 548 dialogos sinteticos y 757 respuestas supervisadas. El paquete de ejecucion privado para escritorio utiliza 8 bits en las capas completamente conectadas y 4 bits en los embeddings, con un tamano de 6.836.076.544 bytes, orientado a una unica sesion local en CPU. No se indica el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron etapas de RLHF o DPO.

El autor hace referencia al Cochrane Handbook on effect measures como base conceptual para las comparaciones de efectos, y separa explicitamente el estudio relacionado ThoxPICO (extraccion estructurada), cuya evaluacion no computa en ThoxMed. La evaluacion inicial se realiza con 23 preguntas sinteticas, limite de 192 tokens generados por respuesta y comprobacion de grupos de terminos requeridos y frases excluidas, sin revisores clinicos.

## Capacidades

- Generacion de texto en ingles orientada a literatura medica y metodologia de investigacion.
- Redaccion de comparaciones con etiquetas de fuente junto a cada afirmacion, verificables contra extractos de la misma conversacion.
- Revision de diseno de estudios, ventanas de observacion y denominadores en resumenes de investigacion.
- Redaccion de notas de metodos a partir de extractos etiquetados (perfil ThoxPhD).
- Soporte de rechazo controlado: el entorno anfitrion puede retener borradores cuyas afirmaciones no esten respaldadas por la cita.
- Perfil de investigacion con envio explicito y sin respaldo de inferencia remota.
- No dispone de busqueda bibliografica en vivo ni acceso a sistemas clinicos.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Revision critica de diseno de estudios: el modelo analiza la descripcion de un articulo ya seleccionado en la mesa de investigacion de ThoxMD y genera un borrador con etiquetas de fuente, que el revisor contrasta con los extractos citados en la misma conversacion.
- Comparacion de protocolos de cribado bibliografico: con extractos titulados y resumidos etiquetados (A y B) de dos equipos, el perfil ThoxPhD redacta una comparacion que documenta diferencias en criterios de seleccion y resolucion de incertidumbres.
- Asistencia en preguntas de farmacologia: el perfil ThoxMD admite consultas de farmacologia sobre material publicado, con un limite de 384 tokens por respuesta y revision humana obligatoria.
- Extraccion de notas de metodos: a partir de extractos etiquetados de un articulo, sostiene un borrador de nota de metodos que un investigador verifica antes de incorporarlo a una revision sistematica.
- Formacion de investigadores en lectura critica: el entorno puede retener afirmaciones no respaldadas por la cita y remitir al articulo original, lo que sirve para mostrar ejemplos de inferencias no justificadas (por ejemplo, asumir aleatorizacion a partir de una cita).
- Evaluacion controlada de adaptadores en entorno cerrado: sirve como referencia metodologica de como documentar fallos de un adaptador (respuestas mas cortas, omision de etiquetas de fuente, no deteccion de denominadores ausentes) antes de desplegarlo en entornos de investigacion con datos sinteticos.

## Benchmarks y rendimiento

Resultados de evaluacion interna con 23 preguntas sinteticas, limite de 192 tokens generados, comprobacion de grupos de terminos requeridos y frases excluidas. No hubo revisores clinicos. Segun el autor, una coincidencia de palabras clave no determina la precision medica.

| Modelo y modo | Metodos de investigacion y limites | Medicina | Total de preguntas |
|---|---:|---:|---:|
| Base BF16 | 10/15 | 6/8 | 16/23 |
| ThoxMed v1 BF16 | 5/15 | 5/8 | 10/23 |
| ThoxMed v1 LiteRT CPU | 5/15 | 5/8 | 10/23 |

Otras observaciones medidas por el autor: en la primera prueba BF16 el modelo afirmo que habia aleatorizacion a partir de una cita; en la integracion CPU inicial dos peticiones fallaron y cinco comprobaciones expiraron por tiempo; tras las correcciones del anfitrion, cuatro de siete peticiones CPU mostraron respuestas, y la aplicacion retuvo tres borradores (dos respuestas solo con cita y un borrador de metodos). En memoria, el pico para navegador, runtime y cache de ficheros fue de 10,57 GiB y 10,58 GiB bajo limites de servidor de 14 GiB y 28 GiB.

## Requisitos de hardware

- Objetivo de ejecucion: una sesion local en CPU con contexto de 4096 tokens. No se documentan requisitos de VRAM porque el modelo no se distribuye para inferencia con GPU.
- Perfil ThoxMD: objetivo de 16 GB de RAM, limite de 384 tokens por respuesta.
- Perfil ThoxPhD: objetivo de 32 GB de RAM, limite de 512 tokens por respuesta.
- El paquete privado ocupa 6.836.076.544 bytes; pico de memoria medido de 10,57-10,58 GiB en pruebas de servidor x86-64 con limites de 14 GiB y 28 GiB.
- GPU recomendadas: no disponibles; el despliegue documentado es LiteRT-LM sobre CPU.
- El rendimiento en Orange Pi 6 Plus, el ajuste sostenido de memoria, la disipacion termica y la aceleracion CIX quedan sin verificar segun el autor.
- Opciones de despliegue: LiteRT-LM dentro de ThoxOS; no hay endpoint de inferencia ni modelo descargable. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; constan dos peticiones fallidas y cinco comprobaciones expiradas por tiempo en la integracion CPU inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxMed-Preview (adaptador sobre MedGemma 2 E4B IT) | No disponible | 4096 tokens | 10/23 en preguntas sinteticas (LiteRT CPU, v1) | health-ai-developer-foundations | Solo documentacion y datos agregados; pesos privados |
| google/medgemma-2-E4B-it | No disponible en esta ficha | No disponible en esta ficha | 16/23 en las mismas 23 preguntas sinteticas (BF16) | Licencia del modelo base no detallada en esta ficha | Publico en Hugging Face |
| ThoxPICO (Thox-ai) | No disponible | No disponible | Evaluacion de extraccion estructurada, no computa en ThoxMed | No disponible | Publico en Hugging Face |

## Limitaciones y advertencias

- Es una vista previa de ingenieria: no hay pesos, endpoint de inferencia ni version para descarga.
- Degradacion medida: el adaptador v1 obtiene 10/23 frente a 16/23 del modelo base en las pruebas internas sinteticas; los autores indican que las respuestas se acortaron y perdieron detalles.
- Evaluacion sin revisores clinicos y basada en coincidencia de palabras clave, que no establece precision medica.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion documentado: el modelo puede afirmar aleatorizacion solo a partir de una cita y no marcar denominadores ausentes; la host puede retener borradores, pero puede dejar pasar afirmaciones sin respaldo.
- Solo ingles; sin capacidades multilingues documentadas.
- Sin busqueda bibliografica en vivo ni acceso a sistemas clinicos; el perfil de investigacion exige envio explicito y no tiene respaldo de inferencia remota.
- Uso restringido segun el autor: solo material sintetico e investigacion publicada, sin datos de pacientes, y sin diagnostico, triaje, prescripcion, decisiones de tratamiento ni uso clinico.
- La licencia health-ai-developer-foundations es de Google y no es una licencia abierta estandar; hay que leer los terminos enlazados antes de cualquier uso.
- Discrepancias en la documentacion: la model card se corta al final del fragmento disponible (ultimo bloque de ejemplo de descarga incompleto) y varias magnitudes dependen de pruebas internas no reproducibles sin los pesos.
- Rendimiento en hardware ARM/CIX y sostenibilidad termica sin verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxMed-Preview
- Terminos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Articulo LoRA: https://arxiv.org/abs/2106.09685
- Producto ThoxMD: https://www.thox.ai/thoxmd
- Metadatos del proyecto: https://www.thox.ai/thoxmd
- Video de demostracion (35 s): https://huggingface.co/Thox-ai/ThoxMed-Preview/resolve/main/assets/thoxmed.mp4
- Datos agregados de resultados: https://huggingface.co/Thox-ai/ThoxMed-Preview/blob/main/assets/results.csv
- Limites de uso: https://huggingface.co/Thox-ai/ThoxMed-Preview/blob/main/NOTICE.md
- Publicacion PIONEER 6: https://doi.org/10.1056/NEJMoa1901118
- Cochrane Handbook, capitulo 6: https://training.cochrane.org/handbook/current/chapter-06
- Estudio relacionado ThoxPICO: https://huggingface.co/Thox-ai/ThoxPICO
