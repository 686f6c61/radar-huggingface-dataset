# TipDex-VTLA/TipDex-VTLA

## Resumen

TipDex-VTLA es un paquete de modelos de visión-lenguaje-acción (VLA) con señal táctil, orientado a la manipulación robótica de precisión, concretamente a la operación de huevos. Lo publica el proyecto TipDex-VTLA y se distribuye en Hugging Face bajo el pipeline `robotics`, con la librería propietaria `tipdex-vtla`. El paquete incluye la política base en formato nativo Orbax, los módulos VASE y TACE, un predictor táctil de codificador compartido, el tokenizer, los parámetros de normalización y ejemplos de reproducción.

Su relevancia reside en que combina tres modalidades de entrada (tres flujos RGB, un vector de estado de 19 dimensiones y 16 fotogramas recientes de lecturas táctiles crudas F1 de 364 valores) para producir una secuencia de 30 pasos de acción de 13 dimensiones junto con mapas de calor táctiles predichos de tamaño H×14×26. El repo ocupa 12,5 GB y el modelo se acompaña de un wheel de inferencia verificado con SHA-256 por archivo. No se publican en la información disponible el número de parámetros, la longitud de contexto ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) con módulos VASE y TACE y predictor táctil de codificador compartido; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la entrada incluye 16 fotogramas recientes de F1 raw364) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-and-gemma (licencia compuesta; ver LICENSE y LICENSE_GEMMA.txt) |
| Formato de pesos | Orbax nativo (política base); el paquete incluye tokenizer, parámetros de normalización y ejemplos de reproducción |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna. Se sabe que el paquete contiene una política base TipDex-VTLA en formato Orbax, los módulos VASE y TACE (ubicados en `src/tipdex/VASE/` y `src/tipdex/TACE/` del código fuente), un predictor táctil con codificador compartido, tokenizer y parámetros de normalización. La entrada es multimodal: tres flujos RGB, un vector de estado de 19 dimensiones y los 16 fotogramas más recientes de lecturas F1 raw364 (364 valores uint16 por fotograma). La salida es una matriz de acciones de 30×13, mapas de calor táctiles de H×14×26 y las salidas de VASE/TACE/q.

El preprocesado táctil convierte los 364 valores uint16 divididos por 65535 en una matriz 14×26 en orden de fila: `heatmap[r,c] = raw364[26*r+c]/65535`. La model card advierte explícitamente que esta representación no corresponde a ocho zonas físicas de tacto y que los valores no son presión ni fuerza calibradas. TACE corrige únicamente acciones sustituibles aún no comprometidas y vuelve a predecir tras aceptar una actualización. No se dispone de información sobre volumen de datos de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de secuencias de acción robótica de 30 pasos con 13 dimensiones por paso.
- Predicción de mapas de calor táctiles de tamaño H×14×26 a partir de lecturas F1 crudas.
- Fusión de tres flujos RGB con estado proprioceptivo de 19 dimensiones y 16 fotogramas de historial táctil.
- Módulo VASE y módulo TACE para corrección de acciones no comprometidas.
- Servidor HTTP local con dashboard para inspeccionar VASE, TACE, q final y mapas de calor predichos.
- Reproducción offline con versiones fijadas por revisión y verificación SHA-256 por archivo.
- No se documentan capacidades de tool calling, agentes genéricos, razonamiento multi-paso textual, visión general ni audio.

## Casos de uso

- Manipulación robótica de precisión con realimentación táctil: el modelo consume 16 fotogramas de lecturas F1 y produce 30 pasos de acción, lo que permite controlar agarres delicados donde la señal visual sola es insuficiente.
- Reproducción de experimentos del paper: el comando `tipdex replay --config paper` ejecuta la configuración del artículo (`G(q_v,0)=q_v`, predicción de 30 fotogramas) sobre pesos reales, útil para validar resultados antes de desplegar.
- Servicio de inferencia local: `tipdex serve --port 8116` expone el modelo por HTTP con dashboard y endpoint de configuración, adecuado para integrarlo en un bucle de control en una estación Linux con GPU NVIDIA.
- Corrección en línea de acciones: TACE revisa acciones aún no comprometidas y las sustituye si la predicción táctil no es consistente, escenario típico en control a baja frecuencia con confirmaciones del SDK.
- Auditoría de calidad táctil: el error se mide como MAE sobre los 364 valores normalizados de la ventana actual, lo que permite monitorizar deriva del modelo en producción sin etiquetas externas.
- Integración en pipelines de robótica con requisitos de reproducibilidad: la fijación por revisión de Hugging Face, el `manifest.json` y la verificación SHA-256 facilitan despliegues auditables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las 49 pruebas automáticas y las reproducciones en bucle cerrado validan la funcionalidad de inferencia, y advierte de que no constituyen evaluaciones de precisión táctil ni de tasa de éxito de la tarea.

## Requisitos de hardware

- Entorno oficial: Linux, Python 3.11 y GPU NVIDIA con CUDA 12.
- VRAM estimada: no disponible; el repo ocupa 12,5 GB, por lo que el peso en memoria de inferencia será al menos de ese orden según el formato de carga.
- GPU recomendadas: no disponibles en la documentación; el entorno exige CUDA 12, lo que excluye GPUs sin soporte de esa versión.
- Cabe en consumer GPU: no disponible; no se indica.
- Despliegue: wheel oficial `tipdex_vtla-0.2.1-py3-none-any.whl` con extra `[cuda]`, comandos `tipdex verify`, `tipdex replay` y `tipdex serve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables de la misma categoría (VLA con señal táctil) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Los mapas de calor táctiles no representan zonas físicas ni presión o fuerza calibradas; su interpretación física es limitada.
- El paquete está orientado a un dominio concreto (operación de huevos) y no se documenta generalización a otras tareas.
- Licencia compuesta apache-2.0-and-gemma: el uso comercial está sujeto a las condiciones de `LICENSE` y `LICENSE_GEMMA.txt`, que deben revisarse antes de desplegar.
- No se publican número de parámetros, contexto, idiomas ni cuantizaciones, lo que dificulta estimar coste y latencia.
- Las pruebas de validación no miden precisión táctil ni tasa de éxito de la tarea; no deben citarse como evidencia de rendimiento.
- El modelo requiere fijar revisión y verificar SHA-256 por archivo; un uso sin esas comprobaciones puede cargar componentes desalineados.
- La reproducción usa eventos SDK confirmados de forma explícita y no envía comandos al robot, por lo que no sustituye a una validación en hardware real.

## Enlaces

- Hugging Face: https://huggingface.co/TipDex-VTLA/TipDex-VTLA
- Repositorio de código: https://github.com/tiplab/TipDex-VTLA
- Documentación del método: https://github.com/tiplab/TipDex-VTLA/blob/main/docs/METHOD.md
- Informes de validación: https://github.com/tiplab/TipDex-VTLA/tree/main/validation
- Licencia Gemma: https://huggingface.co/TipDex-VTLA/TipDex-VTLA/blob/main/LICENSE_GEMMA.txt
- arXiv: 2611.25683
