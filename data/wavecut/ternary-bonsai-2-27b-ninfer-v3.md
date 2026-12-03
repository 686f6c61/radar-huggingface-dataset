# WaveCut/Ternary-Bonsai-2-27B-NInfer-v3

## Resumen

Ternary Bonsai 2 27B NInfer v3 es un artefacto de inferencia optimizado del modelo Ternary Bonsai 2 27B de PrismML, empaquetado por WaveCut para el motor NInfer. Se trata de un modelo multimodal (texto e imagen) de arquitectura híbrida basada en Qwen3.8-27B, con proyecciones de texto cuantizadas a ternario (2 bits) mediante rotación de Hadamard, lo que reduce drásticamente el peso en memoria manteniendo la fidelidad numérica del original. El archivo resultante ocupa 8,87 GiB en un único fichero `.ninfer`.

El modelo resuelve el problema de desplegar un transformer de 27B con ventana de contexto de 262.144 tokens en GPUs de consumo como la RTX 3090, la RTX 4090 o la RTX 5090, además de las RTX PRO 6000 Blackwell. Incorpora decodificación especulativa mediante dos cabezas de borrador (MTP y DFlash2), una torre de visión heredada de Qwen3.8-27B y un head de propuesta con las 131.072 filas más frecuentes del vocabulario para acelerar el muestreo.

