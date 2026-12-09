# thammegowda/Inkling-2-Mini-pi-adapted-vq3dc

## Resumen

Inkling-2-Mini-pi-adapted-vq3dc es una exportación pre-cuantizada del modelo multimodal Inkling-2-Mini (de thinkingmachines), tras fusionar el adaptador LoRA "pi-adapted" del repositorio harness-hub/Inkling-2-Mini-pi-adapted. El autor de esta ficha es thammegowda, que publica el checkpoint ya empaquetado en el formato nativo `kidi-inkling2-vq3d-compact-v1` del motor de inferencia Kidi, de modo que puede descargarse y ejecutarse sin recuantizar localmente.

El modelo es un MoE con núcleo "looped" (capas 6 a 17) y torre de visión, orientado a agentes de código que operan sobre terminal y navegador. La adaptación LoRA reduce, según la model card, entre un 22 y un 33 por ciento las llamadas a herramientas y entre un 38 y un 40 por ciento los tokens de salida en benchmarks agénticos respecto al modelo base, lo que lo hace interesante para sesiones largas en hardware local.

El checkpoint ocupa 8,18 GiB en un único archivo safetensors (frente a los 19,5 GB de los pesos base), con 8,01 GiB para el LLM y 174 MiB para la torre de visión cuantizada en Q4-g32-MSE. Combinado con una caché KV en formato vq3d (~6,0 KiB por token), permite contextos de aproximadamente 350K tokens en unos 11-12 GiB de RAM o VRAM totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo "looped" (capas 6-17), preludio y cola densos, torre de visión |
| Parametros totales | no disponible |
| Parametros activos | no disponible (es MoE) |
| Longitud de contexto | ~350K tokens con caché KV vq3d en ~11-12 GiB (según model card) |
| Tipos de cuantizacion | VQ3D (expertos MoE del núcleo), VQ4D (expertos de preludio y cola), Q4-g32-MSE (atención densa, embeddings, LM head y visión), BF16/FP32 (routers, norms, convoluciones cortas, biases) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Kidi `kidi-inkling2-vq3d-compact-v1`, versión 2) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer de mezcla de expertos con una estructura poco habitual: un preludio denso (capas 0-5), un núcleo "looped" de capas 6 a 17 que se reutiliza iterativamente y una cola densa (capas 18-23), sumando 24 capas en total. Incorpora atención con proyecciones desacopladas (`wq_du`, `wk_dv`, `wv_dv`, `wo_ud`), convoluciones cortas y una torre de visión con 140 proyecciones lineales 2D. El checkpoint incluye además `mtp.safetensors` para decodificación especulativa multi-token en Kidi sobre Apple Metal.

Sobre el entrenamiento del modelo base no se aporta información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es el proceso de esta exportación: fusión del adaptador LoRA `pi` (r=32, lora_alpha=64, escala 2,0) en FP32 sobre las 96 matrices de atención actualizadas de las 24 capas, conversión a BF16 con redondeo round-to-nearest-even, y empaquetado con el conversor nativo de Kidi (809 tensores, 8,01 GiB). El adaptador se entrenó sobre el dataset harness-hub/UltraTerminal, orientado a tareas de terminal y agentes de código.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes: inspección de capturas de pantalla de páginas web, capturas de Playwright y diffs de interfaz de usuario, con la torre de visión cargada de forma perezosa solo cuando se adjuntan imágenes.
- Agentes de código: ejecución de tareas autónomas sobre un workspace, con edición de archivos, terminal integrada y visor de diffs en la interfaz web de Kidi.
- Tool calling y function calling, con una reducción documentada del 22-33 por ciento en llamadas a herramientas gracias al adaptador `pi`.
- Razonamiento multi-paso en sesiones agénticas largas, favorecido por el contexto efectivo de ~350K tokens con caché KV vq3d.
- Decodificación especulativa multi-token (MTP) en Apple Metal.
- Servidor compatible con la API de OpenAI mediante `kidi serve`.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agente de código en terminal: `kidi agent` apunta a un repositorio y el modelo resume la arquitectura, ejecuta la suite de tests y propone parches, aprovechando el modo one-shot (`-p`) o la TUI interactiva.
- Revisión de interfaces web: se envían capturas de Playwright o screenshots de la aplicación y el modelo, con la torre de visión Q4-g32-MSE, detecta regresiones visuales y sugiere cambios en el CSS o en los componentes.
- Automatización de tareas de mantenimiento en CI/CD: mediante `kidi serve` expuesto como endpoint compatible con OpenAI, se integra en pipelines para triaje de fallos de build y generación de parches automáticos con tool calling.
- Sesiones agénticas de larga duración: con ~350K tokens de contexto en 11-12 GiB, el modelo mantiene el estado de una refactorización grande sin compactar el historial con frecuencia.
- Asistente de desarrollo en portátil Apple Silicon: el checkpoint de 8,18 GiB más la caché KV vq3d cabe en equipos con 16 GiB de memoria unificada, con MTP activado para reducir latencia.
- Despliegue local en GPU de consumo: al estar pre-cuantizado, se evita el paso de recuantización y se puede servir en una única GPU NVIDIA con CUDA 13 o superior.
- IDE web local: `kidi agent --web` ofrece árbol de archivos, editor CodeMirror, visor de diffs y terminal integrada, con controles en vivo de modelo, precisión y esfuerzo de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card solo aporta métricas relativas de eficiencia del adaptador `pi` frente al modelo base en benchmarks agénticos (no identificados):

