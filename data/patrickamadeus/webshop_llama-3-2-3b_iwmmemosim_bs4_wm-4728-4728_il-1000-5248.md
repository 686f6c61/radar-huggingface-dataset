# patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.1000.5248

## Resumen

Checkpoint intermedio de un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` sobre el entorno WebShop (compra online simulada), publicado por el usuario `patrickamadeus` dentro de su proyecto `imagined-experience`. El modelo se entrena en dos fases: primero como modelo del mundo (world model) sobre 18.911 transiciones (estado, accion) -> siguiente observacion, y despues como politica de imitacion sobre 15.678 trayectorias expertas del dataset Early Experience de WebShop. Los pesos publicados corresponden al paso 1.000 de una agenda de 5.248 pasos en la segunda fase, es decir, un snapshot a aproximadamente 0,26 epocas de la etapa de imitacion.

Es un modelo de investigacion, no un asistente generalista: su proposito es evaluar si el preentrenamiento como world model mejora el aprendizaje por imitacion en tareas de agente web. La relevancia es acotada pero concreta: sirve como referencia reproducible de una ablacion concreta (brazo IWMmemosim) y demuestra el coste y los resultados de un pipeline de SFT completo con LlamaFactory sobre un modelo de 3.606 millones de parametros.

El repo ocupa 7,2 GB, con 30 descargas y 0 likes en el momento de la consulta, y la model card documenta la configuracion exacta, los hashes del dataset y el commit de git para reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (max length de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible (heredados de Llama-3.2-3B-Instruct, sin evaluacion propia) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso de 3.606 millones de parametros con atencion causal estandar y contexto de 4.096 tokens en el entrenamiento aplicado. El ajuste es completo (full fine-tune), no LoRA, realizado con LlamaFactory SFT en bf16, optimizador paged AdamW 8-bit, learning rate 1e-5, agenda coseno con 3 % de warmup por etapa y semilla 0.

El entrenamiento tiene dos etapas encadenadas. La primera, `WM.4728.4728`, entrena el modelo como world model sobre 18.911 filas de transiciones (estado, accion) -> siguiente observacion; esas filas mezclan transiciones expertas con la observacion real siguiente y alternativas generadas por Llama-3.2-3B-Instruct con MemoSim r2 (Qwen3.8-27B-FP8 con memoria completa). Esta etapa se completa con 1,00 epoca (4.728 pasos de 4.728). La segunda, `IL.1000.5248`, parte de los pesos de la primera y entrena imitacion sobre 15.678 filas expertas del split `webshop/expert_sft.jsonl` de `osunlp/early-experience`; el checkpoint publicado esta en el paso 1.000 de 5.248 (0,26 epocas). El batch efectivo es de 4 filas por paso y el estado del optimizador no se publica, solo los pesos.

La innovacion metodologica es la propia ablacion: comparar si un modelo del mundo entrenado con observaciones reales y simuladas mejora la politica resultante frente a entrenar solo con imitacion. El nombre del brazo (`IWMmemosim`) identifica esa variante dentro del proyecto `imagined-experience`.

## Capacidades

- Generacion de texto autoregresiva en el dominio de interacciones de compra online (observaciones de pagina y acciones de busqueda o seleccion de producto).
- Actuacion como politica de agente en WebShop: dado un historial de observaciones, emitir la siguiente accion.
- Actuacion como world model: predecir la siguiente observacion a partir de un estado y una accion.
- Razonamiento multi-paso limitado a 15 pasos de interaccion en la evaluacion publicada.
- Soporte de tool calling y function calling: no disponible de forma nativa; el modelo se entrena para emitir acciones en el formato del entorno WebShop, no para APIs genericas.
- Capacidades multilingues: no evaluadas; hereda el comportamiento del base Instruct pero el ajuste es solo en ingles del dataset WebShop.
- Modo thinking, vision y audio: no disponibles.

## Casos de uso

- Investigacion en aprendizaje de agentes web: usar el checkpoint como punto de partida o como referencia de ablacion en experimentos de world models frente a imitacion pura, aprovechando que la configuracion y los hashes del dataset estan documentados.
- Simulacion de entorno de compra: emplear la faceta de world model para predecir la siguiente observacion ante una accion y construir un simulador ligero de WebShop sin acceso al entorno real.
- Evaluacion reproducible de politicas: el modelo permite replicar la metrica publicada (256 episodios, 15 pasos, temperatura 0,4) y comparar variantes de entrenamiento con el mismo protocolo.
- Generacion de datos sinteticos de transiciones: a partir de estados del dataset Early Experience, generar observaciones alternativas para aumentar el conjunto de entrenamiento de otros agentes.
- Estudio de degradacion por checkpoints intermedios: al ser un snapshot al 0,26 de epocas de la etapa de imitacion, sirve para analizar como evoluciona el rendimiento con el numero de pasos.
- Docencia y formacion en pipelines de SFT: ejemplo completo y documentado de ajuste fino con LlamaFactory, incluyendo nombres de checkpoint, agenda y reproducibilidad.
- Base para ajustes posteriores en tareas de agente: al estar ya adaptado a un dominio de acciones estructuradas, puede servir de inicializacion para otros entornos con formato similar.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Contexto de evaluacion |
|---|---|---|---|
| WebShop | Success rate | 10,5 | 256 episodios, seeds 1000+, 1.000 productos, objetivos sinteticos, 15 pasos, temperatura 0,4 |
| WebShop | Score | 60,9 | Mismo protocolo; pesos en el update 1.000 de 5.248 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo de pesos, mas cache KV; con contexto de 4.096 tokens y batch pequeno, del orden de 9-11 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB. No se publican cuantizaciones oficiales, por lo que habria que generarlas con herramientas externas.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para entrenamiento y evaluacion a batch alto; para inferencia, RTX 4090 (24 GB) o RTX 3090 (24 GB) con holgura en bf16.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o superiores en bf16 con contexto moderado, y en tarjetas de 8 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama tras convertir a GGUF; al ser un Llama 3.2 estandar, el soporte de herramientas es amplio.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (webshop_Llama-3.2-3B_IWMmemosim) | 3,606 B | 4.096 | Success 10,5; Score 60,9 | llama3.2 | Hugging Face, 30 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,606 B | 4.096 | no disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Llama-3.2-1B-Instruct | 1,24 B | 4.096 | no disponible | llama3.2 | Hugging Face |
| Llama-3.1-8B-Instruct | 8,03 B | 131.072 | no disponible | llama3.1 | Hugging Face |

La comparativa con alternativas de la misma tarea (agentes WebShop) no esta disponible en la informacion proporcionada; no se han encontrado resultados de otros modelos bajo el mismo protocolo de evaluacion.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 1.000 de 5.248 en la etapa de imitacion (0,26 epocas), por lo que el rendimiento puede estar por debajo del modelo al final de la agenda.
- Dominio muy restringido: entrenado exclusivamente con datos de WebShop en ingles; no es un asistente general y su comportamiento fuera de ese formato de acciones no esta caracterizado.
- Success rate bajo (10,5): la tasa de exito en la tarea es limitada, lo que desaconseja su uso en produccion como agente autonomo de compra.
- Riesgo de alucinacion en observaciones: la faceta de world model se entrena tambien con observaciones generadas por otro modelo (MemoSim r2), lo que puede introducir observaciones irreales.
- Idiomas: no hay evaluacion multilingue; se asume herencia del base Instruct, pero el ajuste puede degradar el comportamiento fuera del ingles.
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial para empresas por encima de 700 millones de usuarios mensuales y requisitos de atribucion ("Built with Llama").
- Reproducibilidad parcial: el estado del optimizador no se publica, solo los pesos y la configuracion en `resume/`; reanudar el entrenamiento exacto no es posible sin el.
- Sin cuantizaciones oficiales ni pipeline declarado en el Hub; el uso en produccion requiere conversion y validacion propias.
- Modelo de investigacion con 30 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.1000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset Early Experience (WebShop): https://huggingface.co/datasets/osunlp/early-experience
