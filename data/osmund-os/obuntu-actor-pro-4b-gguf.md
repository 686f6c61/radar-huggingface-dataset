# osmund-os/obuntu-actor-pro-4b-GGUF

## Resumen

OSmund Actor Pro 4B (GRPO v7) GGUF es un modelo vision-lenguaje de aproximadamente 3.880 millones de parámetros, desarrollado por osmund-os (antes Obuntu), derivado de mPLUG/GUI-Owl-1.5-4B-Instruct. Su objetivo concreto es el grounding de interfaz gráfica: a partir de una instrucción en texto y una captura de pantalla, predice la coordenada sobre la que hacer clic. Está pensado como el componente "actor" del sistema OSmund Pilot, es decir, el responsable de localizar el elemento objetivo dentro de un bucle de automatización de escritorio.

La relevancia de esta versión radica en que el 27 de diciembre de 2026 se publicaron los pesos correspondientes al ajuste GRPO v7, que sustituye a v1 en el repositorio manteniendo disponible la versión anterior bajo la etiqueta `grpo-v1`. El modelo se distribuye en formato GGUF cuantizado en 4 bits (IQ4_XS, 2,17 GB) junto con un proyector de visión `q8_0` (454 MB), de modo que puede ejecutarse con llama.cpp/llama-server en GPU de consumo, y su vocabulario está podado a 97.344 tokens para uso únicamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (image-text-to-text) derivada de mPLUG/GUI-Owl-1.5-4B-Instruct; detalles internos de la arquitectura no disponibles |
| Parametros totales | 3.882.712.576 (aproximadamente 3,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso configura `-c 4096`) |
| Tipos de cuantizacion | Pesos de texto IQ4_XS (4 bits, 2,17 GB) y proyector de vision `q8_0` (454 MB) |
| Idiomas soportados | Ingles (unico idioma declarado; vocabulario podado a 97.344 tokens) |
| Licencia | MIT |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de mPLUG/GUI-Owl-1.5-4B-Instruct, un modelo vision-lenguaje orientado a comprensión y grounding de interfaces, y se especializa en la tarea de predicción de coordenadas ("dónde hacer clic") condicionada por una instrucción textual. En distribución GGUF se acompaña de un proyector de visión independiente (`--mmproj`), que debe cargarse junto a los pesos de lingüístico para procesar las imágenes.

El entrenamiento realizado por el autor consistió en un ajuste QLoRA SFT sobre GroundCUA, Jedi, OS-Atlas y recortes sintéticos, seguido de varias rondas de GRPO (v1, v4 y v7). La iteración v7 se entrenó con 578 prompts: 416 procedentes de una máquina virtual GNOME y 162 de GroundCUA, seleccionados porque v4 los resolvía correctamente solo en parte de los intentos. El código y los resultados completos, incluidos los intentos fallidos, están publicados en el repositorio `osmund-os/obuntu-ai`. No se detallan en la información disponible la composición exacta del dataset, el número de tokens de entrenamiento ni si se emplearon técnicas como RLHF o DPO.

## Capacidades

- Grounding de interfaz gráfica: dada una captura de pantalla y una instrucción en inglés, devuelve la posición a cliquear.
- Comprensión imagen-texto (pipeline `image-text-to-text`).
- Uso previsto dentro de una cascada de tres etapas con recorte y zoom (crop-zoom), que es la configuración con la que se reportan los resultados.
- Integración con agentes de "computer use": forma parte del sistema OSmund Pilot y se distribuye también mediante `obuntu-model-fetch pilot`.
- Ejecución local en llama.cpp con soporte de salida JSON vía `--jinja`.
- Multilingüe: no, solo inglés.

## Casos de uso

- Automatización de escritorio GNOME/Linux: el modelo actúa como actor que traduce una instrucción en lenguaje natural en un clic concreto sobre la pantalla, integrándose en un bucle de agente que captura pantalla, consulta al modelo y ejecuta el clic.
- RPA ligera en equipos sin GPU de centro de datos: al caber en 4 bits en una GPU de consumo, permite desplegar agentes de clic en estaciones de trabajo locales con un servidor llama.cpp.
- Pruebas de interfaz guiadas por instrucciones: un pipeline de QA puede pedir "pulsa el botón de guardar" y usar la predicción de coordenadas para verificar que el control es localizable por un modelo, como señal adicional de accesibilidad.
- Asistentes de accesibilidad con control por voz: la instrucción dictada se traduce en coordenadas para operar la interfaz, aprovechando su soporte de imágenes de escritorio.
- Enrutamiento en flujos con recorte y zoom: en pantallas 4K, la cascada de crop-zoom descrita por el autor permite refinar la localización en pasos sucesivos, útil en aplicaciones con controles pequeños.
- Investigación en computer use y grounding: los benchmarks publicados sobre ScreenSpot-v2, ScreenSpot-Pro, OSWorld-G y UI-Vision lo convierten en una referencia reproducible con pesos abiertos para comparar métodos de grounding.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en la misma sesión con una GPU de portátil RTX 2000 Ada (55-75 W), el mismo proyector y la misma cascada de recorte y zoom de tres etapas. Todos los valores son de la cascada, no de un pase único. Los p-valores son McNemar exacto sobre ítems emparejados.

