# staccs/lecore-qwen35-9b-assimilated

## Resumen

`staccs/lecore-qwen35-9b-assimilated` es un checkpoint publicado por el usuario staccs sobre el modelo base `Qwen/Qwen3.5-9B`. Se presenta como un "open bake": un experimento de asimilacion de circuitos holograficos (etiquetas HRR, FHRR, lecore, unicron) dentro de los pesos de un transformer de 9.653.104.368 parametros. El repositorio ocupa 22,4 GB e incluye cuatro shards de safetensors de 19,31 GB en total, tokenizer y ficheros de configuracion.

Su relevancia es limitada y debe interpretarse con cautela: la propia model card declara el estado de la bake como "OPEN" y documenta que la puerta de validacion (gate) falla en varios puntos criticos. En concreto, `stock-loader` falla porque el `config.json` declara la clase `Qwen3_5ForConditionalGeneration` mientras la receta apunta a `Qwen3_5ForCausalLM`, y `forward-reads-circuit` falla porque el checkpoint no contiene un mapa de pesos que materialice el circuito. El autor retira explicitamente afirmaciones de versiones anteriores de la card sobre circuitos SHA-256, QWork/1 o Leanify/1 presentes en los pesos.

Por tanto, no debe tratarse como un modelo listo para produccion ni como una mejora demostrada sobre Qwen3.5-9B: es un artefacto de investigacion en estado incompleto, con 159 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (familia `Qwen3_5ForConditionalGeneration`, `model_type: qwen3_5`), con capas de atencion lineal Gated DeltaNet y SwiGLU segun la model card |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo (solo safetensors en precision completa, 17,98 GiB de pesos); la card menciona "HRR gates" como tipo de cuantizacion, sin detalle |
| Idiomas soportados | ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4 shards, 19,31 GB totales) |

## Arquitectura y entrenamiento

El checkpoint deriva de `Qwen/Qwen3.5-9B` (commit upstream `c202236235762e1c871ad0ccb60c8ee5ba337b9a`) y conserva su arquitectura de transformer con capas de atencion lineal Gated DeltaNet y bloques SwiGLU. La model card indica que el "circuit site" previsto son las capas extra de atencion lineal, pero tambien advierte que el merge `rv1` existente ensancha y renombra tensores base, lo que impide cumplir la fila de identidad byte a byte con el modelo original.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. El proceso descrito es una "asimilacion" mediante el motor leCore 0.2.11 (Unicron assimilate + sample eval), operada por stacc el 2026-08-12. La card incluye una tabla de degradacion HRR referenciada al README de leCore y a `tests/test_degradation_table.py`, pero no se aportan cifras en la informacion disponible. El estado de la bake es "OPEN" y el modo declarado es "card revision (no weights changed)".

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3.5-9B.
- Capacidad multimodal de entrada imagen-texto a texto segun el pipeline declarado (`image-text-to-text` en los tags del Hub), aunque la card no detalla el soporte.
- Soporte previsto de tool calling con sintaxis nativa qwen_hermes/qwen35_xml (`<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`), pendiente de cablear segun la lista de trabajo abierta.
- Soporte de agentes y razonamiento multi-paso: no verificado en este commit.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles o no verificadas.
- Circuitos holograficos HRR/FHRR: planificados pero no demostrados; la fila `forward-reads-circuit` falla.

## Casos de uso

- Investigacion sobre circuitos holograficos en transformers: el repositorio sirve como banco de pruebas para estudiar si es posible inyectar memorias asociativas HRR/FHRR en capas de atencion lineal de un modelo Qwen3.5-9B, siempre que se complete la lista de trabajo abierta.
- Evaluacion de tecnicas de asimilacion (Unicron/leCore): util para reproducir el pipeline `assimilate` y comparar la degradacion HRR frente al modelo base usando `tests/test_degradation_table.py`.
- Analisis de conformidad y trazabilidad: el gate documentado (filas `stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace`, `node-invariant`) sirve como ejemplo de protocolo de verificacion para checkpoints experimentales.
- Estudio de compatibilidad de loaders: permite investigar el desajuste entre `Qwen3_5ForConditionalGeneration` y `Qwen3_5ForCausalLM` en transformers y vLLM.
- Base para experimentos de tool calling estructurado: si se completa `tool-slot`, podria usarse para probar emision de llamadas `sha256(hex)` y `leanify(fragment)` en la ranura nativa de herramientas de Qwen.
- Referencia negativa en auditorias de modelos: util para ilustrar como una model card puede declarar estado "OPEN" y retirar afirmaciones previas no verificadas.

