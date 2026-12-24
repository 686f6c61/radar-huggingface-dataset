# zchx/Morph2Mol

## Resumen

Morph2Mol es un modelo fundacional desarrollado por el usuario zchx (repositorio GitHub: zchxhcz1) para predecir el transcriptoma espacial de celulas individuales a partir de imagenes de histologia H&E. El modelo combina un codificador de imagenes (basado en UNI2-h de MahmoodLab), un decodificador espacial y un banco de referencia de celulas con expresion medida, con el objetivo de inferir patrones de expresion genica sin necesidad de secuenciacion fisica en la muestra objetivo.

Se distribuye como dos checkpoints de PyTorch: `stage1.pt` para alineacion imagen-ARN y `stage2.pt` para prediccion de expresion genica espacial, junto con pesos de fusion, informacion de genes y el banco de referencia. El modelo cubre 18.580 genes y contempla pesos de fusion especificos para 15 organos y 20 grupos organo/panel.

El proyecto es relevante porque propone una alternativa computacional a la transcriptomica espacial experimental, reduciendo costes y permitiendo analisis retrospectivo sobre imagenes histologicas ya existentes. La informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks publicados es limitada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imagenes (UNI2-h) + decodificador espacial + mecanismo de fusion con banco de referencia celular |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Hasta 128 celdas objetivo y 64 celdas vecinas de contexto por bloque (radio de 137 um) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision y datos biologicos) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

Morph2Mol sigue un diseno en dos etapas. La primera etapa (`stage1.pt`) alinea caracteristicas de imagen derivadas de UNI2-h con datos de expresion de ARN. La segunda etapa (`stage2.pt`) predice la expresion genica espacial propiamente dicha, apoyandose en un decodificador espacial que procesa bloques de hasta 192 celdas (128 objetivo y 64 de contexto dentro de un radio de 137 um). Todas las celdas del bloque participan en la atencion, pero solo se guardan las predicciones de las celdas objetivo.

El flujo de inferencia segmenta nucleos (por defecto con Cellpose), extrae recortes centrados en cada celula y combina la prediccion del modelo con una recuperacion desde un banco de referencia de expresion medida. Esta fusion usa pesos ajustados por organo y tipo de panel (`narrow` con menos de 1.000 genes modelados medidos, `wide` con mas de 1.000), con 15 organos y 20 grupos organo/panel disponibles. El particionado de celdas es determinista dado un ID de muestra y una semilla fija. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Prediccion de expresion genica espacial de celula unica a partir de imagenes H&E, cubriendo hasta 18.580 genes del modelo.
- Retroceder a una lista ordenada de simbolos geneticos o predecir el conjunto completo de genes.
- Segmentacion automatica de nucleos (Cellpose) y soporte para limites celulares proporcionados externamente.
- Seleccion de pesos de fusion por organo y anchura de panel (`--tissue organo/narrow` o `organo/wide`).
- Soporte para formatos SVS, NDPI, MRXS mediante OpenSlide, y PNG, JPEG y TIFF.
- Inferencia en GPU (CUDA por defecto) y en CPU (`--device cpu --amp fp32`).
- Guardado de embeddings de imagen y espaciales con `--save-embeddings`.
- Exclude objetos de referencia especificos mediante `--exclude`.
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling ni soporte de agentes: es un modelo especifico del dominio biologia/transcriptomica espacial.

## Casos de uso

