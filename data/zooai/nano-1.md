# zooai/nano-1

## Resumen

Zoo Nano-1 es un modelo de lenguaje causal de 4.000 millones de parametros (3.600 millones sin contar embeddings) desarrollado por zooai, una organizacion sin animo de lucro 501(c)(3). Se distribuye cuantizado en 4 bits para el framework MLX de Apple, con un peso en disco de aproximadamente 700 MB, y esta orientado a inferencia en dispositivos con recursos limitados (edge computing). La arquitectura declarada es Zen 3, derivada de la familia Qwen3, con 36 capas y atencion con GQA (32 cabezas de consulta y 8 de clave-valor).

Su rasgo diferencial es la conmutacion entre modo de razonamiento (thinking) y modo directo dentro de un mismo modelo, controlable mediante el parametro `enable_thinking` en la plantilla de chat. La ventana de contexto nativa es de 32.768 tokens, ampliable a 131.072 mediante escalado YaRN. El modelo se publica bajo licencia Apache 2.0 y se apoya en las versiones recientes de `transformers` (>= 4.52.4) y `mlx_lm` (>= 0.25.2).

La relevancia actual reside en que ofrece capacidades de razonamiento, agentes y soporte multilingue declarado (mas de 100 idiomas) en un paquete de menos de 1 GB apto para portatiles Apple Silicon y dispositivos de borde, un nicho con pocas alternativas abiertas de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Zen 3 Architecture, derivada de Qwen3) con GQA: 32 cabezas Q y 8 KV, 36 capas |
| Parametros totales | 4,0B (3,6B sin embeddings, segun model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | 4 bits (MLX 4-bit, peso ~700 MB) |
| Idiomas soportados | Declara soporte de mas de 100 idiomas y dialectos; el campo de idiomas del repo figura como no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx_lm`) |

## Arquitectura y entrenamiento

Zoo Nano-1 es un transformer causal denso de 36 capas con atencion de consulta agrupada (GQA) que reduce el numero de cabezas de clave-valor a 8 frente a 32 cabezas de consulta. La model card indica que el codigo de la Zen 3 Architecture se ha integrado en `transformers` (>= 4.52.4) y `mlx_lm` (>= 0.25.2), y que versiones anteriores de `transformers` (anteriores a 4.51.0) lanzan un error `KeyError: 'Zen 3 Architecture'`. El modelo se publica ya cuantizado a 4 bits en el formato de pesos de MLX, con un tamano de repositorio de 2,1 GB y un peso en memoria declarado de aproximadamente 700 MB.

La model card indica que el modelo ha pasado por pretraining y post-training, e incluye una cita generica a un articulo de arXiv (2309.00071) en los metadatos. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni los metodos concretos de alineacion (RLHF, DPO u otros). La innovacion tecnica destacada es la doble modalidad de inferencia: un interruptor `enable_thinking` (estricto, en la plantilla de chat) y un mecanismo adicional de "soft switch" mediante entrada del usuario, que permite alternar entre razonamiento explicito con etiquetas think y respuesta directa. La model card recomienda parametros de muestreo distintos para cada modo (temperatura 0,6 con TopP 0,95 y TopK 20 en modo thinking; temperatura 0,7 con TopP 0,8 y TopK 20 en modo directo) y advierte explicitamente contra la decodificacion voraz (greedy) en modo razonamiento por riesgo de degradacion y repeticiones infinitas.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (`apply_chat_template`).
- Razonamiento en modo thinking, activado por defecto y controlable con `enable_thinking`; apto para logica, matematicas y generacion de codigo segun la model card.
- Modo directo (non-thinking) para dialogo general de menor coste, tambien controlable mediante interruptor estricto o "soft switch" por entrada del usuario.
- Alineacion orientada a preferencias humanas declarada para escritura creativa, role-playing, dialogos multi-turno y seguimiento de instrucciones.
- Capacidades de agente con integracion de herramientas externas (tool calling / function calling) en ambos modos.
- Soporte multilingue declarado de mas de 100 idiomas y dialectos, con seguimiento de instrucciones y traduccion.
- Integracion documentada con APIs de SGLang y vLLM para el interruptor `enable_thinking`.
- Razonamiento en contexto largo hasta 131.072 tokens mediante YaRN.
- No se declaran capacidades de vision, audio ni multimodalidad en la informacion disponible.

## Casos de uso

- Asistentes en dispositivos de borde: con ~700 MB en 4 bits, el modelo puede ejecutarse en portatiles Apple Silicon sin GPU dedicada y responder en local a peticiones de chat, con una ventana de 32.768 tokens suficiente para conversaciones largas o documentos medios.
- Atencion al cliente automatizada: el soporte de dialogos multi-turno y el seguimiento de instrucciones permiten gestionar conversaciones con historial extenso; el modo directo (`enable_thinking=False`) reduce latencia en respuestas rutinarias.
- Asistente de programacion en local: el modo thinking y el soporte de tool calling permiten integrar al modelo en editores o scripts de compilacion para completar codigo, explicar errores y llamar a herramientas de analisis estatico sin enviar codigo a la nube.
- Agentes de automatizacion de tareas: la model card declara precision en integracion con herramientas externas en ambos modos, lo que permite encadenar llamadas a APIs (calendario, correo, busqueda) en flujos multi-paso controlados con el interruptor de razonamiento.
- Traduccion y procesamiento multilingue en el dispositivo: el soporte declarado de mas de 100 idiomas permite traduccion de textos cortos y seguimiento de instrucciones traducidas en entornos sin conectividad o con requisitos de privacidad de datos.
- Resumen y analisis de documentos largos: con contexto ampliable a 131.072 tokens mediante YaRN, el modelo puede resumir informes extensos o buscar informacion dentro de un documento cargado en el prompt.
- Clasificacion y extraccion de informacion ligera: el modo directo ofrece respuestas deterministas y de baja latencia para tareas de extraccion estructurada o clasificacion de texto en pipelines de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma mejora frente a modelos QwQ (en modo thinking) y a los instruct de la Zen 2 Architecture (en modo directo) en matematicas, generacion de codigo y razonamiento logico de sentido comun, pero no aporta cifras de MMLU, HumanEval, GSM8K ni de ningun otro conjunto de evaluacion.

## Requisitos de hardware

- VRAM estimada: aproximadamente 700 MB para la cuantizacion 4-bit publicada (segun la model card). El repositorio ocupa 2,1 GB, lo que probablemente incluye ficheros adicionales; no se detalla la composicion.
- Backend principal: MLX (Apple Silicon), con soporte documentado en `mlx_lm` >= 0.25.2. La model card menciona ademas APIs de SGLang y vLLM para el interruptor `enable_thinking`, pero la cuantizacion 4-bit publicada es especifica de MLX; la compatibilidad con CUDA no esta confirmada en la informacion disponible.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max) es el objetivo declarado por el formato MLX. Para SGLang y vLLM no se especifican GPUs concretas.
- Cabe en GPU de consumo: si, en los Mac con chip Apple Silicon, dado el peso de ~700 MB; no se confirma el soporte en GPU NVIDIA consumer en el formato publicado.
- Opciones de despliegue: `mlx_lm`, SGLang, vLLM, y cualquier entorno de Python con `transformers` >= 4.52.4.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / backend | Notas |
|---|---|---|---|---|---|
| Zoo Nano-1 | 4,0B (denso) | 32.768 (131.072 con YaRN) | Apache 2.0 | safetensors MLX 4-bit | Modo thinking conmutable; orientado a edge |
| Qwen3 4B | ~4B (familia citada como base) | no disponible en esta ficha | no disponible en esta ficha | no disponible | Referencia de la arquitectura Zen 3 |
| Zen 2 Architecture instruct | no disponible | no disponible | no disponible | no disponible | Comparacion citada por la model card sin cifras |
| QwQ | no disponible (modelo citado como QwQ-32B en la model card) | no disponible | no disponible | no disponible | Solo se cita en el texto de la model card |

La informacion disponible no incluye datos tabulados de modelos comparables; la model card menciona a QwQ y a los instruct de Zen 2 como referencias cualitativas sin resultados numericos.

## Limitaciones y advertencias

- No se han publicado benchmarks; las afirmaciones de rendimiento de la model card (mejora en matematicas, codigo y razonamiento) no están respaldadas por cifras verificables en la informacion disponible.
- Riesgo de alucinacion no evaluado: al ser un modelo de 4B parametros, la fidelidad factual en tareas abiertas puede degradarse; no hay evaluaciones publicadas de calibracion o verdacidad.
- Sesgos conocidos: no se documentan sesgos concretos ni datos de composicion del dataset de entrenamiento.
- Limitaciones de idioma: la model card declara mas de 100 idiomas, pero el campo de idiomas del repo figura como no disponible y no hay evaluaciones por idioma; el rendimiento en lenguas minoritarias es desconocido.
- En modo thinking se recomienda no usar decodificacion voraz; hacerlo puede producir repeticiones infinitas y degradacion de calidad segun la model card.
- Compatibilidad: requiere `transformers` >= 4.52.4 y `mlx_lm` >= 0.25.2; versiones anteriores fallan con `KeyError: 'Zen 3 Architecture'`.
- El formato publicado es MLX 4-bit; el despliegue en GPU NVIDIA con vLLM o SGLang no esta confirmado en los artefactos disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; conviene revisar el fichero LICENSE del repositorio.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano real de los pesos ni los requisitos de VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zooai/nano-1
- Licencia: https://huggingface.co/zooai/nano-1/blob/main/LICENSE
- Sitio del autor: https://zoo.ngo/
- Sitio del ecosistema: https://zoo.ai
- GitHub del autor: https://github.com/zoo-ai
- Articulo de arXiv citado en los metadatos: https://arxiv.org/abs/2309.00071
