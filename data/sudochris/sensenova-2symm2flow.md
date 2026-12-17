# sudochris/sensenova-2symm2flow

## Resumen

`sudochris/sensenova-2symm2flow` es un conjunto de adaptadores y pesos afinados sobre `sensenova/SenseNova-Vision-7B-MoT`, un modelo multimodal de 7.000 millones de parametros con arquitectura Mixture-of-Transformers (MoT). El modelo resultante aborda dos tareas inversas con una sola red: segmentacion semantica (foto a mapa de segmentacion) y sintesis semantica de imagen (mapa de segmentacion a foto), siguiendo el enfoque descrito en el articulo *Semantic Segmentation Through Aligned Generation*.

Se publican cuatro configuraciones por cada combinacion de dataset y formato de segmentacion: `lora/celebamask-palette`, `lora/celebamask-legend`, `lora/cocostuff-palette`, `lora/cocostuff-legend` y sus equivalentes en ajuste completo (`full/`). Los adaptadores LoRA son de rango 16 sobre todas las capas lineales del decodificador de ambos expertos. El repositorio ocupa 118,2 GB, lo que incluye los pesos BF16 EMA de los ajustes completos y los adaptadores.

El interes practico es que un mismo modelo base resuelve las dos direcciones del problema con calidad competitiva: en CelebAMask-HQ alcanza 75,9 mIoU (78,6 sin regiones finas) y FID de 6,6; en COCO-Stuff, 48,7 mIoU y FID de 5,3. La licencia CC BY-NC 4.0 restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) multimodal, base SenseNova-Vision-7B-MoT |
| Parametros totales | 7.000 millones (modelo base); adaptadores LoRA de rango 16 sobre capas lineales del decodificador |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; LoRA en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC 4.0 (solo uso no comercial) |
| Formato de pesos | safetensors (`adapter_model.safetensors` para LoRA, `ema.safetensors` para ajuste completo) |

## Arquitectura y entrenamiento

El modelo parte de `sensenova/SenseNova-Vision-7B-MoT`, un modelo de vision multimodal con arquitectura Mixture-of-Transformers que combina dos expertos (uno de comprension visual y otro de generacion) dentro de un mismo transformer. Sobre esa base se aplican dos modalidades de ajuste: adaptadores LoRA de rango 16 en todas las capas lineales del decodificador de ambos expertos, o ajuste completo con pesos BF16 EMA. Los datos de entrenamiento son los splits de entrenamiento de CelebAMask-HQ y COCO-Stuff, en dos formatos de mapa de segmentacion: paleta de colores fija por clase y leyenda textual con etiquetas de clase y color RGB.

La innovacion principal es que la segmentacion se formula como generacion alineada: el modelo genera el mapa de segmentacion como si fuera una imagen, y la sintesis de imagen se realiza en sentido inverso. La evaluacion usa 50 pasos de muestreo salvo indicacion contraria; en el ajuste LoRA con paleta se reporta tambien el resultado a 1 paso (61,2 mIoU en CelebA). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Segmentacion semantica de imagenes: convierte una foto en un mapa de segmentacion en formato paleta o leyenda.
- Sintesis semantica de imagen: genera una foto realista a partir de un mapa de segmentacion en formato paleta.
- Doble direccion con un mismo modelo: la misma red resuelve foto a mapa y mapa a foto.
- Soporte de dos formatos de mapa: paleta de colores fija por clase y leyenda textual con etiquetas de clase y color RGB.
- Ajuste fino eficiente mediante LoRA de rango 16, aplicable en memoria sobre el modelo base.
- Generacion en pocos pasos: el modo LoRA con paleta mantiene 61,2 mIoU a 1 paso de muestreo.
- Capacidades multilingues: no disponible.
- Tool calling y uso como agente: no disponible en la informacion proporcionada.

## Casos de uso

