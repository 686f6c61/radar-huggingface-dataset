# SZLHOLDINGS/salad-ring-serve-llama1

## Resumen
`s SZLHOLDINGS/salad-ring-serve-llama1` es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base `unsloth/Llama-3.2-1B-Instruct`. No es un modelo completo, sino un conjunto de pesos de ajuste fino que debe cargarse junto al modelo base para poder realizar inferencia de generacion de texto. El repositorio ocupa aproximadamente 0,7 GB y contiene 41 ficheros de pesos segun la auditoria del propio autor.

El modelo se presenta como un artefacto interno del "estate" de SZL Holdings, con estado historico y marcado como superseded por una linea "frontier" posterior. La model card indica que el adaptador fue verificado operativamente en CPU el 8 de diciembre de 2026, cargando el adaptador y el tokenizador desde este repositorio y ejecutando una generacion. No se documentan datos de entrenamiento, composicion del dataset, hiperparametros de LoRA ni resultados de evaluacion.

Su relevancia practica es limitada: al tratarse de un adaptador propietario sin benchmarks publicados, sin descripciones de capacidades y con cero descargas, no hay evidencia publica de que aporte mejoras medibles sobre el modelo base. Se incluye en esta ficha por rigor documental, pero no se recomienda su uso en produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 1B Instruct) con adaptador PEFT/LoRA |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 1,24 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Llama 3.2 1B soporta 131 072 tokens) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base admite cuantizacion a 8 y 4 bits) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT, subcarpeta `final/`) |

## Arquitectura y entrenamiento
El artefacto es un adaptador LoRA/PEFT que se aplica sobre `unsloth/Llama-3.2-1B-Instruct`, un transformer decoder-only de 1,24 mil millones de parametros con atencion por ventanas deslizantes y RoPE, preentrenado por Meta y ajustado por instrucciones por Unsloth. El adaptador modifica un subconjunto de matrices del modelo base mediante descomposicion de bajo rango, pero la model card no especifica rango, modulos objetivo, tasa de aprendizaje, numero de pasos ni volumen de datos de entrenamiento.

No se documenta el dataset utilizado, ni si hubo RLHF, DPO o ajuste supervisado, ni que tarea concreta persigue el ajuste. La unica evidencia operativa es una ejecucion de carga y generacion en CPU con la pregunta "What is the answer?", sin salida registrada ni evaluacion cualitativa. El autor indica que el adaptador esta "verified operational" pero no aporta metricas de calidad.

## Capacidades
- Generacion de texto autoregresiva heredada del modelo base Llama 3.2 1B Instruct.
- Razonamiento basico y respuesta a instrucciones en el nivel del modelo base (1B parametros).
- Generacion de codigo y matematicas sencillas, limitada por el tamano del modelo base.
- Soporte multilingue segun el modelo base (8 idiomas oficiales de Llama 3.2), aunque la model card no lo confirma para el adaptador.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito en el adaptador.
- No se documentan capacidades de vision, audio ni agentes multi-paso.
- No se documenta ningun comportamiento especifico inducido por el ajuste LoRA.

## Casos de uso
- Prototipado interno de SZL Holdings: el adaptador se uso para verificar el pipeline de carga PEFT sobre Llama 3.2 1B en CPU, como prueba de concepto de despliegue.
- Experimentacion con adaptadores LoRA sobre modelos pequenos: util como ejemplo de estructura de repositorio PEFT (subcarpeta `final/`, tokenizador incluido) para desarrolladores que quieran replicar el formato.
- Pruebas de integracion de `peft` con `transformers`: sirve para validar que un pipeline de carga de adaptadores funciona antes de aplicar adaptadores propios.
- Evaluacion comparativa de adaptadores: puede usarse como linea base negativa o control en experimentos de ajuste fino, dado que no hay evidencia de mejora sobre el base.
- Reproduccion de auditorias de gobernanza: el repositorio incluye trazabilidad (wave-logs, lap105, lap108) que puede servir como ejemplo de documentacion de procedencia.
- No se recomienda para atencion al cliente, generacion de codigo en produccion, agentes ni ninguna aplicacion real sin evaluacion previa, porque no hay benchmarks ni descripcion funcional.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el adaptador anade pocos MB sobre el modelo base. El modelo base Llama 3.2 1B en bfloat16 requiere aproximadamente 2,5 GB de VRAM; en cuantizacion 4 bits, alrededor de 1 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente para el modelo base en bfloat16 o cuantizado.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien se verifico ejecucion en CPU.
- Opciones de despliegue: `transformers` + `peft` (metodo documentado en la model card); el modelo base puede servirse con vLLM, llama.cpp, Ollama o TGI, pero el adaptador LoRA debe fusionarse o cargarse como adaptador dinamico segun el servidor.
- Latencia y throughput estimados: no disponibles. La unica referencia es una ejecucion en CPU sin tiempos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZLHOLDINGS/salad-ring-serve-llama1 | Adaptador sobre 1,24B | No disponible (base: 131 072) | Sin benchmarks | llama3.2 | Publico, 0 descargas |
| unsloth/Llama-3.2-1B-Instruct | 1,24B | 131 072 | Benchmarks publicos de Llama 3.2 1B | llama3.2 | Publico, ampliamente usado |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 131 072 | Benchmarks publicos de Llama 3.2 1B | llama3.2 | Publico, oficial |
| Qwen2.5-1.5B-Instruct | 1,54B | 32 768 | Benchmarks publicos superiores en codigo y matematicas | Apache 2.0 | Publico |

El adaptador no aporta datos que permitan compararlo en rendimiento con alternativas; en la practica, el modelo base `unsloth/Llama-3.2-1B-Instruct` es la referencia directa y no hay evidencia de que el adaptador mejore sus resultados.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; hereda los sesgos del modelo base Llama 3.2 1B.
- Riesgo de alucinacion: alto, como cualquier modelo de 1B parametros; el adaptador no documenta mitigaciones.
- Limitaciones de contexto o idioma: la model card no especifica contexto ni idiomas para el adaptador; se asume el comportamiento del base (131 072 tokens, 8 idiomas), pero no esta verificado.
- Restricciones de licencia: licencia Llama 3.2 Community License, que impone condiciones de uso comercial (incluida la clausula de 700 millones de usuarios mensuales y la obligacion de mostrar "Built with Llama"). El adaptador hereda estas restricciones.
- Caveat importante para produccion: el autor marca el artefacto como "historical/superseded", con cero descargas y sin benchmarks. No hay evidencia de que el ajuste LoRA produzca un comportamiento deseable; cargarlo sin evaluacion previa puede degradar la calidad respecto al modelo base.
- El repositorio contiene 41 ficheros de pesos y 118 ficheros en total, lo que sugiere artefactos auxiliares no documentados; conviene auditar el contenido antes de usarlo.
- La model card mezcla lenguaje de gobernanza interna ("measured truth doctrine", "estate asset") con documentacion tecnica, lo que dificulta extraer especificaciones fiables.

## Enlaces
- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-ring-serve-llama1
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Indice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Repositorio del autor: https://github.com/szl-holdings
