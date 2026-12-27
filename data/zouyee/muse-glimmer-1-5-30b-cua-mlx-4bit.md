# zouyee/Muse-Glimmer-1.5-30B-CUA-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-CUA-MLX-4bit es una versión cuantizada a 4 bits en formato MLX del modelo meta-models/Muse-Glimmer-1.5-30B, adaptada mediante fine-tuning para actuar como agente de uso de ordenador (Computer Use Agent, CUA) en escritorios macOS y Linux de alta resolución. La publica el usuario zouyee y está pensada para ejecutarse en Apple Silicon a través del runtime dmlx, desarrollado por el mismo autor.

El modelo conserva las capacidades nativas del modelo base para invocar herramientas (el tool `computer` con la convención de coordenadas normalizadas en el rango [0, 1000)) y añade un ajuste específico para localización de elementos de interfaz (GUI grounding), con prompts de escritorio bilingües en inglés y chino. El entrenamiento se realizó en BF16 puro sobre las 52 capas del LLM más el adaptador y la proyección de visión (con el ViT de 50 capas congelado), aplicando un currículo multi-resolución y posteriormente una fusión de los pesos en 4 bits con `group_size=64` y cuantización affine.

Es relevante ahora porque los agentes de uso de ordenador están pasando de prototipos de investigación a herramientas de automatización real, y este checkpoint ofrece una mejora sustancial en precisión sobre el modelo base en el benchmark ScreenSpot-Pro para macOS (57,35 % frente a 40,59 %), además de un 100 % de formato de herramienta válido, lo que reduce fallos de parseo en producción. Los datos de benchmarks provienen de la evaluación publicada por el propio autor en la model card, no de una evaluación independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con módulo de visión (ViT de 50 capas congelado), adaptador de visión y proyección de visión; detalles del LLM no disponibles |
| Parámetros totales | 30B según el nombre del checkpoint; número exacto no verificado |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits MLX (group_size=64, affine); pesos fusionados (merged) |
| Idiomas soportados | inglés y chino según los datos de entrenamiento (prompts EN + ZH); lista oficial no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX); tamaño del repo 79,1 GB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Runtime recomendado | dmlx (Apple Silicon) |
| Fecha de creación | 2026-12-27 |

## Arquitectura y entrenamiento

El checkpoint parte de un modelo multimodal Muse-Glimmer-1.5-30B con 52 capas en el LLM y un codificador de visión de 50 capas, más un `vision_adapter` y una `vision_projection` que conectan la entrada visual con el LLM. El fine-tuning se realizó en BF16 puro, actualizando las 52 capas del LLM, el adaptador y la proyección de visión, mientras se mantuvo congelado el ViT. Se empleó un currículo de resolución múltiple con `max_image_tokens` en {1024, 1536, 2048}, lo que permite al modelo procesar capturas de pantalla de alta resolución como las de escritorios modernos.

Los datos de entrenamiento proceden de subconjuntos curados de escritorio y macOS de OS-Copilot/OS-Atlas-data, showlab/ShowUI-desktop y ServiceNow/GroundCUA, con prompts bilingües en inglés y chino y un modo de razonamiento de baja fidelidad (`reasoning_effort="low"`) orientado a reflejos rápidos. Según el autor, no hay solapamiento con los conjuntos de evaluación ScreenSpot-v2 y ScreenSpot-Pro. Tras el ajuste, los pesos se fusionaron y cuantizaron a 4 bits en formato MLX. El modelo conserva la llamada nativa a función `<atem:function_calls>` con la herramienta `computer` y la convención de coordenadas normalizadas [0, 1000).

## Capacidades

- Localización de elementos de interfaz (GUI grounding) en escritorios macOS y Linux a alta resolución.
- Generación de llamadas a función en el formato nativo `<atem:function_calls>` para la herramienta `computer`, con formato válido en el 100 % de los casos evaluados.
- Razonamiento multi-paso para secuencias de acciones de agente (CUA) con modo de esfuerzo de razonamiento bajo (`reasoning_effort="low"`).
- Comprensión de capturas de pantalla en múltiples resoluciones (hasta 2048 tokens de imagen).
- Capacidad multilingüe en inglés y chino para instrucciones y prompts de escritorio.
- Capacidades generales del modelo base (generación de texto y razonamiento) no documentadas en la información disponible.

## Casos de uso

- Automatización de tareas de escritorio en macOS: el modelo puede recibir una captura de pantalla y una instrucción en lenguaje natural y devolver una llamada a la herramienta `computer` con coordenadas normalizadas para hacer clic, escribir o arrastrar, integrándose en flujos RPA modernos.
- Pruebas de interfaz de usuario automatizadas: con un 100 % de formato de herramienta válido en ScreenSpot-Pro y ScreenSpot-v2, es adecuado para pipelines de QA que necesitan localizar botones y campos en pantallas de alta resolución sin intervención humana.
- Agentes de asistencia para usuarios finales: el modelo puede guiar a un usuario por aplicaciones de escritorio paso a paso, interpretando la pantalla actual y proponiendo la siguiente acción en un bucle de agente.
- Asistentes de accesibilidad: localizar elementos de interfaz para usuarios con dificultades motrices o visuales y generar acciones de clic o navegación.
- Investigación en agentes de ordenador: el checkpoint sirve como baseline ajustado para experimentar con nuevos entornos de evaluación y currículos de entrenamiento, dado que el autor publica scripts en el repositorio dmlx.
- Prototipado local en Apple Silicon: al estar en formato MLX 4 bits, permite ejecutar un modelo de 30B en un Mac con memoria unificada suficiente sin depender de la nube, útil para desarrollo y demos.
- Automatización bilingüe inglés/chino: equipos que operan en ambos idiomas pueden usar el mismo modelo para instrucciones y localización de GUI sin cambiar de checkpoint.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluación con `reasoning_effort="low"`):

