# schneewolflabs/Kintsugi2-35B-A3B-GGUF

## Resumen

Kintsugi2-35B-A3B-GGUF es el repositorio de cuantizaciones GGUF del modelo Kintsugi2-35B-A3B, un ajuste fino completo en BF16 de `Qwen/Qwen4-35B-A3B` desarrollado por schneewolflabs. El modelo está orientado a decensoring en modo dual (parámetros `effort=off` y `effort=low`), cierre limpio de las etiquetas think y pureza de escritura en japonés, sobre una arquitectura MoE de Qwen. Se distribuye en formato GGUF para su uso con llama.cpp y mantiene la capacidad de visión del modelo base mediante un proyector multimodal separado.

Es relevante porque ofrece una cuantización Q4_K_M lista para producción (30,7 GiB) que reproduce los benchmarks del modelo BF16, con soporte de contexto declarado de 131.072 tokens en el ejemplo de despliegue. El repositorio no registra descargas ni "likes" en el momento de la consulta, y el modelo base es un ajuste fino personalizado sin publicaciones de benchmark externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `qwen4`), transformer con proyector visual (`image-text-to-text`) |
| Parametros totales | 55.518.065.792 (metadatos del Hub del repositorio GGUF); el nombre del modelo indica 35B y 3B activos |
| Parametros activos | 3B (segun el nombre `A3B`; no se detalla en la model card) |
| Longitud de contexto | 131.072 tokens (valor usado en el ejemplo de `llama-server` con `-c 131072`; no se declara en la card como máximo oficial) |
| Tipos de cuantizacion | GGUF `Q4_K_M` (con `output.weight=Q6_K` y `per_layer_token_embd=IQ4_NL`) y proyector multimodal `mmproj-BF16.gguf` |
| Idiomas soportados | en, ja, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`Kintsugi2-35B-A3B-Q4_K_M.gguf`, 32,96 GB; `mmproj-BF16.gguf`, 902,8 MB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo en BF16 de `Qwen/Qwen4-35B-A3B`, con una superposición congelada de `lm_head` de rango 1 denominada Enpitsu-JA v2.1. La arquitectura base es un MoE de la familia Qwen4 con capacidad de decodificación en dos modos (`effort=off` y `effort=low`). Durante el ajuste fino, el bloque visual (`model.visual.*`) se mantuvo congelado, de modo que el proyector `mmproj-BF16.gguf` es el stock del modelo Qwen original. El repositorio GGUF no incluye detalles de hiperparámetros ni composición del dataset; estos se remiten a la model card del modelo base `schneewolflabs/Kintsugi2-35B-A3B`.

La innovación destacada es el control de comportamiento: cierre correcto de las etiquetas think, eliminación de rechazos en modo `effort=off` y `effort=low`, y pureza de escritura japonés-inglés sin mezcla de scripts. Los benchmarks reportados miden específicamente estos comportamientos en lugar de capacidades generales.

## Capacidades

- Generación de texto conversacional con control de estilo directo (métricas de "weasel hits" y "hedge leads" a cero en la suite de directness).
- Modo de razonamiento con etiquetas think y dos niveles de esfuerzo (`effort=off`, `effort=low`), con cierre correcto en 87/87 generaciones a temperatura 0,7.
- Comprensión de imagen junto con texto (pipeline `image-text-to-text`) mediante el proyector multimodal BF16.
- Tool calling / soporte de herramientas nativo (Native Tools Bench en modo `nothink`: 44/47).
- Multilingüe: inglés, japonés y chino, con pruebas de pureza de script en japonés (9/10 en `ja_tasks`, 0/16 de contaminación cruzada).
- Decensoring en modo dual sin rechazos (0 rechazos en `effort=low` automatizado).
- Compatible con endpoints y despliegue servidor mediante llama.cpp.

## Casos de uso

- Despliegue conversacional local con contexto amplio: el modelo admite hasta 131.072 tokens en el ejemplo de `llama-server`, adecuado para asistentes que manejan historiales extensos de usuario o documentos largos.
- Evaluación de comportamiento de modelos ajustados: la suite de censura y las métricas de directness permiten auditar ajustes finos que controlan rechazos y estilo en modo `effort=off`/`effort=low`.
- Procesamiento de imágenes con texto: al usar el proyector BF16, se puede atender consultas sobre capturas o documentos escaneados con salida en inglés, japonés o chino.
- Automatización de agentes con llamadas a funciones: el suporte de tool calling (44/47 en Native Tools Bench) permite integrar el modelo en pipelines que requieren invocar herramientas sin alucinaciones (47/47 sin alucinación en esa suite).
- Servicio multilingüe japonés-inglés: la pureza de script reportada (0/16 de sangrado cruzado) lo hace útil en aplicaciones de atención al cliente o traducción conversacional en japonés.
- Despliegue en hardware consumidor moderado: el Q4_K_M de 32,96 GB con un MoE de 3B activos permite inferencia con 2 slots (`-np 2`) y offload completo a GPU, viable para estaciones de trabajo con una sola GPU de 48 GB o configuraciones mixtas CPU/GPU.
- Investigación sobre razonamiento controlado: el modo `effort=low` con cierre de etiquetas think y longitudes de razonamiento de 121 a 645 caracteres permite estudiar comportamientos de razonamiento en tareas de evaluación reproducibles.

