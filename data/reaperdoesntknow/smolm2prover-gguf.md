# reaperdoesntknow/SMOLM2Prover-GGUF

## Resumen

SMOLM2Prover-GGUF es la version cuantizada en formato GGUF de SMOLM2Prover, un ajuste fino (SFT) del modelo prithivMLmods/SmolLM2-CoT-360M orientado a generacion de demostraciones matematicas y razonamiento paso a paso (chain-of-thought). Lo publica el usuario reaperdoesntknow dentro de su portafolio de "Convergent Intelligence LLC: Research Division", y esta pensado para ejecutarse en entornos ligeros mediante llama.cpp y runtimes compatibles.

El modelo parte de la arquitectura LlamaForCausalLM con 361.821.120 parametros, 32 capas, dimension de embedding de 960 y atencion con GQA (15 cabezas de consulta y 5 de clave/valor), con una ventana de contexto de 8192 tokens. Se ha entrenado sobre el dataset AI-MO/NuminaMath-1.5 y esta etiquetado para tareas de prueba matematica, calculo y logica en ingles.

Su relevancia practica radica en el tamano: al estar disponible en GGUF F16 (692 MB) y Q4_K_M (258 MB), puede desplegarse en CPU o GPU de gama baja para experimentacion con razonamiento matematico, prototipado de pipelines de demostracion automatica y evaluacion de tecnicas de chain-of-thought en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only con GQA) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | F16 (sin cuantizar) y Q4_K_M (5.94 bits por peso) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo original en formato Transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo Llama con 32 capas, dimension de embedding de 960 y atencion con query grouping (GQA) de 15 cabezas de consulta y 5 de clave/valor. El contexto maximo es de 8192 tokens. Al tratarse de un ajuste fino del base prithivMLmods/SmolLM2-CoT-360M, hereda la arquitectura y el preentrenamiento de la familia SmolLM2 de 360M parametros.

El ajuste se realizo mediante SFT (supervised fine-tuning) con TRL sobre el dataset AI-MO/NuminaMath-1.5, un corpus orientado a problemas matematicos con soluciones razonadas. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor enmarca el modelo dentro de su marco teorico "Discrepancy Calculus" (DISC), una aproximacion medida-teorica al analisis de discrepancias entre comportamiento esperado y observado durante el entrenamiento, aunque no se aportan detalles cuantitativos del proceso de entrenamiento en la ficha.

## Capacidades

- Generacion de texto en ingles con enfasis en razonamiento paso a paso (chain-of-thought).
- Resolucion de problemas matematicos, con especial atencion a calculo, logica y demostraciones.
- Generacion de demostraciones formales y explicaciones intermedias (el modelo esta etiquetado como "proof" y "cot").
- Conversacion multi-turno (etiqueta "conversational").
- Razonamiento multi-paso dentro de la ventana de 8192 tokens.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo thinking explicito con etiquetas think.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.

## Casos de uso

- Asistente de resolucion de problemas matematicos en entornos educativos: el modelo puede generar explicaciones paso a paso de ejercicios de calculo y logica, aprovechando su entrenamiento en chain-of-thought sobre NuminaMath-1.5 y su contexto de 8192 tokens para problemas de varias fases.
- Prototipado de pipelines de demostracion automatica: al estar en GGUF Q4_K_M (258 MB), puede integrarse en scripts de llama.cpp para generar borradores de demostraciones que luego se validan con un sistema formal.
- Evaluacion de tecnicas de razonamiento en modelos pequenos: util como baseline ligero para comparar estrategias de prompting, cuantizacion o destilacion en tareas de razonamiento matematico.
- Inferencia en CPU o dispositivos de borde: su tamano reducido permite ejecutar generacion de texto en portatiles sin GPU dedicada mediante llama.cpp u Ollama, para tareas de razonamiento acotadas.
- Generacion de datos sinteticos de razonamiento: puede producir cadenas de razonamiento matematico que sirvan como material de entrenamiento o evaluacion para modelos mayores.
- Educacion y tutoria interactiva en ingles: conversaciones multi-turno para explicar conceptos de calculo y logica, con la advertencia de que la precision debe verificarse por el riesgo de alucinacion.
- Integracion en flujos de CI para comprobaciones ligeras de razonamiento: al ser un modelo de 360M, puede ejecutarse en runners sin GPU para validar que prompts y plantillas de razonamiento funcionan antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en F16 y unos 0,26 GB en Q4_K_M (mas overhead de contexto KV cache, que crece con la longitud de secuencia hasta 8192 tokens).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100, aunque estas ultimas estan sobredimensionadas para 360M parametros.
- Cabe en GPU consumer y tambien en CPU: es ejecutable en portatiles sin GPU dedicada con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (mediante Modelfile), LM Studio, y runtimes compatibles con GGUF. El modelo original en formato Transformers puede cargarse con la libreria transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (360M parametros) se espera una generacion rapida en GPU consumer y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SMOLM2Prover-GGUF | 361,8M | 8192 | Apache 2.0 | GGUF | Finetune de SmolLM2-CoT-360M sobre NuminaMath-1.5 |
| prithivMLmods/SmolLM2-CoT-360M | ~360M | no disponible en la informacion | no disponible en la informacion | Transformers | Modelo base del que deriva este finetune |
| SmolLM2-360M (HuggingFaceTB) | ~360M | no disponible en la informacion | no disponible en la informacion | Transformers/GGUF | Modelo original de la familia SmolLM2; no es un finetune de razonamiento |

No se dispone de datos de rendimiento comparativo en benchmarks para estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion elevado en un modelo de 360M parametros, especialmente en demostraciones matematicas largas; las salidas deben verificarse.
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre un dataset matematico en ingles, el sesgo linguistico y de dominio es evidente.
- Limitacion de idioma: solo ingles; no hay soporte documentado de castellano ni de otros idiomas.
- Ventana de contexto de 8192 tokens: problemas o demostraciones mas largas requieren truncado o fragmentacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card remite a "same as the original model" para la licencia del modelo base, por lo que conviene verificar la licencia efectiva del base prithivMLmods/SmolLM2-CoT-360M antes de uso comercial.
- El autor enmarca el modelo en un marco teorico propio (Discrepancy Calculus) sin validacion externa documentada; no hay benchmarks publicados que respalden las afirmaciones de calidad.
- La cuantizacion Q4_K_M introduce perdida de precision; para tareas de razonamiento sensible conviene evaluar F16 frente a Q4_K_M.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en flujos automatizados complejos.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/reaperdoesntknow/SMOLM2Prover-GGUF
- Modelo original (Transformers): https://huggingface.co/reaperdoesntknow/SMOLM2Prover
- Modelo base: https://huggingface.co/prithivMLmods/SmolLM2-CoT-360M
- Dataset de entrenamiento: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Portafolio del autor: https://huggingface.co/reaperdoesntknow
- Documento Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Documento Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Documento Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
