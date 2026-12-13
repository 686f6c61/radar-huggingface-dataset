# phungthanhtu/rafdb-fer-checkpoints

## Resumen

Este repositorio no contiene un modelo de lenguaje generativo, sino un espejo del directorio `outputs/` de un estudio sobre reconocimiento de expresiones faciales (FER, por sus siglas en ingles) en el conjunto de datos RAF-DB. Lo publica el usuario `phungthanhtu` y reune 48 ejecuciones de entrenamiento semi-supervisado que combinan un backbone ResNet-18 preentrenado en MS-Celeb-1M con el metodo Ada-CM, evaluado bajo distintos presupuestos de etiquetas (100, 400, 2000 y 4000) y tres semillas (5, 6 y 7).

El interes practico del repositorio es la reproducibilidad: cada ejecucion incluye el checkpoint final en pesos EMA (`last.pt`), las metricas de test (`eval_last.json`), el historial de entrenamiento (`history.json`), los logs y las graficas de curvas y matriz de confusion. El paper evalua el split de test una unica vez tras la ultima epoca, de modo que `last.pt` es el checkpoint que respalda cada cifra reportada; los `best.pt`, seleccionados sobre test, se han excluido deliberadamente.

No se trata de un modelo listo para produccion ni de un LLM: es material de investigacion con licencia de solo uso investigador, derivado de RAF-DB (Li et al., 2017), cuyo uso comercial no esta permitido. El tamano del repositorio (4,5 GB) corresponde al conjunto de 48 checkpoints de aproximadamente 85 MB cada uno mas el backbone preentrenado de 181 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN) con cabecera de clasificacion FER; metodo semi-supervisado Ada-CM |
| Parametros totales | no disponible (ResNet-18 estandar, aproximadamente 11,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante PyTorch) |
| Idiomas soportados | no aplica (clasificacion de expresiones faciales) |
| Licencia | other, solo uso investigador; se aplica la licencia de RAF-DB |
| Formato de pesos | PyTorch `.pt` (`last.pt` con `ema_state_dict`, config y nombres de clase); backbone `resnet18_msceleb.pth` |

## Arquitectura y entrenamiento

El backbone es la ResNet-18 de `model.py` preentrenada en MS-Celeb-1M (`backbone/resnet18_msceleb.pth`, 181 MB), punto de partida comun a todas las ejecuciones. Sobre ella se aplica Ada-CM, un esquema de aprendizaje semi-supervisado con rama etiquetada y rama no etiquetada con vistas fuertes; el configurador del checkpoint incluye tamano de entrada, media, desviacion tipica y dropout. El entrenamiento se organiza en 48 ejecuciones: cuatro presupuestos de etiquetas por tres semillas para el brazo principal (`refaug/`, Ada-CM con RandAugment), el control supervisado (`baseline/`), la variante con desenfoque gaussiano en la vista fuerte no etiquetada (`aug/blur1/`) y brazos exploratorios (`faithful/`, `aug/strong-ref/`, `aug/strong-hard/`) descartados del paper.

Los pesos publicados son los EMA de la ultima epoca. No se incluyen los `best.pt` porque se seleccionaron sobre el split de test. El estudio no reporta en esta informacion el numero de tokens ni composicion de dataset en el sentido de un LLM; los datos son imagenes de RAF-DB con splits privados (`{user}/rafdb-fer-ssl-{100,400,2000,4000}`) que no se redistribuyen por la licencia del conjunto original.

## Capacidades

- Clasificacion de expresiones faciales en siete clases sobre imagenes de rostro (formato RAF-DB).
- Aprendizaje semi-supervisado con pocas etiquetas (desde 100 muestras etiquetadas).
- Prediccion con pesos EMA, con calibracion registrada en `eval_last.json`.
- Evaluacion reproductible: metricas de exactitud, macro-F1, F1 por clase y calibracion.
- No soporta generacion de texto, tool calling, agentes, vision general ni audio.
- No es multilingue en sentido linguistico: opera sobre pixeles, no sobre texto.