| Benchmark | Variante | Precisión | Formato de herramienta válido | L2 medio | Tokens de salida medios |
|---|---|---:|---:|---:|---:|
| screenspot_pro_macos | Base Muse-Glimmer-1.5-30B | 40,59 % | 15,6 % | 0,0424 | 157,7 |
| screenspot_pro_macos (EN / ZH) | Base Muse-Glimmer-1.5-30B | EN 36,47 % / ZH 44,71 % | - | - | - |
| screenspot_pro_macos | CUA-LoRA (este fine-tune) | 57,35 % | 100,0 % | 0,0923 | 84,2 |
| screenspot_pro_macos (EN / ZH) | CUA-LoRA (este fine-tune) | EN 59,41 % / ZH 55,29 % | - | - | - |
| screenspot_v2_desktop | Base Muse-Glimmer-1.5-30B | 92,22 % | 70,7 % | 0,0278 | 145,7 |
| screenspot_v2_desktop | CUA-LoRA (este fine-tune) | 93,71 % | 100,0 % | 0,0294 | 85,0 |

El salto principal se produce en ScreenSpot-Pro para macOS (+16,76 puntos porcentuales) y en la validez del formato de llamada a herramienta (de 15,6 % a 100 %), con una reducción notable del número de tokens de salida medios.

## Requisitos de hardware

- VRAM estimada: el repo pesa 79,1 GB, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM para cargar el checkpoint completo; no se dispone de estimación oficial de memoria en inferencia.
- GPU recomendadas: hardware Apple Silicon con memoria unificada abundante (Mac Studio o MacBook Pro de gama alta con 128 GB o más serían los candidatos razonables); el runtime dmlx está orientado a Apple Silicon.
- Compatibilidad con GPU de consumo: no disponible; el checkpoint MLX no está pensado para GPUs NVIDIA, y no se documenta su uso en CUDA.
- Opciones de despliegue: runtime dmlx del autor (https://github.com/zouyee/dmlx); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Como referencia, el autor reporta 84-85 tokens de salida medios por consulta en los benchmarks, pero sin mediciones de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ScreenSpot-Pro macOS | Formato herramienta | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| zouyee/Muse-Glimmer-1.5-30B-CUA-MLX-4bit | 30B (4 bits MLX) | no disponible | 57,35 % | 100 % | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B | no disponible | 40,59 % | 15,6 % | Apache 2.0 | Hugging Face |
| Otros modelos CUA de 30B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa relevante es con el modelo base, del que este checkpoint es un fine-tune cuantizado. No se dispone de datos de otros modelos CUA comparables en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor; no hay evaluación independiente ni verificación externa de los resultados.
- La cuantización a 4 bits puede degradar ligeramente la precisión respecto al fine-tune en BF16; el autor no publica comparativa BF16 frente a 4 bits.
- El error L2 medio empeora tras el fine-tune en ScreenSpot-Pro (0,0424 a 0,0923), lo que sugiere coordenadas menos finas aunque más tasas de acierto.
- El ámbito de aplicación está limitado a escritorios macOS y Linux; no se documenta soporte para Windows ni móviles.
- Los idiomas oficialmente soportados no están declarados en la model card; los datos de entrenamiento son EN/ZH, por lo que otros idiomas pueden degradar el rendimiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (OS-Atlas, ShowUI, GroundCUA) por si imponen restricciones adicionales.
- Riesgo de alucinación en la localización de elementos inexistentes o ambiguos en pantallas densas; el modo `reasoning_effort="low"` prioriza velocidad sobre verificación.
- El checkpoint está en formato MLX: no es directamente utilizable en ecosistemas CUDA sin reconversión.
- El recuento de parámetros del nombre (30B) no está verificado y el tamaño real del checkpoint (79,1 GB) incluye múltiples resoluciones y artefactos de cuantización, por lo que el consumo de memoria puede variar según el runtime.
- No se indica la longitud de contexto ni el formato de la salida más allá del tool `computer`; el autor menciona etiquetas think para el modo de razonamiento, pero su comportamiento en producción no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zouyee/Muse-Glimmer-1.5-30B-CUA-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Runtime y scripts de entrenamiento (dmlx): https://github.com/zouyee/dmlx
- Datasets de entrenamiento: OS-Copilot/OS-Atlas-data, showlab/ShowUI-desktop, ServiceNow/GroundCUA (referenciados en la model card; enlaces directos no proporcionados)
- Benchmarks de evaluación: ScreenSpot-v2 y ScreenSpot-Pro (referenciados en la model card; enlaces directos no proporcionados)
