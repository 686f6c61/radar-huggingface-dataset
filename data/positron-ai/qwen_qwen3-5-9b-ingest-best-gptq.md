# positron-ai/Qwen_Qwen3.5-9B-ingest-best-gptq

## Resumen
`positron-ai/Qwen_Qwen3.5-9B-ingest-best-gptq` es una cuantizacion GPTQ de 4 bits del modelo Qwen/Qwen3.5-9B publicada por Positron AI el 20 de diciembre de 2026 (subida al repositorio el 25 de septiembre de 2026). El artefacto esta optimizado para el runtime propietario `tron` de Positron en infraestructura de servicio sobre FPGA, priorizando la fidelidad respecto al modelo original y la portabilidad al hardware FPGA sobre la portabilidad general en GPU.

El modelo base es un Qwen3.5 de 9B (identificado en los tags como `image-text-to-text`, con etiqueta de pipeline `text-generation`), lo que indica capacidad multimodal entre imagen y texto. La cuantizacion reduce los pesos a 4 bits con grupo de 64, cuantizacion simetrica y sin cuantizacion de activaciones, con 1.861 muestras de calibracion y longitud de secuencia de 8.192 tokens.

Su relevancia ahora radica en que la model card reporta una evaluacion de fidelidad frente al original en bf16 (KL media de 0,0282 nats/token y 94,7 % de acuerdo top-1) medida sobre el hardware objetivo; el repositorio ocupa 25,7 GB y acumula 170 descargas y 0 likes en Hugging Face. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformador multimodal Qwen3.5; tags `qwen3_5`, `image-text-to-text`) |
| Parametros totales | no disponible (recuento sin verificar; la informacion no detalla el numero exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4 bits, group size 64, simetrica, `desc_act: false`, `act_group_aware: true`, `static_groups: false`, damp 0,05, activaciones sin cuantizar |
| Idiomas soportados | no disponible (la evaluacion menciona prompts en ingles tecnico y cientifico, arabe, japones y espanol, pero no se publica una lista oficial de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`, backend GPTQ) |

## Arquitectura y entrenamiento
La informacion disponible describe el artefacto como una cuantizacion GPTQ del modelo Qwen/Qwen3.5-9B. No se detalla la arquitectura interna del modelo original (tipo de atencion, capas, innovaciones como atencion lineal o decodificacion especulativa), ni los datos de entrenamiento o precipitaciones de RLHF/DPO. Los tags sugieren capacidades multimodal de imagen a texto, coherentes con la familia Qwen3.5.

Los unicos detalles tecnicos disponibles corresponden al proceso de cuantizacion: se ejecuto con GPTQModel 7.12.2, transformers 5.12.1, torch 2.10.0 y CUDA 12.8; se partio de pretrained precision indicada como "n/a"; se calibro con el conjunto `calib-qwen-reasoning-multiturn-2048` (1.861 muestras renderizadas con la plantilla de chat y longitud de 8.192 tokens). La cuantizacion es de 4 bits con grupo de 64, simetrica, sin `desc_act` y con reordenamiento `act_group_aware`. La precision de activaciones no se cuantiza.

## Capacidades
- Generacion de texto conversacional, con plantilla de chat aplicada en la calibracion y etiqueta de pipeline `text-generation`.
- Procesamiento multimodal de imagen a texto, segun el tag `image-text-to-text` y la familia Qwen3.5 (aunque la model card no desarrolla los detalles).
- Razonamiento: el conjunto de calibracion tiene "reasoning" en el nombre, y la evaluacion cubre prompt de codigo, ingles tecnico/cientifico y conversacion multiturno.
- Soporte multilingue implicito: la evaluacion puntua prompts en ingles tecnico y cientifico, arabe, japones y espanol, sin publicar una lista oficial.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni otras capacidades especicias en la informacion disponible.

## Casos de uso
- Inferencia de baja latencia en infraestructura FPGA de Positron: es el escenario para el que se publica el artefacto, con el runtime `tron` y el camino "ingest-serving". Se usaria como sustituto cuantizado del original en despliegues Positron, donde la fidelidad respecto a bf16 (KL media 0,0282) es critica.
- Despliegue con restricciones de memoria: el formato GPTQ 4 bits reduce el ancho de pesos a 4 bits, lo que rebaja el footprint de memoria frente a bf16 (el repo pesa 25,7 GB, y la model card aclara que no infieras VRAM a partir del tamano de pesos).
- Generacion de codigo y asistencia en ingenieria: los prompts de evaluacion incluyen codigo, y la cuantizacion mantiene un 94,7 % de acuerdo top-1 con el modelo original, lo que permite tareas de generacion de codigo en entornos compatibles con `tron`.
- Servicio conversacional multiturno: la calibracion se hizo con datos de razonamiento multiturno con plantilla de chat y longitud de 8.192 tokens, lo que sugiere un uso en dialogos multiturno dentro de un contexto de al menos 8.192 tokens (no confirmado como longitud maxima oficial).
- Procesamiento de consultas multilingues: cobertura demostrada en arabe, japones y espanol, util para portales multilingues en infraestructura FPGA donde se prioriza la fidelidad al modelo original.
- Comparativas controladas de calidad en el runtime `tron`: el artefacto incluye metricas KL frente a bf16, por lo que sirve como referencia para medir el impacto de la cuantizacion en tareas concretas antes de liberar a produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente aporta metricas de fidelidad respecto al modelo original:

| Metrica | Valor |
|---|---|
| Divergencia KL media del original (nats/token, menor es mejor) | 0,0282 |
| Divergencia KL percentil 95 (media de valores por prompt) | 0,135 |
| Acuerdo top-1 con el original | 94,7 % |
| Prompts evaluados | 11 |
| Posiciones totales puntuadas | 11.000 |
| Fecha de medicion | 2026-12-08 |
| Hardware y runtime | FPGA de Positron con runtime `tron` |

La model card advierte que estas cifras describen el acuerdo con el modelo original, no la precision en una tarea, y que no deben compararse con KL medidas sobre otro texto o promediadas de otra forma.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada (la model card aclara que no se infiera del recuento de parametros).
- GPU recomendadas: no disponibles. El artefacto esta destinado a FPGA de Positron con el runtime `tron`.
- Compatibilidad con GPU consumer: no disponible; la model card indica que, para inferencia general en GPU, se compare con el modelo original y otros formatos cuantizados antes de desplegar.
- Opciones de despliegue: runtime `tron` de Positron (objetivo principal). No se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `positron-ai/Qwen_Qwen3.5-9B-ingest-best-gptq` | no disponible (9B en nombre, sin verificar) | no disponible | GPTQ 4 bits | Apache 2.0 | Hugging Face (170 descargas) |
| Qwen/Qwen3.5-9B (original) | no disponible | no disponible | bf16 | Apache 2.0 (enlace en la model card) | Hugging Face |
| Otros cuantizados de Qwen/Qwen3.5-9B | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (mencionados genericamente) |

No se dispone de datos suficientes para una comparativa numerica con modelos alternativos de la misma categoria.

## Limitaciones y advertencias
- Artefacto optimizado para el runtime `tron` sobre FPGA; para GPU de proposito general la model card recomienda comparar previamente con el original y con otros formatos cuantizados.
- No se publican resultados de tareas (benchmarks) ni datos de rendimiento; solo metricas de fidelidad frente al bf16 en el hardware objetivo, que dependen del texto evaluado.
- La lista oficial de idiomas no se publica; la cobertura multilingue solo se infiere de los 11 prompts de evaluacion.
- La precision de activaciones no se cuantiza, pero se desconoce el impacto en memoria y latencia fuera de FPGA.
- Riesgo de sesgos y de alucinacion: no documentado en la informacion disponible.
- Restricciones de licencia: Apache 2.0, pero la model card recuerda que "las restricciones de uso del modelo original continuan aplicandose".
- El recuento de parametros esta sin verificar; el tamano del repo (25,7 GB) no debe usarse para inferir tamano de pesos ni VRAM.
- No se documenta soporte de tool calling, agentes ni multimodalidad en detalle, por lo que no debe asumirse en produccion sin validacion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/positron-ai/Qwen_Qwen3.5-9B-ingest-best-gptq
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del original: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
