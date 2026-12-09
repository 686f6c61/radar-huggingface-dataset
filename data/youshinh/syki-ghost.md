# youshinh/syki-ghost

## Resumen

syki-ghost es un modelo de autocompletado inline (ghost text) para japones, disenado especificamente para predicciones cortas y no intrusivas mientras el usuario escribe. Lo desarrolla youshinh como parte del proyecto syki, un editor con autocompletado asistido por IA que funciona de forma totalmente local y offline. El modelo deriva del modelo base sbintuitions/sarashina2.2-0.5b (licencia MIT) mediante poda estructurada de capas (de 24 a 16), reduccion del vocabulario japones a 24.576 tokens y un proceso de destilacion con datos abiertos y sinteticos, Unlikelihood Loss y DPO para alinear el fin de secuencia (early EOS).

La propuesta de valor es la latencia y el tamano: la version v4.7 en cuantizacion IQ3_XXS ocupa 177,98 MiB y alcanza una latencia P50 de 61,9 ms en CPU de portatil sin GPU dedicada (6 hilos). Genera completados de unos 11,4 caracteres de media (5,6 tokens), lo que evita el problema tipico de los modelos generativos grandes que producen parrafos enteros cuando el usuario solo necesita una frase corta o una linea de plantilla.

Es relevante para desarrolladores que quieran integrar autocompletado japones de baja latencia en herramientas de escritura, editores de codigo o sistemas de informes, sin depender de la nube ni de hardware especializado. Su naturaleza de modelo pequeno y especializado lo hace poco util como modelo de proposito general, pero muy eficiente en su nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de sarashina2.2-0.5b, podado de 24 a 16 capas en v4.7) |
| Parametros totales | 416.851.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (configuracion recomendada en llama-server) |
| Tipos de cuantizacion | IQ3_XXS con imatrix (unico formato publicado) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de sbintuitions/sarashina2.2-0.5b, un transformer decoder-only de aproximadamente 417 millones de parametros. Sobre esa base se aplica una poda estructurada de capas (de 24 a 16 en la version v4.7; la v4.1 conserva 12 capas) y se recorta el vocabulario japones a 24.576 tokens para reducir el coste computacional y el tamano del embedding. El entrenamiento combina destilacion a partir de datos 100% abiertos y sinteticos, Unlikelihood Loss (para penalizar secuencias no deseadas) y DPO con alineacion temprana del token EOS, lo que fuerza completados cortos en lugar de generaciones largas.

La cuantizacion IQ3_XXS se calibra con una matriz de importancia (imatrix) sobre datos japoneses, lo que permite comprimir el modelo hasta 177,98 MiB manteniendo calidad aceptable para la tarea de autocompletado. No se documenta el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset, mas alla de que es abierto y sintetico. La innovacion principal no es arquitectonica sino de objetivo: el modelo esta optimizado para predecir frases concisas (media de 5,6 tokens) con latencia de decenas de milisegundos en CPU.

## Capacidades

- Autocompletado inline de texto japones (ghost text) con predicciones cortas, de unos 11 caracteres de media.
- Generacion de plantillas de informes empresariales y de ingenieria: informes de incidentes, actualizaciones de progreso, actas de reunion, especificaciones y registros de calidad o fabricacion.
- Completado de listas de vinetas tras encabezados Markdown, con parada limpia antes de un nuevo parrafo.
- Inferencia en CPU sin GPU dedicada, con latencia P50 de 61,9 ms a 6 hilos.
- Funcionamiento 100% local y offline, sin llamadas a servicios externos.
- Compatible con el endpoint `/v1/completions` de llama-server (API compatible con OpenAI).
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio documentadas.
- Capacidad multilingue limitada al japones.

## Casos de uso

