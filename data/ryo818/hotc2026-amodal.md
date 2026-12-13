# ryo818/HOTC2026-Amodal

## Resumen

HOTC2026-Amodal es un checkpoint de pesos (fichero `amodal-v10.pt`, 38.957.486 bytes) publicado por el usuario ryo818 correspondiente a la cabeza amodal de la solucion que obtuvo el segundo puesto en el desafio Alpha AI HOTC 2026. No es un modelo de lenguaje ni un modelo fundacional autonomo: se trata de un modulo especializado que se combina con el checkpoint oficial `sam3.pt` de Meta (SAM 3) y con el codigo de inferencia del repositorio `hotc2026-hyperdam` para realizar seguimiento de objetos con completado amodal en imagenes hiperespectrales.

El modelo se enmarca en la linea de investigacion HyperDAM (Hyperspectral Distractor-Aware Memory with Amodal Expansion for SAM 3 Tracking), presentada por Yuzawa y Takagi en el workshop WHISPERS 2026 del IEEE. Su funcion es aportar a SAM 3 una memoria consciente de distractores en el dominio hiperespectral y una expansion amodal que permite estimar la forma completa de un objeto aunque parte de el quede ocluida o fuera del encuadre.

Por su naturaleza, es relevante para investigadores en vision por computador aplicada a teledeteccion y percepcion hiperespectral, no para tareas generativas de texto. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamano de 0.0 GB declarado (pese a que el fichero de pesos ocupa unos 39 MB) y carece de pipeline declarado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | cabeza amodal sobre SAM 3 (no se detalla la arquitectura interna de la cabeza) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache 2.0 para este checkpoint; el checkpoint SAM 3 subyacente queda sujeto a la licencia SAM de Meta |
| Formato de pesos | `.pt` (PyTorch), fichero `amodal-v10.pt` |
| Tamano del fichero | 38.957.486 bytes (aprox. 39 MB) |
| SHA-256 | `718f34dd59f828762b8b0ca33be66516f26968c1d77893a0ac58b2e3d35c3966` |
| Dependencias | `sam3.pt` de Meta (no incluido) y codigo de `hotc2026-hyperdam` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de la cabeza amodal. Por el contexto de la model card y la publicacion asociada, se trata de un modulo complementario a SAM 3 orientado a seguimiento de objetos en imagenes hiperespectrales, con dos componentes conceptuales que da nombre al trabajo: una memoria consciente de distractores (Distractor-Aware Memory) y una expansion amodal (Amodal Expansion). El checkpoint se denomina `amodal-v10`, lo que sugiere una decima iteracion de desarrollo, pero no se detalla el proceso.

No se especifican en la informacion proporcionada el numero de tokens o muestras de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste fino supervisado, RLHF o DPO. Tampoco se documentan innovaciones tecnicas concretas mas alla de las citadas en el titulo del paper. Cualquier dato adicional sobre el entrenamiento debe consultarse en la publicacion de WHISPERS 2026 o en el repositorio de codigo.

## Capacidades

- Seguimiento de objetos (object tracking) en secuencias de imagenes hiperespectrales, en combinacion con SAM 3.
- Completado amodal: estimacion de la mascara o forma completa de un objeto parcialmente ocluido o truncado.
- Discriminacion de distractores en el dominio hiperespectral gracias al modulo de memoria descrito en el paper.
- Integracion con el ecosistema SAM 3 de Meta para segmentacion y seguimiento.
- No se documentan capacidades de generacion de texto, razonamiento linguistico, codigo, matematicas, vision general, tool calling, agentes, multilingueismo, thinking mode, audio ni otras modalidades.
- No se especifican capacidades de function calling ni de razonamiento multi-paso.

## Casos de uso

