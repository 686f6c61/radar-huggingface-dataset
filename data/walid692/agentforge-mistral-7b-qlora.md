# Walid692/agentforge-mistral-7b-qlora

## Resumen

AgentForge Mistral 7B QLoRA es un adaptador LoRA de 13,6 MB entrenado sobre el modelo base Mistral-7B-Instruct-v0.2, publicado por el usuario Walid692 (Ahmed Walid Bouanzoul) dentro del proyecto AgentForge. No es un modelo completo: es un conjunto de pesos delta que debe cargarse junto con el modelo base de 7.240 millones de parametros. Su proposito es servir como ejercicio de aprendizaje del flujo completo de ajuste fino con cuantizacion de 4 bits (QLoRA) en una unica GPU Google Colab T4, desde la cuantizacion hasta la publicacion en Hugging Face.

El adaptador se entrena con 500 conversaciones extraidas de HuggingFaceH4/ultrachat_200k (450 de entrenamiento y 50 de validacion), con un rango LoRA de 8, alpha 16, dropout 0,05 y solo las proyecciones `q_proj` y `v_proj` como modulos objetivo. La perdida de validacion mas baja se alcanza en la primera epoca (1,4584) y empeora en las siguientes (1,4662 y 1,4771), por lo que el checkpoint publicado es el de la epoca 1. El propio autor advierte de que no hay comparativa frente al modelo base y que el adaptador no se usa en la API de AgentForge.

