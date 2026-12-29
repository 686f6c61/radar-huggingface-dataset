# nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4 es la version cuantizada en NVFP4 del modelo de lenguaje Dory2.0-4B de NVIDIA Labs, un modelo de 4B parametros construido sobre una arquitectura hibrida de Gated DeltaProduct (GDP) y atencion, con recurrencia latente elastica. Su rasgo diferencial es que un bloque compartido de 24 capas se aplica repetidamente (de 1 a 4 veces, o "loops") durante la inferencia: asi se incrementa el computo por token sin anadir parametros, y el numero de loops se puede ajustar por peticion para equilibrar precision y coste con un unico checkpoint.

El modelo esta pensado para razonamiento general con huella reducida, con ventana de contexto de hasta 256K tokens y soporte exclusivo de ingles. La version NVFP4 emplea pesos NVFP4 y MXFP8 mezclados por matriz con activaciones en BF16, lo que reduce el peso del repositorio a 3,5 GB. Su relevancia actual radica en que combina varias tecnicas poco habituales: computo elasti­co por inferencia, decodificacion autoespeculativa (el mismo checkpoint genera borradores con 1 loop y los verifica con mas loops) y cache KV solo del ultimo loop, que mantiene la memoria de atencion en el tamano de un solo loop.

Publicado en diciembre de 2026 bajo licencia OpenMDW-1.1, esta disponible en formatos BF16, NVFP4 y GGUF, y es utilizable tanto en ambito comercial como no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped hybrid gated delta product (GDP) + atencion, con recurrencia latente elastica |
| Parametros totales | 4B (3.055.869.248 segun metadatos del Hub) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 en pesos (mixto por matriz), activaciones BF16; version GGUF y BF16 tambien disponibles |
| Idiomas soportados | Ingles |
| Licencia | OpenMDW-1.1 (openmdw.ai/license/1-1/) |
| Formato de pesos | safetensors (version NVFP4); GGUF y BF16 en otros repos de la familia |

## Arquitectura y entrenamiento

Dory2.0 sigue una arquitectura de transformer modificada con un bloque de entrada de 14 capas, un bloque compartido de 24 capas que se ejecuta k veces (k de 1 a 4, configurable por peticion), un bloque de salida de 14 capas y la cabeza LM. Cada iteracion del bloque compartido suma de vuelta la salida del bloque de entrada (h_in) y recibe una condicion de loop (c_i) que codifica su posicion y el presupuesto de loops. La mezcla de capas GDP y atencion sigue el patron de los modelos hibridos de estado recurrente.

El entrenamiento combina los datasets nvidia/nemotron-pre-training-datasets y nvidia/nemotron-post-training-v3. La innovacion central, "Elastic Latent Recurrence", permite que un mismo modelo sirva para distintos presupuestos de computo sin reentrenar: en evaluaciones de NVIDIA, pasar de 1 a 4 loops sube AIME25 de 74,8 a 94,6 y SWE-bench Verified de 47,1 a 65,5, mientras reduce el numero de tokens generados al concentrar el computo extra en razonamiento latente. El modelo tambien soporta cache KV del ultimo loop y decodificacion autoespeculativa sin modelo borrador separado. Las fechas de corte de los datos de pre y postentrenamiento estan marcadas como "TODO" en la model card, por lo que no estan disponibles.

## Capacidades

- Generacion de texto en ingles con razonamiento multi-paso.
- Razonamiento matematico y de competicion (AIME25, AIME26, IMO-AnswerBench).
- Resolucion de tareas de ingenieria de software (SWE-bench Verified) y uso de herramientas en escenarios de agentes (τ³-Banking).
- Razonamiento de contexto largo (AA-LCR) gracias a su ventana de 256K tokens.
- Computo elastico por peticion: ajustar el numero de loops (1-4) segun latencia o presupuesto.
- Decodificacion autoespeculativa para acelerar la generacion.
- Modo conversacional y compatible con endpoints (tag endpoints_compatible).
- Sin capacidades multimodales (vision o audio) documentadas: no disponible.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con hasta 256K tokens de contexto, con el loop count ajustado segun la complejidad de la consulta para contener el coste.
- Agentes financieros o de banca: el modelo obtiene buenos resultados en τ³-Banking y soporta razonamiento multi-paso, adecuado para operaciones encadenadas con herramientas.
- Generacion y revision de codigo en CI/CD: el rendimiento en SWE-bench Verified (65,5 a 4 loops) y su pequeno tamano permiten integrarlo en pipelines con presupuesto GPU limitado.
- Razonamiento matematico asistido: AIME25/AIME26/IMO-AnswerBench son puntos fuertes; util para tutoria o verificacion de soluciones via API.
- Analisis de documentos largos: la ventana de 256K tokens permite resumir o responder preguntas sobre informes extensos sin chunking agresivo.
- Despliegue en edge o GPU de consumo: con 3,5 GB de pesos en NVFP4, cabe en tarjetas consumer y sirve como asistente local en ingles.
- Servicio multiusuario con presupuesto variable: ajustar loops por peticion y activar la cache KV del ultimo loop mantiene la memoria de atencion constante mientras se escala la precision.

