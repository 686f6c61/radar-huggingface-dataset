# neuregex/LTX-2.5-w4a8-comfy

## Resumen

LTX-2.5-w4a8-comfy es una version cuantizada a 4 bits en formato `asym_w4a8_int8` del modelo de generacion de video con audio LTX-2.5 (22B, destilado) de Lightricks, preparada por el usuario neuregex para su uso directo en ComfyUI. El paquete contiene dos ficheros safetensors: el transformer de difusion (12,5 GB) y el text encoder Gemma 4 12B con las capas de proyeccion de LTX-2.5 (10,6 GB), que en total pesan 23,1 GB frente a los 68,3 GB de los pesos originales en bf16 (un 34 %).

El modelo resuelve el problema de ejecutar un generador de video de 22B en GPUs de consumo y estaciones de trabajo con VRAM limitada, manteniendo el flujo de trabajo estandar de ComfyUI sin nodos personalizados. La cuantizacion W4A8 (codigos de 4 bits con codebook Lloyd-Max, escalas fp8 E4M3 cada 16 pesos, escala fp32 por fila y rotacion Hadamard en grupos de 256) reduce la huella de memoria lo suficiente para que el pipeline completo de image-to-video con audio de 4 segundos funcione incluso en tarjetas de 8 GB, a costa de un error relativo de pesos por capa de aproximadamente 0,073.

Es relevante ahora porque demuestra que la cuantizacion de precision mixta integrada en ComfyUI permite desplegar modelos de video de ultima generacion en hardware asequible, con tiempos de inferencia en L40S de 60-70 segundos por clip de 4 segundos con audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (LTX-2.5 22B destilado) + text encoder Gemma 4 12B con proyecciones LTX-2.5 |
| Parametros totales | 22B (transformer) + 12B (text encoder); no se detalla el desglose por componente mas alla de las etiquetas del nombre |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `asym_w4a8_int8` (4 bits, codebook Lloyd-Max, escalas fp8 E4M3 cada 16 pesos, escala fp32 por fila, rotacion Hadamard en grupos de 256) |
| Idiomas soportados | no disponible |
| Licencia | LTX-2.x Community License Agreement (con restricciones comerciales para entidades con ingresos anuales >= 10 M USD); Gemma 4 12B bajo Apache 2.0 |
| Formato de pesos | safetensors (dos ficheros: transformer y text encoder) |

## Arquitectura y entrenamiento

El modelo base es LTX-2.5 en su variante destilada de 22B, un transformer de difusion para generacion de video con audio sincronizado, orientado a tareas de image-to-video. El paquete cuantizado no modifica la arquitectura: unicamente sustituye los pesos de las 1440 capas del transformer y las 328 capas del text encoder que el fichero oficial `comfy-int8-convrot` ya cuantizaba, dejando el resto de tensores en bf16 original.

La cuantizacion se realizo con Comfy Kitchen 0.2.39, la libreria que ComfyUI utiliza para ejecutar este formato. El esquema `asym_w4a8_int8` combina codigos de 4 bits sobre un codebook Lloyd-Max, escalas fp8 (E4M3) cada 16 pesos, una escala fp32 por fila de salida y una rotacion Hadamard en grupos de 256. El error relativo de pesos por capa tras ida y vuelta, ‖W − Ŵ‖ / ‖W‖, es de 0,073 de media y 0,074 maximo en el transformer, y de 0,073 de media y 0,073 maximo en el text encoder. La validacion cualitativa con el mismo flujo y semilla que los ficheros int8 originales (retrato girando la cabeza, 4 s con audio, en L40S) muestra el mismo movimiento y encuadre, con diferencias pequenas en detalle de pelo y piel.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de video a partir de imagen (image-to-video) con audio sincronizado.
- Generacion de clips de 4 segundos con audio en un flujo de dos etapas en ComfyUI.
- Control de movimiento y encuadre a partir de la imagen de entrada y la semilla.
- Integracion nativa en ComfyUI mediante los nodos estandar `UNETLoader` (Load Diffusion Model) y `CLIPLoader` (Load CLIP), sin nodos personalizados.
- Ejecucion con kernels int8 en GPUs RTX 30 series y posteriores; en tarjetas anteriores se deconvoluciona cada capa antes de multiplicar (misma memoria, mas lento).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue explicito.

## Casos de uso

- Prototipado de video generativo en equipos con GPU de consumo: el paquete permite ejecutar un pipeline image-to-video con audio de 4 s en tarjetas de 8 a 24 GB, con tiempos medidos en L40S de 60-70 s por clip, lo que facilita iterar sobre prompts y semillas sin acceso a clusters.
- Animacion de retratos y avatares: a partir de una imagen fija de una persona, el modelo genera un clip con movimiento de cabeza y audio, util para demos de producto, presentaciones o contenido para redes sociales.
- Previsualizacion rapida en estudios de postproduccion: generar borradores de planos con audio antes de comprometer renderizado de mayor calidad con los pesos bf16.
- Educacion y divulgacion: producir clips cortos ilustrativos con narracion o audio ambiental en entornos docentes con presupuesto de hardware limitado.
- Investigacion en cuantizacion de modelos de difusion: el paquete sirve como caso de estudio reproducible de `asym_w4a8_int8` con metricas de error por capa y comparativa de memoria frente a bf16 e int8.
- Integracion en pipelines de ComfyUI existentes: al usar los mismos nodos y nombres de carpeta que los ficheros oficiales, se puede sustituir el transformer y el text encoder sin reescribir el grafo de trabajo.
- Evaluacion de calidad frente a cuantizaciones alternativas: permite comparar visualmente el resultado de w4a8 frente a int8-convrot y bf16 con la misma semilla y flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa proporcionada es el error relativo de pesos por capa tras la cuantizacion y los tiempos de ejecucion en L40S:

