# teemosliang/SAGE-SalientGeneration

## Resumen

SAGE (Salient Factor Discovery and Generation with Visual Foundation Representations) es un conjunto de checkpoints de investigacion publicado por Shuang Liang y colaboradores (repositorio de Hugging Face gestionado por el usuario teemosliang) asociado a un articulo aceptado en ICLR 2027. No es un modelo de lenguaje generativo al uso, sino un sistema de vision por computador en dos etapas orientado al descubrimiento de factores salientes y a la generacion de imagenes condicionada por esos factores, apoyado en representaciones de un modelo fundacional visual congelado (DINOv3-L/16).

La propuesta tecnica se apoya en dos componentes: en la etapa 1 se entrenan codificadores comunes y salientes (`cRAE.safetensors`) dentro del espacio latente espacial del RAEv2 congelado, lo que permite reconstruccion, descubrimiento de subtipos, transferencia y borrado de atributos, interpolacion de latentes salientes y extraccion de vectores de condicionamiento. En la etapa 2 se entrenan checkpoints de un Decoupled Diffusion Transformer (DDT) condicionado por vectores salientes-GMP (`ema.safetensors`), con promedio EMA, para generacion guiada por referencia. Se incluyen ademas clasificadores "SubtypeJudge" basados en DINOv3-L/16 para evaluar la precision de subtipos.

El repositorio ocupa 18,8 GB y contiene pesos en formato safetensors y PyTorch (`.pt`). Es material de investigacion reproducible, no un modelo listo para produccion: no declara pipeline, no declara idiomas y no publica resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoders comunes y salientes en espacio latente RAEv2 (DINOv3-L/16, suma multicapa K7) + Decoupled Diffusion Transformer (DDT) condicionado por vectores salientes-GMP; clasificadores DINOv3-L/16 para evaluacion |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; no aplica ventana de tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pt; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (Stage1 y Stage2) y PyTorch `.pt` (SubtypeJudge) |

## Arquitectura y entrenamiento

SAGE se estructura en dos etapas sobre representaciones visuales congeladas. La etapa 1 entrena codificadores comunes y salientes (`Stage1/<dataset>/cRAE/cRAE.safetensors`) dentro del espacio latente espacial del modelo RAEv2 congelado, construido sobre DINOv3-L/16 con suma de capas K7. Estos codificadores se utilizan para reconstruccion, descubrimiento de subtipos, transferencia y borrado de atributos, interpolacion de latentes salientes y extraccion de vectores de condicionamiento para la etapa 2. La etapa 2 entrena un Decoupled Diffusion Transformer (DDT) condicionado por vectores salientes-GMP (`Stage2/<dataset>_SalientGMP/ema.safetensors`), con promedio EMA de pesos, sobre imagenes objetivo para generacion guiada por referencia.

Los checkpoints cubren tres dominios: Digits-ImageNet, FFHQ (con atributo saliente "gafas") y OCT-Kermany. Adicionalmente se publican clasificadores `SubtypeJudge` (`Stage2/SubtypeJudge/digits/best.pt` y `ffhq/best.pt`), basados en DINOv3-L/16 congelado y entrenados sobre imagenes objetivo reales, destinados a la evaluacion de precision de subtipos (Tabla 2 del articulo). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si se emplearon tecnicas de RLHF o DPO, algo esperable dado que no es un modelo de lenguaje.

## Capacidades

- Descubrimiento de factores salientes y subtipos visuales a partir de representaciones de un modelo fundacional congelado (DINOv3-L/16).
- Reconstruccion de imagenes en el espacio latente espacial del RAEv2.
- Transferencia y borrado de atributos visuales (por ejemplo, el atributo "gafas" en FFHQ).
- Interpolacion de latentes salientes para explorar variaciones controladas.
- Extraccion de vectores de condicionamiento salientes-GMP para la etapa 2.
- Generacion de imagenes guiada por referencia mediante un Decoupled Diffusion Transformer condicionado.
- Evaluacion de precision de subtipos mediante clasificadores DINOv3-L/16 (`SubtypeJudge`).
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (modelo de vision).
- Capacidades especiales: modo de pensamiento, vision o audio no documentados; el modelo es exclusivamente visual.

