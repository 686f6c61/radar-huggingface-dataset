# SlayerLab/Slayer149-balanced

## Resumen

Slayer149 Balanced es un modelo de lenguaje causal en ingles de 149.333.081 parametros, entrenado desde cero por SlayerLab. Se trata de un experimento de investigacion, no de un modelo listo para produccion: la propia model card lo etiqueta como "experimental" y "from-scratch", y advierte de que el entrenamiento podria seguir en curso en el momento de su publicacion. Su interes es principalmente pedagogico y de investigacion: documenta una receta completa de entrenamiento (tokenizer, dataset, checkpoints, evaluacion) sobre un presupuesto de GPU gratuito y limitado.

La arquitectura sigue un transformer decoder de 26 capas, anchura oculta 576, FFN de 2496 y atencion con 9 cabezas de consulta y 3 de clave/valor (GQA), con normalizacion QK y residuales de valor. El vocabulario es un BPE a nivel de byte de 24.576 tokens, atado a la capa de salida. La model card indica que la arquitectura se inspira en Qwen3 y en la receta Apache-2.0 de AltSlate Jugnu, sin reutilizar pesos de este ultimo.

El modelo se publica con licencia Apache-2.0, solo en ingles, y requiere un cargador PyTorch personalizado: no es un paquete AutoModel. El repositorio ocupa 73,8 GB, lo que sugiere que incluye checkpoints intermedios con estados de optimizador ademas de los pesos finales en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal (estilo Qwen3), con GQA, normalizacion QK y residuales de valor |
| Parametros totales | 149.333.081 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint final y raiz del repositorio); estados de entrenamiento en `.pt` por paso |
| Capas | 26 |
| Anchura oculta | 576 |
| FFN | 2496 |
| Cabezas de atencion | 9 query / 3 KV (GQA) |
| Vocabulario | 24.576 tokens, BPE a nivel de byte, atado, EOS ID 0 |
| Libreria | PyTorch (cargador personalizado, no AutoModel) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder causal de 26 capas con anchura 576 y FFN 2496, atencion con 9 cabezas de consulta y 3 de clave/valor (agrupada), normalizacion QK y residuales de valor. El vocabulario de 24.576 tokens es un BPE a nivel de byte que preserva Unicode y espacios en blanco, con EOS en el indice 0. La receta arquitectonica se inspira en Qwen3 y en el recetario Apache-2.0 de AltSlate Jugnu, sin reutilizar pesos de Jugnu; es un experimento separado de SlayerLab/Slayer149.

Los datos de entrenamiento proceden de fuentes fijadas (pinned): FineWeb-Edu, DCLM-edu, Cosmopedia-v2 y FineMath, con validacion disjunta a nivel de documento y filtrado de solapamiento exacto contra la suite de benchmarks. La model card advierte explicitamente de que este filtrado no constituye una garantia de no contaminacion semantica. No se publican el numero total de tokens de entrenamiento ni detalles sobre RLHF, DPO u otras fases de alineamiento. El repositorio incluye checkpoints por paso con estado del modelo y de ambos optimizadores (`checkpoints/<step>/training-state.pt`), lo que permite reanudar el entrenamiento con el tokenizer, la configuracion y el codigo correspondientes.

## Capacidades

- Generacion de texto causal en ingles: es la unica tarea declarada en el pipeline (`text-generation`).
- Modelo base sin ajuste por instrucciones documentado: no se describe un modo chat ni plantilla de conversacion.
- Razonamiento y matematicas: el dataset incluye FineMath, pero no se publican evaluaciones que confirmen estas capacidades.
- Codigo: no documentado en la model card.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la metadata del modelo.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Carga mediante cargador PyTorch propio (`load_model`); no compatible con AutoModel de forma directa.

## Casos de uso

