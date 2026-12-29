# shadow-cann/hispark-modelzoo-hrnet

## Resumen

HRNet (HigherHRNet) es un modelo de estimacion de pose humana 2D de abajo hacia arriba (bottom-up) orientado a la deteccion de multiples personas y de sus puntos clave. El repositorio `shadow-cann/hispark-modelzoo-hrnet` es un espejo publicado en Hugging Face del model zoo de HiSpark/HiSilicon, con pesos compilados para aceleradores NPU de HiSilicon (Hi3403V100) y soporte para OpenHarmony y Linux. Incluye 28,618 millones de parametros y una resolucion de entrada de 512x768.

Su relevancia es de nicho pero concreta: ofrece artefactos ya compilados (`.om`) para el runtime de NPU de HiSilicon, lo que permite desplegar estimacion de pose en dispositivos edge con SoC Hi3403V100 sin pasar por el proceso de compilacion propio. La estrategia multi-resolucion de HigherHRNet aborda el problema de la variacion de escala en escenas con varias personas, con especial atencion a figuras de tamano reducido.

El modelo esta marcado por el autor como material de aprendizaje y evaluacion ("该模型仅供学习"), no como un artefacto listo para produccion. No hay pipeline configurado en Hugging Face, el numero de descargas y likes es 0 y la licencia no esta declarada en la ficha del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional multi-ramificacion (HRNet / HigherHRNet) para estimacion de pose |
| Parametros totales | 28,618 M (28.618M segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada 512x768) |
| Tipos de cuantizacion | A16W8 (`.om` SVP_NNN) y FP16 (`.om` NNN) |
| Idiomas soportados | zh (segun tag de idioma; el modelo procesa imagenes, no texto) |
| Licencia | No disponible en el repositorio; referencia a la licencia upstream en GitHub (HigherHRNet) |
| Formato de pesos | ONNX, `.om` (modelo compilado para NPU HiSilicon) y PyTorch (framework de origen) |
| Entrada | 512x768 |
| Carga computacional | 70,645 GFLOPs |
| Plataformas | OpenHarmony, Linux |
| Aceleradores | Hi3403V100 SVP_NNN, Hi3403V100 NNN |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

HigherHRNet es una evolucion de HRNet para estimacion de pose humana bottom-up. La red mantiene en paralelo varias ramas de resolucion que intercambian informacion en cada etapa, de modo que la representacion de alta resolucion nunca se pierde por submuestreo progresivo. En entrenamiento se aplica supervision multi-resolucion; en inferencia se agregan las predicciones de mapas de calor a distintas escalas para localizar los puntos clave con mayor precision, especialmente en personas pequenas o alejadas.

Los datos concretos de entrenamiento (numero de imagenes, composicion del dataset, uso de RLHF/DPO u otras tecnicas) no estan disponibles en la informacion proporcionada. Tampoco se detalla el proceso de compilacion a `.om` ni las transformaciones aplicadas desde el modelo PyTorch original hasta los artefactos para NPU.

## Capacidades

- Estimacion de pose humana 2D multi-persona en modo bottom-up (deteccion de puntos clave sin detector de personas previo).
- Localizacion de puntos clave con agregacion multi-resolucion, orientada a objetos de distintas escalas.
- Procesamiento de imagenes de entrada de 512x768.
- Inferencia en NPU HiSilicon Hi3403V100 (variantes SVP_NNN con cuantizacion A16W8 y NNN con FP16).
- Ejecucion en OpenHarmony y Linux.
- Exportacion o consumo en formato ONNX y `.om`.
- No dispone de generacion de texto, tool calling, agentes ni capacidades multilingues de lenguaje natural.

## Casos de uso

- Control de aforo y analitica de personas en dispositivos edge: el modelo puede ejecutarse en un SoC Hi3403V100 con OpenHarmony para estimar poses de varias personas en una imagen de 512x768, lo que permite derivar metricas de ocupacion o comportamiento sin enviar video a la nube.
- Monitorizacion de seguridad laboral en planta: con los puntos clave del cuerpo se pueden detectar posturas (caidas, levantamiento de cargas) en camaras fijas; la variante FP16 en NNN es adecuada cuando prima la fidelidad de la estimacion sobre la eficiencia.
- Aplicaciones de ejercicio y rehabilitacion: seguimiento de la postura del usuario en tiempo real desde un dispositivo empotrado, aprovechando la latencia reducida de la inferencia en NPU local.
- Interaccion gestual en dispositivos con pantalla: los puntos clave de brazos y manos permiten reconocer gestos basicos en un terminal con OpenHarmony sin depender de servicios remotos.
- Investigacion y evaluacion de algoritmos de pose: el repositorio sirve como referencia reproducible para comparar HigherHRNet frente a otros modelos del model zoo de HiSpark en el mismo hardware, gracias a los dos artefactos compilados disponibles.
- Prototipado educativo en vision por computador: al estar marcado como material de aprendizaje, es util en cursos y talleres para ilustrar el flujo completo de un modelo PyTorch convertido a ONNX y compilado a `.om` para NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Acelerador objetivo: HiSilicon Hi3403V100, en configuracion SVP_NNN (A16W8) o NNN (FP16).
- El modelo no esta pensado para GPU de proposito general: los artefactos `.om` son especificos de la NPU HiSilicon y no se ejecutan en CUDA.
- No se proporciona estimacion de VRAM ni de memoria del acelerador; el repositorio ocupa 0,4 GB.
- Opciones de despliegue: runtime de HiSilicon para ficheros `.om` sobre OpenHarmony o Linux; version en ONNX para integrar en frameworks como ONNX Runtime en otras plataformas (sin garantias de rendimiento declaradas).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HRNet / HigherHRNet (este repo) | 28,618 M | 512x768 | No aplica | No disponible en el repo (referencia upstream en GitHub) | Espejo en Hugging Face, 0 descargas |
| Otros modelos del HiSpark modelzoo | No disponible | No disponible | No aplica | No disponible | Portal de HiSilicon |
| Modelos de pose de la familia HRNet en PyTorch | No disponible | No disponible | No aplica | Licencia MIT del repositorio upstream (segun enlace de licencia) | GitHub / Mmdetection u otros repos |

La comparacion detallada con alternativas concretas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El autor indica explicitamente que el modelo es solo para aprendizaje ("该模型仅供学习"); no debe tratarse como artefacto validado para produccion.
- La licencia no esta declarada en el repositorio de Hugging Face; antes de cualquier uso comercial hay que revisar la licencia del proyecto upstream HigherHRNet en GitHub.
- Riesgo de alucinacion, sesgos y limitaciones de idioma no aplican de la misma forma que en un LLM, pero no hay informacion sobre el dataset de entrenamiento ni sobre sesgos demograficos o de escena.
- La cuantizacion A16W8 de la variante SVP_NNN puede degradar la precision de los puntos clave frente a la version FP16; no se han publicado metricas comparativas.
- El modelo solo procesa imagenes de 512x768; no se documenta soporte para otras resoluciones ni para video en streaming.
- Los artefactos `.om` dependen del entorno de ejecucion de HiSilicon y no son portables a otras plataformas.
- El repositorio es un espejo del portal de HiSilicon; la trazabilidad de los ficheros se basa en la correspondencia declarada en la model card, no en verificacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-hrnet
- Ficha del portal de HiSilicon: https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lunnnsstjg00
- Repositorio upstream (model zoo HiSpark): https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/pose/HRNet
- Licencia upstream HigherHRNet: https://github.com/HRNet/HigherHRNet-Human-Pose-Estimation/blob/master/LICENSE
