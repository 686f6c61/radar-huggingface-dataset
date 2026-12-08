# sanim05/qwen3-1.7b-vietnamese-math-sft-20261207

## Resumen

Qwen3 1.7B Vietnamese Math SFT es un adaptador LoRA (no un modelo completo) desarrollado por el usuario sanim05 sobre el modelo base Qwen/Qwen3-1.7B de Alibaba. Su proposito es especializar un modelo de 1.700 millones de parametros en la resolucion de problemas matematicos en vietnamita, siguiendo un formato de respuesta paso a paso con la respuesta final delimitada por etiquetas answer. El repositorio contiene unicamente los pesos del adaptador y el tokenizer, con un tamano total de 0,3 GB.

El entrenamiento se realizo mediante dos pasadas consecutivas de SFT (supervised fine-tuning) de una epoca cada una sobre un subconjunto filtrado del dataset Vietnamese MetaMathQA 40K, con QLoRA de 4 bits, rango 16 y alpha 32. El adaptador se publica bajo licencia Apache 2.0 y esta pensado como material de investigacion experimental, no como un sistema listo para produccion.

Su relevancia radica en que demuestra un flujo de trabajo reproducible de especializacion linguistica y de dominio sobre un modelo pequeno de la familia Qwen3, con codigo de entrenamiento publico. No obstante, el propio autor advierte de fallos frecuentes en la generacion de la etiqueta de respuesta y de errores aritmeticos, lo que limita su uso directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3 (adaptador, no modelo completo) |
| Parametros totales | 1.700 millones en el modelo base; el adaptador LoRA se suma sobre el (rango 16, alpha 32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | base entrenado con QLoRA de 4 bits; el adaptador se distribuye en safetensors (precision original del adaptador) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), mas tokenizer |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. El ajuste se realizo con QLoRA: el modelo base se cuantizo a 4 bits durante el entrenamiento y se entrenaron adaptadores de bajo rango con rango 16, alpha 32 y `use_rslora=False`. La tasa de aprendizaje fue 1e-4 con semilla 42, y el entrenamiento se ejecuto en una GPU A100 en Modal.

Los datos proceden del dataset 5CD-AI/Vietnamese-meta-math-MetaMathQA-40K-gg-translated, una traduccion al vietnamita de MetaMathQA. Tras filtrado y particion, se usaron 25.947 ejemplos de entrenamiento y 1.476 de validacion. Se realizaron dos pasadas SFT consecutivas de una epoca cada una sobre la misma particion; la segunda paso continuo desde el primer adaptador, no desde el modelo base. No se incluyen pesos de PPO ni estado del optimizador. El formato de entrenamiento instruye al modelo a resolver en vietnamita, mostrar el razonamiento paso a paso y encerrar la respuesta final en etiquetas answer.

## Capacidades

- Generacion de texto conversacional en vietnamita con formato de chat (chat template de Qwen3).
- Resolucion de problemas matematicos de tipo aritmetico y algebraico elemental, con razonamiento paso a paso.
- Produccion de respuestas finales delimitadas mediante etiquetas answer cuando el modelo las genera correctamente.
- Seguimiento de instrucciones con ejemplos few-shot incluidos en el prompt (el ejemplo de la model card usa un problema resuelto como referencia).
- Inferencia en CPU o GPU mediante Transformers y PEFT; el autor indica que en CPU es posible pero lenta para un modelo de 1.7B.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Prototipado de tutoria matematica en vietnamita: el adaptador puede generar explicaciones paso a paso para problemas aritmeticos sencillos, util para validar un pipeline de SFT antes de escalar a modelos mayores.
- Generacion de datos sinteticos de razonamiento matematico en vietnamita: sirve como generador de borradores de soluciones que luego se filtran y verifican manualmente.
- Investigacion en especializacion linguistica con QLoRA: el repositorio y el codigo de entrenamiento permiten reproducir el flujo sobre el mismo dataset y comparar hiperparametros (rango, alpha, numero de pasadas).
- Evaluacion de adaptadores de bajo rango: util como caso de estudio de como dos pasadas SFT consecutivas afectan al comportamiento de un modelo pequeno.
- Educacion y demos interactivas: puede integrarse en un cuaderno o demo local con Transformers para mostrar resolucion de problemas en vietnamita, siempre con verificacion humana.
- Base para un ajuste posterior (por ejemplo, DPO o RLHF): el adaptador puede servir como punto de partida para experimentos de alineacion sobre tareas matematicas en vietnamita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.7B en float16 requiere aproximadamente 3,4 GB solo para pesos, mas overhead de activaciones y cache KV; en 4 bits se reduce a alrededor de 1 GB para pesos. El adaptador anade una cantidad marginal.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para float16 (RTX 3060, RTX 4060, RTX 4090); A100 o H100 no son necesarias para inferencia, solo se usaron para entrenamiento.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en float16 y en tarjetas con 4 GB o mas usando cuantizacion del modelo base.
- Opciones de despliegue: Transformers + PEFT (metodo documentado por el autor); no se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI para este adaptador concreto, aunque podria fusionarse el adaptador en el modelo base y convertirse a GGUF con herramientas externas.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor solo senala que la inferencia en CPU es lenta para un modelo de 1.7B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3 1.7B Vietnamese Math SFT (este) | 1.7B (base) + adaptador LoRA | no disponible | Apache 2.0 | Hugging Face (adaptador) | Especializado en matematicas en vietnamita; experimental |
| Qwen/Qwen3-1.7B (base) | 1.7B | no disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo generalista multilingue sin especializacion matematica en vietnamita |
| Adaptadores comunitarios de matematicas sobre modelos pequenos | variable | variable | variable | Hugging Face | No se dispone de datos comparativos verificados en la informacion proporcionada |

No se dispone de resultados de benchmarks comparativos verificados para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un adaptador experimental de investigacion, no un modelo listo para produccion.
- Falla con frecuencia al generar la etiqueta answer requerida dentro de los 384 tokens de generacion.
- Puede cometer errores aritmeticos; el autor recomienda verificar los calculos antes de usar la salida.
- Los datos de entrenamiento son traducciones automaticas de MetaMathQA, y el filtrado no garantiza eliminar todos los problemas casi duplicados entre fuentes.
- El soporte linguistico se limita al vietnamita; el rendimiento en otros idiomas no esta documentado.
- No se incluyen pesos de PPO ni estado del optimizador; el repositorio contiene solo archivos de inferencia.
- Aunque la licencia es Apache 2.0, el uso comercial deberia acompanarse de evaluacion propia dada la naturaleza experimental del adaptador.
- Riesgo de alucinacion en pasos intermedios del razonamiento matematico, especialmente en problemas que exceden el dominio del dataset de entrenamiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/sanim05/qwen3-1.7b-vietnamese-math-sft-20261207
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/5CD-AI/Vietnamese-meta-math-MetaMathQA-40K-gg-translated
- Codigo y procedimiento de entrenamiento: https://github.com/Tuancoolboy/Qwen1.7B-SFT-RLHF
