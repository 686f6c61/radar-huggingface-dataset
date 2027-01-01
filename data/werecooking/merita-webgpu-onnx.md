# WeReCooking/MeRiTA-WebGPU-ONNX

## Resumen

MeRiTA-WebGPU-ONNX es un paquete de pesos en formato ONNX publicado por WeReCooking para ejecutar el pipeline de reconstruccion corporal 3D de SAM 3D Body (DINOv3 ViT-H+) en el navegador mediante WebGPU. El modelo base es `facebook/sam-3d-body-dinov3`, de Meta, y este repositorio redistribuye conversiones cuantizadas a 8 bits del backbone y los decodificadores, junto con utilidades auxiliares (eliminacion de fondo BiRefNet, redes faciales GNM, CLIP para Hi3D) y el rig corporal en formato NumPy.

El problema que resuelve es la ejecucion sin PyTorch de las etapas de inferencia de ComfyUI-MeRiTA dentro de una pagina web: separa el trabajo en grafos ONNX independientes que se encadenan en un orden concreto (`meta` → `crop` → `backbone` → `body` → `handcrop` → `backbone` → `hand` → `merge`). Es relevante para desarrolladores que quieran reconstruccion corporal 3D y rigging en cliente, sin servidor GPU, aunque el autor advierte de que el backbone no se ha probado todavia en una GPU real.

El repositorio ocupa 10,0 GB e incluye tambien variantes de eliminacion de fondo optimizadas para los limites de memoria de los navegadores. La licencia es la SAM License de Meta, con condiciones especificas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 3D Body sobre backbone DINOv3 ViT-H+ (convertido a grafos ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision 3D, no de texto; crops de 512 × 512) |
| Tipos de cuantizacion | INT8 (backbone re-cuantizado a 8 bits; decodificadores en punto flotante derivados de INT8); fp16 en CLIP; precision completa en redes faciales GNM |
| Idiomas soportados | no disponibles |
| Licencia | SAM License (Meta), `license_name: sam-license` |
| Formato de pesos | ONNX (`.onnx` + `.bin` externos), NumPy (`.npz`) y JSON |

## Arquitectura y entrenamiento

No se proporcionan detalles de entrenamiento: el repositorio es una conversion y empaquetado de pesos, no un modelo entrenado desde cero. El componente principal es SAM 3D Body con backbone DINOv3 ViT-H+, del que se exportan grafos ONNX separados: `backbone.onnx` + `backbone.bin` generan caracteristicas de imagen con pesos de 8 bits; `body.onnx`, `hand.onnx` y `merge.onnx` (con `decoder.bin`) implementan los decodificadores, el rig corporal y la fusion de manos; `meta.onnx`, `crop.onnx` y `handcrop.onnx` preparan recortes. Los grafos ejecutan codigo nativo de ComfyUI a partir de los pesos que MeRiTA usa (`Comfy-Org/sam-3d-body`, INT8 decodificado a punto flotante).

La innovacion practica esta en el empaquetado para WebGPU: los joins y splits de BiRefNet (hasta 1024 piezas) se reconstruyen como arboles para respetar los limites de memoria de GPU de los navegadores; las convoluciones deformables se expresan como un GridSample por posicion de kernel y las teselas de imagen mediante reshape. Ademas, `hand` y `merge` exigen exactamente 4 fotogramas (8 crops de mano), por lo que el ultimo grupo debe rellenarse.

## Capacidades

- Estimacion de cuerpo 3D (superficie corporal y rig) a partir de imagenes o video, con backbone DINOv3 ViT-H+.
- Reconstruccion de manos y fusion con el cuerpo (`hand`, `merge`) sobre grupos de exactamente 4 fotogramas.
- Manejo de video: el grafo `body` admite cualquier numero de fotogramas.
- Rigging: rig corporal exportado como `rig.npz` y `rig.json` para ejecutar el resto del codigo de ComfyUI y MeRiTA sin PyTorch.
- Eliminacion de fondo: BiRefNet en dos variantes (`birefnet/` y `birefnet2/`).
- Redes faciales y modelo de cabeza GNM: `google/glr-v4` y `google/gmr-v4` convertidos de TFLite a ONNX.
- Representacion CLIP (openai/clip-vit-large-patch14, fp16) con el vector pooled de 1024 valores como salida, para Hi3D.
- Inferencia en navegador con WebGPU.
- No disponible: generacion de texto, tool calling, agentes, razonamiento, codigo o capacidades multilingues.

## Casos de uso

- **Avatares 3D en el navegador**: el pipeline web permite pasar de un recorte de persona a un rig corporal sin servidor, usando los grafos ONNX en WebGPU; adecuado para probadores virtuales y configuradores de ropa en comercio electronico.
- **Animacion y motion capture desde video**: `body` acepta cualquier numero de fotogramas y estima cuerpo 3D por fotograma; util para previsualizar capturas de movimiento de bajo coste antes de una grabacion completa.
- **Rigging sin PyTorch en entornos de edicion**: `rig.npz` y `rig.json` permiten ejecutar el rig de muñeco de forma independiente en JavaScript o Python ligero, integrándose en herramientas de retoque o videojuego.
- **Captura de manos para animacion facial y manual**: los grafos `handcrop`, `hand` y `merge` reconstruyen manos en grupos de cuatro fotogramas, util para tutoriales interactivos o gestos sobre interfaz.
- **Eliminacion de fondo en cliente**: las variantes BiRefNet procesan imagenes sin salir del navegador, con menos memoria intermedia que la exportacion directa de ComfyUI; apropiado para aplicaciones de fotografia privacy-first.
- **Prototipado de investigacion en reproductibilidad**: al conservar la equivalencia numerica con ComfyUI (diferencia mediana de 0,65 mm y peor caso de 4,0 mm en la superficie corporal sobre cuatro fotogramas), sirve para replicar resultados de investigacion en escritorio y navegador.
- **Extraccion de caracteristicas de imagen para Hi3D**: el CLIP fp16 con vector pooled de 1024 valores (error relativo 0,002 frente a PyTorch) permite alimentar modelos de generaracion 3D en cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta comparaciones de fidelidad frente a las implementaciones de referencia:

