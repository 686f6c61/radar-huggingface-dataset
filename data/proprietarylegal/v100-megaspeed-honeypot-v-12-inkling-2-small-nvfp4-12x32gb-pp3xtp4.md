# ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-Inkling-2-Small-NVFP4-12x32GB-PP3xTP4

## Resumen

V100-MegaSpeed-Honeypot-V-12-Inkling-2-Small-NVFP4-12x32GB-PP3xTP4 es un paquete de pesos cuantizados y troceados del modelo Inkling 2 Small (arquitectura MoE) preparado por Nick Mermiges (PLI Labs) para ejecutarse exclusivamente sobre doce tarjetas Tesla V100-SXM2 de 32 GB en una topología de paralelismo de pipeline 3 × tensor 4 (PP3×TP4, tres grupos NVLink de cuatro tarjetas). No es un checkpoint de Transformers al uso: requiere el motor propietario publicado en el repositorio del autor, que implementa kernels CUDA adaptados a la arquitectura Volta (SM70) y lee los pesos de expertos en un layout específico.

El modelo deriva de btbtyler09/Inkling-2-Small-NVFP4 mediante cuantización y calibración adicionales: el paquete `pack` contiene los pesos base recortados para las tarjetas y el `pack-89` incluye matrices densas en 8 y 9 bits calibradas, cuatro shards de ranking y el índice de servido. El objetivo declarado es servir inferencia de texto de alto rendimiento (decodificación especulativa incluida) sobre hardware Volta descatalogado, con velocidades medidas de entre 218 y 510 tokens/s según tipo de tarea y longitud de contexto.