No se recomienda su uso en atencion al cliente, generacion de codigo en produccion, agentes autonomos ni ninguna aplicacion con requisitos de fiabilidad mientras el gate no este en verde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye `runs/wikitext_ppl.log` (2,5 KB) y `runs/qwen72b_report.json` (1,7 KB), pero no se reproducen sus cifras en la model card ni en los metadatos consultados.

## Requisitos de hardware

- VRAM estimada para inferencia en safetensors de precision completa: aproximadamente 18,23 GiB totales segun la tabla de la card (17,98 GiB de pesos + overhead), lo que exige al menos 24 GB de VRAM.
- GPU recomendadas: la card indica compatibilidad con 24 GB, 36 GB y 128 GB (Strix Halo). En la practica, RTX 4090 (24 GB), A6000 (48 GB), A100 (40/80 GB), H100 (80 GB) y AMD Strix Halo con 128 GB de memoria unificada.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en precision completa; no hay GGUF cuantizado en el repo, por lo que no se puede ejecutar en GPUs de 8-16 GB sin cuantizar por cuenta propia.
- Opciones de despliegue: transformers y vLLM con safetensors. TensorFold (ROCm, MLX, MPS) esta en PRs abiertos (#4, #5, #6) y, segun la card, ningun checkpoint ha generado tokens aun.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| `staccs/lecore-qwen35-9b-assimilated` | 9,65 B | no disponible | apache-2.0 | experimental, gate en rojo | derivado de Qwen3.5-9B, sin benchmarks |
| `Qwen/Qwen3.5-9B` | ~9 B | no disponible en esta ficha | no disponible en esta ficha | estable | modelo base upstream; la comparativa directa no es posible sin datos de contexto y benchmarks |
| Alternativas de ~9 B (p. ej. Llama 3.1 8B, Mistral 7B) | 7-8 B | no disponible en esta ficha | licencias variables | estables | no se dispone de datos comparativos verificados en la informacion proporcionada |

No hay datos suficientes en la informacion proporcionada para una comparativa cuantitativa fiable con modelos de la misma categoria.

## Limitaciones y advertencias

- Estado experimental: la bake esta marcada como "OPEN" y varias filas del gate fallan (`stock-loader`, `forward-reads-circuit`) o estan pendientes (`base-identity`, `sha256-trace`, `leanify-trace`, `node-invariant`).
- El `config.json` declara `Qwen3_5ForConditionalGeneration` mientras la receta usa `Qwen3_5ForCausalLM`; el modelo puede no cargar correctamente con el loader estandar.
- No hay mapa de pesos que materialice el circuito holografico; las afirmaciones previas sobre circuitos SHA-256, QWork/1 y Leanify/1 en los pesos han sido retiradas por el autor.
- La card advierte que "una card no hace una bake; el forward pass si", lo que subraya que las capacidades declaradas no estan verificadas.
- Solo ingles declarado; sin datos de sesgos ni de riesgo de alucinacion especificos (heredados del modelo base, no documentados aqui).
- Licencia apache-2.0 permisiva para uso comercial, pero el estado tecnico del checkpoint desaconseja cualquier despliegue en produccion.
- No hay versiones cuantizadas (GGUF) en el repositorio; el despliegue en hardware de consumo requiere cuantizar manualmente.
- Los enlaces de la model card apuntan a un sitio externo (fullstacc.fun) y a un repositorio de GitHub (staccDOTsol/TensorFold) sin relacion tecnica directa con el modelo; deben tratarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/lecore-qwen35-9b-assimilated
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio TensorFold (PRs #4, #5, #6): https://github.com/staccDOTsol/TensorFold
- Sitio externo mencionado en la card: https://fullstacc.fun
- Resultados de busqueda web: los enlaces encontrados corresponden a un juego de cartas llamado STACCS (boardgamegeek.com, sticcy.cc, amazon.com/fr) y no guardan relacion con el modelo.