- Investigacion sobre recetas de entrenamiento desde cero: el repositorio conserva tokenizer, configuracion, manifiestos de checkpoints y estado de optimizador, lo que permite reproducir o reanudar el entrenamiento en un entorno controlado.
- Experimentos de tokenizacion: el tokenizer BPE a nivel de byte con preservacion de Unicode y espacios permite estudiar el efecto de decisiones de tokenizacion en un modelo pequeno.
- Docencia y formacion: un modelo de 149 M de parametros con artefactos completos sirve para explicar el ciclo completo de entrenamiento, evaluacion y publicacion.
- Pruebas de pipelines de evaluacion: los informes `reports/status.json` y `reports/evaluation.json` (derivados de GLINT) permiten validar herramientas de evaluacion sobre un modelo conocido.
- Generacion de texto en ingles de bajo coste: con 149 M de parametros, la inferencia cabe en GPUs de consumo y puede usarse para prototipos de completado de texto sin requisitos de calidad altos.
- Estudio de contaminacion de benchmarks: el filtrado documentado contra la suite de evaluacion permite analizar metodologias de limpieza de datos.
- Baseline para comparativas: util como referencia de un modelo entrenado desde cero con presupuesto limitado frente a modelos preentrenados de tamano similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `reports/evaluation.json` (evaluacion derivada de GLINT) cuando exista, y advierte de que las puntuaciones de competidores podrian usar convenciones de evaluacion distintas. No se reclama ningun puesto en leaderboard ni resultado ganador.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,3 GB solo para pesos (149 M de parametros), mas activaciones y cache KV; en la practica, menos de 2 GB con contexto corto.
- VRAM estimada en fp32: aproximadamente 0,6 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; una RTX 3060, RTX 4090 o una T4 son mas que suficientes. Para entrenamiento o reanudacion desde checkpoint con estados de optimizador, se necesita mas memoria (el repo completo ocupa 73,8 GB en disco).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo.
- Opciones de despliegue: cargador PyTorch personalizado incluido en el repositorio (`load_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al no ser un paquete AutoModel, la integracion con esos frameworks requeriria trabajo adicional.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Slayer149 Balanced | 149,3 M | no disponible | Apache-2.0 | Hugging Face, cargador propio | Experimental, solo ingles, sin benchmarks publicados |
| SlayerLab/Slayer149 | no disponible | no disponible | no disponible | Hugging Face | Experimento separado del mismo autor |
| Qwen3 (variante pequena) | no disponible en la informacion | no disponible | no disponible | no disponible | Referencia arquitectonica citada por el autor |
| AltSlate Jugnu | no disponible | no disponible | Apache-2.0 | no disponible | Receta citada; no se reutilizan pesos |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo experimental: la model card lo etiqueta como tal y advierte de que el entrenamiento podria seguir en curso; no se garantiza la calidad final.
- Sin benchmarks publicados: no hay evidencia de rendimiento frente a modelos de tamano similar; no se debe asumir calidad por el nombre o el tamano.
- Solo ingles: la metadata declara unicamente el idioma ingles.
- Riesgo de alucinacion: al ser un modelo base pequeno y sin alineamiento documentado, la generacion puede ser incoherente o factualmente incorrecta.
- Sesgos: no se documenta ninguna evaluacion de sesgos; los datos de FineWeb-Edu, DCLM-edu, Cosmopedia-v2 y FineMath pueden introducir sesgos propios de esas fuentes.
- Contaminacion de benchmarks: el filtrado de solapamiento exacto no garantiza ausencia de contaminacion semantica, segun la propia model card.
- Integracion: no es un paquete AutoModel; requiere el cargador personalizado y la configuracion y tokenizer correspondientes. El soporte en frameworks de inferencia estandar no esta documentado.
- Licencia Apache-2.0: permite uso comercial, pero el estado experimental y la ausencia de evaluaciones desaconsejan su uso en produccion sin validacion propia.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/Slayer149-balanced
- Modelo relacionado: https://huggingface.co/SlayerLab/Slayer149
- Informes de estado y evaluacion: `reports/status.json` y `reports/evaluation.json` dentro del repositorio (no se proporcionan URLs directas)
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada
