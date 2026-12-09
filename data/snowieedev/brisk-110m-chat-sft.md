# snowieedev/brisk-110m-chat-sft

## Resumen

Brisk-110m-chat-sft es un modelo de lenguaje causal de tipo decoder-only de aproximadamente 110 millones de parametros, desarrollado por el usuario snowieedev y publicado en Hugging Face bajo licencia MIT. Se trata de un modelo construido desde cero en Python y PyTorch, sin partir de pesos preentrenados de terceros, e incluye un tokenizador Byte-Level BPE propio de 32.000 entradas. El modelo ha sido sometido a un proceso de ajuste supervisado (SFT) para tareas de instruccion y chat en formato de un solo turno.

La relevancia de este modelo es fundamentalmente educativa y de investigacion: sirve como referencia para estudiar el ciclo completo de construccion de un LLM (tokenizador, arquitectura, preentrenamiento y SFT) en un tamano manejable que cabe en cualquier GPU de consumo. No obstante, sus dimensiones y datos de entrenamiento son muy limitados: el autor indica que el preentrenamiento se realizo sobre un corpus Python de aproximadamente 3,04 millones de tokens, lo que restringe severamente sus capacidades practicas.

El contexto maximo es de 512 tokens, el vocabulario es de 32.000 entradas y los embeddings de entrada y salida estan atados. El modelo esta pensado para experimentacion ligera con instrucciones, no para sintesis de codigo en produccion ni para razonamiento de contexto largo, tal y como advierte el propio autor en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (custom, "brisk") |
| Parametros totales | 110.025.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (`max_seq_len`) |
| Tipos de cuantizacion | no disponible (pesos en `pytorch_model.bin`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state_dict compatible con `weights_only=True`), `config.json`, tokenizer en `vocab.json` / `merges.txt` / `tokenizer_config.json` |
| Tamano del vocabulario | 32.000 (Byte-Level BPE custom) |
| Dimension oculta (`d_model`) | 768 |
| Capas (`n_layers`) | 12 |
| Cabezas de atencion (`n_heads`) | 12 |
| Tamano feed-forward (`d_ff`) | 3072 |
| Embeddings atados | si |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only clasico con 12 capas, 768 dimensiones ocultas, 12 cabezas de atencion y una capa feed-forward de 3072 unidades, con embeddings de palabra atados entre entrada y salida. El tokenizador es un Byte-Level BPE propio de 32.000 entradas, entrenado especificamente para este modelo. No se emplean mecanismos MoE, atencion lineal ni decodificacion especulativa; se trata de una implementacion convencional de atencion completa sobre una ventana de 512 tokens.

El entrenamiento consta de varias fases segun la informacion disponible: una fase 2 de preentrenamiento sobre un corpus Python pequeno (aproximadamente 3,04 millones de tokens) y una fase 3 de ajuste supervisado (SFT) con contexto de 512 tokens y un formato de prompt de un solo turno con marcadores `### System:`, `### User:` y `### Assistant:`. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni la composicion detallada del dataset de SFT. El checkpoint exportado es `brisk_sft_full_best.pt`, y el repositorio incluye un paquete `brisk/` y un script `inference.py` para carga local o descarga desde el Hub.

## Capacidades

- Generacion de texto autoregresiva en ingles con un contexto maximo de 512 tokens.
- Respuesta a instrucciones de un solo turno mediante el formato `### System:` / `### User:` / `### Assistant:`.
- Conversacion basica de chat en ingles (el ejemplo verificado responde "Hi! I am Brisk. What can I help you?").
- Generacion con temperatura configurable (incluida decodificacion greedy con `temperature=0.0`).
- Ejecucion en modo CLI (`python inference.py --prompt ...` y `python inference.py --chat`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Experimentacion educativa sobre el ciclo completo de un LLM: permite estudiar tokenizacion, preentrenamiento y SFT en un modelo que cabe en cualquier GPU de consumo, con codigo fuente incluido en el repositorio.
- Pruebas de integracion de pipelines de inferencia: el paquete `brisk/` y `inference.py` permiten validar carga de checkpoints, generacion y configuracion de decodificacion antes de escalar a modelos mayores.
- Demostraciones de chat de un solo turno en entornos controlados: adecuado para prototipos de interfaz conversacional donde la calidad de respuesta no es critica.
- Benchmarking de infraestructura: al ser un modelo pequeno con contexto de 512 tokens, sirve para medir latencia y throughput de frameworks propios sin coste de GPU elevado.
- Investigacion sobre tokenizadores Byte-Level BPE: el vocabulario custom de 32.000 entradas permite analizar el impacto del tokenizador en un modelo de escala reducida.
- Docencia y talleres: ejemplo reproducible de un transformer decoder-only con pesos atados y formato de prompt definido, util para explicar conceptos de arquitectura y ajuste supervisado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5 GB en precision completa (fp32) para los 110 M de parametros, mas el overhead del runtime de PyTorch; en fp16 aproximadamente 0,25 GB. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100). El modelo no requiere aceleradores de gama alta.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas e incluso en CPU para inferencia basica.
- Opciones de despliegue: el repositorio proporciona `inference.py` y el paquete `brisk/` para carga local o desde el Hub mediante PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos en GGUF no es directamente compatible con llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| brisk-110m-chat-sft | 110 M | 512 | MIT | Hugging Face | Modelo custom desde cero, corpus de ~3,04 M tokens, solo ingles |
| GPT-2 small | 124 M | 1024 | MIT | Hugging Face | Referencia clasica de escala similar; preentrenado en corpus web mucho mayor |
| TinyLlama-1.1B | 1,1 B | 2048 | Apache 2.0 | Hugging Face | Un orden de magnitud mayor; entrenado con ~3 B tokens |
| Qwen2.5-0.5B | 0,5 B | 32.768 | Apache 2.0 | Hugging Face | Mayor escala y contexto; multilingue y con soporte de tool calling |

La comparacion es orientativa: brisk-110m-chat-sft se distingue por ser un ejercicio de construccion desde cero con licencia permisiva, pero su volumen de entrenamiento (~3,04 M tokens) es orders of magnitude inferior al de los modelos de referencia de su categoria, lo que se traduce en una calidad de generacion muy limitada fuera de dominios triviales.

## Limitaciones y advertencias

- Entrenado sobre un corpus Python muy pequeno (~3,04 millones de tokens en fase 2), lo que provoca una capacidad de generalizacion muy baja y alta probabilidad de respuestas incoherentes o repetitivas.
- Solo soporta ingles; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Contexto maximo de 512 tokens, insuficiente para razonamiento de contexto largo o documentos extensos.
- Formato de prompt de un solo turno: no esta disenado para conversaciones multi-turno complejas ni para mantener estado entre interacciones.
- Riesgo elevado de alucinacion y de generar contenido factualmente incorrecto, dado el limitado corpus de entrenamiento.
- No se documentan evaluaciones de sesgo, seguridad ni alineacion; no se recomienda su uso en produccion ni en aplicaciones orientadas a usuarios finales.
- El autor lo declara explicitamente para investigacion, experimentacion educativa y pruebas ligeras de instrucciones, no para sintesis de codigo en produccion.
- La licencia MIT permite uso comercial, pero las limitaciones tecnicas hacen inviable su uso comercial realista sin un reentrenamiento sustancial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/snowieedev/brisk-110m-chat-sft
- Perfil del autor: https://huggingface.co/snowieedev
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