| Metrica | Mejora respecto al base |
|---|---|
| Llamadas a herramientas | reducción de ~22-33 % |
| Tokens de salida | reducción de ~38-40 % |

## Requisitos de hardware

- VRAM/RAM estimada: ~11-12 GiB totales para el checkpoint (8,18 GiB) más una caché KV vq3d de ~6,0 KiB por token; con 350K tokens de contexto se mantiene en ese rango.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 13 o superior (el binario `make release-cuda` compila para CUDA); Apple Silicon con Metal mediante `-d mps`; también hay backend de CPU.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 12-16 GiB de VRAM, dado el tamaño del checkpoint y la caché KV compacta.
- Opciones de despliegue: motor Kidi (binario C++23, sin PyTorch ni stack Python de ML), con modos `kidi agent`, `kidi agent --web` y `kidi serve` (API compatible con OpenAI). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card solo indica que la decodificación especulativa MTP está disponible en Metal.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de parámetros para comparar con alternativas de la misma categoría. La model card solo referencia el modelo base y el adaptador del que deriva:

| Modelo | Relacion | Tamano | Contexto | Licencia |
|---|---|---|---|---|
| thinkingmachines/Inkling-2-Mini | Modelo base | 19,5 GB en pesos base | no disponible | no disponible |
| harness-hub/Inkling-2-Mini-pi-adapted | Base con LoRA `pi` sin fusionar | no disponible | no disponible | no disponible |
| thammegowda/Inkling-2-Mini-pi-adapted-vq3dc | Esta ficha (pre-cuantizado) | 8,18 GiB | ~350K con KV vq3d | Apache 2.0 |

Comparativa con modelos de terceros: no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al no publicarse la composición del dataset de entrenamiento, no es posible evaluar sesgos de dominio o idioma.
- Riesgo de alucinación: inherente a los modelos generativos; en tareas de código conviene validar los parches y comandos propuestos antes de aplicarlos en producción.
- Limitaciones de idioma: la model card no declara idiomas soportados, por lo que el rendimiento en castellano no está verificado.
- Dependencia de herramienta: el checkpoint está empaquetado en el formato propietario de Kidi (`kidi-inkling2-vq3d-compact-v1`, versión 2) y no se documenta su uso con otros motores de inferencia.
- La cuantización VQ3D/VQ4D y Q4-g32-MSE introduce pérdida de precisión frente a los pesos BF16 originales; la model card no publica métricas de degradación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base thinkingmachines/Inkling-2-Mini, que no se detalla en la información disponible.
- La torre de visión se carga de forma perezosa; en entornos con memoria muy ajustada, adjuntar imágenes incrementa el consumo en unos 174 MiB.
- El repositorio tiene 35 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/thammegowda/Inkling-2-Mini-pi-adapted-vq3dc
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo base con adaptador: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Dataset de entrenamiento del adaptador: https://huggingface.co/datasets/harness-hub/UltraTerminal
- Repositorio de Kidi: https://github.com/thammegowda/kidi
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