## Benchmarks y rendimiento

Resultados publicados en la model card (categoria, benchmark, Dory2.0-4B con K=1 y K=4). Solo estan disponibles los valores destacados en el texto para AIME25 y SWE-bench Verified; el resto de la tabla de la model card no se ha podido extraer completa.

| Benchmark | Dory2.0-4B (K=1) | Dory2.0-4B (K=4) | Comparativa |
|---|---|---|---|
| AIME25 | 74,8 | 94,6 | Mejor que Qwen3.5 4B/9B, Gemma4 12B/26B-A4B y Qwen3.6 35B-A3B segun NVIDIA |
| SWE-bench Verified | 47,1 | 65,5 | Mejor que los modelos comparados segun NVIDIA |
| AIME26 | no disponible | no disponible | Dory2.0-4B con 4 loops obtiene la puntuacion mas alta del grupo comparado |
| IMO-AnswerBench | no disponible | no disponible | Dory2.0-4B con 4 loops obtiene la puntuacion mas alta del grupo comparado |
| τ³-Banking | no disponible | no disponible | Dory2.0-4B con 4 loops obtiene la puntuacion mas alta del grupo comparado |
| AA-LCR | no disponible | no disponible | Dory2.0-4B con 4 loops obtiene la puntuacion mas alta del grupo comparado |

## Requisitos de hardware

- VRAM estimada: alrededor de 3,5 GB solo para pesos en NVFP4; sumar cache KV y activaciones. Con la cache KV del ultimo loop, la memoria de atencion se mantiene en el tamano de un solo loop aunque se usen 4 loops.
- Cabe en GPU de consumo: si, en tarjetas con soporte NVFP4 (familia Blackwell); en generaciones anteriores habria que recurrir a la version GGUF o BF16.
- GPU recomendadas: Blackwell (RTX 50xx, B200) para NVFP4 nativo; A100/H100 para las versiones BF16/GGUF.
- Despliegue: transformers (libreria declarada), formato GGUF para llama.cpp/Ollama; vLLM y TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles; el coste por token crece con el numero de loops, aunque NVIDIA reporta menor coste por tarea resuelta a 2 loops frente a 1 en la mayoria de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento relativo |
|---|---|---|---|---|---|
| Dory2.0-4B | 4B | 256K | OpenMDW-1.1 | NVFP4, BF16, GGUF | Mejor en AIME25/26, SWE-bench, τ³-Banking, AA-LCR a K=4 segun NVIDIA |
| Qwen3.5 4B | 4B | no disponible | no disponible | no disponible | Superado por Dory2.0-4B en los benchmarks citados |
| Qwen3.5 9B | 9B | no disponible | no disponible | no disponible | Superado por Dory2.0-4B en los benchmarks citados |
| Gemma4 26B-A4B | 26B (MoE, 4B activos) | no disponible | no disponible | no disponible | Superado por Dory2.0-4B en los benchmarks citados |
| Qwen3.6 35B-A3B | 35B (MoE, 3B activos) | no disponible | no disponible | no disponible | Superado por Dory2.0-4B en los benchmarks citados |

## Limitaciones y advertencias

- Solo ingles: no ofrece capacidades multilingues documentadas.
- Riesgo de alucinacion no evaluado en la informacion disponible; a 4 loops el modelo razona mas pero el error puede persistir en tareas abiertas.
- El computo por token aumenta con el numero de loops; sin activar la cache KV del ultimo loop, la memoria puede crecer.
- NVFP4 exige hardware compatible; en GPUs anteriores hay que usar BF16 o GGUF, con mayor consumo de memoria.
- La licencia OpenMDW-1.1 es "other" y requiere revisar sus terminos (openmdw.ai/license/1-1/); la model card indica uso comercial y no comercial permitido, pero no es una licencia open source estandar.
- Fechas de corte de datos marcadas como "TODO"; no se puede verificar la frescura de los datos de entrenamiento.
- Los benchmarks comparados provienen del propio fabricante; no hay evaluaciones independientes en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4
- Version BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Paper (arXiv:2610.12582): https://arxiv.org/abs/2610.12582
- Blog de NVIDIA Labs: https://research.nvidia.com/labs/nemotron/dory2.0/
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/ y https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Pagina de desarrollo Nemotron: https://developer.nvidia.com/nemotron
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Datasets citados: https://huggingface.co/datasets/nvidia/nemotron-pre-training-datasets y https://huggingface.co/datasets/nvidia/nemotron-post-training-v3
- Web oficial NVIDIA (enlaces de la busqueda web): https://www.nvidia.com/ y https://www.nvidia.com/fr-fr/drivers/
