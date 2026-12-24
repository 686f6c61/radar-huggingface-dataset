# ThalisAI/solstice-62m-head64-experimental

## Resumen

Solstice 62M 64 px Head (Experimental) es una "cabeza" (head) auxiliar de 2,48 millones de parametros que se acopla como cascada sobre el modelo de difusion Solstice 62M (release d62-1211, modelo Regular/teacher), desarrollado por ThalisAI (thalismind). Su funcion es redibujar sprites de pixel art de 32x32 a 64x64 conservando el diseno original y anadiendo detalle fino real: plumas, pelaje, tejidos, cuerda, vetas de madera y lineas de panel.

El modelo no trabaja de forma autonoma: la etapa de 32 px la genera Solstice 62M y esta cabeza ejecuta el modelo de 32 px congelado sobre la imagen de 64 px reducida 2x, con capas nuevas de 64 px antes y despues para aportar el detalle. La version experimental-2 (16 de diciembre de 2026) se afino sobre pares emparejados de sprites 32 px y 64 px generados con Krea 2 y los LoRA de pixel art del propio autor; la experimental-1, del dia anterior, queda en el historial del repositorio.

Es relevante porque propone un patron de escalado en cascada para modelos de difusion pequenos: reutilizar un modelo de 62M ya entrenado en lugar de entrenar un modelo nativo de 64 px, con anclaje de diseno durante los primeros pasos de muestreo y un postprocesado especifico de limpieza de color. El repositorio ocupa 0,5 GB e incluye pesos en safetensors (fp32 y bf16), codigo Python y exportacion a ONNX. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion en cascada (etapa 64 px sobre modelo base de difusion de 62M congelado); arquitectura interna no disponible |
| Parametros totales | 2,48M en la cabeza; modelo base Solstice 62M de 62M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image condicionado por prompt) |
| Tipos de cuantizacion | fp32 y bf16 (safetensors); ONNX exportado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (fp32 y bf16) y ONNX |

## Arquitectura y entrenamiento

La cabeza de 64 px es un modulo de 2,48M de parametros que envuelve al modelo base congelado Solstice 62M (release d62-1211, modelo Regular). En cada paso de muestreo, la cabeza ejecuta el modelo de 32 px sobre la imagen ruidosa de 64 px reducida 2x, lo que hace que el nivel de ruido coincida exactamente con el del modelo base. Dos bloques nuevos, uno antes y otro despues del modelo congelado, anaden el detalle de 64 px; la prediccion es la salida del modelo de 32 px ampliada 2x mas una correccion. El muestreo usa 30 pasos Heun con guidance 3,0 en la etapa de 64 px y guidance 4,0 en la de 32 px, y el ruido inicial de 32 px es la media 2x2 del ruido de 64 px para que ambas etapas arranquen del mismo ruido grueso.

El entrenamiento de la experimental-2 empleo pares emparejados de sprites de 32 px y 64 px generados con Krea 2 y los LoRA de pixel art del autor (ThalisAI/Krea-2-Pixel-Art-LoRAs). La estrategia de anclaje sustituye la media 2x2 de la estimacion de la cabeza por el sprite de 32 px mientras t >= 0,25 (los primeros tres cuartos del muestreo), de modo que el diseno queda fijado y la cabeza solo rellena detalle. La experimental-2 incorpora una limpieza de color en dos pasadas: fusión de colores a menos de 8 niveles RGB de un color mas frecuente y sustitucion de pixeles aislados por el color mayoritario de sus cuatro vecinos. No se indica el numero de tokens ni la composicion detallada del dataset, ni si hubo RLHF o DPO (no aplica a un modelo de difusion en este contexto; no disponible).

## Capacidades

- Generacion de sprites de pixel art de 64x64 a partir de texto, siempre en cascada con Solstice 62M (que produce primero el sprite de 32x32).
- Escalado de sprites existentes de 32x32 a 64x64 mediante la opcion `--init-32`, describiendo el sprite en el prompt.
- Anadido de detalle fino: plumas, pelaje, tejidos, cuerda, vetas de madera y lineas de panel.
- Anclaje configurable del diseno con `--anchor-until` (por defecto 0,25; 0,5 permite redibujar parcialmente partes pequenas como ojos y bocas).
- Limpieza de color configurable con `--snap` en tres modos: `merge` (radio 8 y despeckle, por defecto), `palette` (snap a la paleta del sprite de 32 px, propio de experimental-1) y `none`.
- Control de seed, guidance y pasos para reproducibilidad.
- Exportacion a ONNX de la etapa de 64 px.
- No dispone de soporte de tool calling, agentes, vision, audio ni capacidades multilingues documentadas (el condicionamiento es por texto en ingles en los ejemplos mostrados).

## Casos de uso

