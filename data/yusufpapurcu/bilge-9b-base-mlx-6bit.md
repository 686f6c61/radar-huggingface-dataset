# yusufpapurcu/Bilge-9B-base-mlx-6bit

## Resumen

Bilge-9B-base-mlx-6bit es una cuantizacion comunitaria en 6 bits del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (el centro de investigacion en informatica y matematicas aplicadas del consejo cientifico y tecnologico de Turquia). La conversion la firma el usuario independiente yusufpapurcu y no cuenta con el respaldo oficial de TÜBİTAK. El modelo original es un transformer causal de tipo Qwen3ForCausalLM con aproximadamente 9.030 millones de parametros, orientado a generacion de texto en turco e ingles.

El interes de esta publicacion es doble: por un lado, da acceso al modelo turco de referencia en un formato optimizado para Apple Silicon mediante MLX, lo que permite ejecutarlo en Macs con memoria unificada sin necesidad de GPUs dedicadas; por otro, aplica cuantizacion afina de 6 bits con group size 64, un compromiso entre calidad y huella de memoria que se situa por encima de las cuantizaciones habituales de 4 bits.

Se trata de un modelo base, no ajustado para instrucciones ni para chat, por lo que su uso natural es el fine-tuning posterior o la generacion de texto sin formato conversacional. La licencia bilge-community-1.0 es propia y no equivale a una licencia open source estandar, algo que conviene revisar antes de cualquier despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3ForCausalLM), decodificador denso |
| Parametros totales | 9.031.693.312 (~9,03 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 6 bits afina (affine), group size 64, ~6,500 bits/peso |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License Agreement) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer causal denso de la familia Qwen3, con 9.030 millones de parametros. Al ser un modelo base preentrenado, no ha pasado por fases de ajuste por instrucciones ni por alineamiento con RLHF o DPO, al menos no en la version que aqui se distribuye. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineamiento empleadas en el modelo original; esa informacion deberia consultarse en la ficha de BILGEM-AI/Bilge-9B-base.

La innovacion tecnica de esta publicacion concreta es la cuantizacion: se ha aplicado cuantizacion afina de 6 bits con group size 64 mediante mlx-lm 0.32.2 sobre mlx 0.32.5, lo que resulta en aproximadamente 6,500 bits por peso. Esto reduce el peso del repositorio a 7,3 GB y permite la inferencia en hardware Apple Silicon con memoria unificada, manteniendo una precision superior a las cuantizaciones de 4 bits habituales. No se documentan en la informacion disponible otras innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en turco e ingles, propia de un modelo base.
- Razonamiento y conocimiento general derivados del preentrenamiento, sin garantia de formato conversacional.
- Generacion de codigo y matematicas como capacidad emergente del preentrenamiento, no evaluada en la informacion disponible.
- Punto de partida para fine-tuning supervisado, ya que al ser un modelo base no incorpora sesgos de formato de chat.
- Inferencia optimizada en Apple Silicon mediante la libreria MLX.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Fine-tuning para turco: el modelo base sirve como punto de partida para ajustar tareas especificas en turco (clasificacion, extraccion, resumen) sin los sesgos de formato de un modelo chat.
- Generacion de texto en local en Mac: gracias a la cuantizacion MLX de 6 bits, se puede ejecutar en un Mac con memoria unificada suficiente para prototipado y experimentacion sin GPU dedicada.
- Investigacion linguistica en turco: permite estudiar el comportamiento de un modelo entrenado especificamente para turco frente a modelos multilingues genericos.
- Generacion de continuaciones y completado de texto: uso directo como modelo base para tareas de continuacion sin instrucciones.
- Base para destilacion o experimentos de cuantizacion: util como referencia para comparar calidad entre 4, 6 y 8 bits en el ecosistema MLX.
- Educacion y docencia: permite ilustrar el flujo de conversion de un modelo Hugging Face a MLX y la evaluacion de cuantizaciones en hardware de consumo.
- Prototipado de aplicaciones de traduccion turco-ingles: aunque no es un modelo de traduccion especifico, su cobertura bilingue permite experimentos iniciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 7,3 GB en pesos de 6 bits; la inferencia requiere al menos esa cantidad de memoria unificada mas overhead de activaciones y cache KV.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente; un equipo con 16 GB puede cargar el modelo, aunque 24 GB o mas ofrece margen para contextos largos.
- GPU dedicadas: el formato MLX esta pensado para Apple Silicon; para NVIDIA seria necesario reconvertir a otro formato, no disponible en esta publicacion.
- Despliegue: mlx-lm (comandos `mlx_lm.generate` y API Python `load`/`generate`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B-base-mlx-6bit | 9,03 B | No disponible | bilge-community-1.0 | MLX safetensors 6 bits | Hugging Face |
| BILGEM-AI/Bilge-9B-base | 9,03 B | No disponible | bilge-community-1.0 | safetensors (original) | Hugging Face |
| Qwen3-8B (referencia de familia) | ~8 B | No disponible | No disponible | safetensors, GGUF | Hugging Face |

La comparativa con alternativas de la misma categoria queda limitada por la falta de datos publicados de benchmarks y de contexto en la informacion disponible. El modelo original de BILGEM es la referencia directa; la familia Qwen3 es la arquitectura de origen, pero no se dispone de cifras comparativas verificadas en esta ficha.

## Limitaciones y advertencias

- Es un modelo base: no esta ajustado para instrucciones ni para chat, por lo que respondera con continuaciones de texto y no con respuestas formateadas.
- La cuantizacion a 6 bits introduce una perdida de calidad respecto al modelo original en precision completa; no se documenta la magnitud de esa perdida.
- Riesgo de alucinacion propio de un modelo de lenguaje de 9 B sin alineamiento; no hay evaluaciones de fidelidad publicadas.
- Cobertura linguistica limitada a turco e ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- La licencia bilge-community-1.0 no es una licencia open source estandar; es imprescindible revisar LICENSE, NOTICE y TRADEMARK.md antes de cualquier uso comercial o redistribucion.
- Esta conversion es no oficial: TÜBİTAK y TÜBİTAK BİLGEM no la respaldan ni la soportan.
- El formato MLX restringe el despliegue a Apple Silicon; no hay versiones GGUF ni para CUDA en este repositorio.
- No se dispone de informacion sobre sesgos conocidos, longitud de contexto ni limites de idioma mas alla de los indicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yusufpapurcu/Bilge-9B-base-mlx-6bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Documentacion de MLX: https://ml-explore.github.io/mlx/
