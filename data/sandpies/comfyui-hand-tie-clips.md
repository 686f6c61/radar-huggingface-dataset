# sandpies/ComfyUI-Hand-Tie-Clips

## Resumen

Hand Tie Clips es un conjunto de nodos personalizados para ComfyUI, desarrollado por el usuario sandpies, que actúa como capa de orquestación sobre el modelo de generación de vídeo MiniMax H3. No se trata de un modelo de pesos en sí, sino de una herramienta de flujo de trabajo que permite encadenar múltiples generaciones de vídeo (hops) de entre 5 y 15 segundos cada una, manteniendo coherencia de identidad y continuidad visual entre tomas. El repositorio tiene un tamaño de 0,2 GB y acumula 129 descargas y 13 me gusta.

La propuesta central es la generación de vídeo multi-toma a partir de un único nodo: el usuario redacta tarjetas de plano, gestiona imágenes de referencia y voces sobre un carril visual, y puede bloquear o repetir tomas individuales desde una caché sin pérdida. Incluye funcionalidades de intercambio guiado de personaje y cabeza, así como reescalado hasta 2 MP. La licencia es MIT y la librería declarada es minimax-h3, con pipeline de image-to-video.

Es relevante para creadores que necesitan producir piezas de vídeo de varios minutos con continuidad narrativa (videoclips, cortometrajes, selfies caminando) sin cortes ni saltos de identidad entre planos, algo que los modelos de vídeo de clip único no resuelven por sí solos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (nodos de orquestación sobre MiniMax H3; no es un modelo de pesos propio) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (repositorio de código y nodos; 0,2 GB) |

## Arquitectura y entrenamiento

No se dispone de información sobre arquitectura de red neuronal, datos de entrenamiento, número de tokens ni procesos de RLHF o DPO, ya que este repositorio no contiene un modelo entrenado sino nodos de ComfyUI que envuelven el modelo MiniMax H3. La arquitectura funcional del proyecto se organiza en pestañas de interfaz: SCRIPT (modos Simple y Shots), REFS (etiquetas @ y modificación de referencias), TIMELINE (tablero de retakes), MEDIA (clips, voces y lip-sync) y WRITE (asistente de borrador con servidor local compatible con OpenAI). Destaca el uso de una caché sin pérdida para permitir repeticiones selectivas de tomas individuales sin regenerar el resto de la secuencia.

La innovación técnica principal es el encadenamiento multi-hop con control de uniones: el sistema permite inspeccionar los fotogramas exactos de la unión entre tomas y bloquear las que se desean conservar. También incorpora un archivo de audio maestro que fija el lip-sync a lo largo de toda la pieza y un modo de reescalado en segunda pasada hasta 2 MP.

## Capacidades

- Generación de vídeo multi-toma encadenado a partir de un solo nodo, con tomas de 5 a 15 segundos cada una.
- Modo Simple para prompts estándar de MiniMax H3 (ref2va / t2va de 6 campos) o prosa libre, con segunda pasada de reescalado.
- Modo Shots para redactar tarjetas de plano por hop con control de cámara, encuadre, ritmo y uniones.
- Gestión de hasta 9 imágenes de referencia de personaje o escenario con etiquetas estables, numeración de sujeto y topes de megapíxeles por foto.
- Programación de referencias por hop (rides hops) y clips de voz por personaje sin cadenas de Load Image.
- Tablero de retakes con bloqueo de tomas y repetición selectiva desde caché sin pérdida.
- Carga de fotograma inicial, hasta 3 vídeos de referencia, 3 clips de timbre de voz, música de fondo con auto-ducking y archivo de audio maestro para lip-sync global.
- Intercambio guiado de personaje y cabeza (character/head swaps).
- Asistente de borrador WRITE (experimental) que conecta con servidores locales compatibles con OpenAI (nInfer, LM Studio, llama.cpp) para proponer películas, redactar tarjetas de plano y editar hops individuales.
- Compatibilidad con Classic LiteGraph y ComfyUI Vue Nodes 2.0.

## Casos de uso

- Videoclips musicales de una sola toma: el archivo de audio maestro fija el lip-sync durante toda la pieza y el encadenamiento multi-hop permite cubrir varios minutos sin cortes visibles, como demuestra el ejemplo de 2:03 incluido en la model card.
- Cortometrajes narrativos con continuidad de personaje: las hasta 9 imágenes de referencia con etiquetas estables y la programación por hop mantienen la identidad del personaje entre planos de distinto encuadre y localización.
- Selfies caminando y planos subjetivos largos: el ejemplo de 65 segundos en una toma con reescalado muestra la capacidad de mantener coherencia en movimientos de cámara continuos.
- Escenas con cambio de localización: el ejemplo de dos personas de 52 segundos que transita de calle a paseo marítimo y a banco ilustra el uso para secuencias que requieren continuidad espacial entre ubicaciones.
- Producción iterativa con control de calidad: el tablero de retakes permite bloquear las tomas aprobadas y repetir solo la defectuosa desde caché, lo que reduce coste y tiempo en flujos de posproducción.
- Doblaje y sincronización de voz: los clips de timbre de voz por personaje y el lip-sync global facilitan escenas dialogadas o narradas con varias voces.
- Intercambio de personaje en material existente: los swaps guiados de personaje y cabeza sirven para sustituir protagonistas en tomas ya generadas sin regenerar la secuencia completa.
- Previsualización y borrador asistido: el asistente WRITE, conectado a un servidor local, permite esbozar la estructura de planos antes del render final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; dependerá del modelo MiniMax H3 subyacente y de su cuantización, no de estos nodos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (Classic LiteGraph y Vue Nodes 2.0); el asistente WRITE requiere un servidor local compatible con OpenAI como nInfer, LM Studio o llama.cpp.
- Latencia y throughput: no disponibles.
- Espacio en disco: el repositorio ocupa 0,2 GB, sin contar los pesos del modelo MiniMax H3 que deben obtenerse por separado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (nodos de orquestación multi-toma para generación de vídeo).

## Limitaciones y advertencias

- No es un modelo de pesos: requiere el modelo MiniMax H3 y ComfyUI para funcionar; el repositorio solo contiene nodos y utilidades.
- El asistente WRITE está marcado como trabajo en curso y experimental; no es un piloto automático totalmente desatendido y requiere revisión humana.
- El modo hand_tie de 10 hops aparece como retirado en la model card, lo que sugiere cambios de API o de flujo entre versiones.
- Los idiomas soportados no están declarados; la interfaz y la documentación están en inglés.
- No se han publicado datos de sesgos, tasas de alucinación visual ni métricas de calidad objetivas.
- La licencia MIT cubre el código del repositorio, pero el uso comercial del modelo MiniMax H3 subyacente puede estar sujeto a sus propias condiciones, no especificadas aquí.
- El repositorio tiene un volumen de adopción reducido (129 descargas, 13 me gusta), por lo que la comunidad y el soporte son limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sandpies/ComfyUI-Hand-Tie-Clips
- Demostración interactiva de la interfaz: https://sandpies.github.io/ComfyUI-Hand-Tie-Clips/demo.html
- Repositorio GitHub (referenciado en las imágenes): https://github.com/sandpies/ComfyUI-Hand-Tie-Clips
