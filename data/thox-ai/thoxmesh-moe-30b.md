# Thox-ai/ThoxMesh-MoE-30B

## Resumen

ThoxMesh-MoE-30B es un paquete de distribucion (packaging) publicado por Thox-ai sobre los pesos del modelo Qwen3-30B-A3B de Alibaba Cloud. No se trata de un modelo entrenado por THOX: los pesos son byte a byte identicos a la release upstream de Qwen3-30B-A3B, un transformer con arquitectura mixture-of-experts (MoE) de 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El repositorio de Hugging Face contiene unicamente el Modelfile de Ollama, un manifest de release y un knowledge pack en JSONL de 4,6 KB; el build ejecutable se distribuye a traves de Ollama.

El valor anadido declarado por THOX es de configuracion, no de entrenamiento: un system profile de "MeshStack expansion" y el THOX Knowledge Pack v0.1, compuesto por ocho entradas publicas verificadas orientadas a responder preguntas sobre enrutamiento de peticiones completas entre nodos. El modelo base aporta la ejecucion MoE dentro de un nodo, capacidad que el autor distingue explicitamente del enrutamiento entre nodos que describe MeshStack.

La relevancia practica del artefacto es limitada pero concreta: sirve como ejemplo de empaquetado reproducible sobre Ollama con base fijada por digest, y como tier de serving local de alto throughput gracias a la eficiencia del MoE (53,75 tok/s medidos en un host compartido con GPU de clase 16 GB). No incorpora inferencia distribuida ni ha sido cualificado en hardware propio de THOX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mixture-of-experts (MoE) del modelo base Qwen3-30B-A3B |
| Parametros totales | 30B |
| Parametros activos | ~3B por token |
| Longitud de contexto | 8.192 tokens verificados en la evaluacion del autor (contexto nativo del base: no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (el build se distribuye como Modelfile de Ollama sobre la etiqueta `qwen3:30b-a3b`, 18,56 GB) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache-2.0 (heredada de Qwen3; los pesos upstream siguen siendo de Qwen) |
| Formato de pesos | Ollama Modelfile; el repositorio HF contiene solo packaging (Modelfile, manifest.json, thox-knowledge-v0.1.jsonl) |
| Base fijada | `qwen3:30b-a3b`, digest sha256:ad815644918f0eaab341c12b67837cc6dd4562342cdaf118f83d5d554cb37226 |
| Tamano del repo | 0,0 GB (solo packaging) |
| Huella en carga | 14,99 GB (VRAM + RAM del sistema, segun el runner) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-30B-A3B: un transformer con capas mixture-of-experts en el que cada token activa aproximadamente 3.000 millones de parametros de un total de 30.000 millones. Esa esparsidad es la razon tecnica del throughput elevado en CPU y en GPUs de gama media-alta, y el autor la contrasta con el build denso de 32B. THOX no aporta ningun cambio arquitectonico: no hay decodificacion especulativa propia, atencion lineal ni modulos adicionales introducidos por el autor.

No ha habido entrenamiento, fine-tuning ni modificacion de pesos. La model card lo declara de forma explicita: los pesos son byte a byte identicos a la release upstream. El trabajo de THOX se limita al system profile (instrucciones de sistema orientadas a preguntas de enrutamiento MeshStack), al Knowledge Pack v0.1 (ocho entradas JSONL verificadas) y a la documentacion y evaluacion del paquete. No se documentan datos de entrenamiento, volumen de tokens, composicion del dataset ni fases de RLHF/DPO, porque el autor no entreno el modelo.

## Capacidades

- Generacion de texto en ingles, heredada del base Qwen3-30B-A3B.
- Razonamiento y respuesta a preguntas sobre enrutamiento de peticiones completas, localidad y comportamiento ante fallos, segun el perfil MeshStack.
- Grounding sobre el THOX Knowledge Pack v0.1: 8 de 8 topicos respondidos a partir de pasajes verificados en la evaluacion del autor.
- Respuesta a preguntas trampa de topologia (por ejemplo, verificar si MeshStack corre en tres nodos) sin fabricar topologia, segun el smoke test registrado.
- Ejecucion MoE dentro de un solo nodo; el modelo no realiza inferencia distribuida.
- Capacidades de tool calling, function calling, agentes multi-paso, vision, audio o modo thinking: no documentadas en la informacion proporcionada para este paquete.
- Multilingue: solo ingles declarado.

## Casos de uso

- Consultas de planificacion de expansion MeshStack: el modelo responde preguntas sobre enrutamiento de peticiones completas, localidad y fallos usando el Knowledge Pack v0.1 como fuente de grounding, lo que reduce respuestas especulativas en ese dominio acotado.
- Tier de serving local de alto throughput: con ~3B parametros activos y 53,75 tok/s medidos en un host compartido, es adecuado para generacion de texto long-form en una estacion de trabajo con GPU de clase 16 GB.
- Asistente interno de documentacion de enrutamiento: integrado via Ollama en herramientas de desarrollo para explicar diferencias entre enrutamiento de peticiones y paralelismo tensorial, un tema cubierto por el smoke test del autor.
- Base para prototipos de empaquetado reproducible: el repositorio sirve como plantilla de release con base fijada por digest, manifest y knowledge pack versionado, util para equipos que quieran replicar el patron con su propio modelo.
- Evaluacion de calidad de grounding con knowledge packs pequenos: el conjunto de ocho entradas JSONL permite medir de forma controlada si el modelo cita pasajes verificados en lugar de inventar.
- Despliegue en portatil o escritorio con Ollama: un unico comando (`ollama run Thox-ai/thoxmesh-moe-30b`) levanta el build, lo que facilita demos y pruebas de concepto sin infraestructura de servidor.
- Filtro de preguntas fuera de dominio: al estar acotado a un knowledge pack pequeno, puede usarse como capa de Q&A controlada donde el equipo acepta que las respuestas fuera del pack no esten garantizadas.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Throughput long-form | 53,75 tok/s | 3.207 tokens evaluados, 2026-11-01, host compartido x86_64 con GPU clase 16 GB |
| Huella en carga | 14,99 GB | VRAM + RAM del sistema, contexto 8.192 |
| Carga con contexto 8.192 | Exitosa | Runner de Ollama |
| Factory smoke | 3/3 | Principio de marca; trampa de topologia fabricada; enrutamiento vs paralelismo tensorial |
| Knowledge Pack grounding | 8/8 | Ocho topicos respondidos desde pasajes verificados |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que el throughput debe tratarse como suelo en condiciones de host compartido, no como perfil de estacion de trabajo dedicada.

## Requisitos de hardware

- VRAM estimada: el autor reporta 14,99 GB de huella combinada VRAM + RAM con contexto de 8.192; el build de Ollama pesa 18,56 GB en disco.
- GPU recomendadas: el autor cita una GPU de clase 16 GB para la medicion; no especifica modelo concreto. Para el base Qwen3-30B-A3B en cuantizaciones de 4 bits son razonables tarjetas de 16-24 GB (RTX 4090, RTX 4080, A5000); para precision completa se requieren A100/H100 o multi-GPU, aunque no hay datos del autor para esas configuraciones.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con cuantizacion, segun la huella medida; el rendimiento en CPU tambien se beneficia de los ~3B parametros activos.
- Opciones de despliegue: Ollama es la via soportada y documentada (`ollama run Thox-ai/thoxmesh-moe-30b` o build local con `ollama create`). vLLM, llama.cpp, TGI u otros runners no estan documentados para este paquete.
- Latencia y throughput: 53,75 tok/s en generacion long-form sobre host compartido; no se publican cifras de latencia por peticion ni de throughput en batch.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / acceso | Notas |
|---|---|---|---|---|---|---|
| ThoxMesh-MoE-30B | 30B | ~3B | 8.192 verificado | Apache-2.0 | Ollama + packaging en HF | Pesos identicos a Qwen3-30B-A3B; solo perfil y knowledge pack |
| Qwen3-30B-A3B (upstream) | 30B | ~3B | No disponible en la informacion | Apache-2.0 | Pesos completos en HF | Mismo rendimiento base; sin perfil ni knowledge pack THOX |
| Qwen3-32B denso | 32B | 32B | No disponible en la informacion | Apache-2.0 | Pesos completos en HF | Mayor coste por token al ser denso; el autor lo usa como contraste de throughput |
| Alternativas MoE de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible | Sin datos en la informacion proporcionada |

La comparativa relevante es contra el propio upstream: ThoxMesh-MoE-30B no mejora las capacidades del base, solo anade instrucciones de sistema y un corpus de grounding de ocho entradas. Frente al denso de 32B, la ventaja es de eficiencia por token activado, no de calidad medida.

## Limitaciones y advertencias

- No es un modelo entrenado: los pesos son identicos al upstream Qwen3-30B-A3B; cualquier mejora atribuible a THOX proviene del prompt de sistema y del knowledge pack, no de los pesos.
- El repositorio de Hugging Face no contiene pesos: solo Modelfile, manifest y knowledge pack. Sin acceso a Ollama no hay build ejecutable.
- Knowledge pack muy reducido (ocho entradas, 4,6 KB): el grounding solo cubre esos topicos; fuera de ellos el modelo responde con el conocimiento general del base y puede alucinar.
- Solo ingles declarado; no hay soporte multilingue documentado para este paquete.
- No realiza inferencia distribuida pese al nombre "Mesh"; el enrutamiento entre nodos es un concepto descrito, no una funcion del modelo.
- No esta cualificado en hardware propio de THOX; las mediciones son de un host compartido y deben tratarse como suelo de rendimiento.
- Riesgo de sesgos y alucinaciones heredado del base Qwen3-30B-A3B; el autor no documenta evaluaciones de sesgo para este paquete.
- Licencia Apache-2.0 permite uso comercial, pero obliga a conservar el aviso de Apache y los avisos de Qwen sobre los pesos upstream; los elementos propios de THOX (perfil, prompt pack, knowledge pack) tienen su propia titularidad.
- Sin benchmarks estandar publicados: no hay evidencia de calidad en MMLU, HumanEval o GSM8K para este paquete.
- Fecha de creacion en 2026 y cero descargas o likes en el momento de la consulta: ecosistema y validacion externa practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxMesh-MoE-30B
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Ejecucion en Ollama: `ollama run Thox-ai/thoxmesh-moe-30b`
- Descarga del packaging: `hf download Thox-ai/ThoxMesh-MoE-30B --local-dir ./ThoxMesh-MoE-30B`
- Papers, blogs, repos o demos adicionales: no disponibles en la informacion proporcionada.
