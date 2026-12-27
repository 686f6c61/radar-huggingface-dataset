# vanch007/GNM-MLX

## Resumen

GNM-MLX es un repositorio de artefactos (pesos preconvertidos y ficheros de correspondencia) para ejecutar en Apple Silicon el sistema GNM (Google Neural Mesh) de Google, orientado al seguimiento facial 3D y la captura de movimiento de rostro. Lo publica el usuario vanch007 el 26 de diciembre de 2026 y actúa como dependencia de datos del proyecto `mlx-gnm`, una reimplementación en MLX que elimina cualquier dependencia en tiempo de ejecución de JAX, TensorFlow, PyTorch, LiteRT, Optax o Mitsuba. No es un modelo de lenguaje: es un conjunto de tres redes neuronales ligeras más un mapeador de blendshapes y utilidades de retargeting de mallas. El repo ocupa 3,5 GB (15 ficheros, aproximadamente 3,26 GiB declarados en la model card) y se distribuye bajo licencia Apache-2.0 heredada de los artefactos originales de Google. Los modelos base declarados son `google/gnm-v4` y `google/gnm-expression-mapper-v4`. Por su especialización —detección de landmarks 2D de 729 puntos, regresión 3D de identidad/expresión/pose de la cabeza y mapeo a blendshapes de OpenXR— es relevante para desarrolladores que quieran llevar tracking facial a macOS/iOS con el framework de Apple sin reescribir el pipeline desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de vision específicas para tracking facial (detectores de landmarks GLRMLX y regresor 3D GMRMLX sobre backbone ViT; mapeador a blendshapes OpenXR). Arquitectura exacta por componente no disponible |
| Parametros totales | No disponible de forma agregada. Aproximadamente 3,2 GB de pesos en safetensors repartidos en tres componentes (glr_edge_xxs ~32 MB, glr_vit_large ~1,5 GB, gmr_vit_large ~1,7 GB) mas 2,6 MB del mapeador de expresiones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo autoregresivo de texto; procesa imagenes/video) |
| Tipos de cuantizacion | No disponible (el repo publica pesos safetensors en la precision resultante de la conversion, sin cuantizaciones alternativas) |
| Idiomas soportados | No disponible (modelo de vision, sin entrada linguistica) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (acompañados de `graph.json` y `metadata.json` por componente), mas ficheros `.npz` para poses y correspondencias |

## Arquitectura y entrenamiento

El repositorio empaqueta cuatro piezas convertidas al formato de MLX. Por un lado, dos detectores de landmarks faciales 2D de 729 puntos (`glr_edge_xxs`, variante ligera de ~32 MB, y `glr_vit_large`, variante de alta precision de ~1,5 GB) agrupados bajo la nomenclatura GLRMLX. Por otro, un regresor 3D de identidad, expresion y pose de cabeza (`gmr_vit_large`, ~1,7 GB) implementado como GMRMLX y construido sobre un backbone ViT-large. Finalmente, un mapeador de blendshapes de ~2,6 MB que proyecta la expresion estimada a las 68 articulaciones que define `XR_ANDROID_face_tracking` de OpenXR. Cada componente incluye un grafico computacional serializado (`graph.json`) y metadatos junto a sus pesos.

Se distribuyen ademas utilidades no neuronales para retargeting entre topologias: `mhr_rest_pose.npz` (pose de reposo del Meta Human Rig, ~339 KB) y `mhr_to_gnm_correspondence.npz` (~565 KB), un mapa barycentrico de Voronoi 1 a 1 sobre 30.584 vertices de piel, acompanado de una hoja de control visual en PNG. No se aportan en la informacion disponible datos sobre el dataset de entrenamiento, numero de imagenes, composicion del mismo, tecnicas de aumento ni si hubo etapas de refuerzo o ajuste fino con datos sinteticos; estos detalles pertenecen a los repositorios upstream de Google. La model card excluye deliberadamente dos binarios Swift compilados (`vision_hand_cropper` y `vision_torso_tracker`), que deben compilarse desde el codigo fuente de `mlx-gnm`. El objetivo tecnico central de la conversion es eliminar el runtime de JAX y el resto del stack de Google, de modo que toda la inferencia ocurra en MLX sobre Apple Silicon sin dependencias externas.