| Comparacion | Resultado |
|---|---|
| MeRiTA-WebGPU-ONNX frente a ComfyUI (INT8), superficie corporal, 4 fotogramas | mediana 0,65 mm, peor caso 4,0 mm |
| BiRefNet ONNX en CPU frente a ComfyUI | mismas mascaras |
| GLR/GMR ONNX frente a TFLite (un rostro) | landmarks dentro de 0,001 pixel |
| CLIP ONNX fp16 frente a PyTorch (rel. error) | 0,002 |

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explicita; el cuerpo ocupa 1,4 GB en disco y el repositorio completo 10,0 GB. Los pesos estan cuantizados a INT8 en el backbone y en punto flotante en los decodificadores, por lo que la memoria en GPU del navegador sera del orden de los pocos GB del conjunto de grafos.
- **GPU recomendadas**: no especificadas. El autor indica que el backbone no se ha ejecutado todavia en una GPU real y que BiRefNet tampoco se ha ejecutado de principio a fin en GPU.
- **Compatibilidad con GPU de consumo**: no confirmada; el requisito es WebGPU, disponible en navegadores modernos sobre sus GPU integradas o dedicadas.
- **Opciones de despliegue**: navegador con WebGPU; exportacion ONNX consumible desde runtimes ONNX y de ComfyUI. No se mencionan vLLM, llama.cpp, TGI ni Ollama (no aplicables a este pipeline de vision).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Pros | Contras |
|---|---|---|---|---|---|
| MeRiTA-WebGPU-ONNX | SAM 3D Body (DINOv3 ViT-H+) en ONNX, cuantizado INT8 | ONNX + rig NumPy | SAM License | Ejecucion en WebGPU, sin PyTorch; fidelidad verificada frente a ComfyUI | No probado en GPU real para backbone y BiRefNet; 10 GB de repo |
| facebook/sam-3d-body-dinov3 (modelo base) | SAM 3D Body original | Pesos de PyTorch | SAM License | Referencia oficial de Meta | Requiere PyTorch y servidor |
| Comfy-Org/sam-3d-body (INT8) | SAM 3D Body para ComfyUI | Pesos para ComfyUI | SAM License | Base de la comparacion; resultados identicos en CPU | Entorno ComfyUI, no navegador |
| onnx-community/BiRefNet-ONNX | BiRefNet en ONNX (componente auxiliar) | ONNX | MIT | Eliminacion de fondo, alternativa MIT | Solo segmenta, no reconstruye cuerpo 3D |

No hay datos de rendimiento (benchmarks) que permitan una comparativa cuantitativa mas alla de las fidelidades reportadas arriba.

## Limitaciones y advertencias

- **Sin prueba en GPU**: el backbone no se ha ejecutado en una GPU real y las variantes BiRefNet no se han completado en GPU; el rendimiento real en WebGPU es incierto.
- **Restriccion de fotogramas**: `hand` y `merge` exigen exactamente 4 fotogramas (8 crops de mano); hay que rellenar el ultimo grupo, lo que puede introducir artefactos en secuencias cortas.
- **Licencia SAM**: `sam-license` de Meta es licencia "other", con condiciones que deben revisarse antes de uso comercial o redistribucion; conviene leer el archivo LICENSE del repo.
- **Sesgos y alucinacion**: no hay datos sobre sesgos demograficos ni sobre tasas de error de reconstruccion fuera de los cuatro fotogramas de prueba; el error superficial de hasta 4,0 mm frente a ComfyUI puede crecer en casos extremos.
- **Idiomas y contexto**: sin informacion disponible. No es un modelo linguistico; no soporta texto ni conversacion.
- **Tamano del repositorio**: 10,0 GB dificultan el despliegue en entornos con limites de almacenamiento o ancho de banda.
- **Caveat de produccion**: la precision de las redes faciales y de CLIP se ha medido en CPU; en WebGPU pueden aparecer diferencias numericas por la implementacion de operaciones en el navegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WeReCooking/MeRiTA-WebGPU-ONNX
- Modelo base: https://huggingface.co/facebook/sam-3d-body-dinov3
- Pesos INT8 de ComfyUI: https://huggingface.co/Comfy-Org/sam-3d-body
- Codigo ComfyUI-MeRiTA: https://github.com/Burgstall-labs/ComfyUI-MeRiTA
- BiRefNet ONNX: https://huggingface.co/onnx-community/BiRefNet-ONNX
- Red facial GLR: https://huggingface.co/google/glr-v4
- Red facial GMR: https://huggingface.co/google/gmr-v4
- CLIP ViT-L/14: https://huggingface.co/openai/clip-vit-large-patch14
- Exportacion ONNX de CLIP: https://huggingface.co/Xenova/clip-vit-large-patch14
