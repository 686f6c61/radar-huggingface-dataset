# patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.4000.5234

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` sobre tareas de hogar en entorno textual del benchmark ALFWorld (TextWorld). Lo publica el usuario `patrickamadeus` como parte del proyecto `imagined-experience`, en el que se entrena al modelo primero como world model (predecir la siguiente observación a partir de estado y acción) y después con imitación de transiciones expertas. El resultado es un agente para entornos textuales de tipo ALFWorld, no un modelo de propósito general.

El checkpoint corresponde al paso 4.000 de una planificación de 5.234 pasos de la segunda etapa (IL), tras haber completado 5.299 pasos de la primera etapa (WM). La arquitectura subyacente es la de Llama 3.2 3B (transformer denso) con 3.606.752.256 parámetros totales y ventana de contexto de 4.096 tokens según la configuración de entrenamiento. La licencia es la Llama 3.2 Community License.

Es relevante porque documenta un pipeline de entrenamiento reproducible (configuración, hashes de dataset y commit en `resume/`) que combina world modeling con imitación en ALFWorld, y reporta una tasa de éxito del 77,3 % en 128 episodios del split seen del benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2 3B, decoder-only) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 4.096 tokens (max length de entrenamiento) |
| Tipos de cuantizacion | no disponible (repo en safetensors en bf16) |
| Idiomas soportados | no disponibles (heredados de Llama 3.2 3B Instruct) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un full fine-tune de `meta-llama/Llama-3.2-3B-Instruct` mediante LlamaFactory SFT, con learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, paged AdamW 8-bit, longitud máxima de 4.096 tokens y semilla 0. El entrenamiento se divide en dos etapas encadenadas:

- **Etapa WM (world model):** 84.780 filas de tipo (estado, acción) -> siguiente observación real, compuestas por transiciones expertas y alternativas propuestas por Llama-3.2-3B-Instruct con sus resultados reales. 5.299 pasos con batch efectivo de 16 (1,00 época).
- **Etapa IL (imitación):** 21.335 filas expertas del dataset `osunlp/early-experience` (`alfworld/expert_sft.jsonl`). El checkpoint publicado está en el paso 4.000 de 5.234 (3,00 épocas planificadas), por lo que es una instantánea intermedia y no el modelo final.

El nombre del repositorio codifica la configuración: benchmark `alfworld`, modelo `Llama-3.2-3B`, brazo `IWMreal`, batch 16, y bloques `LABEL.paso.pasos` por etapa. Los pesos se publican sin estado del optimizador; el directorio `resume/` contiene la configuración exacta, hashes de dataset y commit de git.

## Capacidades

- Generación de texto autoregresiva en el dominio de entornos textuales de ALFWorld (tareas de hogar: buscar, coger, limpiar, calentar, colocar objetos).
- Modelado de transiciones: predicción de la siguiente observación dada una acción y un estado textual.
- Ejecución de políticas de agente en episodios multi-paso (hasta 50 pasos en la evaluación reportada).
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Capacidades multilingües específicas: no disponibles (heredadas del modelo base).
- Modo de razonamiento explícito, visión o audio: no disponibles.

## Casos de uso

- **Investigación en agentes textuales ALFWorld:** el checkpoint sirve como política inicial o intermedia para reproducir experimentos de world modeling + imitación en tareas de hogar; su utilidad principal es académica y de comparación de métodos.
- **Evaluación de pipelines de world model:** permite medir la contribución de la etapa WM sobre la etapa IL comparando este checkpoint con el modelo base o con el checkpoint final de la etapa IL.
- **Generación de transiciones sintéticas:** el modelo puede proponer acciones candidatas y observaciones siguientes en entornos tipo TextWorld para ampliar datasets de entrenamiento, tal como se hizo en la etapa WM.
- **Punto de partida para fine-tuning posterior:** al ser un full fine-tune de Llama 3.2 3B Instruct, puede reutilizarse como base para otras tareas de agentes textuales con presupuesto de cómputo reducido (3B parámetros).
- **Reproducción de resultados de benchmark:** con la configuración reportada (128 episodios del split seen, semillas 1000+, 50 pasos, temperatura 0,4) se puede validar la tasa de éxito del 77,3 %.
- **Estudio de estabilidad de checkpoints intermedios:** al ser una instantánea en el paso 4.000 de 5.234, es útil para analizar cómo evoluciona el rendimiento a lo largo del schedule de imitación.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado |
|---|---|---|
| ALFWorld (split seen) | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4 | 77,3 % de éxito (checkpoint paso 4.000 de 5.234) |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB de pesos más overhead de activaciones y KV cache; en la práctica, entre 8 y 10 GB para contextos de 4.096 tokens.
- En cuantización de 8 bits: en torno a 4 GB; en 4 bits: en torno a 2,5 GB (estimaciones a partir del tamaño de parámetros; no se documentan cuantizaciones publicadas).
- GPU recomendadas: A100, H100 o L40S para evaluación a escala; una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente para inferencia en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16/fp16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (requiere GGUF). El repositorio solo publica safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`alfworld_Llama-3.2-3B_IWMreal_...`) | 3,6 B | 4.096 | Agentes ALFWorld (WM + IL) | llama3.2 | Hugging Face, 27 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,2 B | 128.000 (modelo base) | Propósito general, instrucciones | llama3.2 | Hugging Face, oficial |
| Checkpoint final de la etapa IL (paso 5.234) | 3,6 B | 4.096 | Agentes ALFWorld | llama3.2 | No disponible en la información proporcionada |

No se dispone de datos de rendimiento de los modelos comparables en ALFWorld dentro de la información proporcionada, por lo que no se puede establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 4.000 de 5.234): el rendimiento puede diferir del modelo final del schedule.
- Especialización estrecha: está ajustado para ALFWorld y no conserva necesariamente las capacidades generales del modelo base (código, matemáticas, conversación abierta).
- Riesgo de alucinación en la predicción de observaciones: el modelo fue entrenado para generar observaciones plausibles, no necesariamente veraces fuera del entorno de entrenamiento.
- Sesgos: no documentados; hereda los del modelo base Llama 3.2 3B Instruct.
- Idiomas: no se documenta soporte multilingüe específico tras el fine-tuning; el entrenamiento se realizó sobre datos en inglés de ALFWorld.
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); revisar los términos antes de uso en producción.
- Los pesos se publican sin estado del optimizador; para reanudar el entrenamiento hay que reconstruir el estado a partir de `resume/`.
- No se documentan cuantizaciones oficiales ni pipeline de inferencia en el Hub (`pipeline: no disponible`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.4000.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset experto de referencia: `osunlp/early-experience` (`alfworld/expert_sft.jsonl`)