## Casos de uso

- Investigacion en aprendizaje de representaciones desenredadas: usar los codificadores `cRAE.safetensors` de la etapa 1 para analizar como se separan factores comunes y salientes en el espacio latente de DINOv3-L/16, y reproducir los experimentos del articulo ICLR 2027.
- Transferencia de atributos en imagenes de rostros: aplicar el checkpoint de FFHQ para transferir o borrar el atributo "gafas" en imagenes de referencia, aprovechando la separacion entre factores comunes y salientes.
- Generacion guiada por referencia: emplear el DDT de la etapa 2 (`ema.safetensors`) para sintetizar imagenes condicionadas por vectores salientes-GMP extraidos de una imagen de referencia, en dominios como Digits-ImageNet o FFHQ.
- Evaluacion de modelos generativos: utilizar los clasificadores `SubtypeJudge` (DINOv3-L/16) para medir la precision de subtipos en imagenes generadas frente a imagenes reales, replicando la Tabla 2 del articulo.
- Analisis de imagenes medicas en OCT: aplicar el checkpoint de OCT-Kermany para descubrir subtipos y factores salientes en tomografias de coherencia optica, como paso previo a estudios de clasificacion o generacion controlada.
- Reproducibilidad de investigacion: descargar el repositorio completo (18,8 GB) y apuntar `CKPT_ROOT` a la carpeta local para reproducir los resultados del articulo con el codigo oficial del repositorio de GitHub.
- Exploracion de interpolaciones latentes: generar variaciones controladas interpolando latentes salientes para estudiar la respuesta del DDT a cambios en factores especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una "Tabla 2 Subtype Accuracy" evaluada con los clasificadores `SubtypeJudge`, pero no incluye los valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio completo ocupa 18,8 GB, pero incluye checkpoints de tres dominios y clasificadores de evaluacion; la VRAM necesaria para cargar un subconjunto concreto (etapa 1 o etapa 2 por dominio) no se detalla.
- GPU recomendadas: no disponible. Dado que el sistema se apoya en DINOv3-L/16 congelado y en un DDT de difusion, se requiere una GPU con memoria suficiente para cargar el modelo fundacional y los checkpoints; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de vision de este tipo). El uso previsto es mediante el codigo oficial del repositorio de GitHub, apuntando la variable de entorno `CKPT_ROOT` a la carpeta de checkpoints descargada con `huggingface-cli download`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas. Como referencia contextual, el sistema se construye sobre DINOv3-L/16 y RAEv2 congelados, pero no se ofrecen comparativas cuantitativas con otros metodos de descubrimiento de factores o generacion condicionada.

## Limitaciones y advertencias

- Es material de investigacion (checkpoints de un articulo ICLR 2027), no un modelo listo para produccion; no se documenta pipeline de inferencia estandar.
- No se declaran idiomas soportados ni capacidades de texto; es un sistema exclusivamente visual.
- No se publican benchmarks ni metricas de rendimiento en la informacion disponible, por lo que no es posible evaluar su calidad frente a alternativas.
- Los checkpoints estan especializados por dominio (Digits-ImageNet, FFHQ con atributo "gafas", OCT-Kermany); su generalizacion fuera de esos dominios no esta documentada.
- El uso requiere pesos de terceros congelados (RAEv2, DINOv3-L/16) colocados en `$CKPT_ROOT/pretrained/`, cuyas licencias y condiciones deben verificarse por separado.
- La licencia del repositorio es MIT, lo que permite uso comercial de los pesos publicados, pero las dependencias de terceros pueden imponer restricciones adicionales.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo generativo de difusion, la fidelidad de las imagenes sintetizadas depende del condicionamiento y del dominio de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/teemosliang/SAGE-SalientGeneration
- Pagina del proyecto: https://tsliang.top/SAGE/
- Articulo (arXiv): https://arxiv.org/abs/2609.39635
- Codigo: https://github.com/T-S-Liang/SAGE
- Datasets: https://huggingface.co/datasets/teemosliang/SAGE-Datasets
