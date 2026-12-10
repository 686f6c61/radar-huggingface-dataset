# raeidsaqur/M1-CP-v2

## Resumen

M1-CP-v2 es un modelo de series temporales publicado por el usuario raeidsaqur en Hugging Face, orientado a tareas de forecasting (predicción de series temporales). Se distribuye en formato safetensors con un total de 108.516.160 parámetros (aproximadamente 108,5 millones) y un repositorio de 0,4 GB. Su pipeline declarado en Hugging Face es `time-series-forecasting`, y lleva asociado el tag `research-preview`, lo que indica que se trata de una publicación de carácter exploratorio y no de un modelo listo para producción.

El modelo se publica bajo una licencia etiquetada como "other" con descriptor `research-preview`, y el acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de poder descargarlo. Esta combinación de acceso restringido y licencia no estándar implica que cualquier uso, especialmente el comercial, requiere revisar los términos específicos que el autor haya establecido.

La información pública disponible es muy limitada: no se detallan la arquitectura interna, los datos de entrenamiento, los idiomas soportados ni resultados de benchmarks. La ficha que sigue recoge exclusivamente los datos verificables del repositorio y marca explícitamente como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 108.516.160 (aprox. 108,5 M) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (research-preview) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo (transformer, MoE, SSM, híbrido u otra), ni sobre el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de alineación como RLHF o DPO. El único dato estructural verificable es el recuento de parámetros en safetensors (108.516.160) y el pipeline declarado de forecasting de series temporales.

El tag `research-preview` sugiere que el modelo se publica como avance de investigación, sin garantías de estabilidad ni documentación completa. No se dispone de información sobre innovaciones técnicas (decodificación especulativa, atención lineal u otras) ni sobre el procedimiento de entrenamiento.

## Capacidades

- Predicción de series temporales (forecasting), según el pipeline declarado en Hugging Face.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (los idiomas no están declarados).
- No se ha documentado ningún modo especial (thinking mode, visión, audio u otros).
- El alcance concreto de las capacidades de forecasting (horizonte, variables exógenas, multivariante frente a univariante) no está disponible.

## Casos de uso

- Predicción de demanda: el modelo podría emplearse para estimar la demanda futura de productos o servicios a partir de series históricas, aprovechando su pipeline específico de forecasting. La idoneidad concreta depende de validación previa, ya que no hay benchmarks publicados.
- Planificación de capacidad en infraestructura: estimación de carga de servidores, tráfico de red o consumo energético a partir de series temporales históricas.
- Previsión financiera exploratoria: proyección de series de precios o indicadores económicos en entornos de investigación, dado el carácter research-preview del modelo.
- Monitorización y alerta temprana: detección de desviaciones respecto a la predicción esperada en métricas operativas (por ejemplo, sensores industriales), usando el modelo como referencia de comportamiento normal.
- Investigación académica en series temporales: uso como baseline o punto de comparación en experimentos de forecasting, siempre que se respeten las condiciones de la licencia research-preview.
- Prototipado interno de pipelines de predicción: integración en pruebas de concepto para evaluar el flujo completo (ingesta, inferencia, evaluación) antes de adoptar un modelo con documentación más completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 108,5 M de parámetros, los pesos en precisión completa (fp32) ocupan aproximadamente 0,43 GB; en fp16, unos 0,22 GB; en int8, unos 0,11 GB. A ello hay que sumar memoria para activaciones y buffers, no cuantificada en la información disponible.
- GPU recomendadas: no disponibles. Por tamaño, el modelo cabría holgadamente en cualquier GPU consumer moderna (por ejemplo, RTX 3060 en adelante), pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: previsiblemente sí, dado el reducido número de parámetros, aunque no está verificado oficialmente.
- Opciones de despliegue: no disponibles. No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otras herramientas; además, el acceso gated condiciona la descarga.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan establecer una comparación fundamentada.

## Limitaciones y advertencias

- Documentación muy escasa: no hay información sobre arquitectura, datos de entrenamiento ni metodología, lo que impide evaluar su calidad de forma rigurosa.
- Licencia "other" con etiqueta research-preview: el uso comercial no está garantizado y requiere revisar los términos específicos del autor.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede limitar la automatización de pipelines.
- Sin benchmarks publicados: no es posible verificar el rendimiento frente a alternativas establecidas.
- Riesgo de alucinación y sesgos: no evaluable con la información disponible; al ser un modelo de forecasting, los errores se manifestarían como predicciones sesgadas o poco calibradas.
- Idiomas y contexto: no declarados, por lo que no se puede confirmar su aplicabilidad a dominios o regiones concretas.
- Carácter de avance de investigación: no se recomienda su uso en producción sin una validación independiente y exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/raeidsaqur/M1-CP-v2
