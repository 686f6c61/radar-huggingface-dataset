# shadow-cann/hispark-modelzoo-vdsr

## Resumen

VDSR (Very Deep Super-Resolution Network) es una red neuronal convolucional de 20 capas disenada para superresolucion de imagenes mediante aprendizaje residual. El repositorio `shadow-cann/hispark-modelzoo-vdsr` distribuye el modelo en formato compilado `.om` para aceleradores NPU de HiSilicon, dentro del ecosistema HiSpark/OpenHarmony, y no pesos en formato PyTorch.

Segun la model card, el modelo tiene 0,664704 millones de parametros, una entrada de 516x516 y un coste computacional de 354,611 GFLOPs. Los binarios incluidos estan cuantizados en A8W8 y FP16 y apuntan a los chips Hi3403V100 y Hi3516CV610. El autor indica explicitamente que el material es solo para aprendizaje y evaluacion.

El modelo no es un LLM ni un modelo multimodal generativo: es un componente de vision por computador para reescalado de imagen en dispositivos de borde. Su relevancia practica esta en la disponibilidad de artefactos ya compilados para NPU con soporte de OpenHarmony y Linux, aunque la informacion publica sobre licencia, evaluacion y calidad es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de 20 capas con aprendizaje residual (VDSR) |
| Parametros totales | 0,664704 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | A8W8 (int8 activaciones y pesos) y FP16 |
| Idiomas soportados | zh (etiqueta del repo; no aplica a vision) |
| Licencia | no disponible en el repo; referencia a la licencia upstream de Lornatang/VDSR-PyTorch |
| Formato de pesos | `.om` (modelo compilado para NPU HiSilicon); no se publican safetensors ni GGUF |
| Entrada | 516x516 |
| Coste computacional | 354,611 GFLOPs |
| Framework de origen | PyTorch |
| Sistemas operativos soportados | OpenHarmony, Linux |
| Aceleradores objetivo | Hi3403V100 SVP_NNN, Hi3403V100 NNN, Hi3516CV610 |

## Arquitectura y entrenamiento

VDSR es una red convolucional muy profunda de 20 capas que predice la imagen residual (el detalle de alta frecuencia) en lugar de la imagen completa, lo que estabiliza el entrenamiento de redes profundas y acelera la convergencia. El repositorio incluye tres artefactos compilados: `vdsr_3403_svp_nnn_...om` (A8W8), `vdsr_3403_nnn_...om` (FP16) y `VDSR_610_SVPNNN_...om` (A8W8), orientados a distintos chips y modos de ejecucion de la NPU.

La model card no aporta informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes, el proceso de optimizacion ni si se aplicaron tecnicas adicionales de aumento de datos. Tampoco se documenta el factor de escala (x2, x3, x4) ni el esquema exacto de preprocesado posterior a la entrada de 516x516. No hay datos de RLHF, DPO ni aprendizaje por refuerzo, dado que no es un modelo de lenguaje.

## Capacidades

- Superresolucion de imagenes mediante inferencia de red convolucional de 20 capas.
- Aprendizaje residual para reconstruir detalles de alta frecuencia a partir de una entrada de baja resolucion.
- Ejecucion en NPU HiSilicon con artefactos precompilados en A8W8 y FP16.
- Compatibilidad declarada con OpenHarmony y Linux.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, vision generativa, audio ni modo de pensamiento.
- No se documenta soporte multilingue relevante: la etiqueta `zh` procede del catalogo y no describe capacidades linguisticas.
- No se documenta escalado dinamico de resolucion, batch variable ni metricas de calidad (PSNR/SSIM) en la informacion disponible.

## Casos de uso