## Capacidades

- Deteccion de landmarks faciales 2D con 729 puntos, en dos variantes de compromiso precision/velocidad (edge_xxs liger­a y ViT-large de alta precision).
- Regresion 3D completa de la cabeza: identidad, expresion facial y pose (rotacion y traslacion) a partir de la imagen de entrada.
- Mapeo de expresiones a 68 blendshapes compatibles con la extension OpenXR `XR_ANDROID_face_tracking`, listo para integrarse en ecosistemas XR.
- Retargeting entre topologias de malla: correspondencia precomputada de 30.584 vertices entre MHR (Meta Human Rig) y la malla GNM.
- Ejecucion pura en Apple Silicon con MLX, sin dependencias de JAX, TensorFlow, PyTorch, LiteRT, Optax ni Mitsuba en tiempo de ejecucion.
- Utilidades de apoyo para tracking de manos y torso (los binarios Swift citados), aunque deben construirse desde el codigo fuente.
- No se documentan capacidades de generacion de texto, razonamiento linguistico, tool calling, agentes, multilingueismo, audio ni vision general: el ambito es exclusivamente facial y 3D.

## Casos de uso

- Animacion de avatares en tiempo real en aplicaciones de videollamada o redes sociales: ejecutar `glr_edge_xxs` en local sobre Apple Silicon para seguir 729 landmarks a bajo coste y pasar la salida a `gmr_vit_large` para obtener la pose y expresion que animan el rig del avatar.
- Integracion en aplicaciones XR moviles con `XR_ANDROID_face_tracking`: el mapeador de 68 blendshapes del repo permite exportar las expresiones estimadas directamente al estandar OpenXR, de modo que un visor o un auricular compatible puede consumirlas sin retrabajo.
- Captura de movimiento de rostro (mocap) para produccion audiovisual en macOS: el pipeline completo de landmarks 2D y regresion 3D sobre MLX permite grabar referencias faciales en un MacBook Pro aislado, sin depender de servidores ni GPUs dedicadas.
- Prototipado de efectos de realidad aumentada en iOS/macOS: usar `mhr_to_gnm_correspondence.npz` para adaptar animaciones faciales preexistentes de un rig MHR al rig GNM sin recalcular correspondencias en tiempo de ejecucion.
- Investigacion academica de tracking facial reproducible: como pesos en safetensors con licencia permisiva y sin backend pesado, facilita la reproduccion de experimentos sobre deteccion de landmarks de 729 puntos y regresion 3D de cabeza sin lidiar con entornos JAX/TensorFlow.
- Pruebas de QA de pipelines de vision: la hoja de control `mhr_to_gnm_correspondence_qa.png` y los ficheros NPZ permiten verificar visualmente la calidad del retargeting entre mallas antes de desplegar en produccion.
- Herramientas de accesibilidad y rehabilitacion en macOS: detectar la expresion facial en video local para senalar fatiga, asimetrias o ejercicios faciales sin enviar imagenes a la nube, gracias a la ejecucion on-device en MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: alrededor de 3,3 GiB solo para los pesos en precision de repositorio; con activaciones y buffers de inferencia, cabe con holgura en cualquier Mac Apple Silicon con 8 GB o mas de memoria unificada si se carga un componente a la vez, y requiere 16 GB o mas para cargar simultaneamente `glr_vit_large` (~1,5 GB) y `gmr_vit_large` (~1,7 GB).
- GPU recomendadas: cualquier chip Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max, Ultra). No esta pensado para GPUs NVIDIA/AMD, ya que MLX es exclusivo de Apple.
- Cabe en hardware consumer: si, en Macs consumer con memoria unificada. La ruta `glr_edge_xxs` (~32 MB) cabe incluso en dispositivos con muy poca RAM.
- Opciones de despliegue: MLX como runtime principal, via el repositorio `vanch007/mlx-gnm`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GNM-MLX (`vanch007/GNM-MLX`) | Tracking facial 3D en MLX | ~3,26 GiB | Imagen por fotograma | Apache-2.0 | Hugging Face + `vanch007/mlx-gnm` |
| GNM original (`google/gnm-v4` y `google/gnm-expression-mapper-v4`) | Tracking facial 3D en stack Google (JAX/LiteRT) | No disponible | Imagen por fotograma | Apache-2.0 | Hugging Face + `google/GNM` |
| MediaPipe Face Landmarker (Google) | Tracking facial ligero multiplataforma | Decenas de MB (no disponible exacto) | Imagen por fotograma | Apache-2.0 | Distribucion oficial Google |
| Apple ARKit face tracking | Tracking facial nativo Apple | Integrado en el SO | Imagen por fotograma | Propietaria | Solo Apple, sin pesos publicos |

