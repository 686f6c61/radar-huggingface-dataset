# WaveCut/Ternary-Bonsai-2-27B-NInfer-v3

## Resumen

Ternary Bonsai 2 27B NInfer v3 es un artefacto de inferencia empaquetado por WaveCut a partir del modelo Ternary Bonsai 2 27B de PrismML, un modelo multimodal de 27.000 millones de parámetros con pesos ternarios (2 bits más una escala fp16 por cada 128 columnas) y arquitectura híbrida basada en Qwen3.8-27B con capas GDN (gated delta network). El paquete integra en un único fichero `.ninfer` de 8,87 GiB las proyecciones de texto ternarias, la torre de visión de Qwen3.8-27B, una cabeza MTP (multi-token prediction) en cuantización Q8 y un adaptador de decodificación especulativa DFlash2 en Q4, además de una cabeza de propuestas para los 131.072 tokens más frecuentes.

Su relevancia radica en la eficiencia: comprime un modelo de 27B a menos de 9 GiB, lo que permite servir una ventana de contexto de 262.144 tokens en GPUs de consumo como la RTX 3090, RTX 4090, RTX 5090 y la RTX PRO 6000 Blackwell. Es un artefacto específico para NInfer-all, el fork de NInfer mantenido por iamwavecut, ya que las builds estándar de NInfer rechazan el formato `t2_g128_fp16` y el uso auxiliar `hadamard_signs`.

El modelo está publicado bajo licencia Apache 2.0, acumula unas 14.900 descargas y 22 likes en Hugging Face, y su pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas GDN (gated delta network) y torre de visión; base Qwen3.8-27B |
| Parametros totales | 27B (pesos ternarios en las proyecciones de texto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Ternaria `t2_g128_fp16` (2 bits + escala fp16 por 128 columnas, rotación Hadamard) en proyecciones; BF16/FP32 en controles GDN, normas, convolución, `A_log` y `dt_bias`; Q8 en cabeza MTP y proyección QKV fusionada de DFlash2; Q4 en adaptador DFlash2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (fichero único de 9.520.051.456 bytes, 8,87 GiB) |
| Libreria / runtime | NInfer-all (fork de NInfer, rama `master`) |
| Tamano del repo | 40,1 GB |
| Modelos base | prism-ml/Ternary-Bonsai-2-27B-gguf, ProCreations/Ternary-Bonsai-2-27B-MTP, ProCreations/Ternary-Bonsai-2-27B-DFlash2 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B y sustituye las proyecciones de texto (64 capas), la cabeza de salida y el embedding de tokens por filas ternarias importadas sin redondeo desde PrismML: códigos de 2 bits con una escala fp16 por cada 128 columnas, rotadas con Hadamard. Cada proyección lleva en su uso auxiliar el vector de signos de su anchura de entrada, y el motor restaura cada fila de token con los signos de la anchura oculta. Los controles GDN (A/B), normas, convolución, `A_log` y `dt_bias` se mantienen en BF16/FP32, restaurados según las convenciones del exportador de llama.cpp (cabezas de valor agrupadas, `w` en lugar de `1 + w`, `A_log` derivado de `-exp(A_log)`).

Sobre esa base se añaden dos componentes de aceleración: una cabeza MTP de ProCreations (la cabeza de Qwen3.8-27B ajustada sobre características congeladas de Bonsai 2, en Q8) y el adaptador DFlash2 de z-lab entrenado contra Bonsai 2 (Q4, con su proyección QKV fusionada en Q8). La cabeza de propuestas reutiliza las filas ternarias de la cabeza de salida para los 131.072 tokens más frecuentes del ranking de NInfer, copiadas byte a byte con la rotación de la cabeza. La torre de visión es la de Qwen3.8-27B sin modificaciones. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento sobre una ventana de hasta 262.144 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de visión de Qwen3.8-27B.
- Decodificación especulativa con dos drafter integrados: cabeza MTP y adaptador DFlash2; con `--lm-head-draft`, los drafters puntúan candidatos sobre la cabeza de propuestas en lugar de la completa.
- Aceleración de MTP: el uso de la cabeza de propuestas acelera la decodificación MTP un 4 % manteniendo la misma tasa de aceptación de borradores; DFlash2 no obtiene mejora medible y sus perfiles desactivan el flag.
- Soporte de plantilla de chat `qwen3_8.jinja` fijada por NInfer.
- Soporte de tool calling y agentes: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Atención al cliente con contexto largo: el modelo puede gestionar conversaciones multi-turno extensas gracias a su ventana de 262.144 tokens, manteniendo el historial completo sin truncar y con un peso en disco de menos de 9 GiB, lo que reduce el coste de servir la sesión en una única GPU.
- Análisis de documentos e imágenes: al integrar la torre de visión de Qwen3.8-27B, permite extraer información de capturas, diagramas o páginas escaneadas junto con texto, útil en pipelines de digitalización y revisión documental.
- Generación de código asistida en estaciones de trabajo: su tamaño comprimido permite ejecutarlo en una RTX 4090 o RTX 5090 local, sirviendo autocompletado y explicación de código sin depender de la nube.
- Razonamiento sobre repositorios completos: la ventana de 262.144 tokens admite cargar ficheros de configuración, tests y módulos relacionados en una sola pasada para tareas de refactorización o auditoría.
- Investigación en cuantización ternaria: el artefacto sirve como referencia reproducible para evaluar el impacto de pesos ternarios con rotación Hadamard frente a cuantizaciones de 4 y 8 bits en modelos de 27B.
- Despliegue en entornos con presupuesto de VRAM ajustado: en una RTX 3090 (24 GB) o RTX PRO 6000, el modelo deja margen para caché KV extensa y drafter, algo inviable con pesos en BF16.
- Evaluación de decodificación especulativa: comparar MTP frente a DFlash2 con y sin `--lm-head-draft` sobre el mismo modelo base permite medir tasas de aceptación y throughput en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 8,87 GiB; el consumo real depende de la caché KV para 262.144 tokens y de los componentes auxiliares (torre de visión, MTP en Q8, DFlash2 en Q4), no cuantificados en la información disponible.
- GPU recomendadas por el autor: RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000 Blackwell.
- Cabe en GPU de consumo: sí, según los perfiles de dispositivo incluidos en el artefacto para las cuatro GPUs citadas.
- Opciones de despliegue: NInfer-all (rama `master` de iamwavecut/ninfer-all), desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan el fichero porque `t2_g128_fp16` y el uso auxiliar `hadamard_signs` solo existen en esa línea.
- Latencia y throughput: no disponibles; la única cifra publicada es la mejora del 4 % en decodificación MTP al activar `--lm-head-draft`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2 27B NInfer v3 (este) | 27B | 262.144 | Ternaria `t2_g128_fp16` + Q8/Q4 en auxiliares | Apache 2.0 | Solo NInfer-all |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27B | no disponible | GGUF ternaria | no disponible | llama.cpp / GGUF |
| ProCreations/Ternary-Bonsai-2-27B-MTP | 27B | no disponible | Q8 en cabeza MTP | no disponible | NInfer |
| ProCreations/Ternary-Bonsai-2-27B-DFlash2 | 27B | no disponible | Q4 / Q8 | no disponible | NInfer |

Los tres modelos de la comparativa son componentes base del propio artefacto, no alternativas independientes; no se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de runtime: el artefacto solo funciona en NInfer-all; las builds estándar de NInfer lo rechazan. Requiere instalar el fork o usar su imagen Docker.
- Licencia: Apache 2.0 permite uso comercial, pero los componentes base (MTP de ProCreations, DFlash2 de z-lab, pesos de PrismML) no declaran licencia en la información disponible, por lo que conviene verificar su compatibilidad antes de producción.
- Idiomas soportados no declarados: no hay garantía documentada de cobertura multilingüe.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos ternarios de 2 bits suelen degradar tareas de precisión fina respecto a BF16.
- Sesgos: no disponibles.
- La cabeza de propuestas solo cubre los 131.072 tokens más frecuentes del ranking de NInfer; tokens fuera de ese conjunto no se benefician de `--lm-head-draft`.
- El proyecto depende de financiación externa para alquiler de GPU según el autor, lo que supone un riesgo de continuidad del mantenimiento.
- No se han publicado benchmarks que permitan validar la calidad frente al modelo base en BF16.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Ternary-Bonsai-2-27B-NInfer-v3
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Cabeza MTP: https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-MTP
- Adaptador DFlash2: https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-DFlash2
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/2172a598
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
