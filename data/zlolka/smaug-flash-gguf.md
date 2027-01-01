# Zlolka/Smaug-Flash-GGUF

## Resumen

Smaug-Flash-GGUF es la conversion a formato GGUF de Smaug-Flash, un ajuste fino (finetune) orientado a programacion agentica desarrollado por Abacus.AI sobre el modelo base DeepSeek-V4-Flash-0731. La conversion la firma el usuario Zlolka y emplea `convert_hf_to_gguf.py` de llama.cpp (commit 2342220a6) con `--outtype auto`, lo que la hace consumible directamente por llama.cpp y otros runtimes compatibles con GGUF. El modelo original tiene 284.334.567.511 parametros (aproximadamente 284,3 mil millones) y una ventana de contexto de 1.048.576 tokens.

La propuesta de valor es el rendimiento en bucles agenticos de codigo: segun Abacus.AI, mejora en +14,3 puntos LiveBench agentic-coding, +10,1 en Terminal Bench 2.1, +13,7 en AutomationBench y +19 en NL2Repo-Bench respecto al base, con una mejora global de +3,2 en LiveBench. La arquitectura es un MoE con 43 capas, atencion MLA con indexador disperso y decodificacion especulativa DSpark, lo que resulta relevante para desarrolladores que necesitan ejecutar agentes de codigo de muy largo horizonte en infraestructura propia.

El ajuste se compone de tres adaptadores LoRA (dos pasos SFT y un paso KTO) fusionados como deltas completos que solo tocan las matrices de factor de atencion MLA (129 en total); expertos, router, embeddings y el modulo de decodificacion especulativa permanecen identicos en bytes al release oficial. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, atencion MLA (factores q/o de bajo rango) con indexador disperso de tokens |
| Parametros totales | 284.334.567.511 (aprox. 284,3 B, metadatos del Hub) |
| Parametros activos | No disponible (por token: 6 expertos enrutados de 256 + 1 experto compartido; no se publica el total activo) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Checkpoint nativo: Block-FP8 en atencion (e4m3, bloques 128x128) y packed-FP4 en expertos; GGUF generado con `--outtype auto` |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) y el original del base en safetensors (según layout de DeepSeek-V4-Flash-0731) |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts de 43 capas con dimension oculta de atencion 4096, 64 cabezas de atencion, 256 expertos enrutados (6 seleccionados por token), 1 experto compartido, dimension oculta de experto de 2048 y un vocabulario de aproximadamente 129K tokens. La atencion usa MLA con factores de bajo rango q/o y un indexador disperso de tokens, lo que reduce el coste de memoria del KV cache en contexto largo. Hereda del base el modulo de decodificacion especulativa multi-token DSpark, que llega funcional intacto.

El entrenamiento consiste en la composicion secuencial de tres adaptadores LoRA (dos pasos SFT y un paso KTO) fusionados como deltas completos, sin truncado de rango. Solo se adaptan las 129 matrices de factor de atencion MLA; expertos, router, embeddings y el modulo de decodificacion especulativa quedan byte a byte iguales al release oficial, incluido el packed-FP4. Las matrices tocadas se recuantizan al formato Block-FP8 nativo del checkpoint. Los datasets no se han divulgado: se describe una curation de trazas de bucles agenticos procedentes de repositorios publicos, trazas sintetizadas a partir de casos de uso reales de producto agentico y variaciones sinteticas adicionales. El objetivo declarado es reducir giros y atascos en bucles agenticos de contexto largo en modo de razonamiento maximo.

Un detalle importante de la model card: servir en el formato nativo del checkpoint; recuantizar los pesos fusionados a otro esquema en tiempo de carga degrada el instrumento restringido (la frase queda cortada en la model card).

## Capacidades

- Generacion de texto y razonamiento de proposito general, con interfaz de razonamiento heredada del base (la model card menciona las etiquetas think).
- Programacion agentica de extremo a extremo: escritura de codigo, edicion en repositorios, resolucion de tareas de terminal y automatizacion de flujos.
- Soporte de contextos de hasta 1M tokens, orientado a bucles agenticos largos con uso de herramientas.
- Razonamiento multirritmo con modo de razonamiento maximo, segun la model card.
- Uso de herramientas y funcion calling: la card habla de tool use agentico y de trazas de bucles agenticos, aunque no detalla un esquema formal de function calling.
- Decodificacion especulativa DSpark heredada y operativa para acelerar la generacion.
- Capacidad multimodal: solo texto.
- Idiomas: no disponible.

## Casos de uso

