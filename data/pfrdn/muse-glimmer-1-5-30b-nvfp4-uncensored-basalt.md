# pfrdn/Muse-Glimmer-1.5-30B-NVFP4-Uncensored-Basalt

## Resumen
Muse-Glimmer 1.5 30B NVFP4 Uncensored (Basalt pack) es un empaquetado en formato `.basalt` de un checkpoint multimodal de 29,6B parametros derivado de la familia Muse-Glimmer 1.5 de Meta. El pack lo publica el usuario `pfrdn` y esta pensado para el motor nativo Muse-Glimmer de Basalt sobre GPU NVIDIA Blackwell (SM 12.0), no para Transformers con safetensors. Incluye el modelo de texto, el encoder de percepcion, el tokenizer y el drafter DFlash-2 en un unico archivo de 17,982 GiB.

El modelo base es una variante "uncensored/abliterated" del release oficial NVFP4 de Meta, editada por `Bzzimmy` manteniendo intactos los codigos y escalas de cuantizacion NVFP4. La arquitectura es un modelo causal denso con encoder de percepcion dedicado, con entradas de texto, imagen y video y salida solo de texto. La configuracion fuente admite hasta 1.048.576 posiciones de contexto, sujeto a memoria y runtime.

Su relevancia es doble: por un lado muestra el ecosistema de cuantizacion NVFP4 para Blackwell y la decodificacion especulativa DFlash-2; por otro, al ser una variante sin rechazos de seguridad, exige que el despliegue anada sus propios guardrails. La licencia es Apache 2.0, igual que el modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion dedicado (familia Muse-Glimmer 1.5) |
| Parametros totales | Aproximadamente 29,6B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 posiciones en configuracion fuente; 262.144 en la configuracion de ejemplo del pack |
| Tipos de cuantizacion | NVFP4 (4 bits, codigos y escalas del release oficial); KV cache en int8 en la config de ejemplo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt, 17,982 GiB); no es safetensors de Transformers |

## Arquitectura y entrenamiento
El modelo es un transformer causal denso de aproximadamente 29,6B parametros que combina un lenguaje model con un encoder de percepcion separado para entradas de imagen y video. La cuantizacion NVFP4 se aplica sobre los cinco shards principales del release oficial de Meta, preservando los codigos y escalas originales; la edicion "uncensored" se limita a modificar el comportamiento de rechazo sin recalcular la cuantizacion. El pack anade un drafter DFlash-2 para decodificacion especulativa con una ventana de borrador de 16 tokens por defecto.

No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La verificacion del pack reporta que las siete secciones y las 2.931 comprobaciones de bytes de tensores pasaron, y que el dry-run del motor reconoce la arquitectura `museglimmer` y la especificacion DFlash-2.

## Capacidades
- Generacion de texto con razonamiento en varios niveles de esfuerzo (`low`, `medium`, `high`, `xhigh`; `max` se mapea a `xhigh`), sin interruptor real de razonamiento desactivado.
- Entrada multimodal de texto, imagen y video; salida exclusivamente de texto. No soporta audio ni de entrada ni de salida.
- Programacion y generacion de codigo.
- Flujos agenticos multi-paso y razonamiento encadenado.
- Tool calling y function calling basado en esquema.
- Operacion con contexto largo (hasta 1.048.576 posiciones en configuracion fuente).
- Decodificacion especulativa DFlash-2 con ventana de borrador de 16 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de hasta 1.048.576 posiciones (262.144 en la configuracion de ejemplo), manteniendo el historial completo de la interaccion sin truncar.
- Analisis de documentos con imagenes: al aceptar entrada de imagen y texto, sirve para extraer y razonar sobre capturas, diagramas o paginas escaneadas en pipelines de revision documental.
- Generacion de codigo en produccion: soporta tool calling y function calling con esquemas, por lo que puede integrarse en pipelines de CI/CD para generar parches, escribir tests o invocar herramientas del entorno.
- Agentes multi-paso: los niveles de esfuerzo de razonamiento y el soporte agentico permiten orquestar tareas que requieren planificacion, llamadas a herramientas y verificacion intermedia.
- Analisis de video: la entrada de video combinada con contexto largo permite resumir o consultar grabaciones extensas en tareas de vigilancia, accesibilidad o revision de material audiovisual.
- Procesamiento de contexto masivo: con 1.048.576 posiciones en configuracion fuente, es adecuado para tareas de recuperacion y sintesis sobre corpus muy extensos en una sola pasada.
- Despliegue en Blackwell con decodificacion especulativa: el drafter DFlash-2 acelera la generacion en GPUs SM 12.0, util en servicios de inferencia con requisitos de latencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card del pack remite a la model card del modelo fuente para evaluaciones agenticas, de codigo y multimodales, pero no las reproduce ni las incluye en este repositorio.