- Segmentacion de retratos para edicion fotografica: el modelo LoRA con leyenda alcanza 75,0 mIoU en CelebAMask-HQ, lo que permite obtener mascaras de piel, pelo, ojos y ropa para pipelines de retoque automatizado.
- Generacion de imagenes sinteticas de caras a partir de mapas: con FID de 6,6 en CelebAMask-HQ, sirve para aumentar datasets de entrenamiento de modelos de reconocimiento facial con etiquetas de segmentacion controladas.
- Segmentacion de escenas en interiores y exteriores: el modelo afinado en COCO-Stuff logra 48,7 mIoU, util para etiquetado automatico de imagenes en proyectos de vision por computador.
- Sintesis controlada de escenas: a partir de un mapa de segmentacion en paleta se generan imagenes con la composicion espacial deseada, util para prototipado de escenarios y simulacion visual.
- Investigacion en segmentacion generativa: el codigo y los scripts de evaluacion permiten reproducir el protocolo de *Semantic Segmentation Through Aligned Generation* y comparar variantes LoRA frente a ajuste completo.
- Anotacion asistida en produccion de datasets: el modelo puede proponer mascaras iniciales que luego se revisan manualmente, reduciendo el coste de etiquetado en dominios con clases conocidas.
- Evaluacion de alineacion entre generacion y comprension: el modelo permite estudiar como la generacion de mapas mejora la segmentacion y viceversa, con metricas mIoU y FID publicadas.

## Benchmarks y rendimiento

Resultados en splits de validacion; segmentacion en mIoU (%) sin y con eliminacion de regiones finas; sintesis en FID-50k frente a las fotos de entrenamiento. 50 pasos de muestreo salvo indicacion.

| Configuracion | CelebA mIoU | CelebA mIoU sin finas | COCO mIoU | COCO mIoU sin finas | CelebA FID | COCO FID |
|---|---:|---:|---:|---:|---:|---:|
| Zero-shot, paleta | 30,8 | 32,3 | 3,0 | 3,1 | 71,8 | 79,1 |
| Zero-shot, leyenda | 14,4 | 14,5 | 35,8 | 36,2 | 71,8 | 79,1 |
| Zero-shot, binario | 49,3 | 49,1 | – | – | 71,8 | 79,1 |
| LoRA, paleta | 70,4 | 76,4 | 41,6 | 44,7 | 9,7 | 7,4 |
| LoRA, paleta, 1 paso | 61,2 | 67,8 | – | – | – | – |
| Full, paleta | 71,0 | 77,1 | 38,9 | 42,3 | 7,9 | 4,9 |
| LoRA, leyenda | 75,0 | 77,6 | 47,5 | 48,0 | 11,7 | 6,9 |
| Full, leyenda | 75,9 | 78,6 | 48,7 | 49,2 | 6,6 | 5,3 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base tiene 7.000 millones de parametros en BF16, lo que orienta a un consumo de al menos 14-16 GB solo para los pesos, sin contar activaciones ni el VAE.
- GPU recomendadas: no disponible. Por tamano del modelo base, GPUs de 24 GB o superiores (A100, H100, RTX 4090) son las candidatas habituales, aunque no se confirma en la documentacion.
- Cabe en GPU de consumo: no confirmado; depende de la cuantizacion, que no se documenta.
- Opciones de despliegue: el repositorio de codigo proporciona scripts de evaluacion, protocolo de scoring e imagen Docker; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluacion usa 50 pasos de muestreo, con una variante de 1 paso para LoRA con paleta (61,2 mIoU en CelebA).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo comparte base con `sensenova/SenseNova-Vision-7B-MoT`, pero no se documentan alternativas de segmentacion generativa con las que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: uso exclusivamente no comercial; los pesos derivan de SenseNova-Vision y heredan esa restriccion.
- Los datasets CelebAMask-HQ y COCO-Stuff tienen sus propias licencias, que deben respetarse al usar los modelos afinados.
- El modelo esta especializado en dos dominios (retratos de CelebA y escenas de COCO-Stuff); el rendimiento fuera de esos dominios no esta documentado.
- En zero-shot el rendimiento cae drasticamente en algunos formatos: 14,4 mIoU en CelebA con leyenda frente a 75,9 con ajuste completo, lo que indica una fuerte dependencia del ajuste.
- Riesgo de alucinacion y artefactos en la sintesis de imagen: los FID de 6,6 y 5,3 no garantizan fidelidad estructural en todos los mapas de entrada.
- No se documentan sesgos conocidos, limitaciones de contexto ni idiomas soportados.
- El repositorio ocupa 118,2 GB, lo que exige espacio de almacenamiento considerable para descargar todas las variantes.
- Los ajustes completos requieren enlazar manualmente los archivos del modelo base (VAE, configs, tokenizer) para formar un directorio utilizable.

## Enlaces

- Hugging Face: https://huggingface.co/sudochris/sensenova-2symm2flow
- Modelo base: https://huggingface.co/sensenova/SenseNova-Vision-7B-MoT
- Pagina del proyecto: https://caetas.github.io/2symm2flow.html
- Codigo: https://github.com/cviviers/SenseNova-Vision
- Articulo SenseNova-Vision: https://arxiv.org/abs/2607.06560
