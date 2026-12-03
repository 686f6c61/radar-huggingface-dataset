# XingChen-AGI/Xing4.1-Preview

## Resumen

Xing4.1-Preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por China Telecom Artificial Intelligence Technology (Beijing) Co., Ltd., dentro de la familia Xing (anteriormente TeleChat). Con 286.548.019.456 parámetros totales y unos 17B parámetros activos por token, está disenado especificamente para cargas de trabajo agénticas y de generación de código, con una longitud de contexto nativa de 1M tokens.

La relevancia tecnica del modelo reside en su co-diseno hardware-software: fue entrenado sobre 8.192 aceleradores Ascend 910C utilizando el framework MindSpore, y su arquitectura se adapto a las caracteristicas de dichos chips (alta relacion de computo matricial Cube frente a computo vectorial limitado) en lugar de portar un modelo existente. Combina Multi-head Latent Attention (MLA) con DeepSeek Sparse Attention (DSA) para reducir el coste de atencion en contextos largos.

El modelo se distribuye con pesos en formato PyTorch (safetensors) compatibles con Transformers, SGLang y vLLM, ademas de un repositorio separado con los pesos nativos en formato MindSpore. Su licencia Apache 2.0 facilita la adopcion comercial. La model card menciona evaluacion con arneses agénticos como Codex, OpenCode, Pi, Claude Code y WorkBuddy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse Mixture-of-Experts (MoE) con Multi-head Latent Attention (MLA) + DeepSeek Sparse Attention (DSA) |
| Parametros totales | 286.548.019.456 (aprox. 285B) |
| Parametros activos | 17B por token |
| Longitud de contexto | 1M tokens (nativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch/Transformers); formato nativo MindSpore en repositorio separado |

Datos arquitectonicos adicionales declarados en la model card: 45 capas, hidden size 4096, FFN denso con intermediate size 18432. El vocabulario fue personalizado para escenarios agénticos y de codigo, reduciendo el numero de tokens en un 16% en escenarios agénticos (dato parcial en la informacion disponible).

## Arquitectura y entrenamiento

Xing4.1-Preview emplea una arquitectura transformer dispersa de tipo MoE con atencion hibrida MLA + DSA. La eleccion de DSA frente a alternativas de atencion lineal hibrida (KDA, GDN) se justifica por su dependencia de operaciones matriciales, mejor alineadas con las unidades Cube del Ascend 910C, cuyo rendimiento vectorial es mas limitado. La arquitectura "wide-and-shallow" (45 capas, hidden size 4096) busca aumentar la intensidad aritmetica y la reutilizacion de datos en los operadores matriciales, reduciendo a la vez el overhead secuencial por capa.

El entrenamiento se realizo sobre 8.192 chips Ascend 910C con MindSpore, empleando una estrategia de paralelismo hibrido ("shard within super-pods, replicate across super-pods") que sustituye el paralelismo de pipeline para eliminar burbujas y solapa comunicacion (AllGather, ReduceScatter y AllReduce fusionado) con el computo backward. El vocabulario se optimizo mediante estadisticas de subpalabras, frecuencias y pointwise mutual information sobre corpus de trayectorias agénticas, llamadas a herramientas y repositorios de codigo. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1M tokens.
- Razonamiento complejo y tareas agénticas de horizonte largo (long-horizon agent tasks).
- Generacion de codigo y tareas de coding agéntico (frontend generation, data analysis).
- Comprension de documentos largos.
- Soporte declarado de tool calling / function calling (el vocabulario esta optimizado para llamadas a herramientas).
- Integracion con arneses agénticos: Codex, OpenCode, Pi, Claude Code y WorkBuddy.
- Capacidades multilingues limitadas a ingles y chino.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de codigo autonomos: el modelo puede operar dentro de arneses como Claude Code o Codex para tareas de refactorizacion multi-archivo, aprovechando su contexto de 1M tokens para mantener visible un repositorio completo y su vocabulario optimizado para codigo.
- Analisis de datos conversacional: con 17B parametros activos y contexto largo, puede ingerir datasets tabulares extensos y documentacion asociada en una sola ventana para generar analisis y codigo de visualizacion.
- Generacion de frontend a partir de especificaciones: adecuado para pipelines que transforman descripciones o disenos en componentes de interfaz, una de las cargas declaradas como objetivo del modelo.
- Comprension de documentos largos: contratos, informes tecnicos o expedientes de cientos de miles de tokens pueden procesarse sin chunking agresivo gracias al contexto nativo de 1M.
- Orquestacion de herramientas en produccion: su soporte de tool calling y su entrenamiento orientado a trayectorias agénticas lo hacen apto para backends de agentes que encadenan APIs, busquedas y ejecucion de codigo.
- Asistentes de desarrollo integrados en CI/CD: desplegado con vLLM o SGLang, puede servir revisiones de codigo automatizadas y generacion de tests dentro de pipelines, con la ventaja de una licencia Apache 2.0 para uso comercial.
- Atencion al cliente tecnica bilingue (en/zh): conversaciones multi-turno con historial extenso en entornos donde se requiera soporte en ingles y chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona evaluaciones con arneses agénticos (Codex, OpenCode, Pi, Claude Code, WorkBuddy) y afirma rendimiento competitivo en cargas agénticas, analisis de datos, generacion de frontend y comprension de documentos largos, pero sin cifras concretas.