El principal comparable es el GNM upstream de Google: mismo modelo, misma licencia Apache-2.0, pero con runtime JAX/LiteRT. GNM-MLX reduce las dependencias a MLX, a cambio de quedar restringido a Apple Silicon. Frente a MediaPipe Face Landmarker, GNM-MLX ofrece regresion 3D completa de identidad y expresion y mapeo a OpenXR, aunque con un consumo de memoria notablemente mayor (~3,3 GiB frente a decenas de MB). Frente a ARKit, GNM-MLX es abierto y auditable, mientras que la solucion de Apple es propietaria y no publica pesos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no sirve para generacion de texto, razonamiento ni dialogos; quien lo integre en un pipeline debe aportar esos componentes fuera.
- Solo Apple Silicon: el formato MLX no funciona en Linux, Windows ni GPU NVIDIA/AMD. Para desplegar en otros entornos hay que usar el GNM original de Google.
- Ausencia de datos sobre sesgos y calidad: no se publican evaluaciones ni metricas por grupo demografico, iluminacion, oclusion o calidad de imagen, por lo que su comportamiento en condiciones adversas (gafas, barba espesa, piel oscura en baja luz, perfiles extremos) no esta cuantificado.
- Riesgo de fallo o alucinacion de landmarks: en imagenes fuera de dominio, los detectores pueden producir mallas plausibles pero incorrectas; conviene validar con la hoja de control incluida y con umbrales de confianza.
- Precisión numérica: los pesos se publican en safetensors sin cuantizaciones alternativas oficiales; no hay numeros verificados de latencia ni throughput en el repositorio.
- Licencia Apache-2.0: permisiva para uso comercial, pero conviene mantener los avisos de atribucion hacia Google y hacia los artefactos upstream.
- Repositorio muy reciente (creado el 26 de diciembre de 2026, cero descargas y cero likes): sin comunidad que haya testeado exhaustivamente la conversion, lo que supone un riesgo de madurez para produccion.
- Dos utilidades (`vision_hand_cropper` y `vision_torso_tracker`) no se incluyen como binarios y hay que compilarlas desde `mlx-gnm`, lo que anade friccion al despliegue.
- La correspondencia MHR a GNM esta precomputada para 30.584 vertices; topologias de malla distintas exigen recalcularla.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vanch007/GNM-MLX
- Repositorio MLX de implementacion: https://github.com/vanch007/mlx-gnm
- Repositorio upstream de Google GNM: https://github.com/google/GNM
- Modelo base en Hugging Face: https://huggingface.co/google/gnm-v4
- Mapeador de expresiones upstream: https://huggingface.co/google/gnm-expression-mapper-v4
