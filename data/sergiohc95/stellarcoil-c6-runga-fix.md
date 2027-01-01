# SergioHC95/stellarcoil-c6-runga-fix

## Resumen

`SergioHC95/stellarcoil-c6-runga-fix` es un modelo publicado por el usuario SergioHC95 en Hugging Face, orientado al dominio de la optimizacion de bobinas de stellarators (etiquetas `coilstellaration` y `stellarator`). El artefacto se distribuye en formato ONNX y se describe como una variante "C6 Rung-A" en precision FP16 ("FP16-CF", 320x640x3, sin cuantizacion INT8), pensada para inferencia de una sola pasada ("single-pass").

La model card reporta metricas de evaluacion sobre un conjunto denominado "DESC full Tier-2" con n = 2.743: 0,7156 en modo estricto, 0,9090 de media y 0,5075 en el subconjunto "Tight", junto con un tiempo de proyeccion en hardware "HF" de 0,197 ms. El modelo declara soporte unicamente para la pista `fixed_shape` y afirma cumplimiento "clean-room" (sin exposicion al split `eval` de `proxima-fusion/coilstellaration` durante entrenamiento, generacion del profesor, calibracion o seleccion).

Es relevante ahora porque los stellarators son candidatos a reactores de fusion con configuracion modular, y la generacion/optimizacion automatica de sus bobinas mediante modelos ligeros exportables a ONNX permite integrar la evaluacion en bucles de diseno. No obstante, la informacion publicada es muy escasa: no se detalla arquitectura, parametros, contexto, licencia ni idiomas, y el repositorio figura con 0 descargas, 0 likes y 0,0 GB de tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no describe la arquitectura; se menciona una entrada/salida de 320x640x3 en FP16) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje con ventana de contexto) |
| Tipos de cuantizacion | FP16 ("FP16-CF"), sin INT8 (0 INT8 segun la model card) |
| Idiomas soportados | no disponible (tarea numerica/geometrica; no se declaran idiomas) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del modelo. Los unicos datos tecnicos explicitos son el formato de exportacion (ONNX), la precision (FP16, etiquetada como "FP16-CF") y una resolucion o tensor de 320x640x3. El identificador "C6 Rung-A" sugiere una variante de configuracion con simetria o parametrizacion C6 aplicada a bobinas de stellarator, pero no se detalla su significado en la documentacion publicada.

En cuanto al entrenamiento, se indica unicamente que el modelo es "clean-room" respecto al split `eval` del dataset `proxima-fusion/coilstellaration`: no hubo exposicion a sus fronteras de evaluacion durante el entrenamiento, la generacion del modelo profesor (teacher), la calibracion ni la seleccion. Se menciona la existencia de un "profesor" (posible destilacion), aunque no se describe el procedimiento, el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (probablemente no aplicables a este dominio).

## Capacidades

- Generacion/evaluacion de bobinas de stellarator en modo de una sola pasada ("single-pass").
- Soporte exclusivo de la pista `fixed_shape` (no se declaran otras pistas).
- Salida exportable a ONNX con precision FP16 para despliegue ligero (proyeccion reportada de 0,197 ms en hardware "HF").
- Cumplimiento declarado de "no_eval_training" respecto a `proxima-fusion/coilstellaration`.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes. No aplica el modo "thinking" ni etiquetas think.

## Casos de uso

- Busqueda automatica de configuraciones de bobinas: integrar el modelo ONNX en un bucle de optimizacion (por ejemplo, evolutivos o por gradiente) que proponga y evaluar rapidamente candidatos `fixed_shape`; la latencia de proyeccion de 0,197 ms permite miles de evaluaciones por segundo.
- Filtrado o precribado dentro de pipelines de diseno de stellarators: usar las metricas medias (0,9090) para descartar candidatos antes de validaciones costosas con codigo fisico como DESC.
- Despliegue en entornos con recursos limitados: al ser ONNX FP16 y de una sola pasada, puede ejecutarse en CPU o en GPU de consumo dentro de contenedores de inferencia sin necesidad de pila de entrenamiento.
- Prototipado y demostraciones de investigacion: validar rapidamente ideas de configuracion C6 sin disponer de un entorno de simulacion completo.
- Integracion en servicios de evaluacion bajo demanda: exponer una API que reciba una propuesta de bobina y devuelva la puntuacion del modelo, con trazabilidad respecto a la restriccion de "clean-room" si el caso requiere reproducibilidad.
- Benchmarks internos reproducibles: el repositorio documenta el conjunto "DESC full Tier-2" (n = 2.743) con metricas strict/mean/Tight, lo que permite usarlo como referencia al comparar nuevas variantes del propio autor.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| DESC full Tier-2 (n = 2.743), strict | 0,7156 |
| DESC full Tier-2 (n = 2.743), mean | 0,9090 |
| Subconjunto Tight | 0,5075 |
| Latencia de proyeccion (hardware "HF") | 0,197 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las cifras anteriores son las unicas comunicadas por el autor y no van acompanadas de comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada: no disponible; el unico dato es el tensor 320x640x3 en FP16 (unos 1,2 MB por pasada solo para esa resolucion) y el formato ONNX FP16.
- GPU recomendadas: no disponibles; se menciona un tiempo de proyeccion de 0,197 ms en hardware "HF" sin precisar el dispositivo.
- GPU de consumo: no confirmado; por el tamano del artefacto (repositorio de 0,0 GB) y el uso de ONNX FP16 es plausible ejecutarlo en GPU de consumo o incluso en CPU, pero no hay datos publicados que lo acrediten.
- Opciones de despliegue: ONNX Runtime (unica confirmada por el formato); no se indican soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este dominio.
- Latencia y throughput: 0,197 ms por proyeccion en hardware "HF"; no se especifica el throughput ni el lote utilizado.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SergioHC95/stellarcoil-c6-runga-fix | no disponible | no aplica | DESC Tier-2 strict 0,7156 / mean 0,9090 | no disponible | ONNX, Hugging Face (0 descargas, 0 likes) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no especifica arquitectura, numero de parametros, datos de entrenamiento ni procedimiento de evaluacion completo; la reproducibilidad es limitada.
- La licencia no esta declarada, por lo que no se puede asumir uso comercial ni redistribucion sin consultar al autor.
- El alcance esta restringido a la pista `fixed_shape`; no hay evidencia de generalizacion a otras configuraciones o simetrias.
- El conjunto de metricas reportado es propio del autor ("DESC full Tier-2", n = 2.743) y no viene acompanado de comparacion con lineas base externas; las cifras no deben extrapolarse a otros datasets sin validacion.
- El repositorio figura con 0,0 GB de tamano, 0 descargas y 0 likes en la informacion capturada; conviene verificar que los pesos ONNX estan efectivamente disponibles antes de integrarlo.
- Al tratarse de un dominio cientifico (diseno de bobinas de stellarator), cualquier uso en produccion o en decisiones de ingenieria debe validarse con codigo fisico independiente; no se documentan sesgos ni riesgos de alucinacion aplicables a modelos de lenguaje.
- La restriccion "clean-room" se declara pero no se acredita con artefactos verificables en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-c6-runga-fix
- Dataset referenciado en la model card: `proxima-fusion/coilstellaration` (no se proporciona URL en la informacion disponible)