Es relevante porque demuestra que la cuantización ternaria con rotación Hadamard, combinada con decodificación especulativa y gestión de memoria por capas, permite servir un modelo de 27B con contexto completo en hardware consumer, con un consumo en reposo de entre 12,2 y 15,7 GiB de VRAM según la configuración de caché KV y el método de especulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido basado en Qwen3.8-27B (atención + GDN), con proyecciones ternarias rotadas por Hadamard |
| Parametros totales | 27B (según denominación del modelo base) |
| Parametros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Ternario 2 bits (`t2_g128_fp16`, una escala fp16 por cada 128 columnas) en proyecciones de texto, head de salida y embedding; BF16/FP32 en controles GDN, normas, convolución, `A_log` y `dt_bias`; Q8 en cabeza MTP y proyección QKV fusionada de DFlash2; Q4 en adaptador DFlash2; caché KV en `rk8v4` o `rk4v4` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (fichero único de 9.520.051.456 bytes, 8,87 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Ternary Bonsai 2 27B de PrismML, una variante ternaria de Qwen3.8-27B. Las proyecciones de texto de las 64 capas, el head de salida y el embedding de tokens se representan con códigos de 2 bits y una escala fp16 por cada 128 columnas, rotadas mediante Hadamard; cada proyección porta el vector de signos de su anchura de entrada y el motor restaura cada fila de token con los signos de la anchura oculta. Los controles GDN (`A_log`, `dt_bias`), normas, convolución y parámetros A/B se mantienen en BF16/FP32 siguiendo las convenciones del exportador de llama.cpp (cabezas de valor agrupadas, `w` en lugar de `1 + w`, `A_log` derivado de `-exp(A_log)`).

Sobre esa base se añaden tres componentes: una cabeza MTP procedente de ProCreations/Ternary-Bonsai-2-27B-MTP (cabeza de Qwen3.8-27B afinada sobre características congeladas de Bonsai 2, en Q8), un adaptador DFlash2 de z-lab entrenado contra Bonsai 2 (Q4, con proyección QKV fusionada en Q8) y una cabeza de propuesta que reutiliza las filas ternarias del head de salida para los 131.072 tokens más frecuentes del ranking de NInfer. La torre de visión es la de Qwen3.8-27B sin modificar. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con ventana de contexto de hasta 262.144 tokens.
- Procesamiento de imagen y texto (`image-text-to-text`): la torre de visión de Qwen3.8-27B permite entrada multimodal.
- Decodificación especulativa con dos cabezas de borrador: MTP (3 borradores, con `--lm-head-draft` opcional) y DFlash2 (5 borradores, o 7 en respuestas cortas).
- Modo de bucle opcional mediante `--loop-adapter` (adaptador de Jason Titus): ejecuta las capas 24-39 tres veces por token.
- Servidor compatible con las APIs de OpenAI y Anthropic en `/v1`.
- Gestión de residencia de visión: `overlay` (torre en memoria anfitriona fijada, encode pide prestada memoria de dispositivo) o `resident`.
- Perfiles de ruta medidos e integrados para RTX 3090, 4090, 5090 y las tres ediciones RTX PRO 6000 Blackwell; calibración automática de 20-40 segundos en otras GPUs.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos largos en GPU de consumo: con 262.144 tokens de contexto y un consumo en reposo de 14,2 GiB (sin especulación, `rk8v4`) en RTX 3090, permite procesar contratos, informes o codebases completos en una sola pasada sin fragmentar la entrada.
- Asistente multimodal local: la torre de visión con residencia `overlay` y `--vision-max-merged 12288` permite responder preguntas sobre imágenes en la misma GPU que sirve el texto, sin necesidad de un segundo dispositivo.
- Servicio de inferencia compatible con OpenAI: el servidor expone `/v1` con semántica OpenAI y Anthropic, por lo que se integra directamente en aplicaciones existentes que ya consumen esos endpoints sin cambios de cliente.
- Generación acelerada en tiempo real: con DFlash2 y 5 borradores, el consumo sube a 15,7 GiB pero se gana velocidad de decodificación; adecuado para chat interactivo donde la latencia por token es crítica.
- Despliegue en estaciones de trabajo con RTX PRO 6000 Blackwell: los perfiles de ruta medidos permiten arrancar sin calibración y aprovechar la arquitectura `120a` (requiere CUDA 13.1 o superior).
- Investigación sobre cuantización ternaria: el artefacto incluye el informe de conversión y `SHA256SUMS`, lo que facilita reproducir la conversión con `python3 -m tools.convert --recipe bonsai2_27b_ternary` y comparar fidelidad numérica frente al GGUF original.
- Razonamiento iterativo con bucle de capas: el adaptador de bucle opcional (capas 24-39 ejecutadas tres veces por token) permite experimentar con profundidad efectiva adicional sin cargar otro modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente proporciona mediciones de memoria de dispositivo del servidor en reposo con ventana de 262.144 tokens, una lane y solo texto (RTX 3090; RTX 4090 y 5090 difieren como máximo 0,2 GiB):

| Cache KV | Sin especulacion | MTP, 3 borradores | DFlash2, 5 borradores |
|---|---:|---:|---:|
| `rk8v4` | 14,2 GiB | 15,0 GiB | 15,7 GiB |
| `rk4v4` | 12,2 GiB | 12,9 GiB | 13,7 GiB |

## Requisitos de hardware

- VRAM estimada en reposo (contexto completo de 262.144 tokens, texto): 12,2 GiB con `rk4v4` sin especulación; 15,7 GiB con `rk8v4` y DFlash2 a 5 borradores.
- GPUs con perfil de ruta medido e integrado: RTX 3090, RTX 4090, RTX 5090 y las tres ediciones RTX PRO 6000 Blackwell. Cualquier otra GPU se calibra una vez al primer arranque (20-40 segundos) y conserva el resultado en el volumen `ninfer-cache`.
- Cabe en GPU consumer: sí, en RTX 3090, 4090 y 5090 con las configuraciones de caché indicadas.
- Requisitos de software: driver NVIDIA de la rama CUDA 13 (580 o superior) y NVIDIA Container Toolkit para la imagen Docker. Para compilar desde `master`, `CMAKE_CUDA_ARCHITECTURES` debe ser `86`, `89` o `120a`, y `120a` exige CUDA 13.1 o superior.
- Opciones de despliegue: imagen Docker `ghcr.io/iamwavecut/ninfer-all serve` o binario `ninfer-serve` compilado desde `master`. Los builds estándar de NInfer rechazan este fichero porque `t2_g128_fp16` y el auxiliar `hadamard_signs` solo existen en la línea `ninfer-all`.
- Latencia y throughput: no disponible. La model card solo indica que siete borradores son más rápidos en respuestas cortas y que, tras documentos largos, el mejor recuento está entre tres y siete; MTP decodifica un 4 % más rápido con `--lm-head-draft`, mientras que DFlash2 no gana de forma medible y deja el flag desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2 27B NInfer v3 (este) | 27B | 262.144 | Ternario 2 bits + Q8/Q4 en componentes auxiliares | Apache 2.0 | Hugging Face, motor NInfer-all |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27B | no disponible | GGUF ternario (PQ2_0) | Apache 2.0 (heredada) | Hugging Face, llama.cpp |
| ProCreations/Ternary-Bonsai-2-27B-MTP | 27B | no disponible | Ternario + cabeza MTP en Q8 | no disponible | Hugging Face |
| ProCreations/Ternary-Bonsai-2-27B-DFlash2 | 27B | no disponible | Ternario + adaptador DFlash2 en Q4/Q8 | no disponible | Hugging Face |

Los tres modelos comparados son componentes o variantes del mismo linaje Bonsai 2; no se dispone de información sobre alternativas de otros desarrolladores con parámetros, contexto y licencia comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El fichero solo es compatible con NInfer-all (`master` de `iamwavecut/ninfer-all`); los builds estándar de NInfer lo rechazan por los formatos `t2_g128_fp16` y `hadamard_signs`.
- La cuantización ternaria de las proyecciones de texto introduce una pérdida de precisión no cuantificada en la información disponible; no se han publicado evaluaciones de calidad frente al modelo en BF16.
- La torre de visión en modo `overlay` toma prestada memoria de dispositivo del head de salida, la tabla de tokens y el borrador cargado, lo que puede provocar picos de VRAM durante la codificación de imágenes.
- El consumo de VRAM depende de la longitud de contexto efectiva y del método de especulación; las cifras de la tabla corresponden al servidor en reposo con la ventana completa.
- El adaptador de bucle requiere la release 2026-11-30.2 o superior y un adaptador externo (`WaveCut/Looped-Qwen3.8-27B-Adapter-NInfer-v3`).
- No se dispone de información sobre sesgos, riesgo de alucinación, cobertura idiomática ni evaluación de seguridad del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el `NOTICE` del repositorio puede contener atribuciones adicionales que conviene revisar antes de redistribuir.
- Los perfiles de ruta integrados están medidos solo para las GPU listadas; en otras tarjetas el rendimiento depende de la calibración automática.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Ternary-Bonsai-2-27B-NInfer-v3
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Cabeza MTP: https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-MTP
- Adaptador DFlash2: https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-DFlash2
- Adaptador de bucle: https://huggingface.co/WaveCut/Looped-Qwen3.8-27B-Adapter-NInfer-v3
- Motor NInfer: https://github.com/Neroued/ninfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/2172a598
- Documentación del modo bucle: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md
- Instrucciones Docker: https://github.com/iamwavecut/ninfer-all#docker
- Instrucciones de compilación: https://github.com/iamwavecut/ninfer-all#building
