# showf/hebvoice

## Resumen

HebVoice es un paquete de 12 embeddings de estilo de voz (`voices/*.json`) para el sistema de síntesis de voz BlueV3 / BlueTTS 3.0.1, publicado por el usuario showf en Hugging Face bajo licencia MIT. No es un modelo de pesos en sentido estricto, sino un conjunto de ficheros JSON de estilo que se cargan en el motor de TTS BlueV3 para definir el timbre y la prosodia de la voz generada. El repositorio incluye 8 voces masculinas y 4 femeninas, entre ellas `jonathan_pro_dp`, presentada como la voz de producción del autor.

La propuesta diferencial es que ningún embedding se ha obtenido por clonación de personas reales: cada JSON es una mezcla matemática de los embeddings integrados en BlueV3, que ya vienen con licencia MIT. Esto elimina las dudas legales habituales en TTS comercial y permite redistribución y uso comercial sin restricciones adicionales. El modelo está orientado exclusivamente al hebreo (`he`) y se recomienda combinarlo con `showf/hebnikud-v8` para la conversión grafema-fonema (G2P) y el nikud.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con fecha de creación en diciembre de 2026, por lo que se trata de un lanzamiento muy reciente y sin validación comunitaria todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (embeddings de estilo para el motor TTS BlueV3 / BlueTTS 3.0.1) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | MIT |
| Formato de pesos | ficheros JSON de estilo (`voices/*.json`) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado desde cero, sino 12 ficheros JSON que actúan como embeddings de estilo de voz para el motor BlueV3 / BlueTTS 3.0.1. Cada fichero codifica un timbre y una prosodia concretos que el motor aplica en el momento de la síntesis. Según la model card, todos los estilos son mezclas matemáticas puras de los embeddings integrados de BlueV3, que ya son MIT, y no existe clonación de voces de personas reales en ninguna fase del proceso.

No se publican datos sobre la arquitectura interna del motor BlueV3, el número de parámetros, el volumen o composición de los datos de entrenamiento, ni si hubo etapas de RLHF o DPO. Tampoco se describe ninguna innovación técnica específica más allá del esquema de mezcla de embeddings para generar voces nuevas a partir de estilos existentes.

## Capacidades

- Síntesis de voz (text-to-speech) en hebreo con 12 voces predefinidas: 8 masculinas (`jonathan_pro_dp`, `jonathan_warm`, `jonathan_radio`, `jonathan_calme`, `daniel_pro`, `david_profond`, `ariel_dynamique`, `michael_narrateur`) y 4 femeninas (`noa_douce`, `maya_studio`, `shira_claire`, `tamar_pro`).
- Control de prosodia y timbre mediante parámetros de síntesis: la model card recomienda `total_step=16`, `cfg_scale=3.5` y `pace_blend=0.15`.
- Integración con el componente `showf/hebnikud-v8` para G2P y nikud en hebreo.
- Uso comercial y en proyectos open source sin restricciones derivadas de derechos de imagen, al no haber clonación de personas reales.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, visión, audio de entrada ni modos de pensamiento.

## Casos de uso