## Requisitos de hardware

- VRAM estimada: con 286.548.019.456 parametros, en BF16 se requieren aproximadamente 573 GB solo para pesos, mas KV cache y overhead; el repo ocupa 573,2 GB. En cuantizacion de 8 bits serian unos 287 GB; en 4 bits, unos 143 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: despliegue multi-GPU obligatorio en el rango de 8x H100 80GB o 8x A100 80GB para BF16; el modelo no cabe en una sola GPU.
- Consumer GPU: no cabe en GPUs de consumo (RTX 4090, 24 GB) ni siquiera con cuantizacion agresiva, dado el tamano total de parametros.
- Opciones de despliegue: Transformers, SGLang y vLLM segun la model card; llama.cpp y Ollama no estan confirmados en la informacion disponible. Existe un repositorio con pesos nativos MindSpore para entornos Ascend.
- Latencia y throughput: no disponibles. Como referencia estructural, al activar solo 17B parametros por token, el coste de computo por token es sustancialmente menor que el de un modelo denso de 285B, lo que favorece el throughput en hardware adecuado.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Xing4.1-Preview | 285B / 17B | 1M | Apache 2.0 | MoE con MLA + DSA, entrenado en Ascend 910C |
| DeepSeek V3.2 | no disponible en la informacion | no disponible | no disponible | Fuente declarada de las tecnicas MLA y DSA |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se dispone de datos verificables de modelos comparables en la informacion proporcionada |

La model card unicamente referencia DeepSeek V3.2 como origen de las tecnicas de atencion empleadas; no se aportan comparaciones de rendimiento con otros modelos.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- Alucinacion: no se documentan tasas de alucinacion ni evaluaciones de factualidad; deben aplicarse las precauciones habituales en produccion.
- Sesgos: no se detalla la composicion del dataset de entrenamiento ni los procesos de alineacion, por lo que los sesgos conocidos no estan caracterizados.
- Contexto: aunque el contexto nativo es de 1M tokens, no se publican resultados de rendimiento especificos a esa longitud (por ejemplo, pruebas de aguja en pajar); la degradacion a contextos maximos es desconocida.
- Licencia: Apache 2.0 permite uso comercial, pero deben revisarse las condiciones de los repositorios auxiliares (pesos MindSpore) y de los frameworks de inferencia.
- Formato: los pesos publicados son una conversion a PyTorch desde el formato nativo MindSpore; diferencias de numerica o comportamiento frente al original no estan documentadas.
- Cuantizaciones: no se publican versiones GGUF ni cuantizadas oficiales, lo que limita el despliegue en hardware modesto.
- Estado "Preview": el modelo se presenta como version preliminar; su estabilidad y soporte a largo plazo no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/XingChen-AGI/Xing4.1-Preview
- Pesos nativos MindSpore: https://huggingface.co/XingChen-AGI/Xing4.1-Preview-MindSpore
- GitHub: https://github.com/XingChen-AGI/Xing4.1-Preview
- Informe tecnico (paper): https://huggingface.co/papers/2611.22115
- ModelScope: https://modelscope.cn/models/XingChen-AGI/Xing4.1-Preview
- Modelers: https://modelers.cn/user/XingChen-AGI
- AtomGit: https://atomgit.com/XingChen-AGI
- TeleAI Open Platform: https://www.teleai.com.cn/
