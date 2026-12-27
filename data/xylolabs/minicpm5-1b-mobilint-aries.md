# Xylolabs/MiniCPM5-1B-Mobilint-ARIES

## Resumen

MiniCPM5-1B-Mobilint-ARIES es un paquete cuantizado y empaquetado del modelo openbmb/MiniCPM5-1B (commit `ac83f813ba`) en formato `.mxqpack`, preparado para ejecutarse sobre la NPU Mobilint ARIES (MLA100). Lo publica Xylolabs con su cadena de herramientas `aries-open-compiler`, `aries-open-runtime` y `aries-open-driver`, y esta pensado para despliegue local en hardware de aceleracion dedicada.

El modelo base MiniCPM5-1B es un transformer denso de 1.000 millones de parametros, desarrollado por OpenBMB, disenado para ejecucion on-device y escenarios con recursos limitados. El paquete de Xylolabs aplica cuantizacion W8A16 con esquema Global8 (8 nucleos de prefill en lote con `M=64`), reduciendo el peso a 1,31 GB en disco y 857 MiB de DRAM en la NPU.

Su relevancia radica en trasladar un modelo de 1B a un NPU de bajo consumo con perdida de calidad medida y cuantificada (KL 0,0029 en WikiText-2 y 0,0044 en chat), y con throughput reportado de 51,94 tok/s y TTFT de 79 ms a 128 tokens de entrada. La ficha siguiente documenta lo que es, lo que se ha medido y sus limitaciones para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base MiniCPM5-1B) |
| Parametros totales | 1B (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16 (Global8), empaquetado en `.mxqpack` |
| Idiomas soportados | Ingles (`en`), chino (`zh`), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (bundle para runtime `aries-rt`) |
| Tamano del repositorio | 1,3 GB |
| Tamano del paquete | 1,31 GB en disco; 857 MiB de DRAM en NPU |
| Backend de ejecucion | `aries-rt` >= v0.1.5 + `aries-open-driver` (`/dev/aries0`) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-1B es un transformer denso de 1B parametros. La model card original indica que fue entrenado y posteriormente ajustado con RL y OPD (on-policy distillation); el repositorio openbmB publica variantes separadas: checkpoint base (pre-entrenamiento), SFT-only (antes de RL/OPD) y la version final BF16. El modelo soporta un modo de razonamiento hibrido mediante plantilla de chat con etiquetas think, activable con el parametro `enable_thinking`.

El paquete de Xylolabs no modifica la arquitectura: aplica cuantizacion W8A16 sobre los pesos y activaciones y empaqueta el resultado con el compilador `aries-open-compiler` para el runtime `aries-open-runtime` sobre la NPU MLA100. Las mediciones reportadas comparan contra el modelo FP32 en Hugging Face: KL 0,0029 con 94,53% de top-1 en WikiText-2 (256 tokens) y KL 0,0044 con 96,09% de top-1 en prompts de chat EN+KO. El esquema `Global8` agrupa 8 nucleos y usa prefill en lote con `M=64`.

## Capacidades

- Generacion de texto y razonamiento hibrido con etiquetas think activables por `enable_thinking`.
- Uso de herramientas y function calling, destacado por la model card original como punto fuerte en modelos de su clase.
- Razonamiento de varios pasos y uso como agente local.
- Generacion de codigo y resolucion de tareas de razonamiento dificiles.
- Multilingue con soporte principal de ingles y chino, ademas de otras lenguas (se reporta correccion de tokenizacion para thai, hindi y similares a partir de `aries-rt` v0.1.5).
- Ejecucion en NPU con modo conversacional (`--chat`) en `aries-rt`.

## Casos de uso

- Asistente conversacional embebido en NPU: el paquete permite ejecutar un LLM de 1B sobre MLA100 con TTFT de 79 ms a 128 tokens, adecuado para dispositivos con presupuesto de memoria de 857 MiB de DRAM en NPU.
- Agente local con function calling: el modelo base destaca en uso de herramientas dentro de la clase 1B, por lo que puede emplearse en pipelines locales de automatizacion con un bucle de razonamiento y llamada a APIs internas.
- Generacion de codigo en herramienta de escritorio: el modelo base se reporta con buen rendimiento en generacion de codigo respecto a modelos del mismo tamano, adecuado para autocompletado y asistencia en editores.
- Razonamiento multi-paso en edge: el modo think permite cambiar entre respuesta rapida y razonamiento deliberado en el mismo checkpoint, util para clasificacion compleja o resolucion de problemas en local sin red.
- Despliegue en produccion sobre hardware dedicado: integrable via `aries-rt` y `/dev/aries0`, con driver y runtime open source y calidad medida frente a FP32.
- Chat multilingue EN/ZH: soporta ingles y chino con tokenizacion corregida para otras escrituras a partir de v0.1.5, util para asistentes bilingues en dispositivo.
- Fine-tuning downstream del modelo base: la licencia Apache 2.0 permite derivar versiones propias del checkpoint openbmb/MiniCPM5-1B y reempaquetarlas para la MLA100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. Si se reportan metricas de fidelidad de cuantizacion y rendimiento de inferencia en la propia model card:

| Metrica | Valor |
|---|---|
| Precisión | W8A16 Global8 |
| Tamano en disco | 1,31 GB |
| DRAM NPU | 857 MiB |
| WikiText-2 (256 tokens) KL | 0,0029 |
| WikiText-2 top-1 | 94,53% |
| Chat EN+KO KL | 0,0044 |
| Chat EN+KO top-1 | 96,09% |
| Throughput | 51,94 tok/s |
| TTFT a 128 tokens | 79 ms |
| Plataforma medida | Mobilint MLA100, PCIe 4.0 x8, fw 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS |
| Modo de decodificacion | Greedy |

## Requisitos de hardware

- NPU requerida: Mobilint MLA100 sobre `/dev/aries0`; el paquete no esta pensado para otra plataforma.
- DRAM en NPU: 857 MiB segun medicion del autor.
- Host de referencia: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, PCIe 4.0 x8, firmware 1.2.8.
- Software: `aries-rt` v0.1.5 o superior y `aries-open-driver` (repositorio `aries-open-runtime`).
- Carga del paquete: `hf download Xylolabs/MiniCPM5-1B-Mobilint-ARIES` y ejecucion con `aries-rt pack-llm` en modo `--chat`.
- No se reporta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este bundle `.mxqpack`; para esas plataformas la model card base remite a MiniCPM5-1B-GGUF y MiniCPM5-1B-MLX.
- Latencia medida: 79 ms de TTFT a 128 tokens y 51,94 tok/s en decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-1B-Mobilint-ARIES | 1B | no disponible | `.mxqpack` | Apache 2.0 | NPU MLA100 |
| openbmb/MiniCPM5-1B | 1B | no disponible | BF16 | Apache 2.0 | GPU/CPU |
| openbmb/MiniCPM5-1B-GGUF | 1B | no disponible | GGUF | Apache 2.0 | llama.cpp, Ollama, LM Studio |
| openbmb/MiniCPM5-1B-MLX | 1B | no disponible | MLX 4bit | Apache 2.0 | Apple Silicon |

Los tres ultimos son variantes del mismo modelo base publicadas por OpenBMB. No se dispone de datos de benchmarks comparativos frente a modelos de terceros en la informacion disponible.

## Limitaciones y advertencias

- Dependencia de hardware: solo ejecuta sobre NPU Mobilint ARIES (MLA100) con driver y runtime especificos; no es portable a GPUs convencionales en su formato `.mxqpack`.
- `aries-rt` anterior a v0.1.5 tokeniza incorrectamente tailandes, hindi y escrituras similares; se exige v0.1.5 o superior.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Mobilint, Inc.; los nombres Mobilint y ARIES son marcas de Mobilint.
- Perdida de calidad por cuantizacion medida en KL 0,0029 (WikiText-2) y 0,0044 (chat), con top-1 de 94,53% y 96,09%; el modelo cuantizado no es identico al FP32.
- No se publican datos de sesgos ni evaluaciones de seguridad en la informacion disponible.
- Riesgo de alucinacion inherente a modelos de 1B; el modo think activa razonamiento adicional pero no elimina este riesgo.
- La longitud de contexto no se especifica en la informacion proporcionada; conviene verificarla en la model card del modelo base antes de disenar flujos multi-turno largos.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero se debe conservar el aviso de licencia y la atribucion contenida en NOTICE.
- Los numeros de rendimiento proceden de una unica configuracion (Ryzen 5 9600X, Ubuntu 26.04.1, firmware 1.2.8) y pueden variar en otros entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-Mobilint-ARIES
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Repositorio del compilador: https://github.com/XylolabsInc/aries-open-compiler
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Informe tecnico MiniCPM: https://arxiv.org/pdf/2506.07900
- Wiki MiniCPM: https://openbmb.cn/docs/
- Repositorio OpenBMB/MiniCPM: https://github.com/OpenBMB/MiniCPM
- Dataset UltraData: https://ultradata.openbmb.cn/
- MiniCPM Desk Pet: https://github.com/OpenBMB/MiniCPM-Desk-Pet
- Demo en linea: https://huggingface.co/spaces/openbmb/MiniCPM5-1B-Demo
- Variantes del modelo base: https://huggingface.co/openbmb/MiniCPM5-1B-GGUF y https://huggingface.co/openbmb/MiniCPM5-1B-MLX
