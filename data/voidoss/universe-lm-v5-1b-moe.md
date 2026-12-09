# VoidOSS/Universe-LM-v5-1B-MoE

## Resumen

Universe-LM v5 (1B Sparse MoE) es un checkpoint base de un modelo de lenguaje de arquitectura propia desarrollado por VoidOSS (Talmeez Ahmad). Se trata de un transformer con bucles ("looped transformer") que combina atención latente comprimida de dimensión completa, mezcla de expertos dispersa (8 expertos, top-2 activos) y decodificación adaptativa con salida temprana mediante una compuerta de parada aprendida. El modelo tiene 1,05 mil millones de parámetros únicos, de los cuales 315,4 millones están activos por token, y alcanza entre 3,13 y 4,17 mil millones de parámetros efectivos según el número de bucles (3 o 4).

El modelo se presenta como un checkpoint "desde cero" entrenado durante 30 minutos en una única RTX 4060 Ti de 8 GB, con 613 pasos y 2,51 millones de tokens. No es un asistente terminado: el autor lo describe explícitamente como un objetivo de reanudación para entrenamientos más largos. Su relevancia radica en la demostración de técnicas de entrenamiento con memoria muy ajustada (pesos INT8, momento del optimizador INT4 empaquetado, checkpointing de gradientes) y en una arquitectura con decodificación especulativa integrada nativamente.

La ventana de contexto no está especificada en la información disponible; el entrenamiento usó secuencias empaquetadas de 1024 tokens y el vocabulario del tokenizador BPE es de 8192 entradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), atención latente comprimida T×T con RoPE desacoplado, MoE disperso SwiGLU |
| Parametros totales | 1,05 mil millones únicos; 3,13 mil millones efectivos con 3 bucles; 4,17 mil millones efectivos con 4 bucles |
| Parametros activos | 315,4 millones por token |
| Longitud de contexto | no disponible (entrenamiento con seq_len=1024 empaquetado) |
| Tipos de cuantizacion | Pesos INT8 en el checkpoint (w_q/w_scale); el autor etiqueta el modelo como int8 y low-vram |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (.pt) con pesos INT8; tokenizador BPE en JSON |

## Arquitectura y entrenamiento

La arquitectura emplea una atención latente comprimida de dimensión completa T×T: las claves y los valores se comprimen en un vector latente compacto de dimensión 192 más una clave RoPE compartida y desacoplada de dimensión 32, con absorción de matrices en tiempo de decodificación (diferencia máxima de 2,24e-08 frente a SDPA completa) y una caché latente anti-contaminación de dos fragmentos (Base + Deep). El bucle adaptativo comparte la normalización final y la cabeza de lenguaje entre iteraciones, sin cabeza borrador separada, y usa una compuerta de parada aprendida por token para la salida temprana. La capa MoE tiene 8 expertos con top-2 activos y usa un despacho rápido de ordenación única con pérdida auxiliar de equilibrio de carga estilo Switch/Mixtral.

El entrenamiento se realizó íntegramente en una RTX 4060 Ti de 8 GB sin offloading a RAM fijada ni PCIe: pesos en INT8 (1 byte por parámetro), momento del optimizador BTT-Adam v2 empaquetado en INT4 (unos 0,52 bytes por parámetro), checkpointing de gradientes por capa y pérdida de la cabeza LM troceada en bloques de 128 tokens. Se completaron 613 pasos y 2,51 millones de tokens con seq_len=1024, batch de 4 y acumulación de gradientes de 1, en 1801,6 segundos (1394 tokens por segundo de media), con un pico de VRAM de 4532 MB. El corpus combinó trazas de razonamiento destiladas de DeepSeek-R1 (Bespoke-Stratos-17k), cuatro arquetipos de escenas 3D WebGL en Three.js, trayectorias de tool calling con `edit_file` de Python y aproximadamente un 15 % de mezcla técnica de repetición. La pérdida pasó de 9,304 a un mejor registro de 0,291, con 1,716 final, 2,062 en el borrador del primer bucle y 1,541 en la pérdida auxiliar del MoE.

## Capacidades

- Generación de texto y código, con especial énfasis en HTML animado con Three.js y WebGL (sombras PCFSoftShadowMap, tone mapping ACESFilmic, iluminación con HemisphereLight y luces clave/contorno, bucles de requestAnimationFrame).
- Razonamiento matemático básico, aunque en el estado actual de 2,51 millones de tokens los prompts abiertos de matemáticas derivan hacia formato de tool calling.
- Tool calling con sintaxis `edit_file` de Python: 20 de 20 salidas sintácticamente válidas sobre archivos no vistos, aunque 0 de 20 pasan pruebas unitarias sobre identificadores no vistos.
- Decodificación adaptativa con salida temprana: el modelo gasta de media 1,87 bucles en código estructurado y 2,56 bucles en razonamiento matemático.
- Decodificación especulativa integrada nativamente mediante los bucles compartidos con la cabeza LM.
- Capacidades multilingües: no disponibles (no se documentan idiomas).

