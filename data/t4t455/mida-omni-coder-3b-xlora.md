# t4t455/mida-omni-coder-3b-xlora

## Resumen

MIDA Omni-Coder 3B (X-LoRA) es un adaptador PEFT de tipo X-LoRA (Mixture of LoRA Experts) publicado por el usuario t4t455 sobre el modelo base Qwen/Qwen2.5-3B. Su objetivo es combinar en un unico checkpoint dos especialidades: conversacion general en ruso e ingles (derivada de Qwen2.5-3B-Instruct) y generacion de codigo (derivada de Qwen2.5-Coder-3B-Instruct), mediante un router entrenable que reparte pesos entre ambos expertos en funcion de los estados ocultos de la consulta.

La relevancia tecnica del proyecto radica en el uso de enrutamiento dinamico X-LoRA con dos deltas extraidas con mergekit-extract-lora (rango 16) y un clasificador de profundidad 4 con softmax como unico componente entrenado. El autor documenta tambien una variante GGUF Q4_K_M (~2 GB) en la que ambas deltas se fusionan estaticamente en la base, ya que llama.cpp no soporta el enrutamiento dinamico de X-LoRA.

El estado del repositorio es de publicacion reciente (creado el 18 de diciembre de 2026) con cero descargas y cero likes, y la propia model card indica que los artefactos finales (adapter_config.json, adapter_model.safetensors, tokenizador y GGUF) se generan al ejecutar un notebook en Colab T4 de aproximadamente una hora, por lo que deben considerarse pendientes de verificacion en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) con adaptador X-LoRA / Mixture of LoRA Experts sobre Qwen/Qwen2.5-3B |
| Parametros totales | ~3B en el modelo base; parametros del adaptador (router + deltas r=16) no disponibles |
| Parametros activos | no disponible (no es un MoE clasico de expertos densos; el enrutamiento es a nivel de LoRA) |
| Longitud de contexto | 4096 tokens en la configuracion de Ollama documentada; contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF documentado, ~2 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | ruso e ingles (segun la model card); resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | PEFT (adapter_config.json + adapter_model.safetensors) y GGUF (mida-omni-coder-3b-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo se construye en tres pasos segun la model card. Primero se extraen las deltas LoRA (r=16) de Qwen/Qwen2.5-3B-Instruct y Qwen/Qwen2.5-Coder-3B-Instruct respecto al base Qwen/Qwen2.5-3B mediante `mergekit-extract-lora`. Esas dos deltas se registran como expertos 0 (voice/chat) y 1 (coder) en una configuracion `peft.XLoraConfig` con clasificador de profundidad 4 y activacion softmax. Todo el modelo base y las deltas permanecen congelados; unicamente se entrena el router, que asigna pesos a los expertos en tiempo de inferencia a partir de los estados ocultos.

El entrenamiento del router se realiza sobre un dataset sintetico de aproximadamente 650 dialogos en ruso e ingles que incluyen charla general, codigo y ejemplos de transicion entre ambos dominios, durante 3 epocas con AdamW y tasa de aprendizaje 1e-3. Para la distribucion en GGUF, como llama.cpp no implementa el enrutamiento dinamico de X-LoRA, las dos deltas se fusionan de forma estatica en el modelo base (`base + delta_voice + delta_coder`), de modo que el archivo resultante pierde el router y ofrece ambas capacidades de forma fija.

## Capacidades

- Generacion de texto conversacional en ruso e ingles mediante el experto derivado de Qwen2.5-3B-Instruct.
- Generacion y asistencia de codigo mediante el experto derivado de Qwen2.5-Coder-3B-Instruct.
- Enrutamiento adaptativo por peticion entre conversacion y codigo en la variante X-LoRA completa (no en la variante GGUF fusionada).
- Soporte de plantilla de chat estilo Qwen mediante `apply_chat_template`.
- Capacidades de tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local de proposito general en escritorio: la variante GGUF Q4_K_M (~2 GB) cabe en un PC domestico con 3-4 GB de RAM y sin GPU, y permite usar Ollama o LM Studio para charla general y consultas de codigo en un unico archivo.
- Autocompletado y explicacion de fragmentos de Python en editores integrados: el experto coder heredado de Qwen2.5-Coder-3B-Instruct puede responder peticiones cortas tipo "escribe una funcion de ordenacion" documentadas en la propia model card.
- Chat de atencion tecnica bilingue ruso/ingles en contextos de desarrollo: el modelo mantiene turnos conversacionales en ambos idiomas y alterna con preguntas de codigo gracias al router cuando se usa la variante X-LoRA.
- Prototipado de agentes con modelos pequenos en entornos con poca VRAM (a partir de 8 GB en bf16), donde el enrutamiento por estados ocultos evita mantener dos modelos cargados.
- Evaluacion comparativa de tecnicas MoE ligero sobre LoRA: el repositorio sirve como referencia reproducible de extraccion de deltas con mergekit y entrenamiento de router XLoraConfig con PEFT >=0.22 y transformers >=4.49.
- Banco de pruebas de investigacion en fusion estatica de expertos LoRA: permite comparar la calidad entre el enrutamiento dinamico (PEFT) y la fusion estatica en GGUF para un mismo par de especialidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para la variante X-LoRA completa en bf16: a partir de 8 GB segun la model card (modelo base de ~3B param + deltas r=16). En CPU es posible pero lento.
- VRAM para la variante GGUF Q4_K_M: no requiere GPU; 3-4 GB de RAM segun la model card.
- GPU recomendadas: el autor documenta el entrenamiento del router en Colab T4; para inferencia no se especifican GPU concretas, solo el umbral de 8 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM para la variante PEFT (por ejemplo RTX 3070/4060 Ti o superiores); la variante GGUF funciona en CPU.
- Opciones de despliegue: PEFT con transformers>=4.49 y peft>=0.22, Ollama (con Modelfile), llama.cpp y LM Studio para el GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIDA Omni-Coder 3B (X-LoRA) | ~3B base + adaptador | 4096 en Ollama; nativo no disponible | X-LoRA con 2 expertos (chat ru/en + coder) | apache-2.0 | HF t4t455/mida-omni-coder-3b-xlora |
| Qwen/Qwen2.5-3B-Instruct | ~3B | no disponible en la informacion proporcionada | LLM generalista con post-entrenamiento | apache-2.0 | HF Qwen/Qwen2.5-3B |
| Qwen/Qwen2.5-Coder-3B-Instruct | ~3B | no disponible en la informacion proporcionada | Especializado en codigo | apache-2.0 | HF Qwen/Qwen2.5-Coder-3B |

La comparativa se limita a los modelos referenciados en la propia model card; no se dispone de datos de rendimiento ni de una tercera alternativa evaluada de forma independiente.

## Limitaciones y advertencias

- El texto esta redactado en ruso y los ejemplos de datos sinteticos cubren ruso e ingles; el soporte de castellano no esta documentado.
- La variante GGUF fusiona las deltas de forma estatica y pierde el router dinamico, por lo que la seleccion de experto no ocurre en tiempo de inferencia.
- El router se entrena con un dataset sintetico de ~650 dialogos, lo que supone un volumen muy reducido y un riesgo alto de sobreajuste o de enrutamiento erroneo en dominios fuera de esa distribucion.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-18; los artefactos (adapter_config.json, adapter_model.safetensors, GGUF) pueden no estar presentes hasta ejecutar el notebook de construccion.
- No hay benchmarks publicados, por lo que no existe evidencia cuantitativa de la calidad respecto a los modelos base.
- La licencia apache-2.0 permite uso comercial del adaptador, pero conviene verificar las condiciones de los modelos fuente Qwen2.5-3B, Qwen2.5-3B-Instruct y Qwen2.5-Coder-3B-Instruct, que aparecen referenciados en la model card pero cuyos terminos no se detallan en la informacion proporcionada.
- Riesgo de alucinacion inherente a un modelo de 3B sin evaluacion publicada; no se recomienda su uso en produccion sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/t4t455/mida-omni-coder-3b-xlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Modelo fuente del experto de conversacion: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Modelo fuente del experto de codigo: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Libreria PEFT: https://github.com/huggingface/peft
- mergekit (extraccion de LoRA): https://github.com/arcee-ai/mergekit
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- Notebook de construccion referenciado en la model card: mida_xlora_build.ipynb (no se proporciona URL)