- Agentes de codigo autonomos en repositorios largos: el modelo puede recorrer un repositorio completo sin dividir el contexto en fragmentos gracias a la ventana de 1M tokens, reduciendo perdida de informacion entre archivos y dependencias.
- Resolucion de tareas en terminal (tipo Terminal Bench): puede iterar sobre comandos, leer errores y corregir decisiones en un bucle multi-paso con trazas largas, que es justo donde el ajuste reporta +10,1 puntos sobre el base.
- Automatizacion de flujos de trabajo (tipo AutomationBench): util para pipelines donde el modelo encadena llamadas a herramientas y debe mantener estado durante muchas interacciones, con la mejora reportada de +13,7 puntos.
- Generacion de repositorios a partir de lenguaje natural (tipo NL2Repo-Bench): creacion de proyectos completos con multiples archivos, donde el ajuste reporta +19 puntos sobre el base.
- Integracion en pipelines de CI/CD para revision automatica de cambios: analizar un diff en contexto con el historial relevante y proponer correcciones o tests, aprovechando la ventana de 1M tokens para incluir logs y ficheros auxiliares.
- Asistente de desarrollo en IDE con contexto de monorepo: completar tareas de refactorizacion que cruzan varios modulos manteniendo coherencia global.
- Evaluacion comparativa de agentes frente al base: como el layout de pesos y la interfaz son identicas al checkpoint oficial, sirve para medir de forma aislada el efecto del ajuste con el mismo harness.

## Benchmarks y rendimiento

La model card no publica una tabla numerica de resultados, solo cifras delta frente al modelo base y graficos (no incluidos en la informacion proporcionada). Datos reportados por Abacus.AI:

| Benchmark | Mejora de Smaug-Flash frente a DeepSeek-V4-Flash-0731 |
|---|---|
| LiveBench agentic-coding | +14,3 |
| Terminal Bench 2.1 (harness DeepSeek) | +10,1 |
| AutomationBench | +13,7 |
| NL2Repo-Bench | +19,0 |
| LiveBench overall | +3,2 |

Las puntuaciones absolutas (MMLU, HumanEval, GSM8K u otros) no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- Parametros totales: 284.334.567.511 (284,3 B). El repositorio GGUF ocupa 156,4 GB.
- VRAM estimada para inferencia: no disponible como cifra publicada. Con 284,3 B de parametros, en FP8 el peso ronda los 284 GB y en cuantizaciones de 4 bits alrededor de 142 GB, sin contar KV cache; en contextos de 1M tokens el KV cache es un factor dominante.
- GPUs recomendadas: no disponible en la informacion. Por tamano, el modelo exige despliegues multi-GPU de clase centro de datos (A100 80 GB, H100 80/141 GB o superiores); no cabe en una RTX 4090 en ninguna cuantizacion practica.
- Cabe en GPU de consumo: no, ni en RTX 4090 ni en GPUs consumer de 24 GB.
- Opciones de despliegue: llama.cpp (el repo esta generado con su script de conversion y usa libreria llama-cpp), y cualquier stack compatible con GGUF. El modelo base original se sirve con stacks que soportan Block-FP8 y packed-FP4 mas decodificacion especulativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-Flash-GGUF | 284,3 B totales (MoE) | 1.048.576 | +14,3 LiveBench agentic-coding, +10,1 Terminal Bench 2.1, +13,7 AutomationBench, +19 NL2Repo-Bench sobre el base | MIT | GGUF en Hugging Face (Zlolka/Smaug-Flash-GGUF) |
| DeepSeek-V4-Flash-0731 | No disponible | 1.048.576 | Base oficial; puntuaciones absolutas no disponibles | No disponible | Release oficial DeepSeek |
| DeepSeek-V3 | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |
| Qwen3-Coder | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

Solo se dispone de datos del modelo base y del Smaug-Flash ajustado; el resto de alternativas se incluyen como referencia de categoria y quedan sin cifras en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: la card no publica evaluaciones de sesgo ni de seguridad; el dataset de entrenamiento no se ha divulgado, por lo que su composicion y cobertura no son auditables.
- Alucinacion: riesgo no cuantificado en la informacion disponible; en tareas de codigo suele manifestarse en APIs o firmas inventadas, algo relevante en agentes autonomos sin verificacion.
- Contexto e idioma: la ventana es de 1M tokens, pero no se han declarado los idiomas soportados, por lo que la calidad multilingue no esta verificada.
- Licencia: MIT en el repo GGUF, pero debe verificarse que la licencia del modelo base permita ese relicenciamiento en el caso de uso previsto.
- Advertencia de serving: la card advierte de que recuantizar los pesos fusionados a un esquema distinto del nativo en tiempo de carga degrada el rendimiento; conviene ejecutarlo en su formato nativo o con una cuantizacion GGUF verificada.
- El repo corresponde a una conversion de terceros (Zlolka) con 0 descargas y 0 likes en el momento de redactar la ficha; no es un releas oficial de Abacus.AI.
- La model card original parece proceder del modelo base y contiene texto de plantilla parcialmente traducido o truncado en algun apartado (la frase final sobre recuantizacion queda incompleta).

## Enlaces

- Repositorio GGUF: https://huggingface.co/Zlolka/Smaug-Flash-GGUF
- Modelo base en Hugging Face: https://huggingface.co/abacusai/Smaug-Flash
- DeepSeek-V4-Flash-0731: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Pagina de Abacus.AI: https://abacus.ai
- Organizacion Abacus.AI en Hugging Face: https://huggingface.co/abacusai
- Licencia (MIT): https://huggingface.co/Zlolka/Smaug-Flash-GGUF/blob/main/LICENSE
