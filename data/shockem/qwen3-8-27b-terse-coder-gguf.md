# Shockem/Qwen3.8-27b-Terse-Coder-GGUF

## Resumen

Qwen3.8-27b-Terse-Coder-GGUF es la distribucion en formato GGUF del fine-tune Qwen3.8-27b-Terse-Coder, publicado por el usuario Shockem. Se trata de un ajuste fino de Qwen/Qwen3.8-27B orientado a tareas de programacion, cuyo objetivo es reducir aproximadamente a una decima parte el numero de tokens de cadena de razonamiento en tareas de codigo manteniendo la correccion de las respuestas.

El modelo conserva la arquitectura del Qwen3.8-27B base (27.320.697.856 parametros) e incorpora una capa de borrador MTP (multi-token prediction) en los pesos GGUF, aunque llama.cpp no la utiliza. El repositorio ofrece cuantizaciones Q4_K_M, Q5_K_M, Q6_K y Q8_0, ademas de dos proyectores de vision (mmproj en f16 y Q8_0), lo que indica soporte multimodal de imagenes.

Su relevancia actual radica en el ahorro de tokens de razonamiento en flujos agenticos de programacion: segun el autor, el modelo mantiene la precision en benchmarks de codigo y matematicas (HE+ 91.5, MBPP+ 79.4, GSM8K 98.5, GPQA 79.8 en vLLM) mientras reduce el consumo de tokens, lo que abarata y acelera el despliegue en produccion. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8; capa MTP de prediccion multi-token incluida en los pesos) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explicita; el ejemplo de servidor usa -c 32768 y se menciona un suelo de sesion de 49152 tokens para agentes |
| Tipos de cuantizacion | Q4_K_M (~16,8 GB), Q5_K_M (~19,5 GB), Q6_K (~22,4 GB), Q8_0 (~29,0 GB); proyectores de vision mmproj-f16 (~0,9 GB) y mmproj-Q8_0 (~0,6 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 135,2 GB en total) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3.8-27B realizado por Shockem (denominado "round 8, final"), con un ajuste orientado a reducir el razonamiento superfluo en tareas de codigo. Segun la model card, el fine-tune logra aproximadamente 1/10 de los tokens de cadena de razonamiento en tareas de codigo respecto al modelo base, preservando la correccion. Los pesos completos en fp16 se publican en Shockem/Qwen3.8-27b-Terse-Coder, el adaptador LoRA de la linea de entrenamiento en Shockem/Qwen3.8-27b-Terse-Coder-LoRA y una build para vLLM en Shockem/Qwen3.8-27b-Terse-Coder-NVFP4.

La arquitectura subyacente es la de Qwen3.8-27B, con una capa de borrador MTP (multi-token prediction) presente en los GGUF como tensores `blk.N.nextn.*`; llama.cpp los ignora (emitiendo avisos) y la decodificacion especulativa es una caracteristica del lado de vLLM. El modelo incorpora un proyector de vision (mmproj) para entrada de imagenes. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO.

Un elemento tecnico destacable es el chat template: se recomienda usar Shockem/froggeric-terse-coder (basado en froggeric/Qwen-Fixed-Chat-Templates, incluido en el repo como `chat_template.jinja`), que incorpora reglas anti-rumiacion para tool calling con las que se evaluo el modelo; servirlo sin esa plantilla altera el comportamiento agentico.

## Capacidades

- Generacion de codigo y tareas de programacion, con razonamiento reducido (aproximadamente 1/10 de tokens de cadena de razonamiento frente al base).
- Razonamiento de multiples pasos con modo de pensamiento: el texto de razonamiento llega en el campo `reasoning_content` (un turno con `content` vacio y `reasoning_content` no vacio es normal).
- Escalado de deliberacion mediante `reasoning_effort`: el modelo aumenta el razonamiento en problemas dificiles (mediana de ~900 tokens de razonamiento en GPQA).
- Tool calling / function calling, con reglas anti-rumiacion en la plantilla de chat recomendada; el autor reporta cero bucles de llamadas a herramientas en las trayectorias medidas.
- Capacidades agenticas multi-paso, evaluadas en Terminal-Bench 4.0.
- Vision: soporte de entrada de imagenes mediante los proyectores mmproj (f16 o Q8_0).
- Matematicas y razonamiento cientifico (GSM8K 98.5, GPQA 79.8 segun el repo fuente).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD o asistentes de IDE para generar y revisar codigo, reduciendo el coste de tokens de razonamiento gracias a su ajuste "terse" (aproximadamente 1/10 de los tokens de cadena de razonamiento del base).
- Agentes de terminal y automatizacion de tareas: evaluado en Terminal-Bench 4.0, es adecuado para agentes que ejecutan comandos y editan archivos, siempre que se sirva con la plantilla de chat incluida y se gestione el contexto (mantener ~3 resultados de herramientas recientes y limitar blobs antiguos a ~4k caracteres).
- Asistente de programacion con entrada visual: gracias a los proyectores mmproj, puede analizar capturas de pantalla, diagramas o errores mostrados en imagen junto con el codigo.
- Razonamiento tecnico y resolucion de problemas dificiles: con `reasoning_effort` elevado, el modelo escala la deliberacion en problemas complejos (GPQA, matematicas), siendo util en tareas de diagnostico y analisis.
- Atencion al cliente tecnica en codigo: puede gestionar conversaciones multi-turno con contexto largo (el ejemplo de servidor usa 32768 tokens y se menciona un suelo de 49152 para agentes), respondiendo con razonamiento breve.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (~16,8 GB) permiten ejecutarlo en configuraciones de doble GPU consumer (el autor reporta ~22 tok/s en 2x RTX 5060 Ti) para desarrollo y pruebas sin depender de la nube.
- Evaluacion y prototipado rapido de agentes: al estar en GGUF y ser compatible con llama.cpp, permite probar flujos agenticos en local antes de pasar a un despliegue vLLM con decodificacion especulativa MTP.

