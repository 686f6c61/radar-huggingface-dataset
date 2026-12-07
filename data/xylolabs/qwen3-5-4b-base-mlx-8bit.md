# Xylolabs/Qwen3.5-4B-Base-MLX-8bit

## Resumen

Qwen3.5-4B-Base-MLX-8bit es una cuantizacion en 8 bits del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs y empaquetada en el formato nativo de MLX para su ejecucion sobre Apple Silicon. El modelo original es un transformer denso de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) desarrollado por el equipo Qwen de Alibaba, y esta cuantizacion preserva la licencia Apache-2.0 del modelo base.

El interes de esta publicacion no reside en el modelo en si (que es un base model, sin ajuste por instrucciones ni alineamiento conversacional), sino en la fidelidad de la cuantizacion: segun la model card, la version 8-bit alcanza un 97,77% de top-1 agreement y una divergencia KL de 0,000775 frente a la referencia BF16 en WikiText-2, con un tamano de 4,47 GB. Es una alternativa practica para quien quiera ejecutar el modelo base de Qwen en un Mac sin renunciar practicamente a nada de calidad numerica.

La relevancia actual es doble: por un lado, permite experimentar con el modelo base de la familia Qwen3.5 en hardware de consumo Apple; por otro, sirve como referencia de como una cuantizacion bien calibrada puede reducir el peso a la mitad manteniendo una fidelidad casi indistinguible del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), formato MLX |
| Parametros totales | 4.205.751.296 (4,2 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit (esta publicacion); existe tambien una version 4-bit del mismo autor |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-4B-Base, un transformer denso de la familia Qwen3.5 de Alibaba. La model card de esta cuantizacion no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; al tratarse de un modelo base, lo habitual es que no haya pasado por alineamiento por preferencias, pero este dato no se confirma en la informacion disponible.

La innovacion tecnica de esta publicacion concreta es el proceso de cuantizacion a 8 bits en formato MLX, que produce pesos de 4,47 GB (frente a los aproximadamente 8,4 GB que ocuparia en BF16). La model card reporta metricas de fidelidad frente a la referencia BF16: divergencia KL de 0,000775 y top-1 agreement del 97,77% sobre WikiText-2, y 0,000784 / 98,19% sobre un conjunto held-out. Para comparar, la version 4-bit del mismo autor baja a 0,029900 de KL y 90,35% de top-1 en WikiText-2, lo que ilustra el salto de calidad del 8-bit.

## Capacidades

- Generacion de texto autoregresiva: al ser un modelo base, completa secuencias pero no sigue instrucciones ni mantiene formato conversacional de forma fiable.
- Razonamiento y conocimiento general: hereda las capacidades del Qwen3.5-4B-Base original, aunque la model card no las detalla.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible; los modelos base no suelen estar entrenados para ello.
- Soporte de agentes y razonamiento multi-paso: no disponible; requiere ajuste o prompting especifico.
- Capacidades especiales (vision, audio, thinking mode): no disponible; la pipeline declarada es text-generation.
- Ejecucion nativa en Apple Silicon mediante mlx-lm, con contexto de hasta 32K tokens segun la tabla de hardware del autor.

## Casos de uso

- Experimentacion e investigacion en Apple Silicon: permite cargar un modelo base de 4B en un Mac con memoria unificada y ejecutar generacion de texto con `mlx_lm.generate`, util para prototipar tecnicas de prompting o evaluar el modelo sin GPU dedicada.
- Fine-tuning y adaptacion posterior: al ser un base model en 8 bits, sirve como punto de partida para LoRA o QLoRA sobre el modelo original (conviene usar los pesos BF16 para el entrenamiento y esta version para inferencia), especialmente en flujos de investigacion que necesiten iterar rapido en local.
- Evaluacion de tecnicas de cuantizacion: sus metricas de KL y top-1 agreement publicadas lo convierten en una referencia para comparar metodos de cuantizacion (8-bit frente a 4-bit) sobre la misma arquitectura.
- Generacion de texto sin conexion: al ejecutarse en local con MLX, encaja en escenarios de privacidad estricta donde no se puede enviar texto a servicios en la nube, como borradores internos o generacion de contenido sensible.
- Completado de codigo y texto tecnico en local: con 32K de contexto puede procesar fragmentos de documentacion o ficheros de codigo y completarlos, aunque sin garantias de seguir instrucciones por ser base model.
- Prototipado de pipelines de inferencia en macOS: util para desarrolladores que quieran validar latencia y consumo de memoria de un modelo de 4B en formato MLX antes de migrar a despliegues mayores.
- Baseline para comparativas de modelos pequenos: sirve como referencia de calidad en pruebas A/B frente a modelos ajustados por instrucciones del mismo tamano.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Xylolabs MLX 8-bit | Xylolabs MLX 4-bit |
|---|---:|---:|
| Tamano | 4,47 GB | 2,37 GB |
| WikiText-2 KL | 0,000775 | 0,029900 |
| WikiText-2 top-1 | 97,77% | 90,35% |
| Held-out KL | 0,000784 | 0,033316 |
| Held-out top-1 | 98,19% | 90,46% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 4,47 GB de pesos en 8 bits; con overhead de MLX y cache KV para 32K de contexto, se recomienda al menos 8 GB de memoria unificada, y 16 GB para trabajar con comodidad.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra). La tabla del autor lista equipos con 128, 256 y 512 GB de memoria unificada, aunque el modelo cabe en configuraciones mucho menores.
- GPU dedicadas: no aplica de forma nativa; MLX esta disenado para Apple Silicon. Para NVIDIA habria que recurrir al modelo base en safetensors o a otras cuantizaciones (GGUF/AWQ/GPTQ).
- Cabe en GPU de consumo: si, en cualquier Mac con al menos 8-16 GB de memoria unificada; en NVIDIA consumer (RTX 3060 12 GB en adelante) seria necesario usar otra cuantizacion del modelo base.
- Opciones de despliegue: mlx-lm (libreria oficial de esta publicacion), y de forma indirecta herramientas compatibles con MLX. Para otros backends (llama.cpp, Ollama, vLLM, TGI) habria que usar el modelo base o cuantizaciones GGUF/AWQ equivalentes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-MLX-8bit | 4,2 B | 32K | MLX 8-bit (4,47 GB) | Apache-2.0 | Hugging Face |
| Xylolabs/Qwen3.5-4B-Base-MLX-4bit | 4,2 B | 32K | MLX 4-bit (2,37 GB) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base (original) | 4,2 B | no disponible | safetensors BF16 (~8,4 GB) | Apache-2.0 | Hugging Face |