## Casos de uso

- Reproduccion de resultados academicos: cargar `last.pt` de cada ejecucion y recalcular exactitud y macro-F1 para verificar las cifras del paper.
- Estudio de ablacion de aumentos: comparar `refaug/`, `aug/blur1/` y `baseline/` bajo el mismo backbone y calendario para aislar el efecto del desenfoque gaussiano.
- Analisis de sensibilidad al presupuesto de etiquetas: usar las ejecuciones `n100`, `n400`, `n2000` y `n4000` para trazar curvas de rendimiento frente a datos etiquetados.
- Investigacion sobre calibracion: emplear `eval_last.json` y las matrices de confusion para estudiar la fiabilidad de las probabilidades en regimen de pocas etiquetas.
- Punto de partida para nuevos experimentos FER: reutilizar `resnet18_msceleb.pth` como inicializacion en pipelines propios de reconocimiento de emociones.
- Docencia y formacion: ilustrar un flujo completo de aprendizaje semi-supervisado con checkpoints, logs y graficas listos para inspeccion.
- Auditoria de reproducibilidad: contrastar semillas 5, 6 y 7 para medir varianza entre ejecuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye las metricas por ejecucion en `eval_last.json` (exactitud de test, macro-F1, F1 por clase y calibracion), pero no se proporcionan las cifras concretas en la informacion facilitada.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; una ResNet-18 en precision completa ocupa del orden de cientos de MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son mas que suficientes y solo aportan ventaja en entrenamiento por lotes.
- Cabe en GPU consumer: si, practicamente en todas las tarjetas modernas, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo (`torch.load` con `weights_only=False`), exportacion a TorchScript u ONNX para servir; no aplican vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: 4,5 GB para el repositorio completo; cada checkpoint individual ronda 85 MB.

## Comparativa con modelos similares

| Modelo | Backbone | Enfoque | Dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (Ada-CM) | ResNet-18 MS-Celeb-1M | Semi-supervisado, 48 ejecuciones | RAF-DB | Solo investigacion | Hugging Face |
| Repos curados `rafdb-fer-adacm-{100,400,2000,4000}` | ResNet-18 MS-Celeb-1M | Semi-supervisado, un checkpoint | RAF-DB | Solo investigacion | Hugging Face |
| Repos curados `rafdb-fer-supervised-{...}` | ResNet-18 MS-Celeb-1M | Supervisado, control | RAF-DB | Solo investigacion | Hugging Face |

No se dispone de datos de rendimiento comparativo con otros metodos FER en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia de solo uso investigador: derivado de RAF-DB, cuyo uso comercial no esta permitido; no apto para produccion.
- Los splits de datos son privados y no se redistribuyen, lo que limita la reproduccion exacta fuera del entorno del autor.
- Los `best.pt` no se incluyen; solo hay pesos de ultima epoca (EMA), que pueden no ser los optimos.
- Riesgo de sesgo en FER: RAF-DB esta sesgado hacia determinadas demografias, iluminacion y poses; el modelo puede degradarse en dominios distintos.
- No es un modelo generativo: no responde a prompts, no razona y no soporta tool calling ni agentes.
- No hay informacion sobre cuantizacion, latencia ni despliegue en produccion.
- El repositorio es un volcado de experimentos, no un paquete mantenido; la API de carga depende de la estructura interna del checkpoint.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/phungthanhtu/rafdb-fer-checkpoints
- Repos curados (patron): `phungthanhtu/rafdb-fer-adacm-{100,400,2000,4000}`, `phungthanhtu/rafdb-fer-adacm-blur-{100,400,2000,4000}`, `phungthanhtu/rafdb-fer-supervised-{100,400,2000,4000}`
- Splits privados (patron): `phungthanhtu/rafdb-fer-ssl-{100,400,2000,4000}`
- Dataset de referencia: RAF-DB (Li et al., 2017), no enlazado en la informacion disponible
- Paper, blog o demo: no disponibles en la informacion proporcionada
