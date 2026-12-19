# paulmonday/Qwen4-35B-A3B-Lovecraft-LoRA

## Resumen
`paulmonday/Qwen4-35B-A3B-Lovecraft-LoRA` es un adaptador LoRA de estilo que escribe pasajes de ficcion en la prosa de H. P. Lovecraft, montado sobre el modelo base `Qwen/Qwen4-35B-A3B`. Lo publica el usuario `paulmonday` en Hugging Face bajo licencia Apache 2.0 y el repositorio ocupa 2,3 GB. No es un modelo autonomo: la propia model card lo describe como el paso 2 de un proceso de tres fases en el que un LLM general mas fuerte planifica la historia (paso 1) y edita el resultado final (paso 3).

Su interes practico esta en el enfoque de "pipeline asistido": el adaptador aporta el oido estilistico (ritmo, lexico arcaico, atmosfera), mientras que el modelo planificador cubre la coherencia argumental, un punto debil reconocido por el autor. En pruebas propias, el 87 % de las palabras de los relatos finales procedia de los borradores del adaptador (medido como secuencias compartidas de cuatro palabras), lo que indica que la fase de refinado repara el texto mas que reescribirlo.

El adaptador se entreno sobre 1.152 pasajes de 61 relatos de dominio publico y espera una entrada con un formato muy concreto de cinco etiquetas (`Setting`, `Characters`, `Narration`, `Context`, `Events`). El despliegue recomendado es vLLM en su build nocturno, con flags especificos de LoRA para expertos compartidos y capa de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Qwen4-35B-A3B, que emplea arquitectura MoE segun los flags de vLLM (`--enable-moe-shared-loras`, `--max-expert-lora-rank`) |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 35B-A3B (35.000 millones totales, ~3.000 millones activos, segun la nomenclatura) |
| Parametros activos | ~3B en el modelo base (inferido de la nomenclatura A3B); no disponible para el adaptador |
| Longitud de contexto | 8.192 tokens en la configuracion de ejemplo (`--max-model-len 8192`); la del modelo base no se especifica |
| Tipos de cuantizacion | No disponible; el autor indica que las versiones cuantizadas no han sido probadas |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |
| Tamano del repositorio | 2,3 GB |
| Rango LoRA maximo probado | 128 (expertos: 32) |
| Temperatura recomendada | 0,7 |
| Version de vLLM probada | 0.36.0rc1.dev304+g11fe12931 con transformers 5.27.1 (vLLM 0.35.0 no soporta el modelo base) |

## Arquitectura y entrenamiento
El adaptador es un LoRA que cubre no solo las capas de atencion, sino tambien los expertos compartidos y la capa de salida del modelo base, razon por la cual el comando de despliegue requiere `--enable-moe-shared-loras`, `--enable-lora-embedding-modules` y `--max-expert-lora-rank 32`. El modelo base Qwen4-35B-A3B es un MoE con una tabla de n-gramas de aproximadamente 41 GB que, en la configuracion probada, se mantiene en RAM convencional mediante `--engram-config '{"cpu_offload":true,"dp_shared_memory":false}'`. Los pesos del adaptador ocupan 2,3 GB, lo que es coherente con un rango 128 extendido a expertos y a la capa de salida.

El entrenamiento uso 1.152 pasajes extraidos de 61 relatos de Project Gutenberg, Project Gutenberg Australia y Wikisource. Para cada pasaje, un LLM genero un brief estructurado y el adaptador aprendio a escribir el pasaje a partir de ese brief. Ademas, se entreno en dos tareas auxiliares: expandir un borrador plano corto de cada pasaje y reescribir una version moderna del mismo. El autor advierte que el adaptador fue entrenado con un unico formato de prompt (las cinco etiquetas en orden fijo) y que las instrucciones detalladas funcionan mucho mejor que las escasas. No se mencionan datos de RLHF, DPO ni numero total de tokens de entrenamiento.

## Capacidades
- Generacion de ficcion breve en estilo Lovecraft: pasajes de 250 a 450 palabras por brief.
- Transferencia de estilo: reproduccion de ritmo, lexico arcaico y atmosfera del autor original.
- Expansion de borradores: convierte un resumen plano en prosa estilizada.
- Reescritura de estilo: transforma una version moderna de un pasaje en su equivalente lovecraftiano.
- Seguimiento de un formato de prompt estricto de cinco etiquetas (`Setting`, `Characters`, `Narration`, `Context`, `Events`).
- Integracion en pipeline de tres fases con un LLM planificador/editor externo via API compatible con OpenAI.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento; no es un modelo de proposito general.

