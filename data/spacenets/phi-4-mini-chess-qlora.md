# spacenets/phi-4-mini-chess-qlora

## Resumen
`spacenets/phi-4-mini-chess-qlora` es un adaptador LoRA de tipo QLoRA publicado por el usuario spacenets sobre el modelo base `microsoft/Phi-4-mini-instruct`. El adaptador se ha entrenado mediante SFT para predecir un movimiento de ajedrez en notación UCI a partir de una posición dada en formato FEN, y se acompaña de un pequeño libro de aperturas (`opening_book.json`) con 63 posiciones obtenido por votación mayoritaria del split de entrenamiento. No es un modelo completo, sino pesos de adaptador PEFT que requieren cargar el modelo base.

El entrenamiento es muy reducido: 571 posiciones de apertura, 36 pasos y una sola época sobre GPUs de Kaggle (T4), con cuantización 4-bit NF4 y LoRA de rango 16. El adaptador forma parte de una serie experimental de cinco modelos de la clase 4B comparados en la misma tarea de predicción de movimientos UCI. La relevancia es acotada: se trata de un experimento reproducible de bajo coste que muestra cómo un modelo genérico de 4B puede especializarse en una tarea simbólica concreta con muy pocos datos y recursos, no de un motor de ajedrez competitivo.

La licencia no está declarada en el repositorio, y tampoco se especifican idiomas soportados más allá del inglés del prompt de entrenamiento. El tamaño del repositorio es de 0,1 GB y el modelo base pertenece a la familia Phi-4-mini, de aproximadamente 3.800 millones de parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre `microsoft/Phi-4-mini-instruct` (transformer decoder-only con proyecciones fusionadas) |
| Parámetros totales | No disponible para el adaptador; el modelo base Phi-4-mini-instruct ronda los 3,8 B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el adaptador; heredada del modelo base |
| Tipos de cuantización | QLoRA 4-bit NF4 con doble cuantización (`bnb_4bit_use_double_quant=True`), `lora_dropout=0.05`, `r=16`, `lora_alpha=32` |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | `adapter_model.safetensors` + `adapter_config.json` (PEFT); el modelo base se distribuye en safetensors estándar |

## Arquitectura y entrenamiento
El adaptador entrena 4-bit NF4 QLoRA sobre `AutoModelForCausalLM` con `attn_implementation="sdpa"`. Los módulos objetivo son las proyecciones fusionadas de Phi-4-mini: `qkv_proj`, `o_proj`, `gate_up_proj` y `down_proj`. LoRA usa rango 16, alpha 32, dropout 0,05 y `bias="none"`, con `task_type="CAUSAL_LM"`. Los parámetros entrenables de LoRA se mantienen en fp32 para compatibilidad con GradScaler en GPUs T4.

El conjunto de datos consiste en posiciones de apertura extraídas de un dataset de PGN, dividido por hash de partida en 571/51/153 posiciones (train/validación/test). El entrenamiento usa TRL `SFTTrainer` con `lr=1e-4`, 1 época, `batch_size=8`, acumulación de gradiente 2 (tamaño efectivo 16), `max_length=128` y 40.934 tokens totales. El eval loss final registrado es 0,829 con una precisión de token del 68,6 %. El prompt de entrenamiento sigue el formato conversacional de Phi-4-mini: el usuario envía `FEN: <board FEN>` y pide un movimiento legal en UCI; la respuesta objetivo es `<uci_move><|end|>`. El adaptador no ha recibido RLHF ni DPO, solo SFT supervisado.

## Capacidades
- Generación de un movimiento legal de ajedrez en notación UCI a partir de una posición FEN, restringida a la fase de apertura.
- Predicción de movimientos en posiciones presentes en el libro de aperturas (`opening_book.json` con 63 posiciones) o similares al conjunto de entrenamiento.
- Conversación multi-turno y generación de texto general heredadas del modelo base Phi-4-mini-instruct, aunque degradadas por el ajuste tan específico.
- Uso de plantilla de chat conversacional de Phi-4-mini (`<|user|> ... <|end|><|assistant|>`).
- No se ha entrenado para tool calling, agentes, visión, audio ni razonamiento multilingüe.
- No se documenta soporte de modo de razonamiento (thinking) en este adaptador.

