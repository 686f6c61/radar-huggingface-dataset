# WaveCut/Ternary-Bonsai-2-27B-NInfer-v3

## Resumen

Ternary Bonsai 2 27B NInfer v3 es un artefacto de inferencia empaquetado en formato `.ninfer` por WaveCut, derivado del modelo PrismML Ternary Bonsai 2 27B, un transformer de 27.000 millones de parametros con pesos ternarios (2 bits por peso mas una escala fp16 cada 128 columnas, esquema `t2_g128_fp16`) y rotacion Hadamard. El modelo combina proyecciones de texto ternarias, una torre de vision heredada de Qwen3.8-27B, una cabeza MTP para decodificacion especulativa y un adaptador DFlash2, todo empaquetado en un unico fichero de 8,87 GiB.

La relevancia de este artefacto es que permite ejecutar un modelo de 27B con ventana de contexto de 262.144 tokens en GPUs de consumo como la RTX 3090, RTX 4090 o RTX 5090, y en la RTX PRO 6000 Blackwell, gracias a la compresion ternaria y a un motor de inferencia especifico (NInfer-all, un fork de NInfer mantenido por el autor). No es un modelo nuevo entrenado desde cero, sino una conversion y fusion de artefactos existentes (base GGUF de prism-ml, cabeza MTP y adaptador DFlash2 de ProCreations) para un runtime concreto.

