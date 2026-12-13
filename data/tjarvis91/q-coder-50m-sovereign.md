# tjarvis91/Q-Coder-50M-Sovereign

## Resumen

Q-Coder-50M-Sovereign es un checkpoint de investigacion de 50 millones de parametros desarrollado por Thomas D. Jarvis (JE Horizon LLC) para la generacion de fragmentos cortos de codigo Python a partir de peticiones en lenguaje natural. Forma parte de la familia de especialistas Qovaryx y se presenta explicitamente como un artefacto exploratorio archivado, no como un asistente de programacion de proposito general. El modelo deriva por fine-tuning de una base entrenada desde cero, `tjarvis91/qovaryx-50m-scratch-base`, y emplea un decoder de arquitectura propia denominado `FinanceDecoder` con 12 capas, anchura de 512 y vocabulario de 32.000 tokens.

Su relevancia actual es limitada y de caracter documental: el autor lo marca como archivado (estado de diciembre de 2026) y aclara que no se ejecuta dentro de ningun instalador de escritorio en produccion. La aplicacion Qovaryx 3.1.22.0 distribuida en Microsoft Store es un rebalanceador determinista de carteras de ETF sin componentes de IA, por lo que este checkpoint no debe confundirse con el producto comercial.

La ficha resulta util para investigadores que quieran estudiar el diseno de decoders compactos y las practicas de evaluacion de la familia Qovaryx, incluyendo su tratamiento conservador de las metricas (correccion del intervalo de confianza de Clopper-Pearson frente al bootstrap degenerado). No es un modelo recomendable para despliegues reales de generacion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only custom (`FinanceDecoder` / `DecoderConfig`), ancho 512, 12 capas |
| Parametros totales | 50M (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`), mas `config.json`, `tokenizer.json` y `release.json` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de arquitectura personalizada, no compatible con `AutoModel` de Transformers. La configuracion publicada describe un decoder de anchura 512, 12 capas y vocabulario de 32.000 tokens. El cargador historico importa `FinanceDecoder` y `DecoderConfig` desde el paquete `bleeding_edge.model.decoder`, que no se incluye en el repositorio; el runtime compilado de Q-Office-Suite no sustituye a una instalacion del paquete fuente. Se trata, por tanto, de un artefacto de investigacion con dependencias de codigo no publicadas.

El modelo se obtiene por fine-tuning sobre la base `qovaryx-50m-scratch-base`, aunque el autor advierte que la base publica con nombre similar es un artefacto separado inicializado aleatoriamente, con vocabulario y pesos no intercambiables. No se detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion registrada en `release.json` corresponde a un fixture interno de 53 filas con metrica `exact_match`, obteniendo 53/53 (media 1.000).

## Capacidades

- Generacion de fragmentos cortos de codigo Python a partir de peticiones en lenguaje natural (tarea prevista, sin garantia de correccion).
- Generacion de texto en ingles como pipeline `text-generation`.
- Especializacion declarada en texto estructurado y clasificacion de ambito estrecho.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Estudio academico de decoders compactos: el checkpoint permite analizar el diseno de un decoder de 50M con vocabulario de 32.000 tokens y comparar su comportamiento con arquitecturas equivalentes en trabajos de investigacion sobre eficiencia.
- Reproduccion de experimentos de la familia Qovaryx: util para validar la metodologia de evaluacion descrita en `release.json` y contrastar el tratamiento estadistico de las metricas (intervalo de Clopper-Pearson).
- Generacion de esqueletos de funciones Python en entornos de prototipado aislados: el modelo puede producir snippets cortos que el desarrollador revisara y probara antes de integrarlos, dado que el autor advierte explicitamente de que la salida puede ser incorrecta o insegura.
- Docencia sobre limitaciones de modelos pequenos: sirve como ejemplo practico de por que un `exact_match` de 53/53 en un fixture interno no implica generalizacion a entradas arbitrarias o esquemas distintos.
- Analisis de provenance y licencias en artefactos de investigacion: el repositorio documenta de forma transparente las dependencias no incluidas y las salvedades sobre la procedencia de los datos de entrenamiento.
- Referencia para auditorias de model cards: el caso ilustra buenas practicas de divulgacion de incertidumbre estadistica y de separacion entre clasificacion y senal financiera.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Fixture interno (`exact_match`, n = 53) | 53/53 (media 1.000) | Intervalo de confianza binomial exacto del 95 % (Clopper-Pearson): [0.933, 1.000] |
| MMLU, HumanEval, GSM8K | no disponible | No publicados en la informacion disponible |

El autor advierte de que el `ci_lower: 1.0` registrado en `release.json` proviene de un bootstrap degenerado de varianza cero y no debe citarse como cota de confianza. Una muestra de 53 filas no establece rendimiento en entradas arbitrarias, documentos no familiares, esquemas distintos ni flujos desplegados.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa para 50M de parametros; el repositorio ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: no se puede usar vLLM, llama.cpp, Ollama ni TGI de forma estandar, ya que no es un `AutoModel` de Transformers y requiere el paquete fuente `bleeding_edge.model.decoder`, no incluido en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Q-Coder-50M-Sovereign | 50M | no disponible | Apache-2.0 | Pesos en HF, requiere paquete fuente no publicado |
| SmolLM-135M (HuggingFaceTB) | 135M | 2.048 tokens | Apache-2.0 | Estandar Transformers, ampliamente soportado |
| Qwen2.5-Coder-0.5B | 0,5B | 32.768 tokens | Apache-2.0 | Estandar Transformers, soporte en vLLM/Ollama |
| CodeGemma-2B | 2B | 8.192 tokens | Gemma license | Estandar Transformers |

La comparativa con SmolLM y Qwen2.5-Coder es orientativa: ambos son modelos mas grandes, con soporte nativo en ecosistemas de inferencia y con documentacion publica de benchmarks. Q-Coder-50M-Sovereign no ofrece datos comparables de rendimiento general ni un formato de despliegue estandar.

## Limitaciones y advertencias

- Checkpoint archivado: el autor lo declara artefacto exploratorio de investigacion y no forma parte de ningun instalador en produccion.
- Codigo generado potencialmente incorrecto o inseguro: debe revisarse y probarse antes de cualquier uso.
- No es un asistente de programacion de proposito general; la tarea prevista son snippets cortos de Python.
- Dependencia de codigo no publicada: el paquete `bleeding_edge.model.decoder` no esta incluido y el runtime compilado no lo sustituye.
- Compatibilidad rota con la base: el vocabulario y los pesos del scratch base publico no son intercambiables con este release.
- Evaluacion no representativa: 53/53 en un fixture interno no implica generalizacion; el `ci_lower: 1.0` del bootstrap degenerado no debe citarse.
- Solo ingles: el modelo no soporta castellano ni otros idiomas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado, pero inherente a un modelo de 50M entrenado para generacion.
- Licencia Apache-2.0 declarada, con salvedad explicita del autor sobre la procedencia de cada ejemplo de entrenamiento y dependencia downstream.
- Advertencia financiera: la clasificacion o el texto estructurado generado no constituyen senal de trading ni recomendacion de inversion.

## Enlaces

- Hugging Face: https://huggingface.co/tjarvis91/Q-Coder-50M-Sovereign
- Revision archivada: https://huggingface.co/tjarvis91/Q-Coder-50M-Sovereign/tree/022eef130e1a6ed2e3efe5ca7ab0c206ebe87a3a
- Modelo base: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Coleccion JE Horizon Research: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Papers de investigacion: https://jehorizon.com/research/
- Resumenes y citas en GitHub: https://github.com/jarvist0254/research
- Notas de investigacion publicas: https://github.com/thron-j/qovaryx-ai-research
- Registro de superficies y autoridad: https://jehorizon.com/status/
- Producto Qovaryx ETF rebalancer: https://jehorizon.com/qovaryx/
- Metodologia del rebalanceador: https://jehorizon.com/qovaryx/methodology/
- Informacion de la compania: https://jehorizon.com/llms.txt
- Discord de la comunidad: https://discord.gg/PtuHZDv5ju
- Soporte: support@jehorizon.com
