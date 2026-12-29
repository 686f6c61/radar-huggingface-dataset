# shadow-cann/hispark-modelzoo-paddleocrv4-rec

## Resumen

PaddleOCRv4-rec es el modelo de reconocimiento de texto (rec) de la cuarta version de PP-OCR, la familia de sistemas OCR de PaddlePaddle. Este repositorio concreto, alojado en el espacio `shadow-cann` de Hugging Face, es una copia espejo del catalogo de modelos de HiSpark para HiSilicon: distribuye los pesos ya compilados (`.om`) para las unidades de procesamiento neural (NPU) de HiSilicon y el sistema operativo OpenHarmony, ademas de enlazar al codigo fuente de PaddleOCR.

El modelo resuelve la etapa de reconocimiento de una pipeline OCR: recibe una imagen de una linea de texto recortada y devuelve la transcripcion correspondiente. Se apoya en las mejoras introducidas en PP-OCRv4 sobre PP-OCRv3 en datos de entrenamiento, arquitectura de red y estrategia de entrenamiento, manteniendo la misma estructura de pipeline que la version anterior.

Es relevante ahora para quienes despliegan OCR en dispositivos HiSilicon con NPU (Hi3403V100 en modos SVP\_NNN y NNN, y Hi3516CV610), porque los binarios `.om` permiten ejecutar inferencia sin recompilar el grafo desde PyTorch. El repositorio es de tamano muy reducido (0,1 GB) y los propios ficheros llevan la advertencia de que son "solo para aprendizaje y evaluacion".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de reconocimiento de texto PaddleOCR (PP-OCRv4-rec); estructura interna no detallada en la informacion disponible |
| Parametros totales | 6,584 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje); entrada de imagen 960x960 |
| Tipos de cuantizacion | A8W8 y FP16 en los ficheros `.om` compilados |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible en la ficha; se enlaza la licencia de PaddleOCR (release 2.10) en GitHub |
| Formato de pesos | Modelos compilados `.om` (HiSilicon) y framework PyTorch; no se listan safetensors ni GGUF |
| Cargas computacionales | 5,766 GFLOPs |
| Plataformas | OpenHarmony y Linux |
| Hardware objetivo | Hi3403V100 SVP\_NNN, Hi3403V100 NNN, Hi3516CV610 |

## Arquitectura y entrenamiento

Se trata de un modelo de reconocimiento de texto de la familia PP-OCRv4, orientado a vision por computador y no a generacion de lenguaje. La model card indica que PP-OCRv4-rec parte de PP-OCRv3 y conserva su pipeline, incorporando optimizaciones en tres frentes: datos de entrenamiento, estructura de red y estrategia de entrenamiento. El detalle concreto de capas, atencion o decodificador no se especifica en la informacion disponible.

El repo no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (son tecnicas de modelos de lenguaje y no consta su uso aqui). Los datos disponibles son de computo: 6,584 M de parametros y 5,766 GFLOPs con entrada de 960x960. Los artefactos distribuidos son binarios compilados para las NPU de HiSilicon, en precision FP16 (Hi3403V100 NNN) y A8W8 (Hi3403V100 SVP\_NNN y Hi3516CV610), lo que indica que la cuantizacion se realiza en el proceso de compilacion para el acelerador.

## Capacidades

- Reconocimiento de texto en imagenes de lineas recortadas, en chino.
- Inferencia en NPU de HiSilicon mediante modelos `.om` precompilados.
- Ejecucion sobre OpenHarmony y Linux.
- Compatibilidad con el ecosistema PaddleOCR/PyTorch para el flujo previo de entrenamiento o exportacion.
- Soporte de dos precisiones de despliegue: FP16 y A8W8.
- No se documentan capacidades de generacion, razonamiento, codigo, tool calling, agentes, vision general, audio, modo think ni multilingueismo mas alla del chino.

## Casos de uso

