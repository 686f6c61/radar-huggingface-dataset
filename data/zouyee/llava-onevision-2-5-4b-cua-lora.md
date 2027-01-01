# zouyee/LLaVA-OneVision-2.5-4B-CUA-LoRA

## Resumen

`zouyee/LLaVA-OneVision-2.5-4B-CUA-LoRA` es un adaptador LoRA de tipo PEFT (rango 32, alpha 64, precisión BF16) que ajusta el modelo multimodal `lmms-lab-encoder/LLaVA-OneVision-2.5-4B-Instruct` para actuar como agente de uso de ordenador (Computer Use Agent, CUA) en escritorios macOS. Lo publica el usuario `zouyee` y esta pensado para integrarse en el runtime `dmlx` sobre Apple Silicon, emitiendo acciones de una sola linea muy compactas (`CLICK x y`, `RCLICK x y`, `TYPE text`, `HOTKEY k1+k2`, `ESCALATE_SLOW goal`, `SILENT`) en tan solo 4-10 tokens.

El adaptador entrena unicamente las 32 capas del LLM base (Qwen3.5 con mezcla de capas GDN y atencion completa) y los MLP `visual.merger.mlp.{0,2}`, manteniendo congelado el ViT `OneVision-Encoder` de 24 capas. El ajuste se realiza en BF16 puro con un curriculum de tokens visuales de resolucion multiple (480 a 1400 tokens) y un 35% de aumento de coordenadas por recorte con zoom, orientado al grounding de elementos de interfaz grafica.