## Benchmarks y rendimiento

Resultados reportados en el repositorio fuente (mediciones en vLLM; el GGUF Q4_K_M solo se verifico con una prueba de humo):

| Benchmark | Resultado |
|---|---|
| HE+ | 91.5 |
| MBPP+ | 79.4 |
| GSM8K | 98.5 |
| GPQA | 79.8 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. El autor advierte que la calidad del GGUF Q4_K_M debe validarse en el hardware propio antes de confiar en el.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q4_K_M ~16,8 GB, Q5_K_M ~19,5 GB, Q6_K ~22,4 GB, Q8_0 ~29,0 GB; sumar ~0,6-0,9 GB si se usa el proyector de vision.
- GPU recomendadas: no se especifican modelos concretos; el autor reporta ~22 tok/s en 2x RTX 5060 Ti con Q4_K_M.
- Cabe en GPU consumer: si, en configuraciones de doble GPU consumer para Q4_K_M; las cuantizaciones mayores requieren mas VRAM.
- Opciones de despliegue: llama.cpp (llama-server, con `-ngl 99 -c 32768` y `--mmproj` para vision), vLLM (donde la decodificacion especulativa MTP esta disponible), y build NVFP4 para vLLM en Shockem/Qwen3.8-27b-Terse-Coder-NVFP4.
- Latencia y throughput: ~22 tok/s en 2x RTX 5060 Ti con Q4_K_M (prueba de humo del autor); sin datos adicionales.
- Notas de servido: dejar que el servidor gestione el muestreo (temp 0.6 / top_k 20 / top_p 0.95 / repetition_penalty 1.05); no enviar `min_p` (vLLM lo rechaza con decodificacion especulativa MTP); max_tokens por turno de 4-8k es generoso (respuestas rutinarias de 25-150 tokens, pensamiento mediano ~38 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27b-Terse-Coder-GGUF (este) | 27,3B | No disponible (~32k en ejemplo) | HE+ 91.5 / MBPP+ 79.4 / GSM8K 98.5 / GPQA 79.8 (vLLM) | Apache 2.0 | GGUF |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | No disponible en la informacion | Apache 2.0 | No disponible |
| Shockem/Qwen3.8-27b-Terse-Coder (fp16) | 27,3B | No disponible | Mismos resultados de referencia (vLLM) | Apache 2.0 | safetensors (inferido) |
| Shockem/Qwen3.8-27b-Terse-Coder-NVFP4 | 27,3B | No disponible | No disponible | Apache 2.0 | NVFP4 para vLLM |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparativa de rendimiento se limita a los resultados del modelo fuente.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se documenta; como modelo de codigo, requiere validacion de las salidas generadas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto oficial ni los idiomas soportados; el autor recomienda gestionar el contexto en agentes (mantener ~3 resultados de herramientas recientes, limitar blobs antiguos a ~4k caracteres) porque el historial sin acotar puede alcanzar ~270k+ tokens de entrada por tarea.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion; misma licencia que el modelo base (© Qwen Team, Alibaba Cloud).
- Caveats para produccion: es imprescindible usar la plantilla de chat incluida (Shockem/froggeric-terse-coder) o el comportamiento agentico cambia (modo de fallo "repite pasos ya hechos"); la capa MTP del GGUF no se usa en llama.cpp y genera avisos; la calidad del GGUF Q4_K_M solo se verifico con una prueba de humo, por lo que debe validarse en el hardware propio; no enviar `min_p` en vLLM con decodificacion especulativa MTP.
- El modelo es un fine-tune de terceros (Shockem), no oficial de Qwen; la procedencia y el linaje se documentan en los repos enlazados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-GGUF
- Modelo fuente fp16: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder
- Build NVFP4 para vLLM: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-NVFP4
- Adaptador LoRA: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Plantilla de chat recomendada: https://huggingface.co/Shockem/froggeric-terse-coder
- Plantillas de chat Qwen corregidas: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
