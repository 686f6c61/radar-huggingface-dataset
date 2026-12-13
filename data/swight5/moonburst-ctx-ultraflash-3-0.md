# Swight5/Moonburst-CTX-Ultraflash-3.0

## Resumen

Moonburst-CTX-Ultraflash-3.0 es un adaptador DoRA (Weight-Decomposed Low-Rank Adaptation) de 82.053.641 parametros entrenados, publicado por el usuario Swight5 (firmado como Chuck Lee) bajo licencia Apache 2.0. No es un modelo autonomo: se trata de un adaptador que requiere un modelo padre cuantizado coincidente para funcionar, y ese identificador de modelo padre se omite deliberadamente del paquete. La tarea declarada es la localizacion visual: convertir una consulta visual en coordenadas de un punto sobre una imagen.

El adaptador se aplica sobre 144 capas objetivo con rango 32 y afecta a un modelo combinado pre-fusion de 8.752.394.073 parametros unicos. El entrenamiento se completo en 60 pasos de optimizador con un pico de asignacion de 15,192 GB en Apple Silicon, dentro de un presupuesto de 18 GB. El repositorio ocupa 0,3 GB y contiene pesos en safetensors junto con el `adapter_config.json` que define objetivos y escala.

Su relevancia practica es limitada y muy especifica: sirve como pieza de evaluacion para pipelines de grounding visual que necesiten convertir preguntas en coordenadas, con advertencias explicitas del autor sobre respuestas invalidas y sobre la imposibilidad de ejecutar inferencia solo con la descarga del adaptador. No dispone de descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador DoRA (rango 32) sobre modelo padre cuantizado no identificado; 144 capas objetivo |
| Parametros totales | 82.053.641 (adaptador); 8.752.394.073 en el modelo combinado pre-fusion |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el adaptador requiere un padre cuantizado; el esquema concreto de cuantizacion no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) + `adapter_config.json` |

## Arquitectura y entrenamiento

El artefacto es un adaptador DoRA de rango 32 aplicado sobre 144 capas de un modelo padre cuantizado. DoRA descompone los pesos en magnitud y direccion, lo que permite ajustes de bajo rango con mayor estabilidad que LoRA estandar en tareas de percepcion. El autor indica que el modelo combinado pre-fusion tiene 8.752.394.073 parametros unicos y que no se incluye ninguna cabeza auxiliar de reflejos, modelo de navegador ni motor de razonamiento separado.

El entrenamiento consistio en 60 pasos de optimizador completos (60/60) con un pico de asignacion de 15,192 GB en Apple Silicon, dentro de un presupuesto de 18 GB. La coleccion de datos incluye PixMo, con selecciones especificas por tarea de COCO y FineGym; el archivo NOTICE recoge atribuciones y derechos de medios no resueltos. No se documentan tokens de entrenamiento, composicion exacta del dataset ni si hubo RLHF o DPO. La innovacion tecnica declarada es la conversion de consulta visual a ubicacion con rechazo de coordenadas malformadas antes de dibujar un marcador.

## Capacidades

- Localizacion visual: convierte una consulta visual en coordenadas de un punto sobre la imagen (grounding puntual).
- Validacion de salida: el autor indica que deben rechazarse las coordenadas malformadas antes de dibujar un marcador.
- Integracion como adaptador: se aplica sobre un padre cuantizado mediante `adapter_config.json` con objetivos y escala definidos.
- Sin capacidades adicionales declaradas: no incluye cabeza de reflejos, modelo de navegador ni motor de razonamiento separado.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, audio): no disponibles.

## Casos de uso

- Grounding visual en pipelines de anotacion: dado un par imagen-consulta, el adaptador devuelve coordenadas que pueden usarse para preetiquetar puntos de interes, con validacion previa de formato para descartar las 28 respuestas invalidas observadas en PointBench.
- Evaluacion de sistemas de localizacion: util como componente de referencia en pruebas comparativas de grounding puntual, dado que el autor publica recuentos correctos, invalidos y latencia p95.
- Prototipado en Apple Silicon: el entrenamiento cupo en 18 GB, lo que permite iterar sobre el adaptador en equipos de sobremesa con memoria unificada, siempre que se disponga del padre cuantizado.
- Investigacion sobre adaptadores DoRA: sirve como ejemplo reproducible de ajuste de rango 32 sobre 144 capas en una tarea de percepcion concreta.
- Filtrado previo en herramientas de marcado: el rechazo de coordenadas malformadas evita dibujar marcadores erroneos en interfaces de anotacion humanas.
- Docencia y experimentacion: el paquete incluye instrucciones de descarga y verificacion con SHA256SUMS en macOS, lo que facilita su uso en entornos de aprendizaje controlados.

## Benchmarks y rendimiento

| Tarea | Correctas / total | Invalidas | Latencia p95 (ms) |
|---|---:|---:|---:|
| PointBench | 689 / 982 | 28 | 6.885,7 |
| Emergency | 60 / 120 | 0 | 1.384,7 |

Las salidas invalidas permanecen en el denominador. El conjunto Emergency tiene etiquetas en conflicto y su 50% es solo diagnostico; el autor advierte explicitamente de que no debe usarse este adaptador para decisiones de seguridad. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del padre cuantizado, cuyo identificador se omite.
- Memoria de entrenamiento observada: pico de 15,192 GB en Apple Silicon, dentro de un presupuesto de 18 GB.
- GPU recomendadas: no disponibles; el autor solo documenta entrenamiento en Apple Silicon.
- Compatibilidad con GPU de consumo: no confirmada; el adaptador por si solo (0,3 GB) no ejecuta inferencia.
- Opciones de despliegue: runtime DoRA que cargue el padre cuantizado y su procesador, aplicando `model.safetensors` con los objetivos y la escala de `adapter_config.json`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia observada: p95 de 6.885,7 ms en PointBench y 1.384,7 ms en Emergency.
- Throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores de grounding visual sobre padres cuantizados) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere un modelo padre cuantizado cuyo identificador exacto se omite del paquete; una descarga limpia no permite ejecutar inferencia.
- El autor desaconseja explicitamente su uso para decisiones de seguridad; el conjunto Emergency tiene etiquetas en conflicto y su 50% es solo diagnostico.
- Se observaron 28 respuestas invalidas en PointBench; es obligatorio validar y rechazar coordenadas malformadas antes de dibujar marcadores.
- El conjunto Emergency no es representativo: mezcla etiquetas conflictivas y no debe usarse para calibrar umbrales de produccion.
- Riesgo de alucinacion de coordenadas no cuantificado mas alla de los recuentos publicados.
- Derechos de medios no resueltos en la coleccion de datos (PixMo, COCO, FineGym); revisar NOTICE antes de un uso comercial.
- La licencia Apache 2.0 cubre el adaptador, pero no necesariamente los datos de entrenamiento ni el modelo padre.
- Sin informacion sobre idiomas, contexto, sesgos ni cuantizaciones soportadas.
- Sin descargas ni interacciones registradas; no hay evidencia de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Swight5/Moonburst-CTX-Ultraflash-3.0
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
