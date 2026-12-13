# tjarvis91/Q-FinCite-50M-Sovereign

## Resumen

Q-FinCite-50M-Sovereign es un checkpoint de investigacion de 50 millones de parametros desarrollado por Thomas D. Jarvis (JE Horizon LLC) dentro de la familia de especialistas Qovaryx. Su tarea prevista es redactar respuestas que incluyan anclas (citas) hacia extractos de informes financieros (filings) proporcionados en el propio contexto de entrada. No es un modelo de proposito general ni un sistema de analisis financiero validado: el autor lo describe explicitamente como un artefacto de investigacion exploratoria archivado.

Tecnicamente es un decoder-only de arquitectura transformer con anchura 512, 12 capas y vocabulario de 32.000 tokens, afinado a partir del checkpoint base `tjarvis91/qovaryx-50m-scratch-base`. El repositorio ocupa 0,2 GB y distribuye pesos en formato PyTorch (`pytorch_model.pt`), no en safetensors ni GGUF. No es un release compatible con `AutoModel` de Transformers: requiere importar `FinanceDecoder` y `DecoderConfig` desde el paquete `bleeding_edge.model.decoder`, que no se incluye en el repositorio.

Su relevancia es limitada y de caracter metodologico: sirve como ejemplo de evaluacion honesta de un modelo pequeño (el autor corrige el intervalo de confianza degenerado de su propio fixture y advierte de que la clasificacion no constituye senal de trading). Para produccion o investigacion aplicada sobre informes financieros reales no es una opcion adecuada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (clase `FinanceDecoder`) |
| Parametros totales | 50M (aproximado, segun nombre del modelo) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo checkpoint PyTorch en fp32/fp16 sin confirmar) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`); tokenizer en `tokenizer.json` |
| Anchura (hidden size) | 512 |
| Numero de capas | 12 |
| Tamano de vocabulario | 32.000 |
| Modelo base | `tjarvis91/qovaryx-50m-scratch-base` (finetune) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

La configuracion publicada describe un decoder personalizado con anchura 512, 12 capas y vocabulario de 32.000 tokens, implementado en la clase `FinanceDecoder` con su `DecoderConfig`. No es un modelo estandar de la libreria Transformers y su cargador historico depende del paquete fuente `bleeding_edge.model.decoder`, que no se distribuye en el repositorio; el runtime compilado de Q-Office-Suite no sustituye a esa instalacion desde fuente. El checkpoint base `qovaryx-50m-scratch-base` es un artefacto separado inicializado aleatoriamente y su vocabulario y pesos no son intercambiables con este release.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado mas alla del propio finetune. La model card no documenta innovaciones de inferencia (decodificacion especulativa, atencion lineal, etc.). El unico dato de evaluacion es un fixture interno de 60 filas con metrica de citacion, que el propio autor califica de insuficiente para establecer rendimiento general.

## Capacidades

- Generacion de texto orientada a redactar respuestas con anclas o citas hacia extractos de informes financieros incluidos en el contexto.
- Tarea especializada de citacion de documentos (filing citation), no generacion abierta de proposito general.
- Idioma: unicamente ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- No se documenta capacidad multilingue.
- No se documenta capacidad de codigo ni matematicas.

## Casos de uso

- Prototipado de investigacion sobre citacion de documentos: util para experimentar con tecnicas de anclaje de respuestas a extractos de texto en un modelo pequeño y de bajo coste computacional.
- Reproduccion de experimentos academicos: sirve como punto de partida para comparar estrategias de citacion en dominios financieros con modelos de 50M, siempre sobre datos sinteticos o publicos.
- Docencia y divulgacion: ejemplo de model card con evaluacion honesta y correccion de intervalos de confianza, util en cursos sobre evaluacion de modelos.
- Pruebas de infraestructura de inferencia local: su tamano (0,2 GB) permite validar pipelines de carga de checkpoints PyTorch personalizados en entornos de desarrollo.
- Estudio de dependencias de codigo: permite analizar el acoplamiento entre checkpoint y paquete fuente (`bleeding_edge.model.decoder`) en arquitecturas no estandar.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion, analisis financiero real ni ningun flujo con requisitos de precision o seguridad, dado su caracter de artefacto archivado.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Contexto |
|---|---|---|
| Metrica de citacion (fixture interno) | 60 / 60 (media = 1.000) | n = 60 filas, holdout interno |
| Intervalo de confianza 95% (Clopper-Pearson) | [0.940, 1.000] | Correccion del autor sobre el bootstrap degenerado |
| Intervalo reportado originalmente | ci_lower = 1.0 | Bootstrap de varianza cero, no valido como cota |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte explicitamente de que el fixture de n = 60 no establece rendimiento en entradas arbitrarias, documentos no familiares, esquemas distintos ni flujos desplegados.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 50M de parametros (aproximadamente 200 MB de pesos mas overhead de activaciones y contexto), aunque no se confirma el tipo de dato del checkpoint.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, GTX 1660, etc.) e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: no compatible con vLLM, TGI, llama.cpp u Ollama de forma estandar, al no ser un modelo Transformers `AutoModel` ni distribuirse en GGUF. Requiere el paquete fuente `bleeding_edge.model.decoder` y carga manual del checkpoint PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Q-FinCite-50M-Sovereign | 50M | no disponible | Apache-2.0 | PyTorch custom | Checkpoint archivado, requiere paquete fuente |
| SmolLM-135M (HuggingFace) | 135M | 2.048 tokens | Apache-2.0 | safetensors, GGUF | Estandar Transformers, ampliamente soportado |
| GPT-2 small (OpenAI) | 124M | 1.024 tokens | MIT | safetensors, PyTorch | Estandar Transformers |
| TinyLlama-1.1B | 1.1B | 2.048 tokens | Apache-2.0 | safetensors, GGUF | Estandar Transformers |

La comparativa es orientativa: Q-FinCite es un especialista de dominio con arquitectura no estandar y soporte de herramientas limitado, mientras que los alternativos son modelos de proposito general con ecosistema de despliegue maduro. No hay datos de benchmarks comparables entre ellos en la informacion disponible.

## Limitaciones y advertencias

- Artefacto archivado: el autor indica que no se ejecuta en ningun instalador de escritorio en produccion; la app Qovaryx actual es un rebalanceador determinista no basado en IA.
- No es un sistema de analisis financiero validado ni una recomendacion de inversion; la clasificacion no constituye senal de trading.
- Evaluacion insuficiente: el fixture de 60 filas no establece rendimiento en entradas arbitrarias, documentos no familiares, esquemas distintos o flujos desplegados.
- El intervalo de confianza original (ci_lower = 1.0) es degenerado; la cota correcta de Clopper-Pearson es [0.940, 1.000].
- Dependencia de codigo no distribuida: requiere el paquete `bleeding_edge.model.decoder`, ausente del repositorio; el runtime compilado no es sustituto.
- Incompatibilidad con el checkpoint base publico: vocabulario y pesos no intercambiables.
- Solo ingles; sin soporte documentado de tool calling, agentes, vision ni audio.
- Riesgo de alucinacion no cuantificado; el autor recomienda verificar hechos y anclas contra el filing original.
- Licencia Apache-2.0 declarada, pero el autor no certifica la procedencia ni licencia de cada ejemplo de entrenamiento historico, componente de runtime o dependencia downstream.
- Sin benchmarks estandar publicados (MMLU, HumanEval, GSM8K u otros).

## Enlaces

- Hugging Face: https://huggingface.co/tjarvis91/Q-FinCite-50M-Sovereign
- Revision archivada: https://huggingface.co/tjarvis91/Q-FinCite-50M-Sovereign/tree/21290c5834cb63f5fac8d7616d6c00e3ba3fe03c
- Modelo base: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Papers de investigacion JE Horizon: https://jehorizon.com/research/
- Resumenes y citas en GitHub: https://github.com/jarvist0254/research
- Coleccion en Hugging Face: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Registro de superficies y autoridad: https://jehorizon.com/status/
- App Qovaryx ETF rebalancer: https://jehorizon.com/qovaryx/
- Metodologia del rebalanceador: https://jehorizon.com/qovaryx/methodology/
- Notas de investigacion publicas: https://github.com/thron-j/qovaryx-ai-research
- Informacion de la empresa: https://jehorizon.com/llms.txt
- Discord comunitario: https://discord.gg/PtuHZDv5ju
- Soporte: support@jehorizon.com