- Autocompletado en editores de texto japoneses: el modelo predice la siguiente frase corta mientras el usuario escribe y se acepta con la tecla Tab, gracias a su latencia de 61,9 ms y a su salida de ~11 caracteres que no interrumpe el flujo de escritura.
- Redaccion de informes de incidentes: al escribir un encabezado como "## 障害報告書", el modelo completa plantillas estructuradas ("- 発生日時:", "- 影響範囲:") de forma inmediata, lo que acelera la creacion de documentos repetitivos.
- Actas de reunion y actualizaciones de progreso: el modelo sugiere lineas de lista tras encabezados, adecuado para entornos corporativos donde se rellenan plantillas de forma rutinaria.
- Registros de fabricacion y calidad: completa campos estructurados en registros de produccion, aprovechando su entrenamiento especifico en dominios de ingenieria y manufactura.
- Integracion en herramientas de escritura offline: al ser un GGUF de 178 MiB con licencia MIT, puede empaquetarse dentro de aplicaciones de escritorio sin dependencias de red ni costes de API.
- Despliegue en portatiles sin GPU: sirve como servicio local en llama-server (`-ngl 0 -t 6 -c 2048`) para editores o IDEs que necesiten autocompletado japones en hardware modesto.
- Prototipado de asistentes de escritura en japones: util como componente de bajo coste en pipelines que requieran sugerencias rapidas y no generativas de parrafos completos.

## Benchmarks y rendimiento

Datos publicados en la model card (200 prompts japoneses diversos, CPU 6 hilos, llama.cpp b12818, temperatura 0.0, repeat_penalty 1.05, max_tokens 24, evaluados por Qwen3-4B-Instruct-2507 en escala 0-2):

| Metrica | Resultado (v4.7, 16L+DPO) |
|---|---|
| Latencia CPU P50 (6 hilos) | 61,9 ms |
| Tamano del archivo | 177,98 MiB (186.622.784 B) |
| Longitud media de salida | 11,4 caracteres (5,6 tokens) |
| Suite de informes empresariales/de ingenieria (300 prompts) | Media 1,607 / 2,000 (64,7% listos para aceptar, 4,0% rotos) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo esta pensado para ejecutarse en CPU. En GPU, los 178 MiB de pesos caben en cualquier GPU con al menos ~1 GB de memoria libre (incluida la grafica integrada).
- GPU recomendadas: no requiere GPU dedicada. Funciona con Vulkan o CUDA mediante `-ngl 99` si se dispone de GPU, pero el caso de uso objetivo es CPU.
- Cabe en cualquier GPU de consumo e incluso en portatiles sin GPU dedicada; el requisito es CPU con al menos 6 hilos para alcanzar la latencia de referencia.
- Opciones de despliegue: llama.cpp (llama-server, endpoint `/v1/completions`), integracion directa en la aplicacion syki. No se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput: P50 de 61,9 ms por completado en CPU a 6 hilos con la configuracion indicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| syki-ghost v4.7 | 416,9 M (16 capas, IQ3_XXS) | 2048 | Autocompletado japones inline | MIT | GGUF en Hugging Face |
| sbintuitions/sarashina2.2-0.5b | ~0,5 B | no disponible | Modelo base japones de proposito general | MIT | Pesos completos |
| Modelos de autocompletado genericos (p. ej. variantes pequenas de Qwen o Llama) | 0,5-1,5 B | 4k-32k | Generacion general, no especializada en ghost text | variable | multiples formatos |

No se dispone de datos de benchmarks comparativos directos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en japones; no es adecuado para otros idiomas.
- Disenado para completados cortos (~11 caracteres); no debe usarse para generacion de texto largo, razonamiento complejo ni conversacion multi-turno.
- Riesgo de alucinacion en contenido factual, aunque acotado por la brevedad de las salidas.
- Posibles sesgos derivados de los datos sinteticos y abiertos de destilacion; no se documenta una evaluacion de sesgos.
- La cuantizacion IQ3_XXS introduce perdida de calidad respecto al modelo sin cuantizar; no se publican pesos en otros formatos.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar el archivo LICENSE del repositorio.
- La ventana de contexto recomendada es de 2048 tokens; prompts mas largos pueden degradar la calidad o el rendimiento.
- Requiere ajustar parametros de inferencia (temperatura 0.0, repeat_penalty 1.05, stop en doble salto de linea) para evitar bucles y generaciones truncadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youshinh/syki-ghost
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-0.5b
- Repositorio del proyecto syki: https://github.com/youshinh/syki
- Releases de syki: https://github.com/youshinh/syki/releases/latest
- Video de presentacion (EN): https://youtu.be/EKQ3n2gvK8s
- Video de presentacion (JA): https://youtu.be/Oflt-sd5Lps
- Descarga directa v4.7: https://huggingface.co/youshinh/syki-ghost/resolve/main/syki-ghost-v4.7-IQ3_XXS.gguf