- Teledeteccion hiperespectral: seguimiento de cultivos, masas de agua o infraestructuras a lo largo de secuencias de imagenes satelitales, usando la cabeza amodal para mantener la mascara completa de objetos que salen del encuadre o quedan tapados por nubes.
- Monitorizacion medioambiental: seguimiento de vertidos, incendios o cambios de cobertura del suelo con discriminacion de falsos positivos espectralmente similares, apoyandose en la memoria distractor-aware.
- Agricultura de precision: seguimiento de parcelas y estimacion de su extension completa cuando hay oclusiones parciales por vegetacion o sombras, combinando SAM 3 con esta cabeza.
- Investigacion en vision hiperespectral: reproduccion de los resultados del segundo puesto de HOTC 2026 y experimentacion con variantes de memoria y expansion amodal sobre el benchmark.
- Vigilancia de infraestructuras criticas: seguimiento de vehiculos u objetos de interes en imagenes multiespectrales aereas con oclusiones, donde la expansion amodal recupera la silueta completa.
- Desarrollo de sistemas de percepcion para plataformas aereas no tripuladas: integracion en pipelines de deteccion y seguimiento en tiempo casi real con camaras hiperespectrales embarcadas.
- Evaluacion comparativa de metodos de tracking: uso como referencia publica (Apache 2.0) para reproducir y comparar tecnicas de completado amodal frente a otros checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que el checkpoint corresponde a la solucion que obtuvo el segundo puesto en el desafio Alpha AI HOTC 2026, sin cifras de metricas, y remite al paper de WHISPERS 2026 para los detalles.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint de la cabeza ocupa unos 39 MB, pero requiere cargar en memoria el checkpoint `sam3.pt` de Meta, cuyo tamano y requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible. Depende de los requisitos de SAM 3 y del pipeline de inferencia de `hotc2026-hyperdam`.
- Compatibilidad con GPU de consumo: no confirmada; probablemente condicionada por la huella de SAM 3.
- Opciones de despliegue: inferencia mediante el codigo del repositorio `hotc2026-hyperdam` con PyTorch y los pesos `sam3.pt` y `amodal-v10.pt`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no identifica alternativas comparables de tracking amodal hiperespectral ni ofrece datos de rendimiento que permitan una comparacion cuantitativa con SAM 3 u otros sistemas de seguimiento.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el checkpoint oficial `sam3.pt` de Meta y el codigo de `hotc2026-hyperdam`; sin ellos el fichero `amodal-v10.pt` no es utilizable.
- La licencia Apache 2.0 cubre este checkpoint, pero SAM 3 queda sujeto a la licencia SAM de Meta, cuyos terminos pueden imponer restricciones adicionales al uso comercial del sistema completo.
- No se documentan sesgos conocidos, pero al ser un modelo de vision entrenado para un desafio concreto, su rendimiento puede degradarse fuera de la distribucion de datos de HOTC 2026.
- Riesgo de alucinacion de mascaras: la expansion amodal puede generar formas plausibles pero incorrectas en objetos muy ocluidos; no se aportan metricas de calibracion.
- No se especifican limitaciones de contexto ni de idioma porque no es un modelo linguistico; no obstante, no hay informacion sobre el rango espectral, resolucion o condiciones de captura soportadas.
- El repositorio presenta 0 descargas y 0 likes, y el tamano declarado (0.0 GB) no coincide con el fichero de pesos (unos 39 MB): conviene verificar la integridad mediante el SHA-256 antes de usarlo en produccion.
- No hay pipeline declarado en Hugging Face ni documentacion de API de inferencia, lo que complica la integracion directa.
- Uso en produccion no validado: se trata de un checkpoint de competicion, sin garantias de robustez fuera del benchmark.

## Enlaces

- Hugging Face: https://huggingface.co/ryo818/HOTC2026-Amodal
- Repositorio de codigo de inferencia: https://github.com/RyogaYuzawa/hotc2026-hyperdam
- Paper de referencia (HyperDAM, WHISPERS 2026): no disponible como enlace directo en la informacion proporcionada
- Checkpoint SAM 3 de Meta (`sam3.pt`): no incluido en el repositorio; consultar la distribucion oficial de Meta
