# Xylolabs/Phi-4-mini-reasoning-MLX-4bit

## Resumen

Phi-4-mini-reasoning-MLX-4bit es una cuantizacion en 4 bits del modelo microsoft/Phi-4-mini-reasoning, publicada por Xylolabs y optimizada para ejecutarse sobre Apple Silicon mediante la libreria MLX de Apple. El modelo base es un transformer denso de la familia Phi-4 (arquitectura phi3 segun los tags del repositorio) con aproximadamente 3.836 millones de parametros, orientado especificamente a tareas de razonamiento, y esta distribuido bajo licencia MIT.

El problema que resuelve esta variante es el de permitir ejecutar un modelo de razonamiento de casi 4.000 millones de parametros en equipos Apple con memoria unificada modesta, desde 16 GB, manteniendo una ventana de contexto de 32K tokens. Frente a la version BF16 original, la cuantizacion reduce el peso del repositorio a 2,6 GB (2,55 GB de pesos) mediante una mezcla de precisiones 4/6/8 bits con calibracion Hessian OBS, a costa de una divergencia KL media frente a la referencia BF16 de 0,94 en WikiText-2 y 0,60 en prosa reservada, con una coincidencia top-1 del 66,40% y 67,52% respectivamente.

Es relevante ahora porque el ecosistema MLX permite desplegar modelos de razonamiento localmente en portatiles y equipos de sobremesa de Apple sin GPU dedicada, y porque el autor publica en paralelo una variante de 8 bits para quienes priorizan fidelidad numerica sobre huella de memoria. La ficha se centra en la variante de 4 bits, que es la unica documentada en detalle en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-4, tags phi3) |
| Parametros totales | 3.836.021.760 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | MLX 4-bit con mezcla 4/6/8 bits, affine g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |
| Tamano de pesos | 2,55 GB (repo: 2,6 GB) |
| Libreria | mlx |
| Modelo base | microsoft/Phi-4-mini-reasoning (revision 0e3b1e2d) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Phi-4-mini-reasoning, con unos 3.836 millones de parametros y una ventana de contexto de 32K tokens segun la tabla de compatibilidad de hardware publicada por el cuantizador. Los tags del repositorio indican arquitectura phi3. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion; esos datos corresponden a la model card de microsoft/Phi-4-mini-reasoning, que no se ha facilitado.

La innovacion tecnica de esta variante es el proceso de cuantizacion: un esquema mixto que combina capas en 4, 6 y 8 bits con agrupacion affine de tamano 64, manteniendo normas, escalas y sesgos en BF16, y calibrado mediante estimacion de Hessian con OBS (Optimal Brain Surgeon). El autor reporta metricas de fidelidad frente a la referencia BF16: divergencia KL media de 0,941641 y coincidencia top-1 del 66,40% en WikiText-2, y KL de 0,602771 con top-1 del 67,52% en prosa reservada. La model card no detalla tecnicas de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto y razonamiento: el modelo base esta disenado especificamente para tareas de razonamiento de varios pasos, con etiquetas think para cadenas de pensamiento explicitas.
- Conversacion multi-turno: el pipeline declarado es text-generation con tag conversational.
- Contexto largo: ventana de 32K tokens utilizable segun la tabla de hardware del autor.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada para esta variante; el modelo base esta orientado a razonamiento, pero la model card no documenta integracion con frameworks de agentes.
- Capacidades especiales (vision, audio): no disponible; los tags no indican modalidad distinta de texto.

## Casos de uso

- Razonamiento local en portatiles Apple: ejecutar cadenas de razonamiento de varios pasos en un MacBook Air o Mac mini de 16 GB de memoria unificada, aprovechando que el modelo cuantizado ocupa 2,55 GB y deja margen para el contexto de 32K.
- Asistente de analisis y resolucion de problemas en entornos sin conectividad: al ser un modelo local con licencia MIT, se puede desplegar en equipos desconectados para tareas de diagnostico, planificacion o explicacion de conceptos tecnicos.
- Prototipado rapido de aplicaciones MLX: usar `mlx_lm.generate` para validar prompts y flujos de razonamiento antes de invertir en la variante de 8 bits o en el modelo BF16.
- Educacion y tutoria: generar explicaciones paso a paso de problemas matematicos o logicos con cadenas de razonamiento visibles mediante etiquetas think, en un equipo de sobremesa Apple.
- Procesamiento de documentos largos: con 32K tokens de contexto, resumir o extraer conclusiones de informes tecnicos y contratos en un Mac Studio o MacBook Pro de 36 GB o mas.
- Evaluacion comparativa de cuantizaciones: servir como referencia de 4 bits frente a la variante de 8 bits del mismo autor para medir el impacto de la cuantizacion en tareas concretas, usando las metricas KL y top-1 publicadas como linea base.
- Desarrollo de herramientas CLI: integrar el modelo en scripts de linea de comandos que requieran razonamiento ligero sin dependencia de API externa, gracias a la licencia MIT y al formato MLX.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, GSM8K, HumanEval, etc.).

| Metrica | Valor |
|---|---|
| WikiText-2 KL (vs BF16) | 0,941641 |
| WikiText-2 top-1 (vs BF16) | 66,40% |
| Held-out prose KL (vs BF16) | 0,602771 |
| Held-out prose top-1 (vs BF16) | 67,52% |
| Tamano de pesos | 2,55 GB |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB en MacBook Air o Mac mini, con contexto de 32K segun el autor.
- Equipos recomendados: MacBook Pro o Mac mini con 24 GB, 36 GB o 48 GB; Mac Studio con 64 GB o 128 GB; Mac Studio Ultra con 256 GB (todos con contexto de 32K).
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta pensado para Apple Silicon. No hay datos de despliegue en CUDA en la informacion proporcionada.
- Cabe en consumer hardware Apple: si, desde 16 GB de memoria unificada.
- Opciones de despliegue: `mlx_lm.generate` (CLI oficial de MLX); no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-MLX-4bit | 3.836 M | 32K | MLX safetensors 4-bit | MIT | Objeto de esta ficha; KL 0,94 en WikiText-2 |
| Xylolabs/Phi-4-mini-reasoning-MLX-8bit | 3.836 M (base) | 32K (segun autor) | MLX safetensors 8-bit | MIT | Variante de mayor fidelidad del mismo autor; no se detallan metricas en la informacion disponible |
| microsoft/Phi-4-mini-reasoning | 3.836 M | 32K (segun autor) | safetensors BF16 | MIT | Modelo base sin cuantizar; referencia de calidad |

No se dispone de datos de rendimiento en tareas para comparar con alternativas de otros fabricantes; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: coincidencia top-1 de solo el 66,40% en WikiText-2 frente al BF16, lo que puede afectar a tareas sensibles a la precision numerica.
- Las metricas de fidelidad se basan en perplejidad y coincidencia de tokens, no en benchmarks de razonamiento; no hay evidencia publicada del impacto en tareas como matematicas o codigo.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo base puede heredar sesgos de sus datos de entrenamiento, no documentados aqui.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion agresiva puede incrementarlo en dominios especializados.
- Limitaciones de idioma: no se especifican los idiomas soportados; no se garantiza un rendimiento adecuado en castellano.
- Restricciones de licencia: MIT permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento originales.
- Compatibilidad: el formato MLX solo es utilizable en Apple Silicon; no es portable a CUDA ni a CPU x86 sin conversion.
- Adopcion muy baja: 8 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de las metricas publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-4bit
- Variante de 8 bits: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
