# netprojects/Maple-Preview-MLX-1.64bit

## Resumen

Maple-Preview-MLX-1.64bit es una redistribucion cuantizada del modelo deepgrove/maple-preview, un modelo de razonamiento de tipo mixtura de expertos (MoE) con pesos ternarios del que se indica que tiene 20.000 millones de parametros totales y activa unos 1.000 millones por token (8 de 256 expertos). La ficha corresponde a un empaquetado realizado por netprojects (Paris Michalas) que reduce el peso de descarga de 5,31 GB a 4,40 GB sin recuantizar los pesos.

El empaquetado se orienta a Apple Silicon y al stack MLX: los pesos ternarios originales (guardados como codigos de 2 bits en la version de DeepGrove) se almacenan aqui con 5 pesos por byte, lo que da 1,64 bits por peso incluyendo la escala. Los embeddings de entrada y la cabeza de salida permanecen en 4 bits, y el router y las normalizaciones se mantienen intactos.

La relevancia practica es que permite ejecutar un modelo MoE de razonamiento en un MacBook con memoria unificada, con velocidades reportadas de 309 tok/s en modo de pesos empaquetados y 363 tok/s en modo desempaquetado a 2 bits. El modelo base se centra en razonamiento puro y, segun DeepGrove, ha recibido poco entrenamiento para tareas de tipo agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mixtura de expertos (MoE), pesos ternarios (-1, 0, +1) con escala por fila de salida |
| Parametros totales | 20B (segun la model card; el recuento de parametros del repo no esta verificado) |
| Parametros activos | Aproximadamente 1B por token (8 de 256 expertos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 1,64 bits por peso (5 pesos por byte con escala) en capas empaquetadas; embeddings de entrada y cabeza de salida en 4 bits; router y normas sin cuantizar; modo `fast` desempaqueta a 2 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (licencia original incluida en el repo) |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base, deepgrove/maple-preview, es un transformer con capas de mixtura de expertos: 256 expertos en total, de los cuales 8 se seleccionan por token, lo que da un uso efectivo de aproximadamente 1.000 millones de pesos en cada paso. Los pesos son ternarios, con valores -1, 0 o +1 multiplicados por una escala compartida por toda la fila de salida. Es una arquitectura hibrida en sus dos dimensiones extremas: los pesos son de baja precision y la capa MoE es muy dispersa (ratio de activacion 8/256), lo que explica la reduccion de memoria y de computo activo.

La version de esta ficha es un reempaquetado, no un reentrenamiento. Se parte de deepgrove/maple-preview-2bit-mlx (revision e8be321f) y se agrupan 5 pesos ternarios en cada byte, logrando 1,64 bits por peso con la escala. La model card afirma que cada capa empaquetada se comparo valor a valor con el original y no se encontro ninguna diferencia, por lo que los numeros de calidad del modelo base se trasladan sin cambios. No se dispone de informacion detallada sobre el corpus de entrenamiento, el numero de tokens vistos, el uso de RLHF o DPO, ni sobre mecanismos de decodificacion especulativa.

Hay dos modos de ejecucion con los mismos archivos: `small` (por defecto), que mantiene los pesos empaquetados en memoria (309 tok/s, 4,4 GB) y puede variar el orden de las sumas frente al build de 2 bits, y `fast`, que desempaqueta a 2 bits al cargar para recuperar la velocidad y el texto exacto del original (363 tok/s, 5,9 GB). Ademas incluye la cabeza de salida rapida opcional de DeepGrove (`use_flash_head`), que en modo `fast` eleva la decodificacion a 393 tok/s.

## Capacidades

- Generacion de texto y razonamiento: el modelo base se presenta como un modelo de razonamiento; la model card indica que es su foco principal.
- Codigo y matematicas: no hay declaracion explicita ni benchmarks en la informacion disponible.
- Soporte de tool calling / function calling: no disponible de forma explicita; la model card del empaquetador advierte de que el modelo base tuvo poco entrenamiento para trabajo de agentes.
- Soporte de agentes y razonamiento multi-paso: limitado segun la advertencia de DeepGrove sobre el escaso entrenamiento para tareas agenticas.
- Capacidades multilingues: solo ingles (etiqueta `en`).
- Modo de razonamiento: el modelo esta etiquetado con `reasoning`, pero no se detallan mecanismos como etiquetas think, modos de pensamiento o presupuestos de razonamiento.
- Capacidades especiales del empaquetado: verificacion de integridad por checksums de archivos y tensores (`mlx-ternary-pack verify`), servidor compatible con OpenAI en `mlx-ternary-pack server`, y doble modo de ejecucion `small`/`fast`.
- Vision, audio o multimodalidad: no disponible.

## Casos de uso

- Razonamiento interactivo en local sobre Apple Silicon: uso con `mlx-ternary-pack chat` o `mlx_lm.generate` en un MacBook Pro con memoria unificada, donde el modelo ocupa 4,4 GB en modo `small`. Es el escenario central del empaquetado: 309-363 tok/s de decodificacion medidos en un M5 Max con 2048 tokens de prompt.
- Servidor local con API compatible OpenAI: `mlx-ternary-pack server --port 8080` expone un endpoint que permite enchufar el modelo a clientes y frameworks que hablan la API de OpenAI, util para prototipado sin salida a la nube.
- Evaluacion y experimentacion con cuantizacion ternaria: el reempaquetado conserva los pesos originales bit a bit y publica checksums, lo que lo hace adecuado para estudios reproducibles de precision numerica y de efectos del orden de suma (modo `small` frente a `fast`).
- Procesamiento por lotes de tareas de razonamiento en un solo nodo Apple: los ratios de lectura de prompt reportados (11.748 tok/s en modo `small`, 13.441 tok/s en el original 2-bit) permiten procesar muchos prompts largos por minuto en un dispositivo de escritorio.
- Integracion en asistentes de linea de comandos con `mlx-lm` 0.32.2 o superior: al incluirse `mlx_ternary_pack_model.py` y requerir `--trust-remote-code`, se puede llamar al modelo desde scripts propios que ya usan `mlx_lm.load`.
- Pruebas de memoria y rendimiento en hardware de consumo: con 4,4 GB de pesos en memoria, es viable cargar el modelo en Macs con 16 GB de memoria unificada compartida con el sistema y otras aplicaciones, algo que no es posible con la distribucion sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son mediciones de rendimiento del propio empaquetador, obtenidas en un MacBook Pro M5 Max con MLX 0.33 y mlx-lm 0.32.2, decodificacion greedy, tras un prompt de 2048 tokens, mediana de tres ejecuciones:

| Metrica | Original 2-bit MLX | Repack 1.64-bit (small) | Repack 1.64-bit (fast) |
|---|---|---|---|
| Descarga | 5,31 GB | 4,40 GB | 4,40 GB |
| Memoria de los pesos | 5,9 GB | 4,4 GB | 5,9 GB |
| Decodificacion | 363 tok/s | 309 tok/s | 363 tok/s (393 tok/s con `use_flash_head`) |
| Lectura de prompt | 13.441 tok/s | 11.748 tok/s | No disponible |

## Requisitos de hardware

- VRAM o memoria unificada para los pesos: 4,4 GB en modo `small` y 5,9 GB en modo `fast` (valores declarados en la model card; no se ha verificado el recuento de parametros).
- Soporte de hardware: Apple Silicon con MLX; la model card no declara soporte de CUDA ni de otros backends.
- GPU recomendadas: ninguna CUDA es aplicable; el entorno de referencia es un MacBook Pro M5 Max. No hay datos para otros chips Apple.
- Cabe en GPU de consumo: en el ecosistema Apple, si, dentro de la memoria unificada. No hay informacion sobre ejecucion en GPU NVIDIA de consumo con este formato.
- Opciones de despliegue: `mlx-ternary-pack` (comandos `generate`, `chat` y `server` con API compatible OpenAI), `mlx-lm` 0.32.2 o superior con `--trust-remote-code`, y el fork de DeepGrove `mlx-lm-deepgrove`, que anade kernels para el build de 2 bits. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 309 tok/s en modo `small` y 363-393 tok/s en modo `fast` sobre M5 Max, segun las mediciones citadas; lectura de prompt de 11.748 tok/s en modo `small`.
- Requisitos adicionales: `--trust-remote-code` es obligatorio porque la arquitectura de Maple no forma parte de mlx-lm y se ejecuta el archivo `maple.py` del propio DeepGrove.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maple-Preview-MLX-1.64bit (esta ficha) | 20B MoE, ~1B activos; pesos ternarios empaquetados a 1,64 bits | No disponible | 309 tok/s (small) y 363 tok/s (fast) en M5 Max | MIT | Hugging Face, libreria mlx |
| deepgrove/maple-preview-2bit-mlx | 20B MoE, ~1B activos; pesos ternarios a 2 bits | No disponible | 363 tok/s de decodificacion, 13.441 tok/s de prompt en M5 Max | MIT (heredada) | Hugging Face |
| deepgrove/maple-preview (original) | 20B MoE, ~1B activos; pesos ternarios | No disponible | No disponible | MIT | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada; las tres entradas anteriores son versiones del mismo modelo base en distintos formatos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; al ser un modelo de razonamiento en preview, conviene contrastar las salidas antes de uso en produccion.
- Idioma: solo ingles declarado; no hay informacion sobre calidad en castellano u otros idiomas.
- Capacidades agenticas: la propia model card del empaquetador advierte de que el preview se centra en razonamiento puro y que DeepGrove le dio poco entrenamiento para trabajo de agentes; no debe asumirse fiabilidad en tool calling.
- Restricciones de licencia: MIT, uso comercial permitido; se incluye la licencia original en el repositorio. La redistribucion es de un tercero no afiliado a DeepGrove (NetProjects).
- Diferencias numericas en modo `small`: al mantener los pesos empaquetados se suma en otro orden que el build de 2 bits y, en respuestas largas, puede elegir una palabra distinta cuando dos candidatas estan practicamente empatadas. Para texto identico al original hay que usar `--mode fast`.
- Dependencia de ejecucion: requiere `--trust-remote-code` y, en modo `small` para `mlx_lm`, la variable `MLX_TERNARY_MODE`; sin ella el comportamiento observado puede diferir del esperado.
- Recuentos no verificados: Hugging Face marca el recuento de parametros como no verificado; no deben inferirse tamanos de peso ni requisitos de VRAM a partir de ese dato.
- Repositorio muy reciente y sin traccion: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 26 de diciembre de 2026.
- No hay mediciones fuera de Apple Silicon; el rendimiento en otras plataformas es desconocido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Maple-Preview-MLX-1.64bit
- Modelo base: https://huggingface.co/deepgrove/maple-preview
- Build de 2 bits usado como fuente: https://huggingface.co/deepgrove/maple-preview-2bit-mlx
- Herramienta de empaquetado: https://github.com/internet-projects/mlx-ternary-pack
- Fork de mlx-lm de DeepGrove: https://github.com/deepgrove-ai/mlx-lm-deepgrove
- Coleccion de modelos ternarios en MLX: https://huggingface.co/collections/netprojects/175-bit-ternary-mlx-6b280f204ebe9eb3b7331397
- Sitio del empaquetador: https://netprojects.com
