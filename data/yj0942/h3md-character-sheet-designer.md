# yj0942/H3MD-Character-Sheet-Designer

## Resumen

H3MD Character Sheet Designer es un paquete de nodos personalizados para ComfyUI que automatiza la generacion de hojas de referencia de personajes (character sheets) usando Qwen Image 2.1 como modelo de difusion subyacente. Desarrollado por el usuario yj0942, el proyecto permite crear una imagen base de cuerpo completo y derivar de ella todas las vistas adicionales (turnaround, poses, expresiones) manteniendo la coherencia del rostro, la ropa y el fondo entre celdas.

El repositorio de Hugging Face actua unicamente como espejo de descarga del codigo fuente, alojado en GitHub. No contiene pesos de modelo propios: los archivos distribuidos son paquetes ZIP del nodo (v0.17 y versiones anteriores) junto con documentacion y un manifiesto de modelos y dependencias externas que el usuario debe descargar por separado.

Su relevancia actual radica en que resuelve un problema concreto de los flujos de trabajo de diseno de personajes con IA generativa: la consistencia entre vistas. En lugar de generar cada angulo de forma independiente, el panel construye cada celda a partir de la imagen base mediante LoRA especificos (body swap, Anime_consistency) y una biblioteca de poses y maniquies de angulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de IA; es un nodo/plugin para ComfyUI que orquesta Qwen Image 2.1 y LoRA auxiliares |
| Parametros totales | No disponible (depende del modelo base Qwen Image 2.1 que el usuario instale) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el panel acepta cualquier archivo en cada slot: int8, GGUF, merges, fine-tunes propios) |
| Idiomas soportados | No disponible (interfaz y documentacion en ingles y chino) |
| Licencia | AGPL-3.0 |
| Formato de pesos | No aplica: se distribuyen archivos ZIP con codigo del nodo, biblioteca de poses, maniquies y workflows de ejemplo |

## Arquitectura y entrenamiento

El proyecto no entrena ningun modelo. Se trata de una capa de orquestacion sobre ComfyUI que encadena Qwen Image 2.1 (modelo de generacion de imagen) con LoRA de consistencia de personaje (body swap, Anime_consistency) y modelos auxiliares como segformer_b2_clothes para segmentar cabello y rostro, y SeedVR2/VOSR2 para pases de detalle y ampliacion a 4K.

La innovacion tecnica principal es el flujo "base + derivadas": se genera primero una imagen de cuerpo completo y las celdas restantes se obtienen modificandola, de modo que la identidad visual se conserva. La version 0.16 incorpora un potenciador de prompts integrado basado en llama-cpp-python que carga el modelo una sola vez por hoja, lee cada imagen una vez y escribe las celdas modificadas en paralelo (reduccion de 249 s a 197 s en una RTX 5090 para una hoja Hero + 4 con cuatro poses). La version 0.17 convierte cada modelo en un slot libre sin comprobacion de nombres, versiones ni hashes.

## Capacidades

- Generacion de hojas de personaje con vistas multiples: turnaround (tres vistas), rejillas 2x2 de cabeza y de cuerpo completo con poses.
- Consistencia de identidad entre celdas mediante LoRA de body swap y Anime_consistency.
- Biblioteca de poses y maniquies de angulo incluida en el paquete.
- Celdas de pose: cualquier celda con imagen de pose se trata como celda de pose, con fondo opcional y recorte de cabello y rostro para fijar aspecto y tono de piel.
- Soporte de props: cada celda modificada recibe la imagen del objeto y la nota del usuario; la mano de la pose se ajusta para sostenerlo y los props no visibles en una pose se omiten.
- Potenciador de prompts integrado con modo de razonamiento activado por defecto y sin limite de longitud (etiquetas think).
- Pagina de configuracion (Setup) que detecta paquetes de nodos y modelos faltantes y ofrece botones de descarga e instalacion.
- Pases de detalle y ampliacion a 4K mediante SeedVR2 y VOSR2.
- Interfaz bilingue ingles/chino.

## Casos de uso

