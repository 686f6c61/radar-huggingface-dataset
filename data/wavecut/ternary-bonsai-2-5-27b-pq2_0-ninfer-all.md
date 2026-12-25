# WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-all

## Resumen
Ternary Bonsai 2.5 27B PQ2_0 NInfer-all es un artefacto de inferencia en formato `.ninfer` (version 3) derivado del modelo GGUF `prism-ml/Ternary-Bonsai-2.5-27B-GGUF`, creado por el usuario WaveCut para su fork NInfer-all del motor NInfer. El modelo base es un transformer ternario de 27.000 millones de parametros (~64 capas segun la model card) con torre de vision, orientado a la tarea image-text-to-text y pensado para ejecutarse en GPUs de consumo como la RTX 3090, 4090, 5090 o RTX PRO 6000.

La propuesta clave es la cuantizacion ternaria PQ2_0 a 2,125 bits por peso en rotacion Hadamard, empaquetada en un unico fichero de 7,37 GiB, lo que permite cargar y ejecutar un modelo de 27B en tarjetas de 24 GB de VRAM o menos a velocidades de decodificacion competitivas con decodificacion especulativa MTP. Es relevante ahora porque muestra una via practica de servir modelos grandes con calidad razonable en hardware de consumo, a costa de dependencias muy especificas del motor (NInfer-all rechaza builds upstream de NInfer).

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni proceso de alineacion (RLHF/DPO) en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con conexiones GDN (segunn la model card, capas y controles GDN A/B), torre de vision y cabeza MTP para decodificacion especulativa; basado en Qwen3.8-27B |
| Parametros totales | 27,0 mil millones (27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; PTQ1_0 deja espacio para ventanas mas largas que PQ2_0 |
| Tipos de cuantizacion | Ternaria PQ2_0 (`t2_g128_fp16`, 2,125 bits por peso con escalas binary16 por grupo de 128); controles GDN en BF16/FP32; cabeza MTP en Q4_0; torre de vision en Q4/Q5/Q6/Q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (un fichero de 7.916.473.344 bytes, 7,37 GiB); el modelo base esta en GGUF |

## Arquitectura y entrenamiento
El modelo base presenta cuantizacion ternaria con rotacion Hadamard mediante signos auxiliares (`hadamard_signs`), con las proyecciones de texto en 64 capas, la cabeza de salida y la tabla de tokens representadas en formato `t2_g128_fp16` (codigos ternarios PQ2_0 con escalas binary16 cada 128 pesos). Adicionalmente incorpora controles GDN A/B en BF16/FP32, incluyendo `A_log` y `dt_bias` recuperados segun las convenciones del exportador de llama.cpp. La torre de vision proviene del modelo Qwen3.8-27B en formato `mmproj` con bloques Q4/Q5/Q6/Q8. La cabeza MTP (multi-token prediction) se ha finetuneado a partir de Bonsai 2 y se usa para decodificacion especulativa, junto con una cabeza propuesta basada en las filas de la cabeza de salida para los 131.072 tokens mas frecuentes en el ranking de NInfer.

No se dispone de datos sobre el proceso de entrenamiento del modelo base (tokens de entrenamiento, composicion del dataset, alineacion). El artefacto en si es un proceso de cuantizacion y conversory , no un reentrenamiento; su innovacion tecnica reside en la combinacion de cuantizacion ternaria con rotacion Hadamard y especulacion MTP para mantener un tamaño de 7,37 GiB en un modelo de 27B con torre de vision.

## Capacidades
- Generacion de texto autoregresiva en un transformer de 27B de parametros con cuantizacion ternaria.
- Capacidades de vision-lenguaje (pipeline `image-text-to-text`) gracias a la torre de vision del Qwen3.8-27B.
- Razonamiento y generacion de codigo (categorias heredadas del modelo base, aunque no se documentan benchmarks especificos).
- Decodificacion especulativa via cabeza MTP, con opcion de usar la cabeza completa con `--full-draft-head`.
- Chat multi-turno mediante la plantilla incluida `qwen3_8.jinja`.
- Ejecucion en GPUs de consumo (RTX 3090, 4090, 5090, RTX PRO 6000) segun los tags del repo.
- No se documentan capacidades de tool calling, agentes, audio u otros idiomas mas alla de las inherentes al modelo base (no disponible).

## Casos de uso
- Inferencia local de un modelo de 27B en tarjetas de 24 GB: gracias a los 2,125 bits por peso, el fichero completo (7,37 GiB) mas la torre de vision y la cabeza MTP caben en una RTX 4090 o RTX 3090, permitiendo servir un modelo grande en workstation local.
- Asistentes visuales sobre imagenes: al incluir la torre de vision del Qwen3.8-27B, puede realizar descripcion de imagenes, OCR basico y respuesta a preguntas sobre figuras en entornos sin conexion a la nube.
- Generacion de codigo asistida en local: al derivar del Qwen3.8-27B, el modelo mantiene la calidad de un modelo de su clase mientras reduce el consumo de VRAM, util para copilotos embebidos en IDE con privacidad total.
- Decodificacion con decodificacion especulativa MTP: en escenarios de chat corto con multiples peticiones, la cabeza MTP acelera la generacion; segun la model card, PQ2_0 es mas rapido con MTP y con varias peticiones concurrentes.
- Despliegue con Docker sobre CUDA 12.9/13.4: la imagen `ghcr.io/iamwavecut/ninfer-all` facilita orquestacion en entornos containerizados sin compilar el motor manualmente.
- Experimentacion con cuantizacion ternaria: util para investigadores que estudian rendimiento frente a precision (perplejidad reportada de 6,665 en PQ2_0) y comparan con variantes PTQ1_0 y Bonsai 2 27B.
- Integracion en pipelines de evaluacion multimodal: al ajustarse al pipeline `image-text-to-text`, se puede emplear como nodo generador dentro de sistemas de procesamiento de imagenes y texto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si reporta perplejidad y velocidades de decodificacion:

| Metrica | Valor |
|---|---|
| Perplejidad (PQ2_0) | 6,665 |
| Perplejidad (PTQ1_0) | 6,667 |
| Perplejidad (Ternary Bonsai 2 27B, 8,87 GiB) | 5,631 |
| Velocidad chat corto (RTX 3090, Bonsai 2 27B con DFlash2) | 201,4 tok/s |
| Velocidad chat corto (RTX 4090, Bonsai 2 27B con DFlash2) | 244,8 tok/s |
| Velocidad chat corto (RTX 5090, Bonsai 2 27B con DFlash2) | 368,2 tok/s |
| Velocidad chat corto (RTX PRO 6000, Bonsai 2 27B con DFlash2) | 361,7 tok/s |

Nota: las velocidades reportadas corresponden al modelo Bonsai 2 27B con DFlash2 (no a PQ2_0), medadas en septiembre de 2026. No hay datos de velocidad especificos para este artefacto PQ2_0.

## Requisitos de hardware
- VRAM estimada para inferencia: al menos 7,37 GiB solo para los pesos de texto/vision/MTP; en la practica, con activaciones y contexto adicional, encaja comodamente en GPUs de 16-24 GB.
- GPUs recomendadas segun los tags del repo: RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000.
- Caben en GPUs consumer: si, en RTX 3090/4090/5090 y tarjetas de 16 GB o mas podria ser suficiente segun configuracion, aunque no se documentan configuraciones concretas.
- Opciones de despliegue: solo mediante NInfer-all (fork de NInfer). Las builds upstream de NInfer rechazan este fichero porque no soportan `t2_g128_fp16` ni `hadamard_signs` como Use auxiliar. Se puede ejecutar via imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (cuda12.9 para Pascal y Volta) o compilando la rama `master` de `iamwavecut/ninfer-all`.
- Latencia y throughput: no se reportan valores especificos para este artefacto; las unicas cifras disponibles son las de Bonsai 2 27B con DFlash2 indicadas en la seccion anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B PQ2_0 (este) | 27B | no disponible | Perplejidad 6,665 | Apache 2.0 | `.ninfer` para NInfer-all (7,37 GiB) |
| Ternary Bonsai 2.5 27B PTQ1_0 | 27B | mayor margen de contexto | Perplejidad 6,667; mas rapido en decodificacion 1 peticion sin drafter | Apache 2.0 | `.ninfer` para NInfer-all |
| Ternary Bonsai 2 27B | 27B | no disponible | Perplejidad 5,631; 201-368 tok/s con DFlash2 | Apache 2.0 | `.ninfer` para NInfer-all (8,87 GiB) |
| Qwen3.8-27B (modelo base) | 27B | no disponible | no disponible | Apache 2.0 | GGUF / Hugging Face |

La comparativa con modelos fuera del ecosistema NInfer no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Dependencia critica de NInfer-all: este fichero no puede cargarse con NInfer upstream ni con otros motores convencionales (llama.cpp, vLLM, Ollama, TGI); requiere especificamente el fork `iamwavecut/ninfer-all` o la imagen Docker correspondiente.
- Bonsai 2.5 no tiene adaptador DFlash2, por lo que no puede aprovechar la decodificacion especulativa que si tiene Bonsai 2 27B.
- La perplejidad reportada (6,665) es peor que la de Bonsai 2 27B (5,631), lo que indica una perdida de calidad medible a cambio del menor tamaño.
- Sesgos catalogados, idiomas soportados y riesgos de alucinacion no estan documentados en la informacion disponible; se aplican los heredados del Qwen3.8-27B base, no detallados aqui.
- Restricciones de licencia: Apache 2.0 en la superficie, pero verificar condiciones del modelo base y de las herramientas de cuantizacion (el conversion report y NOTICE incluidos en el repo pueden contener aclaraciones).
- El mantenimiento del proyecto depende de un autor individual con financiacion propia limitada (solicitud explicita de sponsors en la model card), lo que supone un riesgo de continuidad para produccion.
- La fecha de ultima actualizacion del repo (diciembre de 2026) y los tags sobre RTX 5090/PRO 6000 son recientes; el ecosistema puede cambiar rapidamente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-all
- Modelo base (GGUF): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Variante PTQ1_0: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-all
- Bonsai 2 27B: https://huggingface.co/WaveCut/Ternary-Bonsai-2-27B-NInfer-all
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Releases: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/312a964da666fbc9b4ea9c5fbdcb488116c4fe3e
- Contacto/sponsors del autor: https://selit.ski/#contact
