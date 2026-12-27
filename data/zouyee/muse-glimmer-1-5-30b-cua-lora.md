# zouyee/Muse-Glimmer-1.5-30B-CUA-LoRA

## Resumen

Muse-Glimmer-1.5-30B-CUA-LoRA es un adaptador LoRA de tipo PEFT (r=32, alpha=64, BF16) publicado por el usuario zouyee sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`. Su proposito es especializar un modelo de 30.000 millones de parametros en tareas de Computer Use Agent (CUA) y gui-grounding de alta resolucion sobre escritorios macOS y Linux, es decir, interpretar capturas de pantalla y emitir llamadas a herramientas con coordenadas normalizadas para controlar la interfaz grafica.

El adaptador se entrena en BF16 sobre las 52 capas del LLM, el `vision_adapter` y la `vision_projection`, manteniendo congelado el ViT de 50 capas, y emplea un currículo multirresolucion con `max_image_tokens` de 1024, 1536 y 2048, ademas de prompts de escritorio bilingues en ingles y chino con `reasoning_effort="low"`. Preserva la convencion nativa de llamada a herramientas del modelo base (`computer`) y la convencion de coordenadas normalizadas en el rango [0, 1000).

Su relevancia inmediata radica en la mejora medida frente al modelo base en el benchmark ScreenSpot-Pro de macOS (de 40,59 % a 57,35 % de precision) y en la tasa de formato de herramienta valido, que pasa del 15,6 % al 100 %, con una reduccion sustancial de tokens de salida (de 157,7 a 84,2 de media). El repositorio ocupa 0,9 GB y se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible para el adaptador; el modelo base es de 30B con vision encoder (ViT de 50 capas) y 52 capas de LLM, segun la model card |
| Parametros totales | no disponible para el adaptador; el modelo base se denomina Muse-Glimmer-1.5-30B (30.000 millones de parametros) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | adaptador en BF16; no se listan cuantizaciones GGUF/AWQ/GPTQ |
| Idiomas soportados | ingles y chino en los prompts de entrenamiento; no se declara una lista oficial de idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT, r=32, alpha=64) |

## Arquitectura y entrenamiento

El adaptador es un fine-tune LoRA PEFT sobre el modelo base multimodal `meta-models/Muse-Glimmer-1.5-30B`, que combina un codificador de vision de tipo ViT de 50 capas con un LLM de 52 capas. El entrenamiento se realiza integramente en BF16 y actualiza las 52 capas del LLM, el `vision_adapter` y la `vision_projection`, dejando congelado el ViT. El rango y la escala del adaptador son r=32 y alpha=64.

Se aplica un currículo multirresolucion con `max_image_tokens` en 1024, 1536 y 2048, pensado para capturas de escritorio de alta resolucion, y se entrena con prompts bilingues (ingles y chino) bajo un ajuste de razonamiento rapido (`reasoning_effort="low"`). Los datos proceden de subconjuntos curados de escritorio y macOS de `OS-Copilot/OS-Atlas-data`, `showlab/ShowUI-desktop` y `ServiceNow/GroundCUA`, con un solapamiento declarado nulo con ScreenSpot-v2 y ScreenSpot-Pro para que la evaluacion sea estrictamente fuera de dominio. El adaptador conserva la convencion nativa de llamada a herramientas del modelo base (herramienta `computer`, con etiquetas de funcionamiento de tipo think) y la convencion normalizada de coordenadas [0, 1000). No se informa del numero de tokens de entrenamiento ni de si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de comandos de control de escritorio: clic, escritura, desplazamiento y arrastre mediante la herramienta `computer`.
- Gui-grounding a partir de capturas de pantalla, con coordenadas normalizadas en el rango [0, 1000).
- Computer Use Agent de alta resolucion sobre macOS y Linux (superficies de escritorio, no solo movil).
- Llamada a funciones con una tasa reportada del 100 % de formato de herramienta valido en los conjuntos evaluados.
- Razonamiento rapido con `reasoning_effort="low"`, optimizado para respuestas cortas (media de 84,2 a 85,0 tokens de salida).
- Multilingue limitado a ingles y chino en los datos de entrenamiento.
- Capacidad integral de vision via el modelo base multimodal (ViT de 50 capas con adaptador y proyeccion entrenados).

## Casos de uso

- Automatizacion de tareas repetitivas de escritorio en macOS: el adaptador puede localizar elementos de la interfaz (botones, campos, menus) por descripcion textual y emitir la accion correspondiente, gracias a su gui-grounding de alta resolucion y a la tasa de formato valido del 100 %.
- Agentes RPA multiplataforma: al entrenarse sobre datos de escritorio macOS y Linux, encaja en flujos de automatizacion de procesos que requieren interactuar con aplicaciones nativas de ambas plataformas.
- Codigo de entorno de pruebas para aplicaciones GUI: puede generar coordenadas y acciones para scripts de test end-to-end que simulan la interaccion del usuario a partir de capturas.
- Asistentes bilingues de soporte y guiado en escritorio: los prompts de entrenamiento en ingles y chino permiten atender usuarios en ambos idiomas en tareas como localizar una opcion de configuracion o una vista de una aplicacion.
- Control derivado de aplicaciones en Apple Silicon: el adaptador esta pensado para ejecutarse con el runtime `dmlx`, orientado a inferencia en silicio de Apple, lo que habilita prototipos de agentes locales sin depender de la nube.
- Optimizacion de coste y latencia en produccion: la reduccion de tokens de salida (de 157,7 a 84,2 en ScreenSpot-Pro de macOS) abarata y acelera los ciclos de paso de un agente.
- Investigacion sobre cursosres GUI y evaluacion reproducibility: al estar entrenado sin solapamiento con ScreenSpot-v2 y ScreenSpot-Pro, sirve como punto de referencia para experimentos controlados con `reasoning_effort="low"`.

## Benchmarks y rendimiento

Evaluacion fuera de dominio con `reasoning_effort="low"` (o "bajo") segun la model card:

| Benchmark | Variante | Precision | Formato de herramienta valido | L2 medio | Tokens de salida medios |
|---|---|---|---|---|---|
| `screenspot_pro_macos` | Base Muse-Glimmer-1.5-30B | 40,59 % | 15,6 % | 0,0424 | 157,7 |
| `screenspot_pro_macos` (EN / ZH) | Base Muse-Glimmer-1.5-30B | EN 36,47 % / ZH 44,71 % | - | - | - |
| `screenspot_pro_macos` | CUA-LoRA (este) | 57,35 % | 100,0 % | 0,0923 | 84,2 |
| `screenspot_pro_macos` (EN / ZH) | CUA-LoRA (este) | EN 59,41 % / ZH 55,29 % | - | - | - |
| `screenspot_v2_desktop` | Base Muse-Glimmer-1.5-30B | 92,22 % | 70,7 % | 0,0278 | 145,7 |
| `screenspot_v2_desktop` | CUA-LoRA (este) | 93,71 % | 100,0 % | 0,0294 | 85,0 |

Diferencia notable: frente al modelo base, el adaptador gana precision en ambos benchmarks, eleva el formato de herramienta valido al 100 % y reduce los tokens de salida, al tiempo que el L2 medio empeora ligeramente en ScreenSpot-Pro (0,0424 a 0,0923) y en ScreenSpot-v2 (0,0278 a 0,0294).

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo base se denomina 30B, lo que en BF16 implica del orden de 60 GB de pesos, y el adaptador solo ocupa la fraccion LoRA, pero la model card no publica cifras de VRAM.
- GPU recomendadas: no disponibles; el proyecto apunta a Apple Silicon a traves de `dmlx` y a inferencia en BF16, sin lista de GPU especificas.
- Cabida en GPU de consumo: no disponible; un modelo base de 30B en BF16 probablemente no cabe en tarjetas de consumo sin cuantizacion, pero no hay datos publicados.
- Opciones de despliegue: runtime `dmlx` (repositorio del autor); otros motores (vLLM, llama.cpp, Ollama, TGI) no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles; solo se conocen los tokens de salida medios del benchmark (84,2 a 85,0) como referencia de concision, no de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (ScreenSpot-Pro macOS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-CUA-LoRA (este) | base 30B; adaptador LoRA r=32 | no disponible | 57,35 % (100 % formato valido) | Apache-2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B | no disponible | 40,59 % (15,6 % formato valido) | no disponible | Hugging Face |
| Cursosres CUA alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo se ha evaluado en tareas de gui-grounding en escritorio (macOS y ScreenSpot-v2 desktop) y con `reasoning_effort="low"`; su comportamiento en otros regímenes de razonamiento o dominios no esta documentado.
- El L2 medio empeora respecto al modelo base en ambos benchmarks (0,0424 a 0,0923 en ScreenSpot-Pro macOS), es decir, el adaptador acierta mas pero con errores de localizacion ligeramente mayores cuando falla; en produccion conviene validar umbrales de distancia.
- El entrenamiento cubre prompts en ingles y chino; no hay datos sobre el comportamiento en otros idiomas, incluido el castellano.
- Riesgo de alucinacion y de acciones erroneas en interfaces: como agente que ejecuta clics y entradas sobre un sistema real, requiere confirmacion humana o sandboxing en produccion.
- Licencia Apache-2.0 para el adaptador; la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B` no se indica en la informacion disponible, por lo que conviene verificarla antes de uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el modelo se creo y actualizo el 2026-12-27: es una publicacion muy reciente con escasa validacion comunitaria.
- La model card no documenta la version exacta de la libreria PEFT ni los hiperparametros completos de entrenamiento (epocas, learning rate, composicion exacta de datos), lo que dificulta reproducir el ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/zouyee/Muse-Glimmer-1.5-30B-CUA-LoRA
- Repositorio de scripts de entrenamiento y runtime de inferencia para Apple Silicon: https://github.com/zouyee/dmlx
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card; no se ha proporcionado URL directa)
- Datasets referenciados en la model card: OS-Copilot/OS-Atlas-data, showlab/ShowUI-desktop, ServiceNow/GroundCUA (no se han proporcionado URL directas)