Su relevancia actual radica en que demuestra que un adaptador ligero (0,3 GB de repositorio) sobre un modelo de 4B puede mejorar de forma sustancial el grounding de GUI en benchmarks exigentes: en ScreenSpot-v2 desktop pasa del 76,05% al 93,41%, y en ScreenSpot-Pro macOS del 23,71% al 45,71% con una pasada y al 61,43% con un esquema de dos etapas. La licencia Apache 2.0 facilita su adopcion en entornos comerciales con la debida atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre LLM multimodal (Qwen3.5 con capas GDN + FullAttn y ViT OneVision-Encoder de 24 capas) |
| Parametros totales | No disponible (el adaptador LoRA r=32, alpha=64 sobre base de 4B; el repo ocupa 0,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (curriculum de tokens visuales de 480 a 1400 tokens) |
| Tipos de cuantizacion | BF16 en entrenamiento; exportador MLX 4-bit mencionado en dmlx |
| Idiomas soportados | Ingles y chino (se reportan metricas separadas EN/ZH en ScreenSpot-Pro macOS) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |
| Modelo base | lmms-lab-encoder/LLaVA-OneVision-2.5-4B-Instruct |
| Rango LoRA / alpha | r=32, alpha=64 |
| Capas entrenadas | 32 capas del LLM + visual.merger.mlp.{0,2}; ViT congelado |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo multimodal `LLaVA-OneVision-2.5-4B-Instruct`, cuyo backbone de lenguaje son 32 capas Qwen3.5 que combinan bloques GDN (gated delta network) con capas de atencion completa, acoplados a un encoder visual `OneVision-Encoder` de 24 capas ViT. El fine-tuning LoRA congela el ViT y actualiza el adaptador en las 32 capas del LLM mas los modulos `visual.merger.mlp.{0,2}`, lo que concentra el esfuerzo de adaptacion en la proyeccion de tokens visuales a representaciones del habla y en la produccion de acciones de bajo nivel.

El entrenamiento se realizo en BF16 puro con un curriculum de tokens visuales de resolucion variable entre 480 y 1400 tokens y un 35% de aumento por zoom-crop con transformacion de coordenadas, pensado para mejorar el grounding de elementos pequenos en interfaces densas. Los datos provienen de subconjuntos curados de escritorio y macOS de `OS-Copilot/OS-Atlas-data`, `showlab/ShowUI-desktop` y `ServiceNow/GroundCUA`, con solapamiento nulo declarado respecto a ScreenSpot-v2 y ScreenSpot-Pro. No se indica en la informacion disponible si hubo fases de RLHF o DPO, ni el numero total de tokens de entrenamiento.

## Capacidades

- Emision de acciones ultracortas de una linea en el protocolo de `dmlx/tools/realtime_cua/protocol.py`: `CLICK x y`, `RCLICK x y`, `TYPE text`, `HOTKEY k1+k2`, `ESCALATE_SLOW goal` y `SILENT`, con una media de 9,6 a 19,8 tokens de salida segun variante.
- Grounding de elementos de interfaz grafica (GUI grounding) sobre pantallas de escritorio y macOS, con salida estrictamente formateada al 100% en las evaluaciones reportadas.
- Razonamiento multietapa limitado: la variante de dos etapas (2-stage 0,45x) emplea una llamada adicional de ejecucion lenta o escalation para tareas mas exigentes.
- Soporte bilingue ingles y chino, con metricas diferenciadas por idioma en ScreenSpot-Pro macOS.
- Capacidad de invocacion de herramientas implicita a traves del protocolo de acciones, sin tool calling generico estilo function calling de API documentado.
- Flujo multi-turno y de tipo agente rapido a 30 fps segun la descripcion del proyecto dmlx, aunque la model card no detalla el bucle completo de control.
- Integracion con Apple Silicon via el runtime dmlx y su exportador MLX 4-bit.

## Casos de uso

- Automatizacion de tareas de escritorio macOS: el adaptador traduce capturas de pantalla en acciones de clic, teclado y atajos con coordenadas absolutas, permitiendo secuencias de tipo "abrir aplicacion, escribir en el campo y pulsar enviar" sin parsing adicional del resultado.
- RPA de bajo coste en pipelines dmlx: al emitir acciones de una linea en menos de 10 tokens de media, la latencia de generacion se reduce y encaja en un bucle de control en tiempo real a 30 fps sobre Apple Silicon.
- Asistencia a usuarios en apps complejas: el modelo puede identificar controles pequenos en interfaces densas gracias al curriculum de tokens visuales variables (480-1400) y al aumento de zoom-crop del 35%, util para localizar botones de ajustes o campos de formulario.
- Agente de soporte que navega portales web y escritorio en ingles y chino: las evaluaciones bilingues en ScreenSpot-Pro macOS permiten cubrir usuarios de ambas comunidades con un solo adaptador.
- Automatizacion de pruebas de interfaz de usuario ligera: el modelo puede generar clics sobre localizadores visuales durante pruebas de regresion, reduciendo la dependencia de selectores por ID.
- Entrenamiento continuo y prototipado de CUA en portatiles Mac: el adaptador de 0,3 GB puede cargarse sobre el modelo base 4B y ejecutarse en equipos con memoria unificada, lo que facilita iterar sobre dominios de aplicaciones sin GPU dedicada.
- Generacion de trajectorias sinteticas de agente: la salida estricta en formato de una linea al 100% simplifica la creacion de datasets de acciones etiquetadas para reentrenar agentes de mayor escala.

## Benchmarks y rendimiento

| Benchmark | Variante | Exactitud | Formato estricto 1 linea | L2 medio | Tokens de salida |
|---|---|---:|---:|---:|---:|
| screenspot_v2_desktop | Base OV2.5-4B | 76,05% | 80,8% | 0,0329 | 11,0 |
| screenspot_v2_desktop | CUA-LoRA 1-pass | 93,41% | 100,0% | 0,0301 | 9,6 |
| screenspot_pro_macos | Base OV2.5-4B | 23,71% | 70,6% | 0,1170 | 11,3 |
| screenspot_pro_macos | CUA-LoRA 1-pass | 45,71% | 100,0% | 0,1197 | 9,8 |
| screenspot_pro_macos | CUA-LoRA 2-stage 0,45x | 61,43% | 100,0% | 0,1086 | 19,8 |

Metricas por idioma en ScreenSpot-Pro macOS:

| Variante | EN | ZH |
|---|---:|---:|
| Base OV2.5-4B | 17,14% | 30,29% |
| CUA-LoRA 1-pass | 52,00% | 39,43% |
| CUA-LoRA 2-stage 0,45x | 65,71% | 57,14% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con el modelo base de 4B en BF16 se requiere aproximadamente 8-10 GB de memoria entre pesos y activaciones con vision, mientras que la version MLX 4-bit puede situarse en el orden de 3-5 GB, aunque no hay cifras oficiales del autor.
- GPU recomendadas: no se documentan. El autor apunta a Apple Silicon con dmlx; en GPUs dedicadas seria razonable una RTX 4090 o superior, pero es una estimacion no confirmada.
- Cabe en consumer GPU: probable con cuantizacion MLX 4-bit en Apple Silicon y en GPUs de gama alta tipo RTX 4090; en GPUs de 8 GB con vision no se garantiza.
- Opciones de despliegue: el pipeline propio dmlx sobre Apple Silicon con exportador MLX 4-bit. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI para este adaptador LoRA multimodal.
- Latencia y throughput estimados: no disponibles. Solo se menciona un diseno objetivo de 30 fps para el flujo rapido System 1.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto | Benchmark clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Local (zouyee/LLaVA-OneVision-2.5-4B-CUA-LoRA) | Adaptador sobre 4B | CUA / GUI grounding macOS | No disponible (128K en base, no confirmado) | ScreenSpot-Pro macOS 61,43% (2-stage) | Apache 2.0 | HF, 0 descargas, runtime dmlx |
| Base lmms-lab-encoder/LLaVA-OneVision-2.5-4B-Instruct | 4B | VLM general | No disponible | ScreenSpot-Pro macOS 23,71% (1-pass) | Apache 2.0 (segun el adaptador) | HF |
| ShowUI-desktop (showlab) | No disponible | GUI agent | No disponible | Dataset de entrenamiento citado, sin cifras | no disponible | Fuente de datos |
| GroundCUA (ServiceNow) | No disponible | GUI grounding | No disponible | Dataset de entrenamiento citado, sin cifras | no disponible | Fuente de datos |

No se dispone de datos comparativos publicados frente a otros adaptadores CUA de la misma categoria (OS-Copilot/OS-Atlas u otros) en la informacion proporcionada.

## Limitaciones y advertencias

- Uso muy acotado al dominio para el que fue entrenado (desktop y macOS); su rendimiento fuera de ese dominio y en otros sistemas operativos no esta validado.
- Dependencia del protocolo especifico de dmlx (`/v1/realtime`, B=2 Fork-and-Commit); otras integraciones requieren reimplementar el parser de acciones.
- El modelo genera coordenadas absolutas; errores de grounding en pantallas con escalado inusual o cambios de resolucion no documentados pueden degradar la precision.
- No se documentan sesgos sociales, pero los datos de entrenamiento orientados a escritorio pueden sobrerrepresentar aplicaciones, temas e idiomas concreto y desatender otros.
- El ScreenSpot-Pro macOS en chino sigue en 57,14% en la mejor variante, muy por debajo del ingles (65,71%), por lo que el multilingue es limitado.
- El riesgo de alucinacion de coordenadas o de acciones inexistentes persiste; no se reporta mecanismo de verificacion interno salvo la variante de dos etapas con escalado.
- Aunque la licencia es Apache 2.0, el modelo base puede imponer requisitos adicionales de atribucion que conviene revisar antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zouyee/LLaVA-OneVision-2.5-4B-CUA-LoRA
- Proyecto dmlx (pipeline, exportador MLX 4-bit y runtime Apple Silicon): https://github.com/zouyee/dmlx
- Modelo base: https://huggingface.co/lmms-lab-encoder/LLaVA-OneVision-2.5-4B-Instruct
- Dataset OS-Atlas: https://huggingface.co/datasets/OS-Copilot/OS-Atlas-data (referenciado por el autor)
- Dataset ShowUI-desktop: https://huggingface.co/datasets/showlab/ShowUI-desktop (referenciado por el autor)
- Dataset GroundCUA: https://huggingface.co/datasets/ServiceNow/GroundCUA (referenciado por el autor)