La comparativa con modelos de otros fabricantes (Llama, Gemma, Phi del mismo tamano) no esta disponible en la informacion proporcionada; para una comparacion de rendimiento en tareas haria falta consultar los benchmarks del modelo base original, que no se incluyen aqui.

## Limitaciones y advertencias

- Es un modelo base: no esta ajustado por instrucciones ni alineado, por lo que puede generar contenido inapropiado, repetitivo o divagante si se usa como asistente conversacional sin tecnicas de prompting o fine-tuning.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no hay datos especificos de evaluacion de veracidad en la informacion disponible.
- Sesgos conocidos: no disponibles; dependen del dataset de entrenamiento del modelo base, no documentado en esta model card.
- Limitaciones de contexto: la ventana de 32K figura en la tabla de hardware del autor, pero no se detalla en la model card la longitud de contexto nativa del modelo base ni como se comporta mas alla de ese limite.
- Idiomas soportados: no documentados; no se puede garantizar calidad multilingue sin consultar la model card del modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar el fichero NOTICE y la licencia del modelo base por si hubiera terminos adicionales.
- Dependencia de plataforma: el formato MLX solo es utilizable en Apple Silicon con mlx-lm; no es portable a CUDA ni a CPU de forma directa.
- Cuantizacion: aunque la fidelidad es alta (97,77% top-1), sigue siendo una aproximacion; para tareas sensibles a la precision numerica conviene validar contra el modelo BF16.
- Fecha de creacion futura (2026-12-01) y ausencia de likes/descargas relevantes: modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Version 4-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-4bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- CSV de precision por tamano: ./accuracy-by-size.csv (en el repositorio del modelo)
- Comparativa completa: ./BENCHMARKS.md (en el repositorio del modelo)
