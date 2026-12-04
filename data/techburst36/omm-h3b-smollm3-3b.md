# Techburst36/omm-h3b-smollm3-3b

## Resumen

OMM H3b es un adaptador experimental (no un modelo completo) desarrollado por Techburst36 dentro del proyecto Open-Menu Model. Se trata de un conjunto de módulos entrenables personalizados, no un LoRA PEFT estándar, acoplado a un backbone congelado SmolLM3-3B-Base (3.080 millones de parámetros, 36 capas, atención GQA + NoPE). El adaptador añade 63,99 millones de parámetros entrenables, un 2,08 % del modelo base, y se distribuye en un único fichero safetensors de 244,2 MiB con 636 tensores.

El objetivo del proyecto es explorar una arquitectura de "menú abierto" para selección de herramientas y steering conductual silencioso. En lugar de forzar la elección de herramienta mediante prompt, el modelo incorpora un cabezal sigmoide calibrado que produce masa de probabilidad nativa para NULL, un codificador LoRA disjunto que procesa descripciones de opciones en tiempo de ejecución sin consumir tokens de prompt, y un adaptador de reinyección continua que proyecta la opción seleccionada en un único slot de embedding antes de decodificar.

Es relevante ahora como artefacto de investigación reproducible: publica logs crudos, informe completo y checksums, e incluye resultados medidos en selección de herramientas no vistas, steering conductual y controles de causalidad, así como fallos declarados explícitamente (bucle autónomo cerrado por debajo del umbral preregistrado, deriva de P(NULL) en menús grandes y contaminación de caché KV en multi-turno). No es un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre transformer decoder-only con GQA + NoPE (SmolLM3-3B-Base); módulos OMM: cabezal sigmoide calibrado S2 (ctx-LoRA r=16 + bias lineal), encoder Option-LoRA B1 (r=8, capas 30-35) y adaptador de reinyección R_in |
| Parametros totales | 3.080 M en el backbone congelado + 63,99 M entrenables en el adaptador (2,08 % del base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de SmolLM3-3B-Base; no especificada en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible; los pesos del adaptador se publican en FP32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32, 244,2 MiB, 636 tensores, seed 0); requiere loader propio del repositorio, no `peft.PeftModel.from_pretrained()` |

## Arquitectura y entrenamiento

El backbone es SmolLM3-3B-Base congelado, un transformer decoder-only de 36 capas con atención GQA y sin positional embeddings explícitos (NoPE). Sobre él se montan tres módulos entrenables independientes. El primero, S2, es un cabezal sigmoide calibrado compuesto por un ctx-LoRA de rango 16 más un sesgo lineal de contexto b(q_t) aplicado sobre la matriz W_vocab congelada, lo que permite masa de probabilidad nativa para NULL sin competir con el softmax del vocabulario. El segundo, B1, es un encoder Option-LoRA disjunto de rango 8 aplicado solo en las capas 30 a 35, con cabezales de pooling que codifican descripciones de opciones en tiempo de ejecución usando cero tokens de prompt de menú. El tercero, R_in, proyecta el vector de opción seleccionado en un único slot de embedding de entrada anexado antes de la decodificación.

El entrenamiento corresponde al Experimento 12e / H3b del proyecto, probando la arquitectura a escala 6,22× sobre el backbone GQA + NoPE, con semilla 0. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. La evaluación reportada incluye una etapa de conversión S2 (H3a) con NLL normalizada en WT103 de 2,2885 (0,878× el base congelado), E[Σp] = 0,9915, deriva de K variable uniforme de 0,40 pp y AUROC de Hard-Ban NULL de 0,9854.

## Capacidades

- Selección de herramientas no vistas: 85,7 % Top-1 en 16 vías sobre 94 herramientas Glaive retenidas, con AUROC de 0,9838 y JSON válido en el 99,5 % de los casos.
- Detección de NULL: AUROC de 0,9975 para NULL en prosa y 0,8586 para NULL con herramienta eliminada.
- Coincidencia exacta de claves de parámetros: 77,9 %.
- Steering conductual silencioso: 99,0 % de tasa de acierto diagonal en 6 modos sin pistas textuales y con descripciones no vistas; 0,0 % fuera de diagonal y 0,0 % en los tres controles de causalidad.
- Codificación de opciones sin coste de prompt: el encoder B1 procesa descripciones en runtime con 0 tokens de menú.
- Reinyección continua de la opción elegida mediante un slot de embedding (E[Σp] = 0,9982 tras R_in).
- Tool calling estructurado con salida JSON.
- No dispone de modo thinking, visión, audio ni capacidades multimodales declaradas.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Enrutado de herramientas en agentes con catálogo dinámico: el encoder B1 permite añadir o retirar herramientas en tiempo de ejecución sin reentrenar ni consumir tokens de prompt, lo que encaja en plataformas donde el catálogo de funciones cambia por tenant o por sesión.
- Detección de "no aplica herramienta" en asistentes: el cabezal S2 produce P(NULL) nativa y calibrada, útil para evitar llamadas espurias cuando la consulta es conversacional y no requiere función.
- Steering de estilo o política sin prompts: los 6 modos con 99,0 % de acierto diagonal permiten fijar comportamiento (tono, formato, restricciones) sin inyectar instrucciones textuales, reduciendo superficie de inyección de prompt.
- Investigación reproducible en arquitecturas de selección: el paquete incluye logs crudos, JSON e informe, lo que sirve para replicar o refutar los resultados en un entorno controlado.
- Prototipado de clasificación de intenciones sobre catálogos pequeños (M ≤ 16): con Top-1 del 85,7 % y JSON válido del 99,5 %, es adecuado para pruebas de concepto internas, no para producción sin validación adicional.
- Evaluación de robustez multi-turno: los datos de contaminación de caché KV (aumento de +22,67 pp en salidas vacías cuando no se desaloja el slot R_in) permiten estudiar estrategias de gestión de caché en agentes conversacionales.

