# wenzhengzeng/InstBlinkPP

## Resumen

InstBlink++ es un checkpoint preentrenado para la deteccion de parpadeos oculares multi-persona en tiempo real sobre videos sin recortar y en condiciones naturales (in-the-wild). Lo desarrolla wenzhengzeng y se publica bajo licencia Apache 2.0. No es un modelo de lenguaje, sino un modelo de vision por computador especializado en una tarea muy concreta: localizar parpadeos de multiples sujetos en secuencias de video largas.

El modelo se asocia al articulo "InstBlink++: Real-Time Multi-Person Eyeblink Detection in Untrimmed In-the-Wild Videos" y se entrena con el conjunto de datos MPEblink 2.0. El checkpoint publicado corresponde a la configuracion `configs/instblink_plus/abla_full_model.py` del repositorio de codigo, con un backbone ResNet-50.

Su relevancia radica en la deteccion de parpadeos en escenarios reales con varias personas simultaneamente y en tiempo real, un problema relevante para analisis de atencion, fatiga, conduccion o interaccion humano-maquina. La informacion disponible sobre arquitectura completa, parametros y contexto de entrenamiento es limitada; los datos que no constan se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de vision con backbone ResNet-50 (configuracion `instblink_plus/abla_full_model.py`); resto de la arquitectura no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision sobre video); no disponible la ventana temporal |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch) |

## Arquitectura y entrenamiento

El checkpoint emplea un backbone ResNet-50, segun indica la model card al vincularlo con la configuracion `configs/instblink_plus/abla_full_model.py`. El modelo esta disenado para procesar videos sin recortar y detectar parpadeos de multiples personas de forma simultanea y en tiempo real. No se detalla en la informacion disponible el resto de la arquitectura (cabezas de deteccion, modulos temporales, mecanismo de asociacion entre sujetos) ni el numero total de parametros.

El entrenamiento se realiza sobre el conjunto de datos MPEblink 2.0 (Tao-HUST/MPEblink2.0). No consta en la informacion proporcionada el numero de tokens o frames de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de ajuste fino adicionales como RLHF o DPO (improcedentes en esta tarea). Tampoco se documentan innovaciones tecnicas concretas mas alla del enfoque multi-persona en tiempo real que da titulo al articulo.

## Capacidades

- Deteccion de parpadeos oculares en video, incluyendo escenarios con multiples personas simultaneamente.
- Procesamiento de videos sin recortar (untrimmed) y en condiciones in-the-wild.
- Operacion en tiempo real segun el titulo del articulo asociado.
- Evaluacion sobre el dataset MPEblink 2.0 mediante el script `tools/test_eval_instblink_plus.sh`.
- No dispone de generacion de texto, razonamiento, codigo ni matematicas.
- No dispone de soporte de tool calling ni de agentes.
- Capacidades multilingues no aplicables.
- No se documentan capacidades especiales adicionales (vision general, audio, modo thinking) en la informacion disponible.

## Casos de uso

- Monitorizacion de fatiga en conduccion: el modelo puede analizar flujos de video de camaras de cabina para detectar parpadeos de uno o varios ocupantes y estimar somnolencia en tiempo real.
- Analisis de atencion en entornos educativos o de trabajo: procesar grabaciones de aulas o puestos para medir la frecuencia de parpadeo como indicador de carga cognitiva o atencion.
- Evaluacion de interfaces humano-maquina: integrar el modelo en estudios de usabilidad para correlacionar parpadeos con momentos de confusion o esfuerzo visual.
- Investigacion clinica y psicofisiologica: extraer metricas objetivas de parpadeo en videos de sujetos multiples para estudios de comportamiento visual.
- Vigilancia de seguridad en puestos criticos: detectar episodios de microsueno en operadores de maquinaria o control aereo mediante camaras de supervision.
- Analisis de contenido audiovisual: etiquetar automaticamente parpadeos en material de video para tareas de postproduccion, doblaje o analisis de actuacion.
- Sistemas de biometria y liveness detection: usar patrones de parpadeo como senal de vivacidad en procesos de verificacion de identidad por video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con backbone ResNet-50 es previsible que quepa en GPUs consumer, pero no consta una cifra oficial.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: probablemente si, dado el backbone ResNet-50, aunque no se confirma en la informacion proporcionada.
- Opciones de despliegue: el repositorio de codigo (wenzhengzeng/MPEblink) con PyTorch y el script `tools/test_eval_instblink_plus.sh`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible; el titulo del articulo indica operacion en tiempo real, sin cifras concretas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion de parpadeo multi-persona ni datos de rendimiento para establecer una comparacion.

## Limitaciones y advertencias

- La informacion publicada es muy escasa: no constan parametros, benchmarks ni detalles de arquitectura mas alla del backbone ResNet-50.
- Riesgo de sesgo en funcion de la composicion de MPEblink 2.0 (demografia, iluminacion, calidad de video), no documentado.
- Posible degradacion en condiciones no representadas en el entrenamiento (oclusiones, angulos extremos, baja resolucion).
- El rendimiento en tiempo real depende del hardware y de la implementacion; no se ofrecen cifras.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del dataset MPEblink 2.0 por separado.
- Al ser un modelo de vision especializado, no debe emplearse para tareas de texto, razonamiento o generacion.
- No se documentan limitaciones especificas adicionales ni advertencias de produccion por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/wenzhengzeng/InstBlinkPP
- Repositorio de codigo: https://github.com/wenzhengzeng/MPEblink
- Articulo (PDF): https://github.com/wenzhengzeng/MPEblink/blob/main/docs/InstBlinkPP.pdf
- Dataset MPEblink 2.0: https://huggingface.co/datasets/Tao-HUST/MPEblink2.0
