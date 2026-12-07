# Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit

## Resumen

Ornith-1.5-35B-A3B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo ornith-ai/Ornith-1.5-35B-A3B, publicada por Xylolabs para su ejecucion en Apple Silicon. Se trata de una variante optimizada para inferencia local en Mac con memoria unificada, que preserva la arquitectura Mixture-of-Experts (MoE) del modelo original (identificador de arquitectura qwen3_5_moe) con 34.660.608.768 parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun indica el sufijo A3B del nombre.

El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware de consumo Apple sin renunciar a una fidelidad numerica alta respecto al original en BF16. Segun los datos del autor, la cuantizacion 8-bit alcanza una divergencia KL media de 0,021960 y un 93,79% de coincidencia top-1 frente a la referencia BF16 en WikiText-2, con un tamano de repositorio de 36,8 GB.

Es relevante ahora porque permite ejecutar un modelo de 35B parametros totales con contexto de 32K en equipos Mac de 64 GB o mas, algo que la version BF16 no permite con holgura. La licencia MIT facilita su uso comercial, aunque la informacion disponible sobre el modelo base (idiomas, datos de entrenamiento, benchmarks de tareas) es muy limitada en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (identificador qwen3_5_moe) |
| Parametros totales | 34.660.608.768 |
| Parametros activos | aproximadamente 3B (segun sufijo A3B; dato no confirmado en la model card) |
| Longitud de contexto | 32K (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 8-bit affine con grupo de 64, normas/escalas/sesgos en BF16; existe variante 4-bit OBS del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. El identificador qwen3_5_moe sugiere una arquitectura Mixture-of-Experts derivada de la familia Qwen 3.5, con enrutamiento disperso y aproximadamente 3.000 millones de parametros activos por token sobre un total de 34.660 millones. Esta ficha no dispone de informacion sobre el numero de expertos, la dimension de las capas, el mecanismo de atencion ni la composicion del dataset de entrenamiento original.

En cuanto a la cuantizacion, Xylolabs aplica cuantizacion afin de 8 bits con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16. La calibracion del 4-bit se realizo con el metodo Hessian OBS, y la evaluacion de fidelidad se hizo midiendo divergencia KL y acuerdo top-1 contra la referencia BF16 sobre WikiText-2 y prosa reservada. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni otras fases de alineamiento del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, no verificadas en esta ficha.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Inferencia local en Apple Silicon mediante MLX.

## Casos de uso

- Asistente de desarrollo en Mac: ejecutar el modelo con `mlx_lm.generate` o `mlx_lm.server` en un MacBook Pro o Mac Studio de 64 GB para autocompletado, explicacion de codigo y refactorizacion, aprovechando que el MoE activa solo unos 3B parametros por token y mantiene latencia contenida.
- Procesamiento de documentos largos en local: con 32K tokens de contexto, resumir contratos, informes o transcripciones sin enviar datos a la nube, algo relevante para equipos con requisitos de privacidad.
- Prototipado de agentes conversacionales: desplegar un endpoint local compatible con la API de MLX para iterar sobre prompts y flujos multi-turno antes de pasar a produccion en GPU.
- Generacion aumentada por recuperacion (RAG) en estaciones de trabajo Apple: indexar documentacion interna y usar el modelo como generador con contexto largo, manteniendo el corpus en el propio equipo.
- Evaluacion comparativa de cuantizaciones: usar esta variante 8-bit como referencia de alta fidelidad (93,79% top-1 en WikiText-2) frente a la 4-bit del mismo autor para medir el impacto de la compresion en tareas propias.
- Educacion e investigacion: experimentar con un MoE de 35B en hardware asequible para estudiar comportamiento de expertos, enrutamiento y degradacion por cuantizacion sin acceso a clusters.
- Herramienta interna de redaccion tecnica: generar borradores y resumenes en local con licencia MIT, sin restricciones de uso comercial derivadas de la licencia.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas.

| Metrica | MLX 8-bit | MLX 4-bit (OBS) |
|---|---:|---:|
| Tamano | 36,83 GB | 21,39 GB |
| WikiText-2 KL | 0,021960 | 0,045142 |
| WikiText-2 top-1 | 93,79% | 91,28% |
| Held-out KL | 0,015390 | 0,046868 |
| Held-out top-1 | 95,05% | 91,98% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM (memoria unificada) estimada: el repositorio ocupa 36,8 GB; se recomienda al menos 64 GB de memoria unificada para dejar margen al contexto y al runtime.
- GPU recomendadas: Apple Silicon de gama alta (M-series Pro, Max y Ultra). No aplica a GPU NVIDIA o AMD por el formato MLX.
- Cabe en consumer GPU: si, en Mac con 64 GB o mas de memoria unificada; no en GPU de consumo con VRAM discreta por incompatibilidad de formato.
- Opciones de despliegue: MLX (`mlx_lm.generate`, `mlx_lm.server`); no compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion de formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-MLX-8bit | 34,66B totales, ~3B activos | 32K | MLX safetensors 8-bit | MIT | 93,79% top-1 vs BF16 en WikiText-2 |
| Ornith-1.5-35B-A3B-MLX-4bit | 34,66B totales, ~3B activos | 32K | MLX safetensors 4-bit | MIT | 21,39 GB, 91,28% top-1 |
| ornith-ai/Ornith-1.5-35B-A3B (BF16) | 34,66B totales, ~3B activos | no disponible | safetensors BF16 | MIT | Referencia de maxima fidelidad, mayor requisito de memoria |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, composicion del dataset ni procesos de alineamiento; no se puede evaluar el riesgo de sesgo con la informacion disponible.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones de factualidad publicadas para esta variante.
- La cuantizacion introduce degradacion respecto a BF16: 93,79% de acuerdo top-1 en WikiText-2 implica que aproximadamente un 6% de las distribuciones de token difieren del original.
- Idiomas soportados no disponibles; el rendimiento fuera del ingles no esta verificado.
- El contexto maximo documentado es de 32K en la tabla de hardware; no se confirma si el modelo base soporta ventanas mayores.
- Formato MLX exclusivo para Apple Silicon: no es desplegable en GPU NVIDIA o AMD sin conversion previa.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base ornith-ai/Ornith-1.5-35B-A3B antes de produccion.
- El repositorio tiene muy pocas descargas (72) y cero likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit/blob/main/BENCHMARKS.md