Su relevancia es acotada y fundamentalmente didactica: sirve como referencia reproducible de un pipeline QLoRA con PEFT, pero no es un modelo listo para produccion ni aporta mejoras demostradas sobre Mistral-7B-Instruct-v0.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Mistral-7B-Instruct-v0.2 |
| Parametros totales | 7.242 millones en el modelo base; adaptador de 13,6 MB (rango 8 en q_proj y v_proj) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens durante el entrenamiento; la ventana nativa de Mistral-7B-Instruct-v0.2 es de 32.768 tokens |
| Tipos de cuantizacion | bitsandbytes 4-bit NF4 con dtype de computo float16 (configuracion de ejemplo); no se publican GGUF ni otros formatos cuantizados |
| Idiomas soportados | Ingles (tag oficial `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, libreria PEFT (requiere cargar el modelo base) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 8 con alpha 16 y dropout 0,05 aplicado unicamente a las matrices de proyeccion de consulta y valor (`q_proj`, `v_proj`) del transformer Mistral-7B-Instruct-v0.2. El entrenamiento se realizo con cuantizacion QLoRA de 4 bits en una unica GPU Google Colab T4, tasa de aprendizaje 2e-4 y longitud maxima de secuencia de 256 tokens. El dataset de partida es HuggingFaceH4/ultrachat_200k, del que se seleccionaron 500 conversaciones (450 para entrenamiento y 50 para validacion).

No se documenta un proceso de RLHF ni de DPO sobre el adaptador; la alineacion conversacional procede del propio Mistral-7B-Instruct-v0.2. La perdida de entrenamiento pasa de 1,2800 en la epoca 2 y 3 mientras la de validacion sube desde 1,4584 (epoca 1) hasta 1,4771 (epoca 3), senal clasica de sobreajuste con tan solo 450 ejemplos. El autor restauro el checkpoint de la primera epoca, que es el publicado. No hay innovaciones tecnicas adicionales: no se emplean decodificacion especulativa, atencion lineal ni tecnicas de fusion o destilacion.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base y ligeramente modulada por el adaptador.
- Soporte del formato de chat de Mistral mediante `tokenizer.apply_chat_template` con roles `user` y `assistant`.
- Inferencia con cuantizacion de 4 bits en bitsandbytes, lo que permite cargar el modelo en GPUs con menos memoria.
- Razonamiento, codigo y matematicas: no se proporciona evidencia en la informacion disponible de mejoras atribuibles al adaptador.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles; el nombre AgentForge responde al proyecto de origen, no a funcionalidades de agente en el adaptador.
- Multilingue: no; la tarjeta declara unicamente ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Reproduccion de un pipeline QLoRA completo: el adaptador se usa como ejemplo didactico para aprender a cuantizar, entrenar y publicar un LoRA con PEFT, transformers y bitsandbytes en una T4 de 16 GB.
- Generacion conversacional de prototipo en ingles: se puede cargar con `AutoPeftModelForCausalLM` y `BitsAndBytesConfig(load_in_4bit=True)` para probar respuestas en dominio general, sabiendo que la calidad es la de Mistral-7B-Instruct-v0.2.
- Evaluacion de metodos de ajuste fino: sirve para comparar curvas de perdida y estrategias de restauracion de checkpoint con conjuntos muy pequenos (450 muestras), documentando el sobreajuste observado en las epocas 2 y 3.
- Base para experimentos de incremento de rango o modulos objetivo: al ser un adaptador minimo (rango 8, solo `q_proj` y `v_proj`), es un punto de partida razonable para probar rangos mayores o incluir `k_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`.
- Pruebas de despliegue con PEFT en infraestructura limitada: el formato safetensors de 13,6 MB facilita versionar y servir el adaptador junto al base en pipelines internos de demostracion.
- Validacion de plantillas de chat: el ejemplo de la tarjeta con `apply_chat_template` permite verificar la integracion del tokenizador de Mistral en aplicaciones propias antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion durante el ajuste:

| Epoca | Perdida de entrenamiento | Perdida de validacion | Checkpoint |
|---|---|---|---|
| 1 | no registrada | 1,4584 | conservado |
| 2 | 1,2800 | 1,4662 | descartado |
| 3 | 1,2800 | 1,4771 | descartado |

## Requisitos de hardware

- VRAM estimada en cuantizacion 4 bits NF4: aproximadamente 4 a 5 GB para los pesos del modelo base de 7.240 millones de parametros, mas 1 a 2 GB para activaciones y caché KV con secuencias de 256 a 1024 tokens; en float16 completo requeriria unos 14 a 15 GB.
- GPU recomendadas: Google Colab T4 (16 GB), RTX 3070/3080/3090, RTX 4060 Ti de 16 GB, RTX 4090, A10G, A100 o H100. En T4 con 4 bits cabe con holgura para inferencia.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas usando 4 bits; con 16 GB se puede cargar en float16. El entrenamiento QLoRA documentado se realizo en una T4.
- Opciones de despliegue: transformers con PEFT y bitsandbytes (procedimiento oficial de la tarjeta). No se publican pesos en GGUF, por lo que llama.cpp u Ollama requeririan convertir y fusionar el adaptador. vLLM y TGI soportan adaptadores LoRA, pero no hay configuracion documentada para este repositorio.
- Latencia y throughput: no disponibles; dependen del modelo base y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Walid692/agentforge-mistral-7b-qlora | 7.242 M base + adaptador de 13,6 MB | 256 en entrenamiento; 32.768 nativos del base | Perdida de validacion 1,4584; sin benchmarks | Apache 2.0 | Hugging Face, 10 descargas |
| mistralai/Mistral-7B-Instruct-v0.2 | 7.242 M | 32.768 | Benchmark amplios publicados por Mistral | Apache 2.0 | Hugging Face, ampliamente usado |
| Adaptadores LoRA de la comunidad sobre Mistral 7B | Variable | Depende del entrenamiento | Habitualmente sin benchmarks | Variable | Hugging Face |

No hay datos disponibles que permitan afirmar una mejora del adaptador frente a Mistral-7B-Instruct-v0.2. Cualquier comparativa de rendimiento seria especulativa.

## Limitaciones y advertencias

- Sobreajuste rapido: con 450 ejemplos de entrenamiento, la perdida de validacion empeora a partir de la segunda epoca, lo que sugiere que el adaptador no generaliza mas alla del conjunto de entrenamiento.
- Ausencia de comparativa con el modelo base: el autor declara explicitamente que la perdida demuestra que el entrenamiento funciono, no que las respuestas sean mejores.
- Contexto de entrenamiento muy corto: las conversaciones se truncaron a 256 tokens, por lo que el adaptador no fue expuesto a conversaciones largas pese a que el modelo base soporta 32.768 tokens.
- Idioma: solo ingles. No hay evidencia de comportamiento en castellano ni en otros idiomas.
- Alucinaciones: riesgo equivalente al del modelo base; no se ha realizado evaluacion de fidelidad ni de tasas de alucinacion.
- Sesgos: no se documenta ninguna evaluacion de sesgos; hereda los del modelo base y del subconjunto de UltraChat 200k empleado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deberian respetarse tambien las condiciones del modelo base y del dataset de origen.
- Uso en produccion: el adaptador no se utiliza en la API de AgentForge (que llama a Mistral Small), por lo que no hay evidencia de despliegue real. Requiere cargar el modelo base completo, y no se han publicado pesos fusionados ni cuantizados en GGUF.
- Tamano del repositorio: 0,0 GB indicado en la ficha de Hugging Face, coherente con un adaptador de 13,6 MB; no contiene el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Walid692/agentforge-mistral-7b-qlora
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Repositorio del proyecto: https://github.com/AhmedWalidbou/AgentForge/tree/main/module3_qlora
- Repositorio principal: https://github.com/AhmedWalidbou/AgentForge
- Perfil del autor en GitHub: https://github.com/AhmedWalidbou
- Perfil del autor en LinkedIn: https://www.linkedin.com/in/ahmed-walid-bouanzoul-25648328b/
