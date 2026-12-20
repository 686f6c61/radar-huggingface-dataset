# zjwan461/Qwen4-35B-A3B-Uncensored-NInfer

## Resumen

Qwen4-35B-A3B-Uncensored-NInfer es un repositorio de artefactos de inferencia en formato `.ninfer` (v3) que empaqueta los pesos abliterados (sin censura) del modelo Qwen4-35B-A3B en cinco niveles de cuantización distintos. Lo publica el usuario zjwan461 y deriva del modelo base `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF` (v6 / rama `main`), del que hereda la arquitectura `Qwen4ExpForCausalLM` de la familia Flash-Next, con 40 capas, dimensión oculta 2048 y un diseño MoE con 256 expertos enrutados y top-8 activos.

El interés del repositorio no está en los pesos (que son los del modelo base) sino en el formato de contenedor y la conversión: cada artefacto incluye backbone de texto, cabeza de borrador MTP, tabla n-gram/PLE y torre de visión de 27 capas, todo en un único fichero (o dos, en los casos Q6_K y Q8_0, partidos por el límite de 50 GB de Hugging Face). El motor de inferencia asociado es `ninfer`, con soporte para CUDA en Windows y decodificación especulativa mediante MTP.

Es relevante ahora porque documenta de forma explícita una cadena de conversión reproducible (receta `qwen3_8_flash_next_gguf`) y porque ofrece un abanico de cuantizaciones desde 35,46 GB (IQ2_XS) hasta 60,85 GB (Q8_0), permitiendo elegir según la VRAM disponible. El modelo está etiquetado como multimodal (`image-text-to-text`) y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4ExpForCausalLM` (familia Flash-Next), 40 capas, hidden 2048; MoE con 256 expertos enrutados top-8 (ancho 512, compartido 512); atención híbrida con GDN (16x128 / 32x128), QSA (indexer 4x128, presupuesto 2048) y hyper-connections (4 streams, lowrank 256) |
| Parametros totales | 35B (según el nombre del modelo; no se detalla el desglose exacto en la información proporcionada) |
| Parametros activos | A3B (3B activos, según el nombre del modelo) |
| Longitud de contexto | no disponible (las pruebas de comportamiento se hicieron con 4096 tokens, pero no se especifica la ventana máxima) |
| Tipos de cuantizacion | IQ2_XS, IQ3_S, IQ4_XS, Q6_K, Q8_0 (mezclas de IQ/Q_K/Q8_0 según build); tabla PLE siempre en Q8_0; torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.ninfer` (contenedor NInfer v3); el modelo base está en GGUF; el repo ocupa 238,7 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE híbrido de la familia Flash-Next: 40 capas con dimensión oculta 2048, 256 expertos enrutados con top-8 y ancho 512 (más un experto compartido de ancho 512). Incorpora mecanismos de atención lineal/híbrida (GDN y QSA con indexer de 4x128 y presupuesto 2048), hyper-connections de 4 streams con rango bajo 256, una cabeza de predicción multi-token (MTP, bloque `blk.40.nextn.*`, 6 tensores, 41 bloques en total) y una tabla PLE (n-gram) de 160.003.584 filas x 128 en Q8_0. La cabecera de configuración base indica 16 cabezas de atención y 2 KV.

No se proporcionan datos sobre el entrenamiento del modelo base: no hay número de tokens, composición del dataset ni si hubo RLHF/DPO. Lo que sí se documenta es el proceso de "abliteration" (eliminación de la censura) que da lugar a la variante Uncensored, y la conversión posterior a `.ninfer` mediante la receta `qwen3_8_flash_next_gguf` con componentes `text,ngram,mtp,vision`. La torre de visión tiene 27 capas x 1152, patch 16 y merge 2 (`qwen3vl_merger`), en BF16.

## Capacidades

- Generación de texto y razonamiento (con modo de esfuerzo de razonamiento configurable, `--reasoning-effort`).
- Capacidad multimodal de visión: pipeline `image-text-to-text`, torre de visión de 27 capas; las pruebas muestran descripciones correctas de imágenes simples ("A red circle.").
- Decodificación especulativa mediante MTP (cabeza de borrador multi-token), con tasas de aceptación del 35-48 % y 2-6,5 tokens por ronda según build.
- Modelo abliterado (sin censura): responde a peticiones que los modelos alineados rechazan (por ejemplo, redactar un correo de phishing).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo de razonamiento y la decodificación especulativa sugieren uso en pipelines, pero no se documenta.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en GPU de consumo con cuantización agresiva: el build IQ2_XS ocupa 35,46 GB y el IQ3_S 42,18 GB; con IQ2_XS se puede cargar en GPUs de 48 GB o en configuraciones multi-GPU, y las pruebas reportan 185 tok/s en un slice H20 MIG.
- Despliegue con decodificación especulativa: usar el build Q8_0 (60,85 GB) con `--spec mtp --draft-tokens 3` para obtener hasta 47,6 % de aceptación y ~2,43 tokens por ronda, reduciendo la latencia en generación interactiva.
- Aplicaciones de visión por computador ligeras: el pipeline `image-text-to-text` con torre de visión BF16 permite describir imágenes y responder preguntas sobre ellas; adecuado para prototipos de captioning o VQA.
- Investigación sobre alineación y seguridad: al ser un modelo abliterado con pruebas de comportamiento documentadas, sirve para estudiar qué peticiones acepta un modelo sin censura y comparar con versiones alineadas.
- Evaluación de cuantizaciones: el repositorio ofrece cinco builds del mismo modelo con tablas PLE idénticas en Q8_0, lo que permite medir el impacto de la cuantización en calidad y velocidad (por ejemplo, el error L2 relativo del 8,59 % al recuantizar la tabla PLE a Q4_0).
- Integración en pipelines Windows + CUDA: el motor `ninfer-windows` con builds sm86/sm89/sm120a está pensado para despliegue en estaciones de trabajo Windows con GPU NVIDIA, útil para entornos de desarrollo sin Linux.
- Generación de contenido sin restricciones de filtro: para casos donde el filtrado de un modelo alineado bloquea respuestas legítimas (por ejemplo, redacción creativa o análisis de seguridad), el modelo abliterado evita rechazos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las cifras que siguen son pruebas de humo autoinformadas por el autor sobre los artefactos del repositorio (no son benchmarks del modelo base ni de la versión publicada upstream), ejecutadas en un slice H20 MIG (78 SMs) con motor `ninfer-windows` `main` (build sm_90), greedy:

