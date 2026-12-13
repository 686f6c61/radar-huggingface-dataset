# TonyZhan/AlphaRAE-Reconstruction

## Resumen

AlphaRAE-Reconstruction es un conjunto de dos checkpoints de reconstruccion (codecs) publicados por el usuario TonyZhan como parte del proyecto AlphaRAE, un trabajo de investigacion sobre modelado conjunto de color y opacidad mediante autoencoders de representacion. El modelo no es un modelo generativo de texto ni de imagen en el sentido habitual, sino un par de codificadores-descodificadores de imagen a imagen especializados en reconstruir imagenes RGBA (color mas canal alfa) a partir de representaciones latentes extraidas con un encoder DINOv3-L congelado.

El repositorio contiene dos variantes: `codec_k7.pt`, configurado para reconstruccion a 256x256 pixeles con un factor de compresion K7, y `codec_k23.pt`, orientado a 1024x1024 con K23. Ambos se entrenaron durante 50.000 actualizaciones y se exportan como checkpoints de tensores planos cargables con `torch.load(..., weights_only=True)`. Cada archivo incluye el encoder congelado, un decoder compartido entrenado y modulos aprendidos de detalle y lectura para la reconstruccion.

Su relevancia es acotada pero especifica: cubre la reconstruccion de alta fidelidad de imagenes con transparencia, un caso poco atendido por los autoencoders convencionales de RGB. Es material de investigacion, no un modelo listo para produccion, y el propio autor advierte que los priors de generacion y adaptadores no estan incluidos en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder de representacion con encoder DINOv3-L congelado, decoder compartido y modulos de detalle/lectura aprendidos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible; checkpoints en precision original sin conversion |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | other, bajo nombre `alpharae-raev2-and-dinov3` (derivada de RAEv2 y DINOv3) |
| Formato de pesos | `.pt` (PyTorch, tensores planos, cargables con `weights_only=True`) |
| Variantes | `codec_k7.pt` (DINOv3-L/K7, 256x256) y `codec_k23.pt` (DINOv3-L/K23, 1024x1024) |
| Entrenamiento | 50.000 actualizaciones por checkpoint |
| Tamano del repositorio | 10,6 GB |
| Entrada | PNG RGBA de 8 bits con alfa recto |
| Salida | PNG sRGB con alfa recto |
| Espacio de color interno | RGB lineal |

## Arquitectura y entrenamiento

La arquitectura combina un encoder DINOv3-L congelado que proyecta la imagen de entrada a una representacion latente, un decoder compartido entrenado para reconstruir la imagen RGBA y modulos adicionales de detalle y lectura que refinan la reconstruccion. El diseno se apoya en el trabajo RAEv2 para la parte de autoencoder de representacion y en DINOv3 para la extraccion de caracteristicas visuales. El modelo opera en RGB lineal internamente y convierte a sRGB con alfa recto en la salida.

El entrenamiento se realizo durante 50.000 actualizaciones por variante. Los checkpoints publicados se exportaron desde los checkpoints originales seleccionados sin conversion de precision, y segun el autor cada tensor se comparo con su valor original. Se omitieron estados del optimizador, estado del generador de numeros aleatorios, registros de datos de entrenamiento y rutas especificas de maquina. Los inicializadores del decoder RGB original, el encoder DINOv3 congelado y las caches de redes perceptuales estan disponibles en el subdirectorio `training/` para quien quiera reentrenar con sus propios manifiestos RGBA/RGB.

## Capacidades

- Reconstruccion de imagenes RGBA a partir de representaciones latentes, preservando color y canal alfa.
- Dos interfaces nativas de resolucion: 256x256 (K7) y 1024x1024 (K23).
- Conversion interna entre RGB lineal y sRGB con alfa recto.
- Inferencia autocontenida: cada codec incluye su encoder congelado y no requiere un checkpoint DINOv3 separado ni inicializador RGB externo.
- Carga segura de pesos con `torch.load(..., weights_only=True)`.
- No incluye generacion de imagenes desde texto ni priors generativos.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingues: no aplica.

