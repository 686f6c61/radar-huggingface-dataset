# xmattwest/Gemma-4-31B-Loop-Compact

## Resumen

Gemma-4-31B-Loop-Compact es un paquete de adaptadores y compresión desarrollado por Matt West (xmattwest) sobre el modelo base `google/gemma-4-31B-it`. Su objetivo es convertir un transformer denso congelado en un modelo con recurrencia de profundidad (looped transformer) mediante un puente Procrustes ortogonal de 5376x5376, adaptadores Loop-LoRA indexados por paso (K=1..4) y una compresión "hourglass" en INT4/INT8 con poda del 25% del ancho de las MLP externas. El resultado reduce el peso de 62,55 GB a 23,08 GB, permitiendo ejecutarlo en una única GPU de 24 GB.

El problema técnico que aborda es la rotación de coordenadas de 87,1 grados entre la salida del bucle (capa 42) y la entrada del bucle (capa 24), que hace fallar los bucles ingenuos. El puente Procrustes (R0 = U V^T, sin pasos de gradiente) alinea la coseno entre capas 16 veces hasta +0,8326 y reduce la deriva KL de dos bucles en un 84% (de 0,3626 a 0,0581 nats). Con 12,5 minutos de autodestilación Loop-LoRA de etiquetas think a latente, el modelo desbloquea razonamiento multi-paso silencioso (0-CoT) manteniendo el 100% de los pesos base congelados.