- Locución de contenido en hebreo para vídeo y pódcast: las 12 voces permiten asignar timbres distintos a narradores o personajes sin necesidad de contratar locutores ni grabar sesiones, usando `pace_blend` para ajustar el ritmo.
- Audiolibros y lectura de artículos: la voz `michael_narrateur` o `david_profond` encajan en lectura larga, y el parámetro `cfg_scale=3.5` recomendado mantiene la estabilidad de la prosodia en pasajes extensos.
- Asistentes de voz y sistemas de atención al cliente en hebreo: al ser un paquete de estilos ligeros (JSON) sobre BlueV3, se puede desplegar en el servidor GPU con Docker descrito en el repositorio y servir varias voces desde la misma instancia.
- Accesibilidad y lectura de pantalla: `jonathan_calme` y `noa_douce` ofrecen timbres neutros y estables, adecuados para interfaces que leen texto en hebreo a usuarios con discapacidad visual.
- Generación de avisos y mensajes automatizados: la latencia declarada de aproximadamente 110 ms por frase en GPU CUDA con `total_step=16` permite integrar la síntesis en flujos de notificación en tiempo casi real.
- Prototipado y demos sin coste de licencia: la licencia MIT y la ausencia de clonación real simplifican el uso en proyectos comerciales y open source; el notebook de Colab gratuito enlazado en la model card permite probar las voces sin infraestructura propia.
- Personalización de marca: al ser mezclas de embeddings, el autor documenta el mecanismo para derivar variantes de estilo a partir de las voces incluidas, útil para ajustar el tono de una voz corporativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento que aparece en la model card es una estimación de latencia: aproximadamente 110 ms por frase en GPU CUDA con `total_step=16`, `cfg_scale=3.5` y `pace_blend=0.15`. No se especifica la GPU empleada ni la longitud media de frase.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de embeddings JSON sobre BlueV3, los requisitos vienen determinados por el motor BlueTTS 3.0.1, cuyos parámetros no se detallan.
- GPU recomendadas: no disponible. La model card solo indica que la latencia de ~110 ms por frase se mide en GPU CUDA.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor GPU completo con Docker (repositorio `showf68/hebvoice`, también orientado a Vast.ai y API) y demo gratuita en Google Colab (`HebVoice_demo.ipynb`).
- Latencia y throughput estimados: ~110 ms por frase en GPU CUDA con los parámetros recomendados; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| HebVoice (showf) | Paquete de 12 embeddings de estilo para BlueV3 / BlueTTS 3.0.1 | hebreo | MIT | Hugging Face, GitHub, Colab |
| `showf/hebnikud-v8` | Componente G2P / nikud para hebreo (complementario, no alternativa) | hebreo | no disponible en la información | Hugging Face |
| BlueV3 / BlueTTS 3.0.1 | Motor TTS base sobre el que se aplican los embeddings | no disponible | no disponible en la información | Referenciado por la model card |

No se dispone de datos de benchmarks ni de especificaciones de parámetros y contexto de estos componentes en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa con otras alternativas de TTS en hebreo.

## Limitaciones y advertencias

- El repositorio no contiene pesos de un modelo: sin el motor BlueV3 / BlueTTS 3.0.1 los ficheros JSON no son funcionales por sí solos.
- Cobertura lingüística limitada al hebreo; no se documenta soporte para otros idiomas.
- La model card no detalla sesgos, tasas de alucinación ni comportamiento ante texto fuera de dominio; al ser TTS, el riesgo principal es una pronunciación incorrecta o prosodia inadecuada, no la generación de contenido falso.
- Se recomienda usar `showf/hebnikud-v8` para G2P y nikud; sin ese componente, la calidad de la síntesis en hebreo puede degradarse.
- Los parámetros de síntesis recomendados (`total_step=16`, `cfg_scale=3.5`, `pace_blend=0.15`) son una guía del autor y no se han publicado evaluaciones objetivas de calidad (MOS u otras) que los respalden.
- El repositorio tiene 0 descargas y 0 likes y una fecha de creación muy reciente, por lo que no hay validación independiente de la comunidad.
- La licencia MIT cubre los ficheros de estilo, pero no se aclara en la información disponible la licencia del motor BlueV3 subyacente, que es un requisito para el uso en producción.
- No se especifican los requisitos de hardware del motor base, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/showf/hebvoice
- Componente G2P / nikud complementario: https://huggingface.co/showf/hebnikud-v8
- Servidor GPU completo (Docker / Vast.ai / API): https://github.com/showf68/hebvoice
- Demo gratuita en Google Colab: https://colab.research.google.com/github/showf68/hebvoice/blob/main/colab/HebVoice_demo.ipynb
- Portal de modelos de IA en hebreo: https://showf68.github.io/hebstt/