## Casos de uso

- Reconstruccion de activos con transparencia en pipelines de edicion: el codec K23 reconstruye imagenes RGBA a 1024x1024, util para verificar la fidelidad de un pipeline de compresion antes de publicar assets con alfa.
- Investigacion en autoencoders de representacion: sirve como baseline reproducible para estudiar la reconstruccion conjunta de color y opacidad frente a autoencoders RGB convencionales.
- Evaluacion de calidad de codecs: permite medir la perdida de fidelidad introducida por la compresion latente en imagenes con transparencia, comparando K7 y K23 a distintas resoluciones.
- Preprocesado para modelos generativos con alfa: los latentes reconstruidos pueden alimentar etapas posteriores de un pipeline de generacion que necesite representaciones consistentes de RGBA.
- Reentrenamiento con datos propios: los inicializadores y caches en `training/` permiten adaptar el codec a dominios especificos (por ejemplo, sprites, logotipos o material grafico con transparencia) usando manifiestos propios.
- Reproduccion de resultados academicos: el paquete de pesos y el repositorio de codigo permiten replicar las reconstrucciones del paper de AlphaRAE sin depender de checkpoints privados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 10,6 GB y contiene ambos codecs, por lo que cada variante requiere cargar en memoria el encoder DINOv3-L congelado mas el decoder y modulos auxiliares.
- GPU recomendadas: no especificadas por el autor. Por el tamano del encoder DINOv3-L, se espera que requiera GPU con memoria dedicada suficiente para el checkpoint completo; no se confirma que quepa en GPUs de consumo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: scripts oficiales `scripts.infer` del repositorio GitHub TonyZhan10/AlphaRAE; carga directa con PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AlphaRAE-Reconstruction (K7/K23) | Autoencoder RGBA con encoder DINOv3-L | 256x256 / 1024x1024 | no disponible | no aplica | other (RAEv2 + DINOv3) | Hugging Face y GitHub |
| RAEv2 | Autoencoder de representacion RGB | no disponible | no disponible | no aplica | no disponible | referenciado por el autor |
| DINOv3 | Encoder visual auto-supervisado | no disponible | variantes L y otras | no aplica | no disponible | pesos publicos de Meta |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio publica unicamente checkpoints de reconstruccion; no incluye priors de generacion ni adaptadores, por lo que no puede usarse como modelo generativo.
- La licencia es `other` bajo el nombre `alpharae-raev2-and-dinov3`: los archivos contienen material derivado de RAEv2 y DINOv3, y el uso comercial queda sujeto a las condiciones de ambas licencias upstream, recogidas en `LICENSE.md`. Es imprescindible revisarlas antes de cualquier uso en produccion.
- Riesgo de artefactos de reconstruccion en regiones con alfa parcial o bordes semitransparentes; no se documentan metricas de fidelidad (PSNR, SSIM, LPIPS) en la informacion disponible.
- Solo acepta entrada PNG RGBA de 8 bits con alfa recto; no se documenta soporte para otros formatos ni para imagenes sin canal alfa.
- Las resoluciones estan fijadas por variante (256 y 1024); no se describe comportamiento para otras resoluciones.
- Modelo de investigacion con 0 descargas y 1 like en el momento de la consulta: sin validacion comunitaria ni garantias de mantenimiento.
- No hay informacion sobre sesgos, dado que no es un modelo de lenguaje ni de generacion semantica; los sesgos relevantes serian los del encoder DINOv3 subyacente, no documentados aqui.

## Enlaces

- Hugging Face: https://huggingface.co/TonyZhan/AlphaRAE-Reconstruction
- Repositorio GitHub: https://github.com/TonyZhan10/AlphaRAE
- Licencia: https://huggingface.co/TonyZhan/AlphaRAE-Reconstruction/blob/main/LICENSE.md
- Assets de entrenamiento: https://huggingface.co/TonyZhan/AlphaRAE-Reconstruction/tree/main/training
- Paper de AlphaRAE: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
