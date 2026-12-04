# webbrain-one/webbrain-compass-vld-v6-2b-gguf

## Resumen

WebBrain Compass VLD v6 2B es un modelo de decisión multimodal (texto e imagen) orientado a la automatización de tareas en el navegador, desarrollado por webbrain-one como parte de su agente de navegador open source WebBrain. Se construye sobre la arquitectura Liquid LFM3-VL-2B y se distribuye en formato GGUF para ejecución local con llama.cpp y WebGPU, lo que permite desplegarlo directamente dentro del navegador o en hardware de consumo.

El modelo resuelve el problema de la toma de decisiones de un agente web: interpretar el DOM, capturas de pantalla y llamadas a herramientas para seleccionar la siguiente acción en flujos multi-paso. Con 1.728.801.600 parámetros reales y un proyector multimodal independiente, está diseñado para ser ligero y rápido en lugar de maximizar conocimiento general.

Su relevancia actual radica en que, según la model card, supera a su base LFM3-VL-2B en ocho suites de texto (34,2% frente a 26,7%), en tres suites visuales y de navegador (68,1% frente a 63,5%) y en MiniWoB++ (45,0% frente a 17,5%), acercándose a modelos mucho mayores como LFM2.5-24B-A2B en tareas de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Liquid LFM3-VL (base LFM3-VL-2B) con proyector visual independiente |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (configurado en el ejemplo de llama-server) |
| Tipos de cuantizacion | Q4_K_M (1,1 GB), Q8_0 (1,8 GB), BF16 (3,3 GB); proyector mmproj en F16 (362 MB) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp / WebGPU) |

## Arquitectura y entrenamiento

El modelo parte de LFM3-VL-2B, una arquitectura transformer multimodal de Liquid AI, y añade un proyector visual en F16 que se carga por separado en llama.cpp (`--mmproj`). La pipeline declarada es image-text-to-text, por lo que acepta tanto texto como imágenes (capturas de pantalla) como entrada. El contexto operativo documentado en el ejemplo de despliegue es de 16.384 tokens.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card sí indica que el entrenamiento incluyó tareas de la misma familia que las evaluadas en MiniWoB++, aunque la evaluación usó semillas nuevas. La especialización está claramente orientada a tareas de agente web: entrada de texto general, tool calling y tareas basadas en DOM, además de dos suites basadas en capturas de pantalla.

## Capacidades

- Generación de texto y razonamiento general, con especialización en tareas de decisión para agentes.
- Comprensión de imágenes: procesa capturas de pantalla de páginas web mediante el proyector multimodal.
- Comprensión de DOM: resuelve tareas basadas en la estructura del documento.
- Tool calling / function calling: incluido en el grupo de suites de texto evaluadas.
- Automatización de navegador multi-paso: completó 18 de 40 episodios de MiniWoB++.
- Modo de razonamiento conmutable: el ejemplo de despliegue incluye `--reasoning off`, lo que sugiere soporte de etiquetas think.
- Ejecución local e in-browser: compatible con llama.cpp y WebGPU.
- Capacidades multilingües: no disponible.

## Casos de uso

- Automatización de tareas repetitivas en el navegador: el modelo decide la siguiente acción (clic, escritura, navegación) a partir del DOM y de capturas de pantalla, adecuado por su entrenamiento específico en MiniWoB++ y suites de navegador.
- Agente web embebido en el propio navegador: con la cuantización Q4_K_M de 1,1 GB y WebGPU, puede ejecutarse en el cliente sin servidor, lo que encaja en extensiones y aplicaciones web que necesitan privacidad y baja latencia.
- Rellenado y extracción de formularios: interpreta la estructura del DOM para localizar campos y generar valores, usando tool calling para emitir acciones estructuradas.
- Asistente de lectura de páginas y PDF: la pipeline image-text-to-text permite responder preguntas sobre contenido visual de documentos capturados como imagen.
- Enrutamiento de decisiones en pipelines de agentes: actúa como modelo pequeño de decisión que selecciona la siguiente herramienta o paso, reduciendo coste frente a modelos mayores en cada iteración.
- Pruebas automatizadas de interfaz: puede generar y validar secuencias de interacción sobre páginas web en entornos de CI, aprovechando su rendimiento en tareas de navegador.
- Despliegue en hardware de consumo: con 1,1-1,8 GB de pesos, es viable en portátiles y equipos sin GPU dedicada de gama alta para prototipos de agentes.

## Benchmarks y rendimiento

| Benchmark | Compass VLD v6 2B | LFM3-VL-2B | LFM2.5-24B-A2B |
|---|---:|---:|---:|
| Ocho suites de entrada de texto | 34,2% | 26,7% | 33,4% |
| Tres suites visuales y de navegador | 68,1% | 63,5% | no disponible |
| MiniWoB++ | 45,0% | 17,5% | 0,0% |

La evaluación del 2 de diciembre de 2026 usó muestras fijas con respuestas visibles o resultados de tarea. Las puntuaciones de grupo son medias no ponderadas con cobertura completa de suites. Compass y LFM3-VL-2B se evaluaron en Q8_0 GGUF, y LFM2.5-24B-A2B en Q4_K_M. MiniWoB++ usó ocho tareas con cinco semillas cada una y un límite de salida de 512 tokens.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5 GB para Q4_K_M, 2,2 GB para Q8_0 y 3,7 GB para BF16, sumando el proyector visual F16 de 362 MB y el contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16; GPU integradas o de gama baja son suficientes para Q4_K_M.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y en muchos portátiles, así como en ejecución por CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), WebGPU para ejecución en navegador; compatibilidad declarada con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento texto | Rendimiento navegador | Licencia |
|---|---|---|---|---|---|
| WebBrain Compass VLD v6 2B | 1,73 B | 16.384 | 34,2% | 68,1% / 45,0% MiniWoB++ | lfm1.0 |
| LFM3-VL-2B | no disponible | no disponible | 26,7% | 63,5% / 17,5% MiniWoB++ | no disponible |
| LFM2.5-24B-A2B | 24 B (MoE, activos no disponibles) | no disponible | 33,4% | 0,0% MiniWoB++ | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: presente como en cualquier modelo de 1,7 B; no se documentan mitigaciones específicas.
- Contexto limitado a 16.384 tokens, insuficiente para páginas muy extensas o historiales de agente largos.
- Idiomas soportados no documentados; el rendimiento fuera del inglés no está garantizado.
- Licencia lfm1.0 (etiquetada como "other"): es necesario revisar los términos antes de uso comercial, ya que las restricciones no se detallan en la ficha.
- La evaluación incluyó tareas de la misma familia que el entrenamiento (MiniWoB++), lo que puede inflar los resultados frente a entornos reales.
- El modelo está especializado en decisiones de agente web; su conocimiento general y sus capacidades de código o matemáticas no están documentadas y probablemente sean limitadas.
- El uso del modo de razonamiento requiere gestión explícita de las etiquetas think en el prompt.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/webbrain-one/webbrain-compass-vld-v6-2b-gguf
- Modelo base: https://huggingface.co/webbrain-one/webbrain-compass-vld-v6-2b
- Web oficial de WebBrain: https://webbrain.one/
- Repositorio GitHub de WebBrain: https://github.com/webbrain-one/webbrain
