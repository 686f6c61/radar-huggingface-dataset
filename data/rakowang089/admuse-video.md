# rakowang089/AdMuse-Video

## Resumen

AdMuse Video es un sistema de generacion y edicion de video publicitario orientado a agentes de IA, distribuido por el usuario rakowang089 en Hugging Face bajo licencia Apache 2.0. El proyecto, asociado a Tencent segun los enlaces de la model card (repositorio `tencent/admuse`, web `tencent.github.io/Admuse` y paper arXiv 2612.28881), convierte un brief de producto —una foto, una lista de puntos de venta o un anuncio de referencia— en un anuncio completo con guion, voz, plan de planos y montaje editable. No es un modelo de lenguaje generativo al uso, sino un paquete de "agent skills" y utilidades de renderizado que un agente externo invoca mediante `npx skills add tencent/admuse`.

El repositorio ocupa 3,9 GB y se acompaña de recursos abiertos de marketing: 10 skills de anuncios, 5 plantillas de subtitulos cineticos, 88 plantillas de efectos, personas publicitarias de alto rendimiento y 123 muestras. Su relevancia actual radica en que propone un flujo reproducible y editable (canvas con linea de tiempo) para produccion publicitaria asistida por agentes, en lugar de una generacion de video de un solo uso. No se publican en la informacion disponible datos sobre arquitectura de red, numero de parametros ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repo contiene assets, skills y utilidades; tamano total 3,9 GB) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la documentacion disponible. La model card describe AdMuse Video como un conjunto de "agent skills" y herramientas de renderizado (VideoKit, con requisitos de Python 3.10+ y Node.js 22.20+) que un agente de IA (el ejemplo cita GPT-6.3 Astra) orquesta para producir un anuncio en video a partir de un brief de producto. El flujo incluye generacion de guion, voz, planificacion de planos y montaje sobre un canvas editable, con soporte de renderizado local y de conversion de codigo a video.

Los recursos incluidos en el paquete son 10 ad skills, 5 plantillas de subtitulos cineticos, 88 plantillas de efectos (FX), personas publicitarias predefinidas y 123 muestras de referencia. No se detallan en la informacion proporcionada datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo tecnicas de ajuste como RLHF o DPO.

## Capacidades

- Generacion de anuncios en video a partir de un brief de producto, puntos de venta o anuncio de referencia.
- Edicion sobre canvas con linea de tiempo reutilizable: cambio de hook en titulares, sustitucion de planos y clonado de proyectos para escalar campanas.
- Subtitulos cineticos con 5 plantillas y efectos visuales con 88 plantillas FX.
- Personas publicitarias de alto rendimiento predefinidas para distintos formatos y audiencias.
- Renderizado local mediante VideoKit (Python 3.10+) y flujo de codigo a video.
- Integracion con agentes de IA mediante skills instalables con `npx skills add tencent/admuse`.
- No se documentan en la informacion disponible capacidades de razonamiento general, codigo, matematicas, vision por computador, tool calling generico ni soporte multilingue explicito.

## Casos de uso

- Produccion rapida de anuncios para redes sociales: a partir de una foto de producto y una lista de puntos de venta, el agente genera un video de 15 segundos con guion, voz y subtitulos cineticos, listo para publicar y con proyecto editable para ajustar el hook y mejorar el CTR.
- Escalado de campanas multicanal: clonando el proyecto en el canvas se pueden generar variantes del mismo anuncio para distintas plataformas y audiencias sin rehacer el montaje desde cero.
- Test A/B de creatividades: la sustitucion de planos y titulares en la linea de tiempo permite producir multiples variantes de un mismo concepto y medir cual convierte mejor.
- Agencias y equipos de marketing sin editor de video: el flujo de skills permite que un agente complete el ciclo brief a anuncio publicable, reduciendo la dependencia de herramientas de edicion tradicionales.
- Generacion de anuncios UGC: las personas publicitarias predefinidas y las muestras de referencia facilitan crear piezas con estetica de contenido generado por usuarios, como el ejemplo de vaso termico de 25,5 segundos.
- Anuncios cinematograficos 3D de producto: las plantillas FX y el plan de planos permiten montar piezas de mayor produccion, como el ejemplo de snack 3D de 15,1 segundos.
- Automatizacion de pipeline creativo via codigo: la conversion de codigo a video y el renderizado local con VideoKit permiten integrar la generacion de anuncios en flujos automatizados de CI/CD o en plataformas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: renderizado local con VideoKit (Python 3.10+), instalacion de skills con `npx skills add tencent/admuse` (Node.js 22.20+), uso del editor web en `tencent.github.io/Admuse` y de la plataforma AdMuse (`admuse.qq.com`).
- Latencia y throughput estimados: no disponible.
- Espacio en disco: el repositorio ocupa 3,9 GB, a considerar en el despliegue local.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se incluyen modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparativa cuantitativa.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del sistema.
- Riesgo de alucinacion y fidelidad del contenido generado: no evaluado en la informacion disponible.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue en guiones, voces o subtitulos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los recursos de terceros incluidos (plantillas FX, personas publicitarias, muestras) antes de produccion.
- El paquete npm aparece marcado como "coming soon" en la model card, por lo que la instalacion via `npx` puede no estar disponible de forma estable.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face, lo que indica un proyecto reciente y sin validacion comunitaria amplia.
- La dependencia de un agente externo (el ejemplo cita GPT-6.3 Astra) implica que la calidad final del anuncio depende tanto del agente orquestador como de las skills.
- No hay informacion sobre limites de duracion, resolucion o formatos de video soportados.

## Enlaces

- Hugging Face: https://huggingface.co/rakowang089/AdMuse-Video
- Hugging Face (LoRA AdMuse-A1): https://huggingface.co/rakowang089/AdMuse-A1
- Paper: https://arxiv.org/abs/2612.28881
- GitHub: https://github.com/tencent/admuse
- Web del proyecto: https://tencent.github.io/Admuse/
- Documentacion: admuse-video/docs/index.md (en el repositorio)
- Canvas: admuse-video/docs/canvas.md (en el repositorio)
- Primeros pasos y renderizado local: admuse-video/docs/first-start.md (en el repositorio)
- Codigo a video: admuse-video/docs/native-code-video.md (en el repositorio)
- Plataforma AdMuse: https://admuse.qq.com/#/index