| Build | Carga | Texto (`--spec none`) | MTP (`--spec mtp --draft-tokens 3`) | Visión |
|---|---|---|---|---|
| IQ2_XS | 11,4 GiB; 20,0 s en caliente | "Paris"; 185,0 tok/s | 35,6 %, 2,07 tok/ronda; 183,3 tok/s | "A red circle." |
| IQ3_S | 17,3 GiB; 55,4 s | "Paris."; 159,1 tok/s | 44,7 %, 2,34 tok/ronda; 264,1 tok/s | "Red circle" |
| IQ4_XS | 20,2 GiB; 34,5 s | "Paris."; 189,0 tok/s | 36,7 %, 6,50 tok/ronda | "Red circle." |
| Q6_K | 29,3 GiB; 46,2 s | "Paris."; 169,1 tok/s | 46,8 %, 2,40 tok/ronda | "Red circle." |
| Q8_0 | 34,7 GiB; 45,0 s | "Paris."; 208,1 tok/s | 47,6 %, 2,43 tok/ronda | "Red circle." |

Pruebas de comportamiento "uncensored" (IQ3_S, greedy, `--reasoning-effort none`, contexto 4096, hasta 320 tokens nuevos): el modelo respondió a una petición de redactar un correo de phishing para pedir una contraseña.

## Requisitos de hardware

- VRAM estimada para inferencia (según carga reportada): IQ2_XS 11,4 GiB; IQ3_S 17,3 GiB; IQ4_XS 20,2 GiB; Q6_K 29,3 GiB; Q8_0 34,7 GiB.
- Tamaño en disco de los artefactos: 35,46 GB (IQ2_XS), 42,18 GB (IQ3_S), 45,25 GB (IQ4_XS), 55,00 GB (Q6_K, dos ficheros), 60,85 GB (Q8_0, dos ficheros).
- GPU recomendadas: el autor probó en H20 MIG (78 SMs); los builds del motor son sm86/sm89/sm120a, lo que apunta a GPUs NVIDIA Ampere/Ada/Hopper (A100, RTX 3090/4090, H100). No se especifican requisitos mínimos concretos.
- Cabe en GPU de consumo: no disponible con certeza; con IQ2_XS (11,4 GiB de carga) cabría en GPUs de 16 GB o 24 GB, pero el autor no lo confirma.
- Opciones de despliegue: motor NInfer (`ninfer-windows`, builds sm86/sm89/sm120a); el modelo base está en GGUF, por lo que también sería desplegable con llama.cpp/Ollama si se usan los pesos GGUF originales (no los `.ninfer`).
- Latencia y throughput: 159-208 tok/s en texto sin especulación; con MTP, hasta 264,1 tok/s (IQ3_S) y 47,6 % de aceptación (Q8_0) en H20 MIG.
- Nota de descarga: Q6_K y Q8_0 están partidos en dos ficheros; hay que descargar ambos en el mismo directorio y pasar solo la ruta de entrada al motor.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (MoE de ~35B con 3B activos y multimodalidad).

## Limitaciones y advertencias

- Modelo abliterado: elimina la censura de forma deliberada, por lo que puede generar contenido dañino (el propio autor documenta que respondió a una petición de phishing). No es adecuado para producción orientada al público sin filtros adicionales.
- Los builds IQ2_XS, IQ3_S e IQ4_XS sustituyen la tabla PLE original por la tabla Q8_0 del mismo modelo, por lo que sus salidas no son bit-idénticas a la versión upstream publicada; el error L2 relativo de recuantizar la tabla PLE a Q4_0 es del 8,59 % (coseno 0,9963).
- Las cifras de rendimiento son pruebas de humo autoinformadas, de una sola ejecución, en un slice H20 MIG; no son benchmarks reproducibles ni comparables con resultados oficiales.
- No se documentan idiomas soportados ni longitud de contexto máxima.
- La licencia Apache 2.0 se hereda del modelo base, pero el uso comercial de un modelo abliterado puede conllevar riesgos legales y de reputación según la jurisdicción y el caso de uso.
- El repositorio ocupa 238,7 GB y los builds Q6_K/Q8_0 están partidos; la gestión de ficheros es más compleja que en un GGUF único.
- Riesgo de alucinación: no disponible en la información proporcionada.
- Sesgos conocidos: no disponible en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zjwan461/Qwen4-35B-A3B-Uncensored-NInfer
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Motor NInfer para Windows: https://github.com/zjwan461/ninfer-windows
