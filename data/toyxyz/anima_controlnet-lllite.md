# toyxyz/Anima_ControlNet-LLLite

## Resumen

Anima ControlNet-LLLite es una colección de adaptadores ControlNet ligeros (formato LLLite v2) desarrollados por toyxyz para el modelo de difusión Anima Base 1.0, publicado por circlestone-labs. Resuelve el problema del control espacial fino en la generación de imágenes: en lugar de depender únicamente del prompt de texto, estos adaptadores condicionan la síntesis a partir de mapas de regiones RGB, mallas 3D de cuerpo sombreadas o mallas 3D con contornos, permitiendo fijar la disposición de sujetos, la pose y los límites entre personajes.

El paquete contiene tres adaptadores independientes: `anima_regional_4335` (control de regiones por mapa de colores de instancia), `anima_3dpose_6200` (control de pose 3D desde mallas RGB sombreadas, incluidos dedos) y `anima_3dpose_outline_7000` (pose 3D más contornos de color complementario y límites de solapamiento corporal). Están pensados para integrarse en flujos de trabajo de ComfyUI y se distribuyen en safetensors, con un tamaño de repositorio de 0,2 GB.

Es relevante porque aborda dos casos habitualmente problemáticos en modelos de difusión: la separación estable de múltiples personajes en escena (combinando el adaptador regional con el de pose) y el control de pose con detalle de manos, sin necesidad de reentrenar el modelo base. Cada adaptador tiene su propio documento de entrenamiento y evaluación dentro del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ControlNet ligero en formato LLLite v2 sobre un modelo de difusión (Anima Base 1.0) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; resolución de referencia 768 px en el lado corto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | other (upstream-anima-and-source-data-terms) |
| Formato de pesos | safetensors |
| Modelo base | circlestone-labs/Anima (anima-base-v1.0.safetensors) |
| Pipeline | image-to-image |
| Tamano del repositorio | 0,2 GB |
| Adaptadores incluidos | anima_regional_4335, anima_3dpose_6200, anima_3dpose_outline_7000 |

## Arquitectura y entrenamiento

Los tres adaptadores son ControlNet de tipo ligero (LLLite v2) acoplados al modelo de difusión Anima Base 1.0. No son modelos autónomos: requieren el modelo base, su text encoder y su VAE del repositorio oficial de Anima. El adaptador regional emplea un mapa de instancia RGB de 3 canales donde cada color sólido identifica una región y el negro marca píxeles no asignados; los colores no son etiquetas semánticas fijas, sino identificadores de instancia. El adaptador de pose 3D consume mallas corporales RGB sombreadas sobre fondo negro, y la variante con contorno añade silueta en color complementario y límites de solapamiento entre cuerpos.

El entrenamiento se realizó sobre tres datasets propios de toyxyz: `booruregion_10k`, `booru3dpose_10k` y `boorupose_outline_10k`. El adaptador regional completó 4.335 actualizaciones; el de pose 3D completó 6.200 actualizaciones (4.335 más 1.865 en reanudación de estado completo); el de pose con contorno completó 7.000 actualizaciones desde cero y no es una continuación del modelo de 6.200 pasos. La comparación de contornos se hizo con 50 poses y 300 imágenes, misma semilla, prompt, cámara y encuadre, usando el derivado miaomiaoHarem_anima16 en lugar de Anima Base 1.0. La combinación de pose y región no se ha evaluado cuantitativamente en esta versión.

## Capacidades

- Control de disposición de sujetos y objetos mediante mapas de regiones RGB de instancia, útil para siluetas y colocación espacial.
- Control de pose corporal 3D desde mallas sombreadas, con soporte de dedos de la mano (precisión variable).
- Control de pose 3D con contornos de color complementario y límites de solapamiento corporal para separar personajes.
- Condicionamiento combinado de pose y región para escenas con múltiples personajes, con mejor separación y colocación (sin evaluación cuantitativa publicada).
- Generación image-to-image dentro de flujos de ComfyUI mediante nodos y workflows JSON de ejemplo.
- No soporta tool calling, agentes, razonamiento multi-step ni otras capacidades de lenguaje: es un adaptador de imagen.
- Idiomas: únicamente inglés en la documentación y los prompts de ejemplo.

## Casos de uso

