# Synaptivo/Synaps-PL-Small-9B-GGUF

## Resumen

Synaps-PL-Small-9B-GGUF es la distribucion en formato GGUF (cuantizacion Q8_0) de Synaps-PL-Small-9B, un ajuste fino en polaco del modelo Qwen3.5-9B desarrollado por Synaptivo. El modelo esta orientado a generacion de texto en polaco e ingles y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en proyectos derivados.

La relevancia de esta publicacion reside en que ofrece una version lista para llama.cpp con un impacto minimo en calidad frente a los pesos completos en BF16: segun las mediciones del autor, la perdida en Synaps-Bench-PL es de 0,015 puntos y en los benchmarks en polaco (Belebele-pl, LLMzSzL, INCLUDE-pl) inferior a 0,005. Ademas, el autor descarta publicar Q4_K_M por su perdida notable en tareas empresariales y en INCLUDE-pl.

El modelo tiene 9.197.093.888 parametros (aproximadamente 9,2 mil millones), un contexto declarado de 32.768 tokens en la configuracion de ejemplo y soporte de modo de razonamiento con etiquetas think, activable mediante `enable_thinking`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-9B; detalles especificos no disponibles) |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de ejecucion) |
| Tipos de cuantizacion | Q8_0 (unica publicada; Q4_K_M medido pero descartado) |
| Idiomas soportados | pl, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino en polaco de Qwen3.5-9B, por lo que hereda la arquitectura transformer del modelo base. La model card de esta version GGUF no detalla la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion se remite a la ficha del modelo base Synaptivo/Synaps-PL-Small-9B.

Como innovacion destacable en esta distribucion, el autor documenta una comparativa de fidelidad de la cuantizacion Q8_0 frente a BF16 en vLLM sobre cuatro benchmarks, con errores estandar, y justifica la decision de no publicar Q4_K_M por la perdida observada en tareas empresariales (-0,064) y en INCLUDE-pl (-0,049). El archivo GGUF contiene solo la parte textual, sin el codificador de imagen ni la cabeza MTP del modelo base.

## Capacidades

- Generacion de texto en polaco e ingles.
- Modo de razonamiento activable por peticion mediante `enable_thinking` (etiquetas think), con formato de razonamiento compatible con `--reasoning-format deepseek` en llama.cpp.
- Soporte de tool calling y salida estructurada en JSON, segun la recomendacion del autor de usar el modo con razonamiento para codigo, JSON y herramientas.
- Ejecucion de conversaciones multi-turno mediante plantilla de chat Jinja (`--jinja`).
- Capacidad de contexto largo de hasta 32.768 tokens en la configuracion de ejemplo.
- Sin capacidades de vision: el archivo GGUF excluye el codificador de imagen.

## Casos de uso

- Atencion al cliente en polaco: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto, lo que permite mantener historial extenso y documentacion de referencia en la misma ventana.
- Generacion de codigo y JSON estructurado: el autor recomienda activar el modo de razonamiento para tareas de codigo, JSON y herramientas, lo que lo hace adecuado para pipelines que requieren salidas estructuradas verificables.
- Asistentes con tool calling: la integracion con llama-server y plantilla Jinja permite exponer funciones externas y encadenar llamadas a herramientas en flujos de agente.
- Procesamiento de documentos en polaco: el rendimiento medido en Belebele-pl (0,930 en Q8_0) e INCLUDE-pl (0,774) lo respalda para tareas de comprension lectora y evaluacion de conocimiento en polaco.
- Despliegue en entornos con GPU de consumo: al ser un GGUF Q8_0 de 9,79 GB, puede ejecutarse en llama.cpp con descarga completa de capas a GPU (`-ngl 99`) en tarjetas de gama alta de consumo.
- Traduccion y generacion bilingue pl-en: al soportar ambos idiomas, sirve para tareas de reescritura, resumen y generacion cruzada entre polaco e ingles.
- Evaluacion comparativa de cuantizaciones: el autor publica mediciones con error estandar que permiten reproducir la comparativa BF16 frente a Q8_0 en tareas en polaco.

## Benchmarks y rendimiento

El autor publica una comparativa de calidad entre BF16 (vLLM) y Q8_0 (llama.cpp) medida el 22.12.2026 con las mismas tareas y semillas. El simbolo ± corresponde a un error estandar.

| Medicion | BF16 (vLLM) | Q8_0 (llama.cpp) | Diferencia |
|---|---:|---:|---:|
| Synaps-Bench-PL, conjunto dev (OFF) | 0,611 | 0,596 | -0,015 ± 0,011 |
| Belebele-pl (ON) | 0,933 | 0,930 | -0,003 ± 0,006 |
| LLMzSzL (ON) | 0,839 | 0,841 | +0,002 ± 0,008 |
| INCLUDE-pl (ON) | 0,777 | 0,774 | -0,004 ± 0,014 |

No se han publicado en la informacion disponible resultados de benchmarks frente a otros modelos (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 9,79 GB, por lo que se requiere al menos esa cantidad de memoria de GPU para descarga completa de capas, mas la memoria del contexto KV (que crece con los 32.768 tokens de contexto).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, encaja en GPU de 24 GB o superiores para descarga completa; el autor no especifica modelos concretos.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas con `-ngl 99`; en tarjetas con menos VRAM habria que descargar parcialmente capas a CPU, con la consiguiente perdida de rendimiento.
- Opciones de despliegue: llama.cpp (probado en la version b13579), mediante `llama-server`. El modelo base tambien se ha evaluado en vLLM en BF16, pero esta distribucion GGUF esta pensada para llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Synaps-PL-Small-9B-GGUF (Q8_0) | 9,2 B | 32.768 tokens (ejemplo) | Apache 2.0 | GGUF | Ajuste fino en polaco de Qwen3.5-9B |
| Synaps-PL-Small-9B (BF16) | 9,2 B | no disponible | Apache 2.0 | safetensors (inferido) | Modelo base del ajuste; referencia de calidad |
| Qwen3.5-9B | 9 B (aproximado) | no disponible | Apache 2.0 | no disponible | Modelo base original; multilingue generalista |

No se dispone de datos de rendimiento comparativo frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; como modelo de 9 B en generacion de texto, debe validarse en produccion.
- Limitaciones de contexto o idioma: solo polaco e ingles; el contexto de 32.768 tokens depende de la configuracion de llama-server y del consumo de memoria KV.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia.
- Caveats para produccion: el archivo GGUF solo contiene la parte textual (sin codificador de imagen ni cabeza MTP); la cuantizacion Q4_K_M no se publica por perdida de calidad en tareas empresariales e INCLUDE-pl; el autor recomienda el modo con razonamiento para codigo, JSON y herramientas; el modelo ha sido probado en llama.cpp b13579, por lo que versiones distintas pueden requerir verificacion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Synaptivo/Synaps-PL-Small-9B-GGUF
- Modelo base: https://huggingface.co/Synaptivo/Synaps-PL-Small-9B
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia: https://huggingface.co/Synaptivo/Synaps-PL-Small-9B-GGUF/blob/main/LICENSE