| Metrica | Transformer | Text encoder |
|---|---|---|
| Capas cuantizadas en w4a8 | 1440 | 328 |
| Error relativo medio ‖W − Ŵ‖ / ‖W‖ | 0,073 | 0,073 |
| Error relativo maximo ‖W − Ŵ‖ / ‖W‖ | 0,074 | 0,073 |

Rendimiento medido en NVIDIA L40S, image-to-video de 4 s con audio, dos etapas, ComfyUI con `--reserve-vram`, limite de memoria PyTorch y `--disable-dynamic-vram`:

| Tarjeta | Ficheros originales | Con estos ficheros |
|---|---|---|
| 8 GB | 64 s · 50 GB RAM | 60 s · 39 GB RAM |
| 12 GB | 69 s · 52 GB RAM | 64 s · 40 GB RAM |
| 16 GB | 232 s · 61 GB RAM | 70 s · 42 GB RAM |
| 24 GB | 71 s · 57 GB RAM | 60 s · 33 GB RAM |

## Requisitos de hardware

- VRAM: el pipeline completo funciona con tarjetas de 8 GB, 12 GB, 16 GB y 24 GB segun las mediciones del autor, aunque por debajo de cierto tamano ComfyUI mantiene parte de los pesos en RAM del sistema.
- RAM del sistema: entre 33 GB (24 GB de VRAM) y 42 GB (16 GB de VRAM) con estos ficheros; con los originales sube a 50-61 GB.
- GPU recomendadas: NVIDIA L40S (mediciones oficiales); RTX 30 series y posteriores ejecutan con kernels int8; tarjetas anteriores deconvolucionan cada capa antes de multiplicar, con la misma memoria pero mas lentitud.
- Tamano en disco: 23,1 GB en total (12,5 GB transformer + 10,6 GB text encoder).
- Despliegue: ComfyUI desde el 2026-10-19 o posterior (probado en el commit `e3bee7f`, despues de 0.42.0), con los nodos `UNETLoader` y `CLIPLoader`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, al tratarse de un modelo de difusion para ComfyUI.
- Latencia y throughput: 60-70 s por clip de 4 s con audio en L40S en todos los tamanos de tarjeta probados; en tarjetas mas pequenas el tiempo aumenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.5-w4a8-comfy (este) | 22B transformer + 12B text encoder | no disponible | safetensors, asym_w4a8_int8, 23,1 GB | LTX-2.x Community License | Hugging Face, ComfyUI |
| LTX-2.5 bf16 (Lightricks) | 22B transformer + 12B text encoder | no disponible | safetensors bf16, 68,3 GB | LTX-2.x Community License | Hugging Face |
| LTX-2.5 comfy-int8-convrot | 22B transformer + 12B text encoder | no disponible | safetensors int8, 36,9 GB (21,5 + 15,4 GB) | LTX-2.x Community License | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base documentadas en la model card; no se dispone de datos de otros modelos de video comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce diferencias visibles en detalle fino (pelo y piel) respecto a los ficheros int8 y bf16, aunque el movimiento y el encuadre se mantienen.
- Licencia restrictiva: el uso de LTX-2.x y sus derivados esta sujeto a la Seccion 4 y el Anexo A del LTX-2.x Community License Agreement, incluidas sus politicas de uso aceptable. Una entidad comercial con ingresos anuales de al menos 10 M USD necesita una licencia comercial de pago de Lightricks antes de cualquier uso, salvo que sea un proposito no comercial segun el acuerdo.
- El text encoder incorpora pesos de Gemma 4 12B de Google bajo Apache 2.0; su uso queda sujeto tambien a esa licencia.
- Los ficheros son una version modificada de LTX-2.5: solo se han cuantizado los pesos, nada mas ha cambiado.
- Requiere ComfyUI desde el 2026-10-19 o posterior (commit `e3bee7f`, despues de 0.42.0); versiones anteriores no cargaran el formato.
- En tarjetas anteriores a RTX 30 series el rendimiento cae por la deconvolucion por capa.
- Cerca del limite de VRAM, ComfyUI mantiene parte de los pesos en RAM, por lo que el consumo de memoria del sistema puede ser elevado (hasta 42 GB medidos).
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/neuregex/LTX-2.5-w4a8-comfy
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Discord de la comunidad: https://discord.gg/HxfP9TnctJ
