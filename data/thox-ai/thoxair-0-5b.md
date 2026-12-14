# Thox-ai/ThoxAir-0.5B

## Resumen

ThoxAir-0.5B (publicado tambien como ThoxQwen2.5-0.5B) es un modelo de generacion de texto de 0,5 mil millones de parametros desarrollado por Thox-ai. Se trata de un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen2.5-0.5B-Instruct, con el adaptador LoRA entrenado por THOX fusionado en los pesos base en bf16 mediante `merge_and_unload`. El modelo esta orientado a ejecucion local y en dispositivos edge, con artefactos listos para Ollama y llama.cpp.

El modelo se presenta como el buque insignia de la linea ThoxAir y su proposito declarado es incorporar "hechos canonicos THOX" y el comportamiento de marca de la compania en un modelo pequeno que pueda ejecutarse en cualquier equipo. La relevancia practica esta en su tamano reducido (494 millones de parametros) y en la disponibilidad de cuantizaciones GGUF (Q4_K_M y Q8_0), lo que permite despliegue en hardware de consumo y en entornos sin conectividad.

La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct (transformer decoder-only), con licencia Apache 2.0 tanto en el modelo base como en este ajuste. El modelo esta pensado exclusivamente para conversacion en ingles y no incorpora capacidades multimodales ni de razonamiento extendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (safetensors), Q4_K_M, Q8_0 (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 494 millones de parametros. Sobre esta base, THOX entreno un adaptador LoRA de precision completa (fp-LoRA) y lo fusiono en los pesos base en bf16. El resultado se valido con una recarga independiente en la configuracion evaluada antes de su publicacion. El repositorio incluye los pesos fusionados en safetensors, las cuantizaciones GGUF Q4_K_M y Q8_0, y el Modelfile de Ollama.

El entrenamiento se realizo mediante SFT (supervised fine-tuning) sobre el dataset propio Thox-ai/thox-factory-sft-v5. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases posteriores de RLHF o DPO. La model card menciona una evaluacion interna denominada GATE49, con un resultado de 47/49 en el conjunto de desarrollo para esta compilacion (Wave C.2), sin fallos duros conocidos como falsos. No se detalla la naturaleza de esas pruebas.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Ajuste especifico para incorporar hechos canonicos de THOX y el comportamiento de marca de la compania.
- Soporte de plantilla de chat (chat_template.jinja) compatible con el formato de Qwen2.5.
- Despliegue via Ollama, llama.cpp y transformers.
- API compatible con OpenAI a traves de llama.cpp (`/v1/chat/completions`).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente conversacional local en dispositivos: el modelo puede ejecutarse en portatiles y equipos de gama baja gracias a sus 494 millones de parametros y a la cuantizacion Q4_K_M (unos 398 MB), lo que permite conversaciones sin conexion.
- Atencion al cliente de marca THOX: al estar ajustado sobre hechos canonicos de la compania, es adecuado para responder consultas sobre productos y politica de la empresa con un tono consistente.
- Prototipado rapido de aplicaciones de chat: su integracion con Ollama y la API compatible con OpenAI permiten levantar un servicio de generacion de texto en minutos para pruebas de concepto.
- Demos en entornos sin GPU: la version Q4_K_M cabe en CPU y en GPUs integradas, lo que facilita demostraciones en ferias, portatiles o dispositivos embebidos.
- Filtrado y respuestas en pipelines de bajo coste: para tareas de clasificacion ligera o generacion de respuestas cortas donde el coste por inferencia es critico.
- Base para ajustes adicionales: al ser un modelo pequeno con licencia Apache 2.0, sirve como punto de partida para fine-tuning especifico de dominio en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica reportada es la evaluacion interna GATE49, con 47/49 en el conjunto de desarrollo para la compilacion Wave C.2. No se dispone de la definicion de dicha prueba ni de comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en bf16 (pesos de 988 MB), unos 0,5 GB en Q8_0 (531 MB) y unos 0,4 GB en Q4_K_M (398 MB), mas el overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050 en adelante, integradas con suficiente memoria compartida) y en CPU.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxqwen2.5-0.5b`), llama.cpp (`llama serve`), transformers con safetensors, y servidores compatibles con la API de OpenAI via llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ThoxAir-0.5B | 494 M | no disponible | Apache 2.0 | Hugging Face, Ollama |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens (segun documentacion publica del base) | Apache 2.0 | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre ThoxAir-0.5B y sus alternativas en la informacion proporcionada. La comparacion con Qwen2.5-0.5B-Instruct es directa por herencia del modelo base, pero el ajuste SFT de THOX puede alterar el comportamiento en tareas generales.

## Limitaciones y advertencias

- Modelo unicamente en ingles; no se declara soporte multilingue.
- Con 494 millones de parametros, la capacidad de razonamiento, matematicas y codigo es limitada en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion inherente a modelos pequenos, especialmente en consultas factuales fuera del dominio de entrenamiento.
- El ajuste esta orientado a hechos y comportamiento de marca de THOX; su uso fuera de ese contexto puede producir respuestas sesgadas hacia la marca.
- No se documentan capacidades de tool calling ni de agentes; no debe asumirse su disponibilidad en produccion.
- La longitud de contexto no se especifica en la model card; conviene verificar la configuracion del modelo base antes de desplegar cargas con contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct tambien debe cumplir sus propios terminos (Apache 2.0).
- La model card incluye notas del fundador y de la CAO con afirmaciones de politica corporativa; no constituyen garantias tecnicas ni de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxAir-0.5B
- Adaptador Wave C.2: https://huggingface.co/Thox-ai/ThoxQwen2.5-0.5B-WaveC2
- Repositorio de pesos fusionados (registro de build): https://huggingface.co/Thox-ai/ThoxQwen2.5-0.5B-WaveC2-Merged
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de SFT: https://huggingface.co/datasets/Thox-ai/thox-factory-sft-v5
- Ollama: https://ollama.com/Thox-ai/thoxqwen2.5-0.5b
