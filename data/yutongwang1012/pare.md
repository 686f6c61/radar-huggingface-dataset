# yutongwang1012/PARE

## Resumen

PARE (Pruning and Adaptive Routing for Efficient Video Generation) es un conjunto de checkpoints de generacion de video por difusion construidos sobre Wan2.1-14B. Lo publica el usuario yutongwang1012 en Hugging Face, con articulo asociado (arXiv 2605.27336) y codigo en GitHub del mismo grupo. El objetivo declarado es acelerar la generacion de video mediante poda, enrutamiento adaptativo y destilacion a cuatro pasos, manteniendo la calidad de un modelo de 14.000 millones de parametros.

El repositorio incluye dos variantes: `pare-t2v-4step` (texto a video, aproximadamente 18,7 GiB en bf16) y `pare-i2v-4step` (imagen a video, aproximadamente 21,6 GiB en bf16). Cada carpeta contiene `config.json`, pesos en safetensors y un modulo de enrutamiento `router.pt`. La licencia es Apache 2.0 y el repositorio completo ocupa 43,2 GB.

Su relevancia radica en la reduccion del coste de inferencia: pasar de los decenas de pasos habituales en difusion de video a cuatro pasos con modelos base de 14B abre la puerta a despliegues con menor presupuesto de calculo, aunque el modelo sigue requiriendo los pesos base de Wan2.1 como dependencia externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion para generacion de video derivada de Wan2.1-14B, con poda, enrutamiento adaptativo y destilacion a cuatro pasos |
| Parametros totales | 14B (modelo base Wan2.1-14B); numero de parametros tras la poda no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`diffusion_pytorch_model.safetensors`) mas `router.pt` en PyTorch; `config.json` por subcarpeta |

Tamanos de checkpoint: `pare-t2v-4step` aproximadamente 18,7 GiB y `pare-i2v-4step` aproximadamente 21,6 GiB, ambos en bf16. Repositorio completo: 43,2 GB.

## Arquitectura y entrenamiento

PARE se apoya en el modelo de difusion Wan2.1-14B para texto a video y Wan2.1-I2V-14B-480P para imagen a video. La propuesta tecnica combina tres elementos segun las etiquetas y el titulo del trabajo: poda de componentes del modelo, enrutamiento adaptativo (modulo `router.pt` que decide rutas de computo por paso o por bloque) y destilacion por pasos (*step-distillation*) que reduce el muestreo a cuatro pasos.

No se dispone de detalles sobre el volumen de datos de entrenamiento, la composicion del dataset ni si hubo optimizacion por preferencias (RLHF/DPO). Tampoco se especifica la arquitectura interna exacta (por ejemplo, transformer con atencion espacial-temporal de Wan2.1) ni la tasa de poda aplicada; esa informacion debe consultarse en el articulo arXiv 2605.27336.

## Capacidades

- Generacion de video a partir de texto (text-to-video) en cuatro pasos de muestreo.
- Generacion de video a partir de una imagen (image-to-video) en cuatro pasos de muestreo.
- Resolucion de trabajo de la variante I2V: 480P, heredada de Wan2.1-I2V-14B-480P.
- Prompts descriptivos en ingles en los ejemplos de la model card.
- Muestreo reproducible mediante semilla (`--seed`).
- Enrutamiento adaptativo para seleccionar rutas de computo.
- No disponible: soporte de tool calling, capacidades de agentes, vision mas alla de la imagen de condicionamiento, audio, ni modo de razonamiento.

## Casos de uso