- Analisis retrospectivo de cohortes historicas: aplicar Morph2Mol sobre laminas H&E archivadas permitiria estimar expresion genica espacial alli donde no existe secuenciacion, gracias a su cubierta de 18.580 genes y la fusion con banco de referencia por organo.
- Seleccion de regiones de interes para secuenciacion: el modelo puede generar predicciones previas sobre la lamina completa y usarse para priorizar areas candidatas antes de gastar presupuesto en transcriptomica espacial experimental.
- Investigacion de tumores sin datos moleculares: para muestras oncologicas con solo diagnostico histopatologico, la prediccion de expresion por celula (hasta 128 objetivo por bloque) puede apoyar estudios de heterogeneidad celular.
- Control de calidad de datos transcriptomicos: comparar la expresion experimental con la predicha por el modelo para detectar artefactos o desviaciones sistematicas en muestras ya procesadas.
- Estudios de alto rendimiento a gran escala en tejidos concretos: los grupos `wide` con miles de genes (por ejemplo, colon con 18.539 genes o ovario con 8.512) permiten analisis detallados sin coste de secuenciacion adicional.
- Validacion de biomarcadores morfologicos: utilizar las predicciones y los embeddings guardados (`--save-embeddings`) para estudiar asociaciones entre patrones histologicos y expresion genica predictiva en organos con pesos `narrow` (por ejemplo, pulmon con 973 genes).
- Despliegue online rapido: la demo en Hugging Face Space y el portal permiten probar el modelo sobre imagenes concretas sin instalar dependencias locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 3,1 GB (dos checkpoints `stage1.pt` y `stage2.pt`, pesos de fusion, informacion de genes y banco de referencia).
- UNI2-h requiere acceso separado y autenticacion con la cuenta de Hugging Face del usuario.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. CUDA es el dispositivo por defecto.
- Cabe en GPU consumer: no disponible; no se indican requisitos minimos de VRAM. Existen opciones para reducir memoria transitoria en GPU (`--enc-chunk 32 --query-batch 64`).
- Despliegue: inferencia mediante el script `predict/predict.py` del repositorio GitHub; no se documentan vLLM, llama.cpp, Ollama ni TGI. Requiere Python 3.10 o superior, PyTorch y OpenSlide para laminas grandes.
- Inferencia en CPU disponible con `--device cpu --amp fp32`. Latencia y throughput no disponibles.
- Recomendacion del autor: usar formatos legibles por OpenSlide para evitar cargar laminas grandes enteras en memoria. La matriz de salida se escribe por lotes en disco.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible. No obstante, Morph2Mol depende de UNI2-h (MahmoodLab) como codificador de imagenes, que actua como componente base del pipeline.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Morph2Mol | no disponible | Bloques de hasta 192 celdas (radio de 137 um) | no disponible | Hugging Face (`zchx/Morph2Mol`) y GitHub |
| UNI2-h | no disponible en esta ficha | no aplica | acceso restringido | Hugging Face (`MahmoodLab/UNI2-h`) |

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial sin consultar el repositorio o al autor.
- Requiere acceso a UNI2-h, sujeto a los terminos y aprobacion de MahmoodLab.
- La prediccion depende del banco de referencia y de los pesos de fusion por organo; organos sin grupo `narrow` o `wide` o paneles fuera de los 20 disponibles pueden tener cobertura de genes limitada.
- La segmentacion automatica (Cellpose) produce nucleos, no limites celulares completos; el autor recomienda usar limites proporcionados cuando esten disponibles.
- La primera ejecucion descarga el modelo de segmentacion Cellpose; el entorno de produccion debe preverlo o usar `--segment-model`.
- Las imagenes sin metadatos de resolucion fisica requieren indicar `--mpp` manualmente; una resolucion erronea afecta a la seleccion de contexto (radio de 137 um).
- Riesgo de alucinacion o de predicciones espurias fuera de la distribucion de tejidos y organos contemplados; no hay validacion publicada en benchmarks.
- Uso previsto en investigacion biologica; no consta validacion clinica para diagnostico.
- No disponible informacion sobre sesgos, idiomas (no aplica) o limitaciones de contexto textual.

## Enlaces

- Hugging Face: https://huggingface.co/zchx/Morph2Mol
- Demo (Space): https://huggingface.co/spaces/zchx/Morph2Mol-demo
- Portal: https://morph2mol.vercel.app/
- GitHub: https://github.com/zchxhcz1/Morph2Mol
- Articulo: https://arxiv.org/abs/2608.08366
- Codificador base UNI2-h: https://huggingface.co/MahmoodLab/UNI2-h