Es relevante porque documenta una vía práctica para reaprovechar clústeres V100 de 32 GB con NVLink, con cifras de rendimiento publicadas hasta 420K tokens de lectura y 252K de generación, algo poco habitual en despliegues sobre Volta. El repositorio ocupa 354 GB y se distribuye con licencia Apache 2.0; no obstante, el nombre incluye "Honeypot" y el propio autor advierte de que los archivos no pueden abrirse como checkpoint estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según tags: inkling2, moe); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE, ratio no especificado) |
| Longitud de contexto | Hasta 420K tokens de lectura de prompt documentados; generación medida hasta 252K tokens (límite de entrenamiento no disponible) |
| Tipos de cuantizacion | NVFP4; matrices densas calibradas en 8 y 9 bits (`pack-89`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Layout personalizado para el motor del autor (no compatible con checkpoint Transformers estándar); 594 archivos, 354.036.729.041 bytes; sin mención a safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete es una redistribución cuantizada de Inkling 2 Small, un modelo con mezcla de expertos (MoE) según las etiquetas del repositorio. La cuantización base es NVFP4 (formato de 4 bits con escalas de bloque), complementada por un directorio `pack-89` con matrices densas calibradas a 8 y 9 bits, cuatro shards de ranking y el índice del directorio de servido. La topología de despliegue es PP3 × TP4: el modelo se parte en tres etapas de pipeline, cada una sobre un grupo NVLink de cuatro V100-SXM2 de 32 GB; los grupos se comunican por PCIe.

El repo incluye programas de conversión y calibración, y advierte de que una calibración local puede producir bytes distintos a los publicados. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras fases de alineamiento. Las innovaciones destacables del despliegue son los kernels CUDA con layout de expertos optimizado para Volta (SM70) y la decodificación especulativa con un drafter propio (el autor menciona "dos reparaciones al drafter" entre las mediciones del 26 y el 29 de diciembre de 2026). No se dispone de datos sobre mecanismos de atención lineal, SSM ni híbridos.

## Capacidades

- Generación de texto en dominios diversos: prosa, texto legal, código y razonamiento, todos ellos medidos explícitamente por el autor.
- Modo de razonamiento ("reasoning on") activable por petición, según la metodología de las mediciones.
- Generación de código en varios lenguajes: las pruebas de varios chats mencionan Python, SQL y Rust.
- Decodificación especulativa con drafter dedicado para acelerar la generación.
- Soporte de contexto largo: lectura de prompts de hasta 420K tokens y generación con ventanas de hasta 252K tokens en las mediciones publicadas.
- Servido multisesión: el autor mide de uno a cuatro chats concurrentes escribiendo código.
- Capacidades de visión: no disponibles (el autor indica que se omitió el procesamiento de imágenes).
- Soporte de tool calling / function calling y de agentes multi-paso: no disponible en la información proporcionada.
- Idiomas adicionales al inglés: no disponibles (los idiomas del modelo no se listan).

## Casos de uso

- Servicio de generación de código sobre clúster V100 legado: el paquete y su motor permiten servir un modelo MoE cuantizado en doce V100 de 32 GB con 290-510 tokens/s medidos en tareas de código, aprovechando hardware que de otro modo quedaría infrautilizado.
- Asistentes de análisis legal o documental de contexto largo: con lectura de prompts de hasta 420K tokens y 250-327 tokens/s en texto legal, resulta viable cargar contratos o expedientes completos y sostener conversaciones multi-turno.
- Razonamiento con modo thinking: las mediciones de la columna "Reasoning" (320-414 tokens/s) muestran que el modo de razonamiento se puede activar por petición con un coste de latencia acotado, adecuado para tareas de análisis que requieren cadena de razonamiento.
- Generación de prosa o documentación técnica a gran volumen: 218-277 tokens/s en prosa permiten generar borradores largos en segundos por petición en un servidor loopback.
- Servido multiusuario ligero: el autor mide de uno a cuatro chats de código concurrentes con un único servidor, útil para equipos pequeños que comparten un clúster V100.
- Evaluación y benchmarking de decodificación especulativa sobre Volta: los scripts `bench.sh` y las tablas de tokens/s por longitud de contexto permiten reproducir mediciones y comparar configuraciones de drafter y calibración.
- Investigación sobre cuantización NVFP4 y calibración 8/9 bits: el repo incluye los programas de conversión y calibración, lo que facilita estudiar el impacto de la calibración local frente a los bytes publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica, en cambio, mediciones de velocidad de inferencia sobre doce V100-SXM2 de 32 GB (grupos a 185-200 W, relojes de memoria de 877-1.053 MHz), en tokens/s de salida medios tras el primer fragmento del stream, con dos preguntas por celda y límite de 500 tokens de salida:

| Tokens de apertura | Temperatura | Prosa | Legal | Código | Razonamiento |
|---|---|---|---|---|---|
| 1.024 | 0 | 277,2 | 327,0 | 509,9 | 413,7 |
| 1.024 | 1 | 274,9 | 327,0 | 488,6 | 387,1 |
| 61.440 | 0 | 267,6 | 296,6 | 332,1 | 360,8 |
| 61.440 | 1 | 256,7 | 282,6 | 302,7 | 346,5 |
| 127.642 | 0 | 256,2 | 277,0 | 383,0 | 370,2 |
| 127.642 | 1 | 242,4 | 281,1 | 313,8 | 347,9 |
| 251.893 | 0 | 232,9 | 271,4 | 289,6 | 321,1 |
| 251.893 | 1 | 218,1 | 250,5 | 290,5 | 320,2 |

Además, se documenta lectura de prompts nuevos de 1K a 420K tokens y una curva de velocidad combinada para uno a cuatro chats concurrentes de código y segundos de respuesta a una pregunta de seguimiento, sin valores numéricos en el texto disponible.

## Requisitos de hardware

- VRAM: doce GPU Tesla V100-SXM2 de 32 GB (384 GB totales), organizadas en tres grupos NVLink de cuatro tarjetas (PP3 × TP4).
- Memoria de sistema: al menos 130 GiB de RAM de host disponibles.
- Almacenamiento: aproximadamente 400 GB libres (el repo pesa 354 GB).
- Plataforma: Linux x86-64 con doce UUID de dispositivo configurados en `CUDA_VISIBLE_DEVICES`.
- GPU recomendadas: únicamente V100-SXM2 de 32 GB con NVLink según el autor; no se documenta compatibilidad con A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en ninguna GPU de consumo; requiere el clúster de doce V100.
- Despliegue: exclusivamente el motor propio del autor (clonado desde GitHub e instalado con `scripts/install.sh`); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 218-510 tokens/s de salida según tarea, temperatura y longitud de contexto (tabla anterior); el autor indica que las mediciones se hicieron sobre HTTP en loopback en una sola máquina.
- Nota: el servidor solo se probó en una máquina y sobre una configuración de energía y relojes concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V100-MegaSpeed-Honeypot-V-12 (este) | no disponible (MoE, NVFP4) | Lectura hasta 420K; generación medida hasta 252K | 218-510 tokens/s en 12× V100-SXM2 32 GB | Apache 2.0 | Hugging Face + motor propio en GitHub |
| btbtyler09/Inkling-2-Small-NVFP4 (base) | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Inkling 2 Small (no cuantizado) | no disponible | no disponible | no disponible | no disponible en esta ficha | no disponible |

No se dispone de datos suficientes para comparar el rendimiento del modelo frente a alternativas cuantizadas de su misma categoría (mismo tamaño o misma tarea); la comparativa se limita a la relación con su modelo base, que es el origen de los pesos aquí troceados y calibrados.

## Limitaciones y advertencias

- Formato propietario: los archivos no se pueden abrir como checkpoint ordinario de Transformers; solo funcionan con el motor enlazado del autor.
- Nombre "Honeypot" en el identificador del repositorio: conviene verificar la procedencia y el contenido del motor antes de desplegarlo en producción.
- Solo texto: se omitió el procesamiento de imágenes, por lo que no hay capacidades de visión.
- Pruebas limitadas: el servidor se probó en una única máquina y con una configuración de energía y relojes concreta (185-200 W, 877-1.053 MHz); el rendimiento en otras configuraciones no está verificado.
- Cambio de nombre del repositorio: hasta el 28 de diciembre de 2026 la página se llamaba "Volta 12X AmPLIfy"; enlaces antiguos redirigen aquí.
- Reproducibilidad de la calibración: el autor advierte de que una calibración local puede producir bytes distintos a los publicados, lo que puede afectar a resultados y rendimiento.
- Sin benchmarks de calidad: no hay datos de MMLU, HumanEval, GSM8K ni similares, por lo que la calidad intrínseca del modelo no está documentada en esta fuente.
- Idiomas: no se listan idiomas soportados; la capacidad multilingüe no se puede confirmar.
- Sesgos y alucinación: no disponibles en la información proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero el software del motor tiene su propia licencia en el repositorio de GitHub, no detallada aquí.
- Coste de infraestructura: requiere doce V100-SXM2 de 32 GB con NVLink, 130 GiB de RAM de host y ~400 GB de disco, lo que limita su uso a entornos de clúster.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-Inkling-2-Small-NVFP4-12x32GB-PP3xTP4
- Checksums: https://huggingface.co/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-Inkling-2-Small-NVFP4-12x32GB-PP3xTP4/blob/main/SHA256SUMS
- Repositorio del motor: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-Inkling-2-Small-NVFP4-12x32GB-PP3xTP4
- Requisitos de ejecución: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-Inkling-2-Small-NVFP4-12x32GB-PP3xTP4/blob/main/RUNNING.md
- Diseño de kernels CUDA: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-Inkling-2-Small-NVFP4-12x32GB-PP3xTP4/blob/main/docs/design.md
- Conversión desde el checkpoint original: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-Inkling-2-Small-NVFP4-12x32GB-PP3xTP4/blob/main/RUNNING.md#convert-from-the-original-checkpoint
- Descargador y enlaces de pesos: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-Inkling-2-Small-NVFP4-12x32GB-PP3xTP4/blob/main/tools/model.py
- Página de builds V100 de PLI Labs: https://proprietarylegal.com/v100-builds.html
- PLI Labs: https://proprietarylegal.com/labs.html
- Modelo base: https://huggingface.co/btbtyler09/Inkling-2-Small-NVFP4