Es relevante porque demuestra una vía de retrofit de razonamiento recurrente sobre modelos densos congelados, con un scorecard verificado en tareas de multi-hop donde el modelo base obtiene 0,8% y la versión con K=2 alcanza 25,8% (32x) sin tokens de cadena de pensamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con recurrencia de profundidad retrofitted (looped transformer) sobre Gemma 4 31B; capas L24..L42 con puente Procrustes ortogonal 5376x5376 |
| Parametros totales | No disponible (modelo base google/gemma-4-31B-it; paquete de adaptadores de 0,4 GB en repo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 e INT8 (compresion hourglass en tiempo de carga); pesos base en BF16 antes de comprimir |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (paquete de adaptadores); el modelo base requiere aceptar la licencia de Google Gemma 4 |
| Formato de pesos | Paquete PyTorch (adaptadores, puente Procrustes, mascaras de neuronas); pesos base cargados desde google/gemma-4-31B-it |

## Arquitectura y entrenamiento

La arquitectura parte del transformer denso `google/gemma-4-31B-it` con d_model = 5376 y pesos congelados. El retrofit introduce un bucle recurrente sobre las capas L24..L42: la salida de la capa 42 se realimenta a la entrada de la capa 24 a través de un puente Procrustes ortogonal calculado en forma cerrada (R0 = U V^T, 0 pasos de gradiente). Este puente corrige la rotación de 87,1 grados (cos = +0,0514) entre los estados residuales emparejados, elevando la alineación coseno a +0,8326. Además se aplica anclaje de skip de primera pasada para contrarrestar la atenuación por `layer_scalar < 1` (mediana 0,824) de Gemma 4.

El entrenamiento se limita a 12,5 minutos de autodestilación Loop-LoRA de etiquetas think a latente, con adaptadores indexados por paso para K=1..4 y una cabeza de detención adaptativa en L42. La compresión hourglass combina cuantización INT4/INT8 con poda del 25% del ancho de las MLP externas, guiada por mascaras de importancia de neuronas (diferencia de logits verificada de 0,00e+00 al recargar). El paquete incluye además una base moral no financiera Q42 de 5376x3 que permite aplicar una proyección ortogonal de subespacio seguro (R_safe = R_proc P_perp) dentro del puente con coste cero en FLOPs y 0,0% de pérdida de precisión multi-hop.

## Capacidades

- Generacion de texto en ingles con razonamiento multi-paso silencioso (0-CoT, sin tokens de cadena de pensamiento).
- Razonamiento recurrente con profundidad configurable K=1..4 pasos sobre las capas L24..L42.
- Razonamiento multi-hop verificado en tareas de 3, 5 y 7 saltos (7-Hop no visto en destilación).
- Tareas aritmeticas y de seguimiento de estado (por ejemplo, seguimiento de enteros a lo largo de saltos y saldo con 0% de prestamo).
- Cabeza de detencion adaptativa en L42 para controlar el numero de pasos.
- Capacidad de proyeccion ortogonal de subespacio moral dentro del puente (apply_safety_fold).
- No se documentan capacidades de tool calling, function calling, vision, audio ni agentes multi-paso con herramientas.

## Casos de uso

- Razonamiento multi-hop sin cadena de pensamiento: el modelo con K=2 alcanza 25,8% en multi-hop (n=128) frente al 0,8% del base, adecuado para escenarios donde los tokens de razonamiento explicito son costosos o no deseados.
- Seguimiento de estado aritmetico: tareas de saldo con 0% de prestamo (91,7% en K=1, 93,8% en K=4) aprovechando el bucle recurrente sobre L24..L42.
- Evaluacion de mecanismos interpretativos: el paquete expone el puente Procrustes, adaptadores por paso y mascaras de neuronas, util para investigacion en interpretabilidad mecanica.
- Despliegue en GPU consumer de 24 GB: la compresion hourglass a 23,08 GB permite ejecutar un modelo de 31B en una sola RTX 4090 o similar con ~23,3 GB de VRAM.
- Investigacion en alineacion: la proyeccion de subespacio seguro Q42 permite estudiar intervenciones de alineacion sin coste adicional en FLOPs.
- Estudio de recurrencia de profundidad: los adaptadores K=1..4 y la cabeza de detencion permiten analizar el efecto del numero de pasos en la precision multi-hop.
- Prototipado de compresion hourglass: las mascaras de importancia de neuronas y la poda del 25% de MLP sirven como referencia para tecnicas de compresion de modelos densos.

## Benchmarks y rendimiento

Scorecard verificado con 0 tokens de cadena de pensamiento en conjuntos held-out (0 solapamiento con items de destilacion):

| Condicion (0 CoT) | VRAM / Tamano | Loops K | KL held-out (nats) | 3-Hop | 5-Hop | 7-Hop (no visto) | Multi-Hop All (n=128) | Saldo 0% prestamo (n=48) | Prob. palabra (n=48) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| google/gemma-4-31B-it (BF16, 1 pasada) | 62,55 GB | 1 | 0,0000 | 3,1% | 0,0% | 0,0% | 0,8% | 0,0% | 0,0% |
| Uniform-Compact (poda plana 0-shot) | 22,18 GB | 1 | 0,5320 | 3,1% | 0,0% | 0,0% | 0,8% | 0,0% | 0,0% |
| Hourglass-Compact (0-shot, embudo protegido) | 22,77 GB | 1 | 0,5075 | 3,1% | 0,0% | 0,0% | 0,8% | 0,0% | 0,0% |
| Gemma-4-Loop-Compact (K=1) | 23,08 GB | 1 | 0,4565 | 43,8% | 3,1% | 3,1% | 12,5% | 91,7% | 14,6% |
| Gemma-4-Loop-Compact (K=2) | 23,08 GB | 2 | 0,5274 | 71,9% | 18,8% | 9,4% | 25,8% (32x) | 83,3% | 6,2% |
| Gemma-4-Loop-Compact (K=4) | 23,08 GB | 4 | 0,5423 | 68,8% | 15,6% | 12,5% | 24,2% | 93,8% | 22,9% |

## Requisitos de hardware

- VRAM estimada: ~23,3 GB en una GPU de 24 GB tras la compresion en tiempo de carga (de 62,55 GB a 23,08 GB).
- GPU recomendadas: una sola GPU de 24 GB (por ejemplo RTX 4090); el modelo base en BF16 requiere 62,55 GB, lo que exige A100 80GB, H100 o similar antes de comprimir.
- Cabe en GPU consumer: si, en GPUs de 24 GB o superiores con la compresion hourglass aplicada.
- Opciones de despliegue: carga mediante el paquete `afriat` (`load_gemma4_loop_compact`), con `device_map="cuda"`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento multi-hop (0 CoT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| google/gemma-4-31B-it (BF16) | 31B (base) | No disponible | 0,8% (n=128) | Licencia Google Gemma 4 | Hugging Face |
| Uniform-Compact | Base 31B con poda plana | No disponible | 0,8% (n=128) | MIT (adaptadores) | Hugging Face |
| Hourglass-Compact | Base 31B con embudo protegido | No disponible | 0,8% (n=128) | MIT (adaptadores) | Hugging Face |
| Gemma-4-31B-Loop-Compact (K=2) | Base 31B + adaptadores | No disponible | 25,8% (n=128) | MIT (adaptadores) | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el modelo base Gemma 4 puede heredar sesgos propios.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; el scorecard se centra en tareas multi-hop y aritmeticas.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles (en); la longitud de contexto no esta disponible.
- Restricciones de licencia: el paquete de adaptadores es MIT, pero el modelo base `google/gemma-4-31B-it` requiere aceptar la licencia de Google Gemma 4 en Hugging Face, con las restricciones de uso comercial que esta imponga.
- Caveats para produccion: el modelo es un experimento de investigacion (0 descargas, 1 like en el momento de la ficha); depende del repositorio `afriat` y de un pipeline de carga especifico; la compresion hourglass se aplica en tiempo de carga, lo que anade coste de inicializacion; el uso de la proyeccion de subespacio seguro requiere llamada explicita (`apply_safety_fold`); no se documentan integraciones con servidores de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/xmattwest/Gemma-4-31B-Loop-Compact
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio afriat: https://github.com/xmattwest/afriat
- Monografia "Rotating the Bottleneck": https://shelltoho.me/pubs/rotating-the-bottleneck/
- Resultados phase9_loop_compact: https://github.com/xmattwest/afriat/tree/pubs/rotating-the-bottleneck/results/phase9_loop_compact
- Dataset afriat-bench: https://huggingface.co/datasets/xmattwest/afriat-bench
- Perfil del autor en Hugging Face: https://huggingface.co/xmattwest
- GitHub del autor: https://github.com/xmattwest
- Google Scholar del autor: https://scholar.google.com/citations?user=khPjLQcAAAAJ&hl=en
- ORCID del autor: https://orcid.org/0009-0008-5557-9394
- DOI: https://doi.org/10.5281/zenodo.24419425
- Web del autor: https://shelltoho.me/
- Articulo relacionado "Money is Moral" (Parte 1): https://shelltoho.me/pubs/money-is-moral/