- Ilustración de personajes con pose fija: se introduce una malla 3D sombreada en el adaptador `anima_3dpose_6200` para reproducir exactamente la postura, incluida la posición de los dedos, y se deja que el modelo base genere el estilo y el detalle.
- Escenas con varios personajes: se combinan el adaptador regional (regiones de color por personaje) y el de pose para evitar fusiones de cuerpos y mantener la colocación de cada figura.
- Composición editorial y storyboard: el mapa regional RGB permite reservar zonas de la imagen para sujeto, objetos y fondo antes de generar, lo que agiliza la iteración sobre el layout.
- Control de silueta y recorte: el adaptador regional sirve para fijar contornos y límites de objetos en tareas de composición, aunque no es un modelo de inpainting con máscara binaria.
- Producción de arte conceptual con cámara y encuadre controlados: el adaptador de pose con contorno permite variar el grosor nominal del trazo (4, 6, 8, 12 px sobre referencia de 768 px) para ajustar la legibilidad del contorno.
- Integración en pipelines de ComfyUI: los workflows JSON de ejemplo (30 pasos de muestreo, CFG 4, fuerza 1.0) se importan directamente y permiten automatizar la generación condicionada por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una comparación cualitativa de contornos (50 poses, 300 imágenes, misma semilla y encuadre) sin métricas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Anima Base 1.0, su text encoder y su VAE, no solo del adaptador (0,2 GB de repositorio).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (flujos de ejemplo incluidos); otros entornos no documentados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anima ControlNet-LLLite (toyxyz) | ControlNet ligero LLLite v2 para Anima Base 1.0 | no disponible | no aplica | other (upstream-anima-and-source-data-terms) | Hugging Face, ComfyUI |
| ControlNet estándar para modelos de difusión | ControlNet completo | no disponible | no aplica | variable según modelo | amplia |
| OpenPose / control de pose 2D | Condicionamiento de pose por keypoints | no disponible | no aplica | variable | amplia |

No se dispone de datos de rendimiento comparables en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Requiere obligatoriamente Anima Base 1.0 y sus componentes (text encoder y VAE); no funciona como modelo independiente.
- El adaptador regional usa colores de instancia, no etiquetas semánticas: no es un modelo de inpainting con máscara blanco y negro.
- El adaptador de pose espera mallas 3D sombreadas; no acepta lineart simple, figuras de palo tipo OpenPose, mapas de profundidad ni máscaras binarias.
- La precisión de pose y manos puede variar según el caso.
- La combinación de pose y región no se ha evaluado cuantitativamente; su comportamiento en producción es incierto.
- La comparación de contornos se realizó con el derivado miaomiaoHarem_anima16, no con Anima Base 1.0, por lo que los resultados pueden no transferirse directamente.
- Licencia restrictiva: "other" con términos heredados de Anima y de los datos de origen; revisar el LICENSE.md del modelo base antes de cualquier uso comercial.
- Idiomas: solo inglés en documentación y ejemplos.
- Riesgo de alucinación visual y de desviación del layout en escenas complejas con muchos sujetos.

## Enlaces

- Hugging Face: https://huggingface.co/toyxyz/Anima_ControlNet-LLLite
- Modelo base Anima: https://huggingface.co/circlestone-labs/Anima
- Pesos del modelo base: https://huggingface.co/circlestone-labs/Anima/blob/main/split_files/diffusion_models/anima-base-v1.0.safetensors
- Licencia del modelo base: https://huggingface.co/circlestone-labs/Anima/blob/main/LICENSE.md
- Dataset regional: https://huggingface.co/datasets/toyxyz/booruregion_10k
- Dataset de pose 3D: https://huggingface.co/datasets/toyxyz/booru3dpose_10k
- Dataset de pose con contorno: https://huggingface.co/datasets/toyxyz/boorupose_outline_10k
- Documentación del adaptador regional: https://huggingface.co/toyxyz/Anima_ControlNet-LLLite/blob/main/docs/anima_regional_4335.md
- Documentación del adaptador de pose 3D: https://huggingface.co/toyxyz/Anima_ControlNet-LLLite/blob/main/docs/anima_3dpose_6200.md
- Documentación del adaptador de pose con contorno: https://huggingface.co/toyxyz/Anima_ControlNet-LLLite/blob/main/docs/anima_3dpose_outline_7000.md
- Workflow de ejemplo regional: https://huggingface.co/toyxyz/Anima_ControlNet-LLLite/blob/main/example_workflow/regional_example.json
- Workflow de ejemplo de pose 3D: https://huggingface.co/toyxyz/Anima_ControlNet-LLLite/blob/main/example_workflow/3dpose_example.json