## Casos de uso
- **Prototipo de asistente de aperturas en aplicaciones de ajedrez**: integrando el adaptador sobre Phi-4-mini en un servicio de sugerencias de apertura, el modelo puede proponer un movimiento legal en UCI dado un FEN de la fase inicial con coste de cómputo muy bajo (4-bit).
- **Verificación experimental de reproducibilidad**: el repositorio incluye `training_manifest.json`, `trainer_state.json` y `training_notebook.ipynb`, lo que permite replicar en Kaggle T4 la metodología completa de SFT en unas pocas horas como caso de estudio de fine-tuning de bajo presupuesto.
- **Comparación entre familias de modelos de 4B en tareas simbólicas**: al formar parte de la serie con Nemotron-Mini-4B, Gemma-3-4B, Qwen3-4B y Qwen3.5-4B, sirve como baseline comparativo en estudios de adaptación de LLM a tareas regladas (ajedrez, juegos de tablero).
- **Generación de dataset sintético de aperturas**: el adaptador más el libro de aperturas pueden usarse para producir etiquetas adicionales de movimientos en posiciones de apertura que alimenten modelos más grandes o bases de datos de entreno.
- **Aprendizaje educativo sobre QLoRA y PEFT**: el repositorio ejemplifica de forma muy concisa el flujo de `BitsAndBytesConfig` + `PeftModel.from_pretrained` con proyecciones fusionadas de Phi-4-mini, útil para tutoriales de fine-tuning con LoRA.
- **Submódulo de un pipeline de ajedrez park/experimental**: como componente auxiliar en un sistema de análisis de aperturas junto con un motor clásico, donde el modelo aporta un sesgo estilístico predecible en lugar de fuerza bruta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es el eval loss de 0,829 y la precisión de token del 68,6 % sobre el split de validación del propio dataset de aperturas, que no es comparable con benchmarks públicos estándar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware
- VRAM estimada: al cargar el modelo base Phi-4-mini-instruct en 4-bit NF4 (como en el script de uso del repositorio) alrededor de 3-4 GB para los pesos; el adaptador LoRA añade apenas unas decenas de MB. En fp16 el modelo base completo necesita aproximadamente 8 GB.
- GPU recomendadas: T4 (entorno de entrenamiento original), RTX 3060 12 GB, RTX 4070/4080/4090, A10G, L4, A100 y H100 para uso en servidor.
- En consumer GPU: sí, cabe en GPUs de 8-12 GB con cuantización 4-bit; en fp16 encaja en RTX 4090 o RTX 3090 sin problemas.
- Opciones de despliegue: `transformers` + `peft` + `bitsandbytes` (flujo oficial del repositorio); también es posible exportar a GGUF combinando adaptador y modelo base para usarlo con llama.cpp/Ollama, aunque no está documentado en el repo.
- Latencia y throughput: no se han publicado mediciones de latencia ni tokens por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Base | LoRA | Pasos | Evaluación | Datos de entrenamiento |
|---|---|---|---|---|---|
| `spacenets/phi-4-mini-chess-qlora` | `microsoft/Phi-4-mini-instruct` | r=16, α=32 | 36 | eval 0,829; acc. token 68,6 % | 571 posiciones de apertura |
| `spacenets/nemotron-mini-4b-chess-qlora` | `nvidia/Nemotron-Mini-4B-Instruct` | r=32, α=64 | 540 | train 1,176 | ~34,5k posiciones solo ganadoras |
| `spacenets/gemma-3-4b-chess-qlora` | `google/gemma-3-4b-it` | r=16, α=32 | 502 | train 0,915 / eval 0,908 | 10k posiciones de Lichess Elite |
| `spacenets/qwen3-4b-chess-qlora` | `Qwen/Qwen3-4B` | r=16, α=32 | 100 | train 2,634 / eval 2,684 | 8,28k posiciones (smoke test) |
| `spacenets/qwen3.5-4b-chess-qlora` | `Qwen/Qwen3.5-4B` | r=16, α=32 | 6 | eval 1,108 | 176 posiciones de apertura |

Como comparación externa en la categoría de adaptadores LoRA para ajedrez no se han identificado modelos similares en la información disponible. Las cifras de eval loss entre modelos no son directamente comparables porque el conjunto de datos y el número de pasos difieren entre ellos.

## Limitaciones y advertencias
- El entrenamiento se ha hecho sobre solo 571 posiciones de apertura y 36 pasos; el adaptador está orientado a la fase de apertura y no debe usarse como motor de ajedrez general.
- La precisión de token del 68,6 % sobre validación no garantiza legalidad del movimiento ni calidad estratégica; el modelo puede producir movimientos ilegales o incluso tokens que no son UCI válidos.
- No se documenta evaluación en posiciones fuera del dominio de aperturas ni en partidas completas.
- No hay información sobre sesgos conocidos del modelo base ni específicos del adaptador.
- La licencia no está declarada: no puede asumirse uso comercial libre y conviene verificar la licencia de `microsoft/Phi-4-mini-instruct` antes de cualquier despliegue.
- Al ser un adaptador PEFT, requiere cargar el modelo base Phi-4-mini-instruct completo, con sus propias dependencias (versiones compatibles de transformers, peft y bitsandbytes).
- El repo reporta 0 descargas y 0 likes en el momento de la consulta: se trata de un experimento reciente y sin validación comunitaria.
- Los idiomas soportados no están declarados; el prompt de entrenamiento está en inglés, lo que puede reducir la fiabilidad con instrucciones en castellano.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/spacenets/phi-4-mini-chess-qlora
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Adaptadores de la serie: https://huggingface.co/spacenets/nemotron-mini-4b-chess-qlora, https://huggingface.co/spacenets/gemma-3-4b-chess-qlora, https://huggingface.co/spacenets/qwen3-4b-chess-qlora, https://huggingface.co/spacenets/qwen3.5-4b-chess-qlora
