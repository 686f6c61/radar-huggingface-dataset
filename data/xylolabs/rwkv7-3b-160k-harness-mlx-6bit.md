# Xylolabs/RWKV7-3B-160k-harness-MLX-6bit

## Resumen

`Xylolabs/RWKV7-3B-160k-harness-MLX-6bit` es una cuantizacion en 6 bits, en formato MLX, del modelo `rwkv-org/RWKV7-3B-160k-harness` (tambien conocido como RWKV-7 2.9B Agentic). Lo publica Xylolabs para su uso con la libreria `mlx-lm` de Apple, y ocupa 2,72 GB en el repositorio, frente a los aproximadamente 5,5 GiB que necesita la version BF16 del modelo base.

El modelo original es un RNN lineal de 2,9 mil millones de parametros (`RWKV7ForCausalLM`) construido sobre `rwkv7-g1m-2.9b`. Su rasgo diferencial es que mantiene una huella de memoria constante, sin cache KV, lo que permite inferencia rapida en contextos largos, junto con razonamiento controlable en cuatro niveles (`reasoning_effort`) y llamada a herramientas multi-turno en entornos agente.

Esta variante resulta relevante para desarrolladores que quieren ejecutar un modelo de razonamiento y uso de herramientas en hardware Apple Silicon con una perdida minima de calidad: segun la model card, la divergencia KL media respecto a BF16 es de 0,0011 y la coincidencia top-1 es del 98,4%, manteniendose estable hasta 64k tokens. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7, RNN lineal (`RWKV7ForCausalLM`), 32 capas |
| Parametros totales | 2,9 mil millones (modelo base); recuento de parametros del repo sin verificar |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 160k tokens (segun el nombre del modelo); calidad de cuantizacion verificada hasta 64k |
| Tipos de cuantizacion | 6 bits (MLX); el autor publica tambien versiones de 8 y 4 bits |
| Idiomas soportados | Ingles y chino (`en`, `zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX, safetensors; tamano del repo 2,72 GB |

Otros datos de arquitectura: `hidden_size=2560`, `num_heads=40`, `vocab_size=65536`.

## Arquitectura y entrenamiento

El modelo usa la arquitectura RWKV-7, un RNN lineal de estado con coste de memoria O(1) y sin cache KV, lo que lo diferencia de los transformers clasicos en inferencia de contexto largo. El modelo base `RWKV7-3B-160k-harness` se construye sobre `rwkv7-g1m-2.9b` y se ha ajustado para conversacion, razonamiento, programacion y uso de herramientas (harness agente).

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se documenta el sistema de plantilla de chat (`chat_template.jinja`) con cuatro niveles de esfuerzo de razonamiento (`off`, `low`, `medium`, `high`) mediante etiquetas think, compatibilidad con los harness agente `dsh` y `pi`, fusion automatica de mensajes consecutivos de usuario, soporte de marcadores de llamada y respuesta de herramienta, y preservacion del razonamiento entre turnos. El modelo tambien declara mejoras frente a la version 1.0, con una reduccion superior al 65% en errores de llamada a herramienta.

La cuantizacion a 6 bits realizada por Xylolabs se evaluo en `mlx-lm` sobre una H200 midiendo divergencia KL respecto a BF16.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con esfuerzo controlable (cuatro niveles: `off`, `low`, `medium`, `high`).
- Programacion: generacion y edicion de codigo, escritura de tests y correccion de errores (HumanEval pass@1 de 64,02% en modo `medium`).
- Matematicas: resolucion de problemas aritmeticos y algebraicos (GSM8K 78,06%, MATH-500 63,20% en modo `medium`).
- Llamada a funciones y herramientas (`function-calling`), con soporte de BFCL estatico, agentico con memoria y multi-turno.
- Comportamiento agente en harness reales (`pi` y `dsh`), incluyendo tareas de lectura de errores, escritura de pruebas, edicion y decisiones de no invocar herramientas.
- Multilingue limitado a ingles y chino.
- Contexto largo (hasta 160k tokens nominales) con memoria constante O(1) y sin cache KV.
- Modo de razonamiento visible mediante etiquetas think, configurable por nivel.

## Casos de uso

- Asistencia de programacion en local sobre Apple Silicon: con 2,72 GB en 6 bits, el modelo cabe en un Mac con memoria unificada y puede generar codigo o escribir tests sin conexion a servicios externos, manteniendo el razonamiento entre turnos.
- Agentes de edicion de codigo en flujos reproducibles: el modelo esta ajustado especificamente para harness como `pi` y `dsh`, con un 84,77% de tasa de exito `avg@32` en tareas de lectura de errores, escritura de tests, edicion y ausencia de herramienta, lo que lo hace adecuado para pipelines de CI/CD que requieren ejecutar tareas repetitivas con herramientas.
- Atencion al cliente multilingue (ingles y chino): el soporte de conversacion multi-turno y de contexto largo permite gestionar sesiones extensas sin crecer en memoria gracias a la huella O(1) del RNN.
- Procesamiento de documentos extensos: la ventana de 160k tokens (con calidad de cuantizacion verificada hasta 64k) permite resumir o responder preguntas sobre contratos, manuales o informes sin trocear el contenido.
- Razonamiento matematico asistido: con GSM8K y MATH-500 evaluados entre 62% y 78%, es util para tutoria o generacion de pasos intermedios en problemas de nivel escolar y universitario bajo, regulando el esfuerzo con `reasoning_effort`.
- Orquestacion de llamadas a API en agentes: el soporte de BFCL y de marcadores de herramienta permite integrar el modelo como planificador que decide que funcion invocar y con que parametros en aplicaciones de automatizacion.

## Benchmarks y rendimiento

La model card del modelo base reporta las siguientes evaluaciones con muestreo `temperature=0.8, top_p=0.95`. Las suites estaticas usan `avg@3` (media ± desviacion tipica) y los harness agente usan `avg@32` sobre 256 ejecuciones (8 tareas x 32 ejecuciones).

| Benchmark | `low` | `medium` |
|---|---:|---:|
| GSM8K | 76,27% ± 0,72% | 78,06% ± 1,07% |
| MATH-500 | 62,20% ± 1,31% | 63,20% ± 1,11% |
| HumanEval (pass@1) | 55,89% ± 2,54% | 64,02% ± 0,61% |
| BFCL-13 (estatico) | 70,92% ± 0,50% | 69,72% ± 0,80% |
| BFCL agentico (memoria) | 20,43% | no disponible |
| BFCL multi-turno | 6,75% | no disponible |
| `pi + dsh` global (`avg@32`) | 84,77% (217/256) | 84,38% (216/256) |
| `pi` (4 tareas) | 91,41% | 91,41% |
| `dsh` (4 tareas) | 78,12% | 77,34% |

Desglose del harness agente:

| Harness | Tarea | `low` | `medium` |
|---|---|---:|---:|
| `pi` | `t1_read_bug` | 100,0% (32/32) | 100,0% (32/32) |
| `pi` | `t2_write_test` | 84,4% (27/32) | 90,6% (29/32) |
| `pi` | `t3_edit_fix` | 81,2% (26/32) | 75,0% (24/32) |
| `pi` | `t4_no_tool` | 100,0% (32/32) | 100,0% (32/32) |
| `dsh` | `t1_read_bug` | 96,9% (31/32) | 96,9% (31/32) |
| `dsh` | `t2_write_test` | 56,2% (18/32) | 53,1% (17/32) |
| `dsh` | `t3_edit_fix` | 59,4% (19/32) | 62,5% (20/32) |
| `dsh` | `t4_no_tool` | 100,0% (32/32) | 96,9% (31/32) |

Metricas de cuantizacion del propio repo (divergencia KL respecto a BF16 en `mlx-lm`, H200, menor es mejor):

| Cuantizacion | Tamano | KL respuestas propias | KL WikiText-2 | KL held-out | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,25 GB | 0,0001 | 0,0002 | 0,0003 | 99,3% |
| Xylolabs MLX 6-bit | 2,72 GB | 0,0008 | 0,0013 | 0,0013 | 98,4% |
| Xylolabs MLX 4-bit | 2,06 GB | 0,0139 | 0,0257 | 0,0237 | 93,6% |

## Requisitos de hardware

- VRAM para inferencia: el repo ocupa 2,72 GB en 6 bits; el modelo base en BF16 requiere aproximadamente 5,5 GiB. La inferencia debe anadir el overhead del runtime MLX y del contexto activo.
- Diferencia clave: por ser un RNN lineal sin cache KV, la memoria de contexto no crece de forma proporcional a la longitud de la secuencia, lo que reduce los requisitos frente a un transformer del mismo tamano en contextos largos.
- GPU recomendadas: hardware Apple Silicon (series M) es el objetivo natural por el formato MLX; la model card cita una H200 para las mediciones de divergencia KL, aunque MLX se ejecuta en Apple Silicon.
- Cabe en hardware de consumo (portatiles Mac con memoria unificada de 8 GB o superior), segun el tamano del repositorio; no se especifican cifras oficiales de memoria unificada minima.
- Opciones de despliegue: `mlx-lm` es el runtime documentado; requiere `--trust-remote-code` para cargar el tokenizer de rwkv-org (`hf_rwkv_tokenizer.py`). No se documentan despliegues en vLLM, llama.cpp u Ollama para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| RWKV7-3B-160k-harness-MLX-6bit (este) | 2,9B | 160k (calidad verificada hasta 64k) | MLX 6 bits, 2,72 GB | Apache 2.0 | Cuantizacion para `mlx-lm`; KL 0,0011, top-1 98,4% |
| Xylolabs RWKV7-3B-160k-harness-MLX-8bit | 2,9B | 160k | MLX 8 bits, 3,25 GB | Apache 2.0 | KL 0,0003, top-1 99,3%; mayor fidelidad, mas tamano |
| Xylolabs RWKV7-3B-160k-harness-MLX-4bit | 2,9B | 160k | MLX 4 bits, 2,06 GB | Apache 2.0 | KL 0,0237, top-1 93,6%; menor tamano, mayor degradacion |
| `rwkv-org/RWKV7-3B-160k-harness` (BF16) | 2,9B | 160k | safetensors BF16, ~5,5 GiB | Apache 2.0 | Modelo base de referencia sin cuantizar |

No se dispone de datos comparativos frente a transformers de tamano equivalente en la informacion proporcionada.

## Limitaciones y advertencias

- El contexto nominal es de 160k tokens, pero la fidelidad de la cuantizacion solo se ha verificado de forma explicita hasta 64k tokens.
- Solo soporta ingles y chino; el rendimiento en otros idiomas, incluido el espanol, no esta documentado.
- Los resultados de BFCL en modo agentico con memoria (20,43%) y multi-turno (6,75%) son bajos en terminos absolutos, lo que limita su uso en agentes que requieran memoria persistente o conversaciones muy largas con herramientas.
- La tarea `t2_write_test` del harness `dsh` cae al 53-56%, mostrando debilidad en la escritura de tests dentro de determinados entornos agente.
- Como RNN, puede presentar riesgos de alucinacion y deriva en tareas que requieran recuperacion exacta de informacion dentro del contexto; no se documentan sesgos especificos.
- Requiere ejecutar con `--trust-remote-code`, lo que implica ejecutar codigo del tokenizer del modelo base; conviene revisar el fichero antes de desplegar en entornos sensibles.
- La cuantizacion en 6 bits anade una divergencia KL de 0,0011 respecto a BF16; para tareas de alta precision puede ser preferible la version de 8 bits.
- Licencia Apache 2.0, permisiva para uso comercial; no se documentan restricciones adicionales de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-6bit
- Modelo base: https://huggingface.co/rwkv-org/RWKV7-3B-160k-harness
- Version 8 bits: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-8bit
- Version 4 bits: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/rwkv7-3b-160k-harness-mlx-6bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-6bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-6bit/blob/main/LICENSE