- Generacion de assets para videojuegos independientes: se describe un objeto con texto ("red potion bottle with a cork, front view") y la cascada produce el sprite de 32x32 y su version de 64x64 con detalle, listos para integrar en un sprite sheet.
- Remasterizacion de sprites existentes: con `--init-32` se parte de un sprite propio de 32x32 y la cabeza lo redibuja a 64x64 manteniendo el diseno, util para actualizar assets antiguos sin redisenarlos.
- Prototipado rapido de iconos e inventario: un objeto por prompt con seed fija permite iterar variantes de diseno en unos 15 segundos por sprite.
- Creacion de conjuntos coherentes de enemigos u objetos: el anclaje a t >= 0,25 fija el diseno y evita que la cabeza lo altere, algo necesario cuando se requiere consistencia entre elementos de un mismo juego.
- Produccion de arte pixel con control de paleta y textura: el modo `merge` (radio 8 mas despeckle) conserva el detalle anadido sin ruido de color, lo que facilita cumplir restricciones de paleta de plataformas como Pico-8 o Game Boy si se ajustan los umbrales.
- Entorno de investigacion sobre difusion en cascada: al ser Apache 2.0 y con codigo Python y exportacion ONNX incluidos, sirve para reproducir el patron de cabeza sobre modelo congelado y evaluar el anclaje y la limpieza de color en otros dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye comparaciones cualitativas con imagenes: la experimental-2 frente a la experimental-1 sobre sprites no vistos en entrenamiento, y frente al redibujado libre de Krea 2 a 64 px. No hay metricas numericas (FID, LPIPS ni similares).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base es de 62M parametros y la cabeza de 2,48M, de modo que el peso total en bf16 es del orden de decenas de MB, pero el consumo real depende del text encoder (T5Gemma gated o `prism-60m`, este ultimo no probado con la cabeza) y del tamano de las imagenes intermedias (64x64).
- GPU recomendadas: no disponibles; por tamano de los modelos, cabe en cualquier GPU consumer reciente, aunque no se documentan pruebas.
- Si cabe en consumer GPU: si, segun el tamano de los modelos; no hay datos publicados de VRAM pico.
- Opciones de despliegue: inferencia de referencia con PyTorch, transformers, safetensors, numpy y pillow mediante `cascade64.py`; exportacion a ONNX incluida en `onnx/d62-1211/head64/` (exportador en `export_head64_onnx.py`). No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput: aproximadamente 15 segundos por sprite segun la model card; el numero exacto depende de hardware no especificado.

## Comparativa con modelos similares

No se han encontrado en la informacion disponible alternativas publicadas claramente comparables en el nicho concreto de "cabeza" en cascada para modelos de difusion de pixel art de ~62M. La comparativa interna mas directa es con la experimental-1 (misma cabeza, version anterior del 15 de diciembre de 2026) y con el propio modelo base.

| Modelo | Parametros (cabeza) | Rol | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice 62M 64 px Head (experimental-2) | 2,48M | Cabeza en cascada sobre Solstice 62M | 64x64 con detalle fino | Apache 2.0 | Hugging Face (repo ThalisAI/solstice-62m-head64-experimental) |
| Solstice 62M 64 px Head (experimental-1) | no disponible | Version anterior, misma arquitectura | 64x64 con curvas suavizadas | Apache 2.0 | Historial del mismo repo |
| Solstice 62M 16 px Head | no disponible | Cabeza para sprites nativos de 16x16 desde texto | 16x16 | Apache 2.0 | Hugging Face (ThalisAI/solstice-62m-head16-experimental) |
| Solstice 62M (base) | 62M | Modelo de difusion de 32 px | 32x32 | Apache 2.0 | Hugging Face (ThalisAI/solstice-62m-pixel-art) |

## Limitaciones y advertencias

- Uso obligatorio en cascada: muestreada libremente desde ruido, la cabeza cambia el diseno. La model card exige usar siempre `cascade64.py` o replicar el anclaje.
- Es una version experimental: puede haber cambios incompatibles con scripts, parametros o formatos en futuras revisiones.
- La salida cruda de 64 px contiene alrededor de 1.500 colores ligeramente distintos; sin la limpieza por defecto (`--snap merge`) el resultado tiene speckle.
- El modo `--snap palette` (propio de experimental-1) aplana el resultado y pierde la mayor parte del detalle nuevo.
- Riesgo de alucinacion visual y de deriva de diseno si se relaja el anclaje (`--anchor-until` bajo) o el guidance.
- El text encoder por defecto puede requerir descarga con acceso restringido (T5Gemma gated); la alternativa `prism-60m` no esta probada con la cabeza.
- No hay documentacion sobre sesgos, idiomas soportados ni evaluacion cuantitativa; no existiran garantias de calidad fuera del dominio de sprites de pixel art.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el text encoder deben cumplir sus licencias y condiciones de acceso respectivas.
- Impacto actual minimo: 0 descargas y 1 like en el momento de la consulta, sin comunidad ni soporte documentados.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-62m-head64-experimental
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Cabeza de 16 px: https://huggingface.co/ThalisAI/solstice-62m-head16-experimental
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio del autor: https://github.com/thalismind