- Generacion de clips publicitarios a partir de texto: con cuatro pasos de muestreo y el modulo de enrutamiento, se reduce el tiempo de sintesis por clip frente al muestreo completo de Wan2.1-14B, lo que resulta adecuado para prototipado rapido de piezas.
- Animacion de fotografias para redes sociales: la variante `pare-i2v-4step` acepta una imagen de entrada y un prompt de movimiento sutil, util para animar retratos o paisajes en 480P.
- Creacion de material B-roll: prompts de escenas cinematicas (el ejemplo de la model card usa un plano aereo sobre montanas nevadas) permiten generar planos de recurso sin rodaje.
- Iteracion creativa en pipelines de estudio: el coste de cuatro pasos facilita regenerar variaciones con distintas semillas (`--seed`) y comparar resultados.
- Previsualizacion de efectos o storyboards: para equipos de produccion que necesitan validar composicion y movimiento antes de un render final de mayor calidad.
- Investigacion en eficiencia de difusion: el checkpoint y el `router.pt` sirven como base para reproducir los experimentos del articulo y estudiar poda y enrutamiento en modelos de 14B.
- Prototipos de imagen a video en producto: integracion mediante la libreria `diffusers` en un servicio interno que anima capturas o fotos enviadas por usuarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los checkpoints en bf16 ocupan aproximadamente 18,7 GiB (T2V) y 21,6 GiB (I2V), por lo que la inferencia en bf16 requiere de forma orientativa mas de 24 GB de VRAM, ademas de los pesos base de Wan2.1-14B que el script descarga/consulta via `--model-dir`.
- En consumer GPU: una RTX 4090 de 24 GB esta en el limite y puede no ser suficiente para el checkpoint i2v en bf16 sin cuantizacion u offload; una RTX 3090 de 24 GB queda en la misma situacion.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o varias GPU con paralelismo de datos/tencion para ejecutar los 14B en bf16 con margen.
- Opciones de despliegue: la model card documenta inferencia mediante su repositorio `scripts/launch.py infer` con las tareas `t2v` e `i2v`; la libreria declarada es `diffusers`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables o no disponibles).
- Latencia y throughput estimados: no disponibles. El unico dato de eficiencia explicitado es el muestreo en cuatro pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Pasos de muestreo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PARE (T2V) | 14B (base Wan2.1-14B) | Difusion video | 4 | Apache 2.0 | Hugging Face, safetensors |
| PARE (I2V) | 14B (base Wan2.1-I2V-14B-480P) | Difusion video | 4 | Apache 2.0 | Hugging Face, safetensors |
| Wan2.1-14B | 14B | Difusion video | no disponible en esta ficha | no disponible en esta ficha | Requerido como base por PARE |

No se dispone de informacion suficiente en la busqueda para comparar con alternativas adicionales de generacion de video (por ejemplo, modelos de menor tamano) en parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Dependencia obligatoria de los pesos base Wan2.1-T2V-14B y Wan2.1-I2V-14B-480P: los checkpoints PARE no son autonomos.
- No se han publicado datos de benchmarks, por lo que no hay evidencia cuantitativa de calidad frente al modelo base.
- Riesgo de artefactos tipicos de la difusion de video y de la destilacion a pocos pasos: movimiento incoherente, objetos que aparecen o desaparecen o alucinacion visual. No cuantificado en la informacion disponible.
- Resolucion limitada a 480P en la variante imagen a video segun el nombre del modelo base.
- Sesgos: no documentados; heredables de los datos de entrenamiento de Wan2.1.
- Idiomas: no disponibles; los ejemplos estan en ingles.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones de la licencia deben verificarse tambien para los pesos base Wan2.1, que se distribuyen por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- El script de inferencia se ejecuta desde codigo externo (`scripts/launch.py`), lo que exige auditar y actualizar una dependencia adicional en produccion.
- Tamanos de 18,7 y 21,6 GiB en bf16 implican costes de VRAM y de almacenamiento relevantes; no hay checkpoints pre-cuantizados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yutongwang1012/PARE
- Articulo (arXiv 2605.27336): https://arxiv.org/abs/2605.27336
- Codigo: https://github.com/hhhh1138/PARE
- Resultado de busqueda web relevante: no se han encontrado otros enlaces utiles (solo un enlace a YouTube Kids, sin relacion con el modelo).