- Diseno de personajes para videojuegos: generar una hoja de turnaround completa (frontal, lateral, trasera) desde una unica imagen base garantiza que el modelo 3D o el ilustrador reciba vistas coherentes de rostro, vestuario y paleta.
- Produccion de webcomics y manga: crear rejillas 2x2 de cabeza con expresiones y de cuerpo completo con poses para mantener la consistencia del personaje entre capitulos.
- Concept art para animacion: obtener rapidamente hojas de referencia con poses especificas de la biblioteca incluida y props definidos por el usuario.
- Flujos de trabajo en estudio pequeno: el panel de un solo clic reduce la iteracion manual de generar, recortar y recomponer vistas en ComfyUI.
- Prototipado de merchandising: generar vistas coherentes de un personaje para simular productos (camisetas, figuras) manteniendo el diseno entre angulos.
- Automatizacion de pipelines de asset generation: al aceptar cualquier archivo en cada slot (int8, GGUF, fine-tunes propios), el nodo se integra en pipelines que cambian de modelo base sin reconfigurar nombres ni hashes.
- Generacion de fichas de referencia para cosplay o caracterizacion: la consistencia de vestuario y fondo entre vistas facilita documentar el diseno completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento aportado por el autor es una medicion interna: la hoja Hero + 4 con cuatro poses paso de 249 s a 197 s en una RTX 5090 tras optimizar el potenciador de prompts en la version 0.16.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende del modelo base Qwen Image 2.1 y de los LoRA y modelos auxiliares instalados (segformer_b2_clothes, SeedVR2, VOSR2, llama-cpp-python para el potenciador).
- GPU recomendadas: el autor reporta pruebas en Windows y Linux con GPU NVIDIA; se cita una RTX 5090 como referencia de rendimiento. macOS no ha sido probado.
- Cabe en GPU de consumo: no disponible; el nodo acepta cuantizaciones int8 y GGUF en cada slot, lo que sugiere viabilidad en GPUs de consumo, pero no se especifican minimos.
- Opciones de despliegue: ComfyUI (requisito); el potenciador de prompts usa llama-cpp-python; el pase de detalle y 4K usan el nodo oficial VOSR2 y SeedVR2 integrado en ComfyUI.
- Latencia y throughput: 197 s para una hoja Hero + 4 con cuatro poses en RTX 5090 (version 0.16).

## Comparativa con modelos similares

| Proyecto | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| H3MD Character Sheet Designer | Nodo ComfyUI sobre Qwen Image 2.1 | Hojas de personaje con consistencia entre vistas | AGPL-3.0 | Hugging Face (espejo) y GitHub |
| ComfyUI-Prompt-Enhancer | Nodo ComfyUI | Potenciacion de prompts (integrado en H3MD desde 0.16) | No disponible | No disponible |
| Generacion manual en ComfyUI con Qwen Image 2.1 + LoRA | Flujo manual | Requiere encadenar nodos y LoRA a mano | Segun componentes | No disponible |

No se dispone de datos comparativos de rendimiento ni de otros proyectos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio de Hugging Face es solo un espejo de descarga; la fuente de verdad, documentacion y actualizaciones estan en GitHub.
- No incluye pesos de modelo: el usuario debe descargar Qwen Image 2.1, los LoRA (body swap, Anime_consistency), segformer_b2_clothes y demas dependencias por separado.
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso en servicios en red puede requerir publicar el codigo modificado.
- Probado solo en Windows y Linux con NVIDIA; macOS no esta soportado ni verificado.
- El potenciador de prompts requiere llama-cpp-python; el recorte de cabello y rostro requiere segformer_b2_clothes.
- La falta del LoRA body swap impide ejecutar el flujo; otros LoRA son opcionales.
- Riesgo de alucinacion visual propio de los modelos de difusion: la consistencia entre vistas no es garantizada al 100 % y puede requerir reintentos.
- No se documentan sesgos conocidos ni limitaciones de idioma del modelo base.
- El proyecto esta en version 0.17 con cambios frecuentes de API y estructura de archivos entre versiones.

## Enlaces

- Hugging Face: https://huggingface.co/yj0942/H3MD-Character-Sheet-Designer
- GitHub (fuente): https://github.com/1113800942/ComfyUI-H3MD-Character-Sheet-Designer
- Espejo de descarga en China: sustituir huggingface.co por hf-mirror.com
- Documentacion de modelos y nodos: MODELS_AND_NODES.md (en el repositorio)
- Guia en ingles: README_EN.md (en el repositorio)
- Instalacion en chino: H3MD角色设定表_安装说明.txt (en el repositorio)