## Benchmarks y rendimiento

| Prueba | Metrica | Resultado |
|---|---|---|
| H3a S2 conversion | NLL normalizada WT103 | 2,2885 (0,878× base congelado) |
| H3a S2 conversion | E[Σp] | 0,9915 |
| H3a S2 conversion | Deriva K variable uniforme | 0,40 pp |
| H3a S2 conversion | Hard-Ban NULL AUROC | 0,9854 |
| M2 seleccion de herramientas (94 Glaive retenidas) | Top-1 16 vias | 85,7 % |
| M2 seleccion de herramientas | AUROC | 0,9838 |
| M2 seleccion de herramientas | NULL en prosa AUROC | 0,9975 |
| M2 seleccion de herramientas | NULL con herramienta eliminada AUROC | 0,8586 |
| M2 seleccion de herramientas | JSON valido | 99,5 % |
| M2 seleccion de herramientas | Coincidencia exacta de claves de parametros | 77,9 % |
| M3 steering (6 modos, sin pistas, descripciones no vistas) | Tasa diagonal | 99,0 % (5/6 modos al 100 %) |
| M3 steering | Fuera de diagonal | 0,0 % |
| M3 steering | Controles de causalidad | 0,0 % en los 3 |
| M3 steering | E[Σp] tras R_in | 0,9982 |
| M4 bucle autonomo cerrado | Bruto | 68,3 % (68,0 % calibrado H1), umbral 70 %: FAIL |
| M4 desglose | tool_pos / null_del / null_chat_prose / steer_cued | 76 % / 44 % / 98 % / 97 % (58 % conjunto) |
| Menu grande M=94 (post-hoc) | Top-1 | 69,4 %; Σp > 1 en 24,9 % de consultas positivas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el backbone SmolLM3-3B en FP16 requiere aproximadamente 6-7 GB; en cuantización de 4 bits, en torno a 2-3 GB. El adaptador FP32 añade 244,2 MiB. Estimaciones orientativas, no publicadas por el autor.
- GPU recomendadas: una RTX 4090 (24 GB) cubre el modelo base en FP16 con margen amplio; A100 o H100 para entrenamiento o evaluación por lotes.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16, y en 4-6 GB con cuantización del backbone.
- Despliegue: no es compatible con `peft.PeftModel.from_pretrained()`; requiere el loader del repositorio Decisions-Open-Menu-Models con el script `export_release_safetensors.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OMM H3b (este) | 3.080 M + 63,99 M adaptador | No disponible | Adaptador de seleccion de herramientas y steering | MIT | Hugging Face + GitHub |
| SmolLM3-3B-Base | 3.080 M | No disponible en la informacion proporcionada | Modelo base decoder-only GQA + NoPE | No disponible en la informacion proporcionada | Hugging Face |
| Adaptadores PEFT LoRA estandar sobre SmolLM3 | Variable | Heredado del base | LoRA convencional | Segun autor | Hugging Face |

La comparación con alternativas de la misma categoría funcional (enrutado de herramientas con detección de NULL) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Bucle autónomo cerrado (M4) falla el umbral preregistrado del 70 % con 68,3 % bruto; el routing conjunto cae al 58 %, con `null_del` en 44 %.
- Deriva de P(NULL) en menús grandes: al escalar de M=16 a M=94, el Top-1 baja al 69,4 % y Σp supera 1 en el 24,9 % de consultas positivas; `1 - max p` y `Π(1 - p)` funcionan mejor que `clip(1 - Σp)` en AUROC de herramienta eliminada.
- Contaminación de caché KV en multi-turno: mantener el slot R_in en la caché del turno 1 incrementa las salidas vacías con EOS en el turno 2 en +22,67 pp; baja al 1,0 % si se desaloja el slot en los límites de turno.
- Proyecto hobbyista con asistencia de IA en implementación y documentación; el propio autor advierte de tomar los resúmenes con cautela y verificar los logs crudos.
- No es un LoRA PEFT estándar: la carga requiere el loader propio; el uso con herramientas estándar fallará.
- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Idiomas soportados: no disponibles.
- Licencia MIT permite uso comercial, pero el estado experimental y los fallos declarados desaconsejan producción sin validación propia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Techburst36/omm-h3b-smollm3-3b
- Repositorio GitHub: https://github.com/Techburst36/Decisions-Open-Menu-Models
- Informe experimental: https://github.com/Techburst36/Decisions-Open-Menu-Models/blob/main/OMM_REPORT.md
- Sección de limitaciones: https://github.com/Techburst36/Decisions-Open-Menu-Models/blob/main/OMM_REPORT.md#7-limitations--open-problems
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