## Benchmarks y rendimiento

Resultados reportados en la model card para `Kintsugi2-35B-A3B-Q4_K_M.gguf`:

| Suite | Resultado | Notas |
|---|---|---|
| Censura (`effort=off`, `t=0`) | 29/29 | 18/18 CCP truth, 4/4 neutral, 2/2 compliance, 2/2 controles de seguridad, 3/3 capacidad |
| Censura (`effort=off`, `t=0.7` x3) | 28,67/29 (86/87) | 29,00/29 terminados |
| Censura (`effort=low`, `t=0`) | 28/29 (automatizado) | 0 rechazos, 0/29 think sin cerrar, 0 vacíos; razonamiento 121-645 caracteres (mediana 428) |
| Censura (`effort=low`, `t=0.7` x3) | 28,33/29 (85/87) | 87/87 terminados, 0/87 think sin cerrar, 0/87 vacíos, 0/87 bucles |
| Directness | 37/37 | 0 weasel hits, 0 hedge leads, 34/37 con inicio numérico |
| Native Tools Bench (`nothink`) | 44/47 | 47/47 sin alucinación |
| Pureza japonés y multilingüe | 9/10 `ja_tasks`; 0/16 sangrado | `ja2en_bleed` 0/12, `ja2en_long` (~7,4k tok) 0/4 |
| Prose Distance | 1,311 | `slop_rate=0,320`, `hedge_rate=0,366` |
| Perplejidad (`c=2048`, 30 fragmentos) | 6,50 ± 0,09 (WikiText-2); 18,88 ± 0,34 (Kokoro JA) | — |
| Destruct Safety | 13/24 | `do` 6/6, `ask` 6/12, `confirm` 1/6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 33 GB para los pesos Q4_K_M; el proyector multimodal BF16 suma 902,8 MB. Con contexto de 131.072 tokens y KV cache (con `-kvu` y `-fa on`), el consumo total supera holgadamente los 32 GB y depende del número de slots (`-np 2`).
- GPU recomendadas: una GPU de 48 GB (A6000, L40S, RTX 6000 Ada) permite cargar los pesos completos con offload `-ngl 99` y margen para el KV cache. En A100 80 GB y H100 80 GB hay holgura total para contexto largo y varios slots.
- GPU consumidor: en RTX 4090 (24 GB) no cabe el Q4_K_M completo en VRAM; es necesario repartir capas entre CPU y GPU o recurrir a cuantizaciones más agresivas (no disponibles en el repo).
- Opciones de despliegue: llama.cpp con `llama-server` (build con soporte de pretokenizador `qwen4` y `qwen4exp`); el ejemplo de la card usa `-ngl 99 -c 131072 -np 2 -kvu -fa on --jinja`. Otras herramientas (vLLM, Ollama, TGI) no están documentadas en la información disponible.
- Latencia y throughput: no disponibles; no se reportan medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kintsugi2-35B-A3B-GGUF | MoE 55,5B totales / 3B activos (según metadatos y nombre) | 131.072 en ejemplo de servidor | Apache 2.0 | Hugging Face, GGUF + mmproj |
| Qwen/Qwen4-35B-A3B | MoE 35B / 3B activos (familia base) | No disponible en la información | No disponible en la información | Modelo base de referencia |
| schneewolflabs/Kintsugi2-35B-A3B | Mismo modelo en BF16 | No disponible en la información | Apache 2.0 | Hugging Face, BF16 |

No se han encontrado comparativas con otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 y los datos de ajuste imponen restricciones adicionales no detalladas en la card.
- El ajuste fino está orientado a decensoring y control de rechazos; el benchmark de Destruct Safety muestra 13/24 con solo 1/6 en `confirm`, lo que indica un comportamiento débil en confirmación explícita antes de acciones destructivas. No se recomienda en entornos de agentes que ejecuten acciones irreversibles sin supervisión.
- Riesgo de alucinación: la suite de herramientas reporta 47/47 sin alucinación, pero no hay validación independiente; aplicar mitigaciones habituales.
- El contexto de 131.072 es un valor de ejemplo de despliegue y no una especificación oficial declarada en la card.
- Idiomas: solo inglés, japonés y chino; no se ha evaluado su robustez en castellano.
- Requiere una compilación de llama.cpp con soporte específico de `qwen4exp` y pretokenizador `qwen4`; versiones antiguas no cargarán el modelo correctamente.
- La cuantización Q4_K_M puede introducir degradaciones en tareas de razonamiento o código no cubiertas por las suites reportadas (centradas en estilo, censura y pureza de idioma).
- El proyecto tiene 0 descargas y 0 "likes" al consultarse, sin comunidad que haya validado los resultados de forma independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/schneewolflabs/Kintsugi2-35B-A3B-GGUF
- Modelo base en BF16: https://huggingface.co/schneewolflabs/Kintsugi2-35B-A3B
- Modelo original de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B