| Benchmark | n | GRPO v1 | GRPO v7 | Gana / pierde | p |
|---|---:|---:|---:|---:|---:|
| OSWorld-G | 510 | 68,04 % | 71,37 % | 28 / 11 | 0,0095 |
| UI-Vision (basic, functional, spatial) | 900 | 32,56 % | 35,89 % | 59 / 29 | 0,0018 |
| ScreenSpot-v2 | 1.272 | 91,43 % | 93,24 % | 32 / 9 | 0,0004 |
| ScreenSpot-Pro | 1.581 | 63,50 % | 65,15 % | 93 / 67 | 0,048 |
| GroundCUA, seis aplicaciones retenidas (split interno) | 741 | 63,43 % | 65,86 % | 39 / 21 | 0,027 |

Dato adicional: en el split espacial de UI-Vision, v7 obtiene 22,7 %, sin mejora real respecto a v1. En modo de pase único sin crop-zoom, v1 obtendría 40,48 % en ScreenSpot-Pro; v7 no se ha medido sin la cascada.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete del repositorio ocupa 4,7 GB; con pesos IQ4_XS de 2,17 GB y proyector `q8_0` de 454 MB, la carga cabe holgadamente en GPU con más de 4-5 GB libres, antes de contar la caché KV.
- GPU recomendadas: cualquier GPU con soporte de llama.cpp; el autor reporta medidas en una RTX 2000 Ada (55-75 W) de portátil.
- ¿Cabe en GPU de consumo?: sí; con 4-6 GB de VRAM o superiores se puede cargar el modelo y el proyector.
- Opciones de despliegue: llama.cpp / `llama-server` (opciones usadas por el autor: `-ngl 99 -c 4096 --image-min-tokens 1024 --flash-attn on --jinja`). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.
- Descarga gestionada: comando `obuntu-model-fetch pilot`, con sumas de verificación en `SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato |
|---|---|---|---|---|---|
| osmund-os/obuntu-actor-pro-4b-GGUF (GRPO v7) | 3,9 B | no disponible | ScreenSpot-v2 93,24 %; ScreenSpot-Pro 65,15 %; OSWorld-G 71,37 % (cascada) | MIT | GGUF |
| mPLUG/GUI-Owl-1.5-4B-Instruct (modelo base) | no disponible | no disponible | no disponible en la información dada | no disponible | no disponible |
| Alternativas de grounding GUI (otros tamaños) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información ofrecida de cifras comparativas de terceros; el autor sí compara v7 con su propia versión GRPO v1, con las diferencias mostradas en la tabla de benchmarks.

## Limitaciones y advertencias

- Las instrucciones espaciales son débiles: 22,7 % en el split espacial de UI-Vision, sin mejora respecto a v1.
- Los resultados publicados corresponden a la cascada de recorte y zoom; en pase único sobre pantallas 4K el rendimiento cae de forma notable (v1: 40,48 % en ScreenSpot-Pro). v7 no se ha medido sin cascada.
- OSWorld-G se reporta sobre 510 ítems, excluyendo 54 ítems de rechazo; no se ha evaluado el conjunto completo de 564 ni el conjunto completo de UI-Vision de 5.479 ítems.
- Existen pantallas casi duplicadas respecto al entrenamiento SFT: 3 ítems de OSWorld-G y 20 de UI-Vision se parecen mucho a capturas públicas de entrenamiento.
- El modelo predice una posición: no verifica si el clic es seguro ni si es deseado, por lo que requiere salvaguardas externas en producción.
- Solo inglés; el vocabulario está podado a 97.344 tokens.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base mPLUG/GUI-Owl-1.5-4B-Instruct y de los datasets empleados (GroundCUA, Jedi), no detalladas aquí.
- Riesgo de alucinación de coordenadas cuando el elemento no está presente: no hay mecanismo de abstención documentado.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/osmund-os/obuntu-actor-pro-4b-GGUF
- Modelo base: https://huggingface.co/mPLUG/GUI-Owl-1.5-4B-Instruct
- Proyecto OSmund: https://osmund.uk
- Código y resultados de entrenamiento: https://github.com/osmund-os/obuntu-ai/blob/master/docs/models/actor-pro-ab.md
- Dataset ServiceNow/GroundCUA: https://huggingface.co/datasets/ServiceNow/GroundCUA
- Dataset xlangai/Jedi: https://huggingface.co/datasets/xlangai/Jedi
- Dataset osmund-os/obuntu-desktop-gym-v1: https://huggingface.co/datasets/osmund-os/obuntu-desktop-gym-v1