- Reescalado de imagen en dispositivos de borde: el modelo puede ejecutarse en chips Hi3403V100 y Hi3516CV610 para aumentar la resolucion de capturas de camara en dispositivos OpenHarmony sin depender de la nube.
- Mejora de miniaturas y previsualizaciones en interfaz de usuario: con una entrada de 516x516 y 0,66 M de parametros, encaja en pipelines de renderizado de bajo coste en paneles o terminales con NPU.
- Restauracion de fotogramas en videovigilancia: los binarios A8W8 permiten reducir el coste de inferencia en camaras IP basadas en Hi3516CV610 para mejorar la legibilidad de matricula o rostro en fotogramas de baja resolucion.
- Prototipado de pipelines de vision en OpenHarmony: sirve como bloque de referencia para validar la integracion de modelos `.om` en el runtime NNN/SVP_NNN antes de sustituirlo por una red propia.
- Documentacion y formacion tecnica: el autor declara que los archivos son solo para aprendizaje y evaluacion, por lo que el caso de uso realista es el estudio de despliegue de CNN en NPU y de cuantizacion A8W8 frente a FP16.
- Comparativa interna de cuantizacion: al incluir versiones A8W8 y FP16 para el mismo chip Hi3403V100, permite medir la perdida de calidad y la ganancia de rendimiento entre ambas configuraciones en un entorno controlado.
- Integracion en demostraciones de superresolucion para terminales HiSpark: util como ejemplo funcional en ferias o entornos de evaluacion de hardware, siempre que se respete la restriccion de uso no productivo indicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye PSNR, SSIM, latencia, throughput ni comparaciones con Set5, Set14, BSD100 u otros conjuntos de evaluacion de superresolucion. Tampoco se aportan mediciones de inferencia en Hi3403V100 ni en Hi3516CV610.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo pesa 0,664704 M de parametros, por lo que en FP16 ocuparia del orden de 1,3 MB de pesos, pero no se publican requisitos de memoria de activaciones para la entrada de 516x516.
- GPU recomendadas: no aplica; los artefactos son `.om` para NPU HiSilicon, no para GPU.
- Cabe en consumer GPU: no hay artefactos para CUDA ni ROCm; solo seria posible reentrenar o exportar desde el codigo PyTorch upstream, no incluido en este repo.
- Aceleradores objetivo: Hi3403V100 SVP_NNN, Hi3403V100 NNN y Hi3516CV610.
- Opciones de despliegue: runtime NNN/SVP_NNN de HiSilicon sobre OpenHarmony o Linux. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VDSR (este repo) | 0,664704 M | 516x516 | `.om` (A8W8, FP16) | no disponible en el repo; referencia upstream | Hugging Face y GitCode HiSpark modelzoo |
| VDSR-PyTorch (Lornatang) | no disponible en la informacion | no disponible | PyTorch | licencia upstream referenciada | GitHub |
| EDSR / SRCNN | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de superresolucion: faltan metricas PSNR/SSIM, factor de escala y requisitos de ejecucion de los modelos comparables.

## Limitaciones y advertencias

- La model card indica que los archivos son solo para aprendizaje y evaluacion ("仅供学习评估"); no debe asumirse autorizacion para uso comercial en produccion.
- La licencia no esta declarada en el repositorio; solo se enlaza la licencia del proyecto upstream VDSR-PyTorch, cuya compatibilidad con estos binarios compilados no esta verificada.
- El repositorio tiene 0 descargas y 0 likes, sin historial de uso ni validacion por la comunidad; el tamano del repo es 0,0 GB segun la ficha de Hugging Face, lo que sugiere que los artefactos pueden no estar materialmente disponibles o que el campo no esta actualizado.
- El aviso de la model card contiene caracteres mezclados en el nombre de los archivos `.om`, lo que puede complicar la descarga y el despliegue automatizado.
- No se especifica el factor de escala de superresolucion, el espacio de color ni el preprocesado, por lo que la integracion requiere inspeccionar el codigo upstream en GitCode.
- No hay metricas de calidad publicadas; la cuantizacion A8W8 puede degradar la reconstruccion de texturas finas frente a FP16.
- La etiqueta de idioma `zh` y los tags son metadatos de catalogo, no capacidades funcionales del modelo.
- Al ser un modelo espejo del portal de HiSilicon, puede quedar desactualizado respecto al repositorio upstream.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-vdsr
- Ficha del portal de HiSilicon (espejo): https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lojhnprh2000
- Repositorio upstream en GitCode (HiSpark modelzoo, VDSR): https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/super_resolution/VDSR
- Referencia de licencia upstream (VDSR-PyTorch): https://github.com/Lornatang/VDSR-PyTorch/blob/master/LICENSE