## Requisitos de hardware
- VRAM estimada para inferencia: el pack ocupa 17,982 GiB en disco; con KV cache en int8 y contexto de 262.144 posiciones, el consumo real de VRAM sera superior al tamano del pack y depende de la longitud de contexto y del numero de secuencias concurrentes.
- GPU recomendadas: NVIDIA Blackwell con SM 12.0; el pack se ha probado en una RTX 5090. No se indica soporte para A100, H100 ni GPUs anteriores.
- Cabe en consumer GPU: si, en RTX 5090 (Blackwell), segun la prueba reportada por el autor.
- Opciones de despliegue: motor Basalt con soporte Muse-Glimmer (rama `release/muse-glimmer`, commit `2fd604ece03a95f77dafa6e892d4fd4f4c5aafb4`); comando `basalt serve Muse-Glimmer-1.5-30B-NVFP4-Uncensored.basalt`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Configuracion de ejemplo: un slot GPU0 con `kv: int8`, `max-context: 262144`, `max-running: 4` y `vision: dynamic`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer 1.5 30B NVFP4 Uncensored (Basalt pack) | ~29,6B | Hasta 1.048.576 (fuente) | `.basalt` | Apache 2.0 | Hugging Face, motor Basalt |
| Bzzimmy/Muse-Glimmer-1.5-30B-NVFP4-Uncensored | ~29,6B | Hasta 1.048.576 (fuente) | Safetensors NVFP4 | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | ~29,6B | Hasta 1.048.576 | Safetensors NVFP4 | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | ~29,6B | Hasta 1.048.576 | Safetensors | Apache 2.0 | Hugging Face |

Los tres modelos comparables son la misma familia en distintos formatos y niveles de edicion; no se dispone de datos de benchmarks para comparar rendimiento entre ellos.

## Limitaciones y advertencias
- Modelo uncensored/abliterated: los rechazos de seguridad se han eliminado o debilitado; no debe asumirse la alineacion de seguridad del modelo fuente.
- El despliegue exige guardrails propios, revision humana en acciones consecuentes y cumplimiento de la legislacion aplicable y de la politica de uso del modelo fuente.
- La inferencia cuantizada en NVFP4 puede mostrar diferencias de calidad respecto a la inferencia en precision completa.
- Riesgo de salidas inexactas, sesgadas u objetables; la model card remite a las consideraciones y limitaciones del modelo fuente.
- El pack solo funciona con el motor Basalt en GPUs Blackwell SM 12.0; no es un checkpoint de Transformers y no se documenta compatibilidad con otros runtimes.
- El contexto maximo de 1.048.576 posiciones depende del runtime y de la memoria disponible; la configuracion de ejemplo lo limita a 262.144.
- No hay interruptor real para desactivar el razonamiento en este dialecto.
- No se dispone de informacion sobre idiomas soportados ni sobre sesgos especificos documentados.
- La licencia Apache 2.0 permite uso comercial, pero siguen aplicando la politica de uso del checkpoint fuente y la de Meta.

## Enlaces
- Pack en Hugging Face: https://huggingface.co/pfrdn/Muse-Glimmer-1.5-30B-NVFP4-Uncensored-Basalt
- Checkpoint fuente uncensored: https://huggingface.co/Bzzimmy/Muse-Glimmer-1.5-30B-NVFP4-Uncensored
- Release oficial NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Modelo base en precision completa: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Motor Basalt (rama Muse-Glimmer): https://github.com/jesdga95/basalt/tree/release/muse-glimmer
- Politica de uso del checkpoint fuente: https://huggingface.co/Bzzimmy/Muse-Glimmer-1.5-30B-NVFP4-Uncensored/blob/main/USAGE_POLICY.md
