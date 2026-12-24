# tektyman/Inkling-2-Mini-Loom-890M

## Resumen
Inkling-2-Mini-Loom-890M es un paquete de despliegue para Loom (`.loom` programs y una tarjeta `model.json`) que sirve el checkpoint GGUF sin modificar `unsloth/Inkling-2-Mini-GGUF`, en su cuantización `Inkling-2-Mini-UD-Q4_K_XL.gguf`. Lo publica el usuario `tektyman` el 20 de diciembre de 2026, con licencia MIT y pipeline `image-text-to-text`. No es un modelo nuevo: es un artefacto de empaquetado y perfilado específicamente orientado a la GPU integrada AMD Radeon 890M (arquitectura gfx1150, Strix Point).

El interés radica en que demuestra cómo ejecutar un modelo de mezcla de expertos (MoE) con capacidades de visión y contexto declarado de 1.048.576 tokens sobre una GPU integrada con 48 GB de GTT compartidos, con decodificación especulativa (DFlash, profundidad 7) activada por defecto y servidor compatible con la API OpenAI. El autor documenta una comparativa frente a llama.cpp ROCm con mejoras de hasta +687 % en prefill de 32k y +131 % en decodificación con prompt corto.

El paquete limita el presupuesto de memoria a 45.000.000.000 bytes, lo que acota la ventana por petición a 262.144 tokens en la Radeon 890M. El repositorio tiene un tamaño declarado de 0,0 GB y 29 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) según etiquetas del autor; arquitectura interna del base no disponible |
| Parametros totales | No disponible (el sufijo "890M" del nombre no es un tamaño de parámetros verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens nativos; 262.144 tokens por petición con el presupuesto de 45.000.000.000 bytes en Radeon 890M |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (checkpoint servido); proyector de visión `mmproj-F16.gguf`; drafter de decodificación especulativa en Q8_0 (`dspark-Inkling-2-Mini-Q8_0.gguf`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de paquete Loom (`.loom`), más `model.json` e `info.json` |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos, según la etiqueta `moe` de la model card, del que no se detallan ni el número de parámetros totales/activos ni la composición del dataset. La model card del paquete no describe el proceso de entrenamiento del base `unsloth/Inkling-2-Mini-GGUF`; solo indica la relación de finetune/empaquetado y que el GGUF se sirve sin modificar. Por lo tanto, tokens de entrenamiento, fases de RLHF/DPO y datos multimodales no están disponibles.

La innovación técnica documentada está en la capa de inferencia, no en el entrenamiento: Loom sirve el mismo GGUF con decodificación especulativa DFlash de profundidad 7 (activada por defecto, con el propio modelo base como drafter), espera activa en finalizaciones de GPU (`completion_spin_ns=4294967295`), slabs separados para estado (`8mib`) y pesos (`64mib`), y un presupuesto de memoria configurable (`--memory_bytes`). El autor publica techos roofline calculados para la Radeon 890M a 96 GB/s y 24 TFLOP/s, y señala que el techo de cuatro streams asume que las cuatro peticiones enrutan a los mismos expertos.

## Capacidades
- Generación de texto y razonamiento con modo de pensamiento activado por defecto, desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Control granular de esfuerzo de razonamiento con `reasoning_effort`: `none`, `minimal`, `low`, `medium`, `high`, `xhigh`, `max` (por defecto `high`).
- Entrada de imágenes en estilo OpenAI (`image_url`) mediante el proyector `mmproj-F16.gguf`, con tarea `image-text-to-text`.
- Tool calling y function calling en formato OpenAI (`tools` y `tool_calls`).
- Decodificación especulativa DFlash con profundidad 7 activada por defecto.
- Muestreo configurable: `temperature`, `top_p`, `top_k` y `seed`.
- Servidor HTTP con endpoint compatible con `/v1/chat/completions`.
- Concurrencia de hasta cuatro streams en las mediciones publicadas (agregado de 48,2 tokens/s).
- Audio: no aplica según la model card.

## Casos de uso
- Asistente local con razonamiento en PC con GPU integrada AMD: el paquete está calibrado para una Radeon 890M con 48 GB de GTT, de modo que un desarrollador puede levantar un asistente con modo thinking y effort ajustable sin GPU dedicada.
- Análisis de documentos largos en local: con 262.144 tokens por petición bajo el presupuesto de 45 GB, encaja en tareas de resumen y preguntas sobre contratos, informes o bases de código extensas.
- Atención al cliente automatizada con multi-turno: el endpoint OpenAI permite integrarlo en backends existentes, y el modo de razonamiento con `reasoning_effort` bajo o medio reduce coste en turnos rutinarios.
- Procesamiento de capturas y documentos escaneados: la entrada de imagen vía `image_url` y el proyector F16 habilitan OCR asistido, extracción de campos y descripción de figuras.
- Pipelines de agentes con herramientas: el soporte de `tools`/`tool_calls` y el razonamiento multi-paso permiten orquestar consultas a APIs, cálculo y edición de ficheros en flujos de varios saltos.
- Evaluación de motores de inferencia en hardware AMD: el paquete incluye `info.json` con techos roofline y metodología reproducible, útil para comparar Loom frente a llama.cpp ROCm en la misma máquina.
- Servicio multiusuario ligero: con cuatro streams agregando 48,2 tokens/s sin decodificación especulativa, sirve para un grupo reducido de usuarios internos con presupuesto de memoria acotado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) en la información disponible. El autor sí publica mediciones de rendimiento de inferencia en AMD Ryzen AI 9 HX 370 con Radeon 890M (gfx1150), CachyOS Linux, hrx-loom 0.3.0, frente a llama.cpp ROCm `llamacpp-rocm/b1406`:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decodificacion, prompt corto | 32,6 tok/s | +131 % | 79 % |
| Decodificacion, contexto 2k | 26,6 tok/s | +43 % | 67 % |
| Decodificacion, contexto 32k | 24,6 tok/s | +78 % | 75 % |
| Prefill, documento de 1k | 839,9 tok/s | +276 % | 16 % |
| Prefill, documento de 2k | 936,4 tok/s | +301 % | 19 % |
| Prefill, documento de 8k | 1003,0 tok/s | +352 % | 21 % |
| Prefill, documento de 16k | 973,5 tok/s | +441 % | 21 % |
| Prefill, documento de 32k | 882,6 tok/s | +687 % | 20 % |
| 4 streams, decodificacion agregada | 48,2 tok/s | No medido | 30 % |
| Tokens aceptados en decodificacion especulativa | No medido | No aplica | No aplica |

Caveats metodológicos declarados por el autor: los valores son medianas de 1 a 2 sesiones (1 sesión para cuatro streams); Loom usa DFlash profundidad 7 y llama.cpp usa `draft-dspark` con `n-max 3`, es decir, configuraciones de drafting distintas; no hubo barrido de ajuste en ninguno de los dos motores; los márgenes dentro de ±3 % se consideran empate; Loom se mide del lado cliente y llama.cpp del lado servidor.

## Requisitos de hardware
- VRAM/GTT estimada: el paquete se sirve con `--memory_bytes=45000000000` (unos 45 GB) en la Radeon 890M, memoria compartida GTT del sistema.
- GPU objetivo: AMD Radeon 890M integrada en Ryzen AI 9 HX 370 (gfx1150, Strix Point), 48 GB de GTT y techo roofline de 96 GB/s y 24 TFLOP/s.
- Otras GPU: la model card afirma que los ficheros del paquete son los mismos en cualquier GPU, aunque no se publican mediciones fuera de la 890M.
- GPU de consumo: sí cabe en la Radeon 890M integrada; no hay datos para RTX 4090, A100 ni H100.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` para descargar el paquete y `loom-serve` con los parámetros de memoria, slabs y espera activa; la comparativa se hace contra llama.cpp ROCm con `-ngl 99`.
- Throughput medido: 32,6 tok/s en decodificación con prompt corto, 24,6 tok/s tras 32k de contexto y 48,2 tok/s agregados en cuatro streams sin drafting; prefill entre 839,9 y 1003,0 tok/s según el tamaño del documento.
- Latencia: no publicada de forma explícita; se deduce del throughput anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Loom-890M | No disponible (MoE; nombre con sufijo 890M no verificado) | 1.048.576 nativos; 262.144 por petición en 890M | Inferencia: 32,6 tok/s decodificacion, 1003 tok/s prefill en 890M | MIT | Paquete Loom en Hugging Face (29 descargas) |
| unsloth/Inkling-2-Mini-GGUF (base) | No disponible | No disponible en la información proporcionada | Sirve como drafter y como checkpoint fuente; mediciones indirectas vía la comparativa | No disponible | Hugging Face |
| llama.cpp ROCm b1406 sobre el mismo GGUF | Iguales que el checkpoint | Contexto configurado con `-c 65536` | Base de comparación: hasta 687 puntos porcentuales por debajo de Loom en prefill y 131 por debajo en decodificación de prompt corto | No aplica (motor) | Distribución de llama.cpp |
| dspark-Inkling-2-Mini-Q8_0.gguf (drafter) | No disponible | No aplica (borrador) | Usado por llama.cpp con `n-max 3`; DFlash usa profundidad 7 | No disponible | Hugging Face |

No se dispone de modelos comparables de la misma categoría fuera del ecosistema de este GGUF en la información proporcionada.

## Limitaciones y advertencias
- No hay datos sobre sesgos, idiomas soportados ni evaluación de alucinación; un despliegue en producción exigiría evaluación propia antes de exponer el modelo.
- La ventana efectiva en la Radeon 890M es de 262.144 tokens, no el millón declarado nativo, por el presupuesto de memoria de 45 GB; el contexto nativo completo no está validado en este hardware según la información disponible.
- La licencia MIT del autor cubre el paquete de despliegue; la licencia del checkpoint base `unsloth/Inkling-2-Mini-GGUF` no se detalla en la información proporcionada y debería verificarse antes de uso comercial.
- La comparativa con llama.cpp no es de igual a igual: profundidad de drafting, ajustes y lado de medición son distintos, y se declara ruido de ±3 % entre ejecuciones.
- Las mediciones provienen de una única máquina (`Ryzen AI 9 HX 370`, Radeon 890M, CachyOS Linux) y de una a dos sesiones; no hay garantía de generalización a otras GPU ni a otros sistemas operativos.
- El uso de `completion_spin_ns=4294967295` consume CPU mientras hay trabajo en GPU, lo cual es problemático en máquinas compartidas o con presupuesto térmico ajustado.
- El soporte de audio no aplica y el multilingüe no está documentado; el modelo no debe asumirse como multilingüe fuera de los idiomas evaluados por el base.
- El sufijo "890M" del nombre del paquete no identifica un número de parámetros y no debe usarse para estimar VRAM en otras GPU.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tektyman/Inkling-2-Mini-Loom-890M
- Modelo base: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Loom / ROCm hrx-system: https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Fichero de mediciones y roofline del paquete: `info.json` dentro del repositorio del modelo