## Casos de uso

- Generación de escenas 3D WebGL: el modelo produce HTML válido y animado con Three.js, lo que permite prototipar visualizaciones interactivas o demos de producto a partir de una descripción textual.
- Edición de código asistida por herramientas: con la sintaxis `edit_file` integrada, puede encadenarse en pipelines de parcheo de archivos, aunque requiere validación y pruebas posteriores por su baja tasa de acierto en pruebas unitarias.
- Investigación en arquitecturas con bucles: sirve como banco de pruebas reproducible para estudiar el equilibrio entre número de bucles, calidad y coste computacional, dado que el checkpoint y el tokenizador exacto están publicados.
- Experimentos de decodificación adaptativa: la compuerta de parada aprendida permite medir la asignación dinámica de cómputo por tipo de tarea (código frente a matemáticas) en un entorno de 8 GB de VRAM.
- Entrenamiento con memoria restringida: las técnicas de INT8 más INT4 empaquetado y checkpointing de gradientes documentadas sirven de referencia para ajustar modelos en GPUs de consumo.
- Reanudación de entrenamiento: el autor lo designa como objetivo de reanudación por defecto para Universe-LM v5, útil para laboratorios que quieran continuar el preentrenamiento con corpus propios.
- Evaluación de atención latente comprimida: la implementación con absorción de matrices y caché de dos fragmentos permite comparar fidelidad frente a SDPA completa en tareas de contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son las pruebas cualitativas del autor:

| Prueba | Resultado |
|---|---|
| Three.js 3D WebGL | HTML animado válido, alcanza renderer.render en el límite de 760 tokens; 19,7 tok/s en modo adaptativo |
| Bucles medios en código estructurado | 1,87 |
| Bucles medios en razonamiento matemático | 2,56 |
| Tool calling `edit_file` (20 archivos no vistos) | 20/20 sintaxis válida; 0/20 pruebas unitarias superadas |
| Pérdida de entrenamiento | 9,304 a 0,291 mejor registro; 1,716 final |
| Throughput de entrenamiento | 1394 tok/s; 1801,6 s para 613 pasos |

## Requisitos de hardware

- VRAM para inferencia: el checkpoint ocupa 1,1 GB en disco con pesos INT8; el entrenamiento usó 4532 MB de pico, por lo que la inferencia en bf16 con caché de pesos debería caber holgadamente en 8 GB.
- GPU recomendadas: RTX 4060 Ti de 8 GB validada por el autor; cualquier GPU con 8 GB o más debería ser suficiente para inferencia.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB como la RTX 4060 Ti, la RTX 3060 Ti o la RTX 4060.
- Opciones de despliegue: carga mediante PyTorch con el paquete `btt` (clase `UniverseV5Model` y `UniverseV5Config`), con `enable_eval_weight_cache(True)` para caché de inferencia rápida y `generate_adaptive` con umbral de parada configurable. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 19,7 tokens por segundo en modo adaptativo durante la generación de Three.js en la RTX 4060 Ti, con 1,87 bucles medios.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de tamaño o categoría similares.

## Limitaciones y advertencias

- Es un checkpoint base de 30 minutos y 2,51 millones de tokens, no un asistente terminado; el propio autor advierte que el razonamiento abierto aún deriva hacia formato de tool calling.
- El tool calling produce sintaxis válida pero no generaliza a identificadores no vistos: 0 de 20 pruebas unitarias superadas.
- No hay datos publicados sobre sesgos, alucinación o comportamiento multilingüe; el vocabulario de 8192 tokens limita la cobertura lingüística.
- La longitud de contexto no está especificada; el entrenamiento usó secuencias de 1024 tokens, por lo que contextos mayores no están validados.
- La arquitectura es personalizada y requiere el paquete `btt` y el tokenizador exacto publicado; no es compatible con ecosistemas estándar como transformers sin trabajo adicional.
- Licencia MIT: permite uso comercial, pero al ser un checkpoint experimental de investigación conviene validar su comportamiento antes de cualquier despliegue en producción.
- El rendimiento medido (19,7 tok/s) corresponde a una única GPU de consumo y a un estado de entrenamiento muy temprano; no es representativo de un modelo convergido.

## Enlaces

- Hugging Face: https://huggingface.co/VoidOSS/Universe-LM-v5-1B-MoE
- Corpus de razonamiento citado: https://huggingface.co/datasets/bespokelabs/Bespoke-Stratos-17k
- Repositorio del paquete `btt` (atención y modelo): no disponible
- Paper, blog o demo adicionales: no disponibles