## Casos de uso
- Generacion de relatos de terror cosmico por encargo: el adaptador redacta cada escena a partir de un brief detallado producido por un LLM planificador, y un editor final ensambla y corrige el conjunto. Es adecuado porque el estilo es el punto fuerte y la coherencia argumental queda delegada en las otras dos fases.
- Prototipado rapido de ficcion interactiva: dado un brief generado dinamicamente por un motor de juego, el adaptador produce descripciones atmosfericas de 250 a 450 palabras en cada turno, con temperatura 0,7.
- Reescritura estilistica de textos existentes: la tarea auxiliar de reescritura permite convertir una version moderna de un pasaje en prosa lovecraftiana, util para ediciones conmemorativas o adaptaciones.
- Generacion de contenido para juegos de rol de mesa: el master puede introducir un brief con cinco o siete eventos concretos y obtener una narracion lista para leer en voz alta.
- Creacion de corpus sintetico de estilo: el adaptador puede generar variantes de un mismo brief para aumentar datos de entrenamiento de otros modelos de estilo o de clasificadores de autoria.
- Demostraciones y articulos tecnicos sobre LoRA en MoE: el repositorio incluye un pipeline en Python de biblioteca estandar y un ejemplo completo (`examples/logbook`) que sirve como caso de estudio reproducible de adaptadores que cubren expertos compartidos y capa de salida.
- Publicacion editorial asistida: el flujo de tres pasos con intervencion humana entre fases (`outline`, `draft`, `refine` ejecutables por separado) encaja en un proceso editorial donde el autor edita los ficheros intermedios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta una metrica interna: en sus relatos de prueba, el 87 % de las palabras del texto final procedia de los borradores del adaptador (contadas como secuencias compartidas de cuatro palabras); en el ejemplo publico con Claude Opus en los pasos 1 y 3, la cifra fue de aproximadamente el 84 %.

## Requisitos de hardware
- VRAM estimada: unos 87 GB en una GPU de 96 GB (RTX PRO 6000) con la configuracion de ejemplo, manteniendo la tabla de n-gramas del modelo base (unos 41 GB) en RAM convencional.
- GPU recomendadas: RTX PRO 6000 de 96 GB (unica probada por el autor); por tamano, tambien serian candidatas A100 80 GB o H100 80 GB, aunque no estan verificadas.
- GPU de consumo: no cabe en tarjetas consumer actuales con los ajustes probados; el autor indica que las tarjetas mas pequenas y las versiones cuantizadas no han sido probadas.
- Despliegue: vLLM en build nocturno (`0.36.0rc1.dev304+g11fe12931`) con transformers 5.27.1; vLLM 0.35.0 no soporta el modelo base. Se requiere `--trust-remote-code`, `--enable-lora`, `--max-lora-rank 128`, `--max-expert-lora-rank 32`, `--enable-moe-shared-loras`, `--enable-lora-embedding-modules` y `--engram-config '{"cpu_offload":true,"dp_shared_memory":false}'`.
- Latencia y throughput: no disponibles. El pipeline admite `--print-prompt` para usar un chat externo si no hay API del modelo planificador.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| `paulmonday/Qwen4-35B-A3B-Lovecraft-LoRA` | LoRA de estilo sobre MoE | Adaptador 2,3 GB; base 35B-A3B | 8.192 en la config probada | Apache 2.0 | Publicado, 0 descargas, 0 likes |
| `Qwen/Qwen4-35B-A3B` | Modelo base MoE | 35B totales, ~3B activos | No disponible | No disponible en la informacion | Modelo base de referencia |
| LoRA de estilo genericos sobre modelos abiertos | Adaptadores de estilo | Variable | Variable | Variable | No disponible una comparativa concreta en la informacion proporcionada |

No se dispone de datos de benchmarks ni de otros adaptadores de estilo comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la categoria generica.

## Limitaciones y advertencias
- El adaptador no funciona de forma autonoma: pierde la coherencia de quien sabe que y produce tramas que no cuadran; necesita un LLM planificador y otro editor.
- Fue entrenado con un unico formato de prompt; alterar las cinco etiquetas o su orden degrada el resultado.
- Solo soporta ingles.
- La longitud de contexto probada es de 8.192 tokens; no hay datos sobre contextos mayores.
- Las versiones cuantizadas y las GPU de menor memoria no han sido probadas, lo que limita su despliegue en infraestructura convencional.
- Requiere vLLM en build nocturno y `--trust-remote-code`, que ejecuta codigo Python del repositorio del modelo base: riesgo de seguridad a evaluar en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el codigo remoto deben verificarse por separado.
- Repositorio con 0 descargas y 0 likes: no hay validacion comunitaria ni soporte.
- Riesgo de alucinacion argumental y de mezcla de detalles entre escenas si los briefs son escasos; el autor recomienda briefs detallados con cinco a siete eventos concretos.
- Sesgos de estilo: la imitacion de Lovecraft arrastra el lexico y las actitudes del autor original (racismo y xenofobia presentes en su obra), que conviene filtrar en aplicaciones publicas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/paulmonday/Qwen4-35B-A3B-Lovecraft-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pipeline de ejemplo: https://huggingface.co/paulmonday/Qwen4-35B-A3B-Lovecraft-LoRA/blob/main/pipeline.py
- Prompt de esquema: https://huggingface.co/paulmonday/Qwen4-35B-A3B-Lovecraft-LoRA/blob/main/prompts/outline.md
- Prompt de refinado: https://huggingface.co/paulmonday/Qwen4-35B-A3B-Lovecraft-LoRA/blob/main/prompts/refine.md
- Ejemplo completo: https://huggingface.co/paulmonday/Qwen4-35B-A3B-Lovecraft-LoRA/tree/main/examples/logbook
- Relato de ejemplo: https://huggingface.co/paulmonday/Qwen4-35B-A3B-Lovecraft-LoRA/blob/main/examples/logbook/story.md
- Borradores del adaptador: https://huggingface.co/paulmonday/Qwen4-35B-A3B-Lovecraft-LoRA/blob/main/examples/logbook/drafts.md
- Wheels nocturnos de vLLM: https://wheels.vllm.ai/nightly/cu132