- Digitalizacion de documentos en dispositivos HiSilicon: el modelo reconoce lineas de texto chino sobre NPU y se integra en una pipeline OCR completa junto con el detector y el clasificador de angulo de PP-OCR, sin necesidad de recompilar desde PyTorch.
- Terminales OpenHarmony con lectura de texto: por ejemplo, lectores de etiquetas, tickets o formularios en hardware basado en Hi3516CV610, usando el binario A8W8 de menor coste computacional.
- Extraccion de texto en camaras IP y dispositivos edge: la inferencia en NPU SVP\_NNN reduce el consumo frente a ejecutar en CPU y permite reconocer rotulos o matricula en tiempo casi real.
- Automatizacion de archivo y trazabilidad: reconocimiento de numeros de serie o codigos impresos en lineas de produccion con Hi3403V100, combinando el modelo FP16 para mayor fidelidad.
- Prototipado de soluciones OCR en Linux antes de portar a dispositivo: validar el reconocimiento con el modelo original en PyTorch y despues compilar para la NPU objetivo.
- Evaluacion comparativa de precision en chinos con PP-OCRv4 frente a versiones anteriores en un entorno controlado, dado que el repositorio esta marcado como material de aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo declarado: Hi3403V100 en modo SVP\_NNN (A8W8) y NNN (FP16), y Hi3516CV610 en modo SVPNNN (A8W8).
- No se especifica VRAM; el despliegue es sobre NPU, no sobre GPU.
- No consta compatibilidad con GPU consumer (RTX 4090, etc.) ni con aceleradores tipo A100 u H100.
- Opciones de despliegue: ejecucion de los ficheros `.om` en el runtime de HiSilicon; el modelo original en PyTorch puede ejecutarse en entornos Linux con PaddleOCR, pero la informacion disponible no detalla el backend concreto.
- Latencia y throughput: no disponibles.
- Con 6,584 M de parametros y 5,766 GFLOPs por inferencia, la carga es pequena, pero no se aportan mediciones de rendimiento en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Idiomas | Formatos | Licencia | Notas |
|---|---|---|---|---|---|---|
| PaddleOCRv4-rec (este repo) | 6,584 M | 960x960 | zh | `.om`, PyTorch | No disponible en ficha (referencia PaddleOCR) | Compilado para NPU HiSilicon |
| PP-OCRv3-rec | No disponible | No disponible | zh | PyTorch | PaddleOCR (Apache 2.0 segun repositorio upstream) | Version previa, referencia de la model card |
| Otros OCR de la familia HiSpark modelzoo | No disponible | No disponible | No disponible | `.om` | No disponible | No se aportan datos comparativos |

No hay datos de benchmarks en la informacion disponible para establecer comparativas cuantitativas con alternativas.

## Limitaciones y advertencias

- El propio autor marca los ficheros como "solo para aprendizaje y evaluacion"; no debe asumirse autorizacion para uso comercial sin revisar la licencia upstream de PaddleOCR y los terminos de HiSpark.
- El repositorio es un espejo del portal de HiSilicon; la licencia no esta declarada en la ficha y debe verificarse en la referencia a PaddleOCR 2.10.
- Soporte unicamente de chino (zh); no se garantiza el reconocimiento de otros alfabetos.
- No disponible informacion sobre sesgos, tasa de alucinacion (en OCR, errores de sustitucion/omision de caracteres) ni calidad sobre dominios concretos.
- Los modelos `.om` estan compilados para aceleradores HiSilicon especificos: no son portables a otras NPU ni a GPU sin recompilacion.
- La entrada esta fijada en 960x960; imagenes de otra relacion de aspecto o resolucion pueden requerir preprocesado.
- No se documentan versiones cuantizadas adicionales (INT4, GGUF) ni pesos safetensors.
- Cualquier uso en produccion requiere validacion propia de precision, dado que no hay benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-paddleocrv4-rec
- Ficha del portal de HiSilicon: https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lojh1404v000
- Repositorio upstream (HiSpark modelzoo): https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/ocr/PaddleOCRv4-rec
- Licencia de referencia de PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR/blob/release/2.10/LICENSE
