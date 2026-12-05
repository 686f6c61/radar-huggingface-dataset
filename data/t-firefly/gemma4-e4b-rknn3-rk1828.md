# t-firefly/gemma4-e4b-rknn3-rk1828

## Resumen

Gemma 4 E4B IT es un modelo multimodal instruction-tuned desarrollado por Google DeepMind que acepta entradas de texto, imagen y audio y genera texto. Esta ficha describe la conversión publicada por el equipo Firefly AI, que adapta los pesos originales para su ejecución en la plataforma Rockchip RK1828 mediante la herramienta de despliegue LlamaPi. El repositorio, con formato GGUF y 14,1 GB, está pensado para inferencia en dispositivos edge y sistemas embebidos basados en el SoC RK1828, no para servidores GPU convencionales.

La relevancia de esta publicación radica en que traslada un modelo multimodal de Google a un ecosistema de hardware de bajo consumo, algo poco habitual en el catálogo de modelos abiertos. El modelo base está etiquetado como `google/gemma-4-E4B-it`, con pipeline `any-to-any`, lo que indica soporte nativo de múltiples modalidades de entrada. La model card menciona capacidades de razonamiento, código, multilingüismo y tareas agénticas, aunque no aporta detalles sobre arquitectura interna, número de parámetros ni longitud de contexto.

La licencia declarada en el repositorio es Apache 2.0, con enlace a la licencia oficial de Gemma 4 de Google. No obstante, la model card aclara que los derechos de propiedad intelectual del modelo subyacente pertenecen al equipo original y que su distribución se rige por la licencia oficial correspondiente, por lo que conviene verificar la compatibilidad antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de Google DeepMind; sin detalle en la informacion proporcionada) |
| Parametros totales | no disponible (la nomenclatura E4B sugiere un tamano efectivo de 4B, sin confirmacion oficial) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio se distribuye en formato GGUF, cuantizacion concreta no especificada) |
| Idiomas soportados | no disponible (la model card menciona capacidades multilingues sin listar idiomas) |
| Licencia | Apache 2.0 (con enlace a la licencia oficial de Gemma 4) |
| Formato de pesos | GGUF (adaptado para RKNN3 / plataforma RK1828) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. La model card lo describe como un modelo multimodal de generacion instruction-tuned que acepta texto, imagen y audio, y que ha sido disenado como modelo abierto eficiente para despliegue on-device y en el borde. No se especifican el tipo de transformer, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion no esta en el entrenamiento, sino en la conversion: el equipo Firefly AI ha adaptado los pesos originales al formato GGUF y a la cadena de herramientas RKNN3 para el SoC Rockchip RK1828, con integracion en LlamaPi como runtime de despliegue. Esto implica un proceso de cuantizacion y compilacion especifico para la NPU del chip, cuyos detalles tecnicos no se documentan en la model card.

## Capacidades

- Generacion de texto a partir de entradas multimodales: texto, imagen y audio.
- Razonamiento y tareas de codigo, segun la descripcion del modelo original.
- Capacidades multilingues, sin listado de idiomas concretos.
- Tareas agenticas y de razonamiento multi-paso, mencionadas en la model card.
- Instruccion-tuning: el sufijo IT indica ajuste para seguir instrucciones conversacionales.
- Etiqueta `endpoints_compatible` en Hugging Face, lo que sugiere compatibilidad con endpoints de inferencia estandar.
- No se documenta soporte explicito de tool calling ni de modo thinking en la informacion disponible.

## Casos de uso

- Asistentes de voz en dispositivos empotrados: al aceptar audio como entrada y generar texto, el modelo puede integrarse en altavoces o terminales industriales con RK1828 para transcripcion y respuesta conversacional local, sin depender de la nube.
- Inspeccion visual en el borde: con entrada de imagen, puede emplearse en camaras inteligentes o equipos de control de calidad para describir escenas o detectar anomalias, ejecutandose en la NPU del RK1828.
- Interfaces conversacionales offline: el despliegue via LlamaPi permite ejecutar `llamapi run gemma4:e4b` en dispositivos con conectividad limitada, util en entornos industriales o remotos.
- Prototipado rapido de productos edge: el comando unico de LlamaPi gestiona descarga, carga y ejecucion, lo que reduce el tiempo de puesta en marcha para equipos que evaluan hardware Rockchip.
- Procesamiento multimodal en kioscos o terminales de atencion: combinacion de entrada de texto e imagen para guiar al usuario en entornos publicos con requisitos de privacidad (datos que no salen del dispositivo).
- Educacion y demostraciones tecnicas: al ser un modelo abierto con licencia Apache 2.0, sirve para talleres y pruebas de concepto de IA multimodal en placas RK1828.
- Automatizacion documental ligera: extraccion de informacion a partir de capturas o fotos de documentos en dispositivos de campo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataforma objetivo: SoC Rockchip RK1828, con aceleracion via RKNN3.
- VRAM estimada: no aplicable en el sentido convencional; el modelo se ejecuta sobre la memoria del sistema y la NPU del RK1828. El repositorio ocupa 14,1 GB, lo que da una idea del espacio de almacenamiento necesario.
- GPU recomendadas: no disponible para el formato adaptado; el artefacto esta compilado para RK1828.
- Compatibilidad con GPU de consumo: no confirmada. El formato GGUF podria permitir ejecucion en llama.cpp sobre CPU/GPU, pero la conversion esta orientada a RKNN3 y no se documenta su portabilidad.
- Opciones de despliegue: LlamaPi (`llamapi run gemma4:e4b`); el resto de runtimes (vLLM, TGI, Ollama) no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Plataforma |
|---|---|---|---|---|---|
| Gemma 4 E4B IT (Firefly RK1828) | no disponible (E4B) | no disponible | texto, imagen, audio | Apache 2.0 | RK1828 via LlamaPi |
| Gemma 4 E4B IT (Google original) | no disponible (E4B) | no disponible | texto, imagen, audio | licencia Gemma 4 | GPU/TPU, frameworks estandar |
| Alternativas edge multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base ni del proceso de conversion.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones publicadas en esta ficha.
- La longitud de contexto no esta especificada, lo que impide planificar cargas de trabajo con documentos largos.
- No se listan los idiomas soportados; el castellano no esta confirmado.
- La licencia del repositorio es Apache 2.0, pero la model card remite a la licencia oficial de Gemma 4 y recuerda que los derechos del modelo subyacente pertenecen a Google; es imprescindible revisar ambas antes de un uso comercial.
- El artefacto esta especializado para RK1828; su ejecucion en otras plataformas no esta garantizada ni documentada.
- El tamano del repositorio (14,1 GB) y la ausencia de datos de cuantizacion complican la planificacion de recursos.
- No se documenta soporte de tool calling ni de modo thinking, pese a que la model card menciona tareas agenticas.
- La fecha de creacion del repositorio (2026-08-10) y la nomenclatura del modelo base deben tratarse con cautela si no se confirman en la fuente oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/t-firefly/gemma4-e4b-rknn3-rk1828
- Modelo base en Hugging Face: https://huggingface.co/google/gemma-4-E4B-it
- Modelo base en ModelScope: https://modelscope.cn/models/google/gemma-4-E4B-it
- Licencia oficial de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Documentacion de LlamaPi: https://community.t-firefly.com/en/docs/ai/applications/LlamaPi/llamapi/introduction
- Sitio del equipo Firefly AI: https://www.t-firefly.com/