Es importante senalar que el fichero solo funciona con NInfer-all: las builds estandar de NInfer rechazan el archivo porque los tipos `t2_g128_fp16` y el vector auxiliar `hadamard_signs` solo existen en esa rama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con proyecciones ternarias y rotacion Hadamard; componentes GDN (A/B controls, normas, convolucion) en BF16/FP32 |
| Parametros totales | 27B (segun nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Ternario `t2_g128_fp16` (2 bits + escala fp16 cada 128 columnas) en proyecciones de texto, cabeza de salida y embeddings; Q8 en cabeza MTP y proyeccion QKV de DFlash2; Q4 en adaptador DFlash2; BF16/FP32 en controles GDN |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (fichero unico de 9.520.051.456 bytes / 8,87 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer de 64 capas con proyecciones de texto ternarias importadas sin redondeo desde los pesos de PrismML (codigos de 2 bits con una escala fp16 por cada 128 columnas), rotadas mediante transformada de Hadamard. Cada proyeccion incluye un vector de signos (`hadamard_signs`) que el motor usa para restaurar cada fila de token recogida con los signos del ancho oculto. Los controles GDN (A/B, normas, convolucion, `A_log`, `dt_bias`) se almacenan en BF16/FP32 siguiendo las convenciones del exportador de llama.cpp (cabezas de valor agrupadas, `w` en lugar de `1 + w`, `A_log` a partir de `-exp(A_log)`).

Sobre esa base se injertan varios componentes: una cabeza MTP (Qwen3.8-27B ajustada sobre caracteristicas congeladas de Bonsai 2, en Q8) para decodificacion especulativa multi-token; un adaptador DFlash2 de z-lab entrenado contra Bonsai 2 (Q4, con su proyeccion QKV fusionada en Q8); una cabeza de propuesta que copia las filas ternarias de la cabeza de salida para los 131.072 tokens mas frecuentes del ranking de NInfer; y una torre de vision vanilla de Qwen3.8-27B. Con el flag `--lm-head-draft`, los drafters puntuan candidatos sobre la cabeza de propuesta: MTP decodifica un 4% mas rapido con la misma tasa de aceptacion, mientras que DFlash2 no obtiene mejora medible y sus perfiles desactivan el flag. No se proporcionan datos sobre el dataset de entrenamiento original ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo de 27B con pesos ternarios.
- Capacidad multimodal de imagen a texto mediante la torre de vision de Qwen3.8-27B (pipeline `image-text-to-text`).
- Decodificacion especulativa multi-token (MTP) y mediante adaptador DFlash2, con cabeza de propuesta dedicada para los 131.072 tokens mas frecuentes.
- Ventana de contexto de 262.144 tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Plantilla de chat fijada `qwen3_8.jinja`, orientada a la familia Qwen3.8.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de documentos largos en local: con 262.144 tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de codigo extensas en una sola pasada sobre una RTX 4090 o RTX 5090, sin recurrir a troceado agresivo.
- Asistencia multimodal en estacion de trabajo: la torre de vision de Qwen3.8-27B permite describir capturas, diagramas o documentos escaneados junto con texto, ejecutandose en GPUs de consumo gracias a los pesos ternarios.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP y el adaptador DFlash2 aceleran la generacion de secuencias largas, util en bucles de razonamiento multi-paso donde la latencia por token es critica.
- Despliegue privado con requisitos de soberania de datos: al caber en 8,87 GiB de pesos, el modelo puede ejecutarse en una unica GPU consumer dentro de una infraestructura on-premise, evitando enviar datos a APIs externas.
- Investigacion sobre cuantizacion ternaria: el artefacto sirve como referencia reproducible para estudiar el impacto de pesos ternarios con rotacion Hadamard y escalas por grupo en calidad y velocidad de inferencia.
- Evaluacion de motores de inferencia alternativos: permite comparar NInfer-all frente a llama.cpp u otros runners sobre el mismo modelo base, midiendo el efecto de los tipos `t2_g128_fp16` y del vector `hadamard_signs`.
- Generacion de codigo asistida en IDE: con contexto largo y pesos comprimidos, puede integrarse en un flujo local de autocompletado y refactorizacion sobre repositorios grandes, aunque no se documenta soporte explicito de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una mejora del 4% en velocidad de decodificacion con MTP al usar `--lm-head-draft`, sin cifras absolutas de throughput ni de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 8,87 GiB en disco; el consumo real en VRAM depende del runtime y de la cache KV para 262.144 tokens, que no se cuantifica en la informacion disponible.
- GPUs objetivo declaradas: RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000 Blackwell.
- Cabe en GPU de consumo: si, segun los tags y la model card, en las RTX 3090, 4090 y 5090.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut sobre NInfer), mediante binarios de GitHub Releases o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estandar de NInfer rechazan el archivo.
- Latencia y throughput estimados: no disponible, salvo la mejora relativa del 4% con MTP y `--lm-head-draft`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2 27B NInfer v3 (este) | 27B | 262.144 | Ternaria `t2_g128_fp16` + Q8/Q4 en componentes auxiliares | Apache 2.0 | Solo NInfer-all |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27B | no disponible | GGUF ternario | no disponible | llama.cpp y derivados |
| ProCreations/Ternary-Bonsai-2-27B-MTP | no disponible | no disponible | Q8 (cabeza MTP) | no disponible | Componente auxiliar |
| ProCreations/Ternary-Bonsai-2-27B-DFlash2 | no disponible | no disponible | Q4 + Q8 en QKV | no disponible | Componente auxiliar |

La comparativa se limita a los artefactos de la misma familia, ya que no se dispone de datos de modelos externos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de NInfer-all: el fichero no carga en NInfer estandar ni en otros motores, lo que limita la portabilidad y crea riesgo de mantenimiento si el fork deja de actualizarse.
- El autor solicita patrocinio para costear alquileres de GPU, lo que indica un proyecto mantenido por una sola persona.
- No se documentan sesgos conocidos, idiomas soportados ni evaluaciones de alucinacion.
- La licencia Apache 2.0 permite uso comercial, pero los componentes derivados (MTP, DFlash2, torre de vision) no detallan sus propias condiciones en la informacion disponible.
- La cuantizacion ternaria puede degradar tareas sensibles a precision numerica; no hay benchmarks que cuantifiquen esa perdida.
- El contexto de 262.144 tokens exige una cache KV considerable cuyo consumo en VRAM no se especifica.
- El flag `--lm-head-draft` solo aporta mejora a MTP; en DFlash2 no tiene efecto medible.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Ternary-Bonsai-2-27B-NInfer-v3
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Cabeza MTP: https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-MTP
- Adaptador DFlash2: https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-DFlash2
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
