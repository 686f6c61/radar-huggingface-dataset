# pandakingpunc/panda-filozoflasiyor

## Resumen

Panda Filozoflaşıyor es un adaptador LoRA (QLoRA de 4 bits) desarrollado por Mustafa Karatüm (usuario pandakingpunc) sobre el modelo base Qwen3-1.7B, en su variante pre-cuantizada `unsloth/Qwen3-1.7B-unsloth-bnb-4bit`. El adaptador, de 34,9 MB, se ha entrenado mediante SFT para reproducir el estilo filosófico socrático (método de la elenco o mayéutica) en la tradición de Platón y Jenofonte, con especial atención al idioma turco.

Se trata de un proyecto experimental y lúdico, integrado en la serie "Panda" del autor, orientado a la generación de texto conversacional con tono filosófico. No está pensado para uso en producción, tal y como advierte el propio autor en la model card. Su relevancia es limitada a nivel técnico, pero resulta un ejemplo ilustrativo de ajuste fino eficiente con QLoRA sobre hardware de consumo (RTX 4060 de 8 GB) y de publicación de adaptadores pequeños sobre modelos base cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA 4 bits) sobre Qwen3-1.7B (transformer decoder-only) |
| Parametros totales | No disponible (adaptador de 34,9 MB; el modelo base Qwen3-1.7B tiene 1.700 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit); adaptador LoRA en safetensors |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se ha entrenado con la tecnica QLoRA de 4 bits sobre el modelo base `unsloth/Qwen3-1.7B-unsloth-bnb-4bit`, con rango `r=8` y `lora_alpha=16`. El entrenamiento se realizo en una NVIDIA GeForce RTX 4060 de 8 GB en precision `bf16`, empleando el dataset de 636 ejemplos (574 de entrenamiento y 62 de validacion) y alcanzando una `eval_loss` que descendio de 4,0595 a 2,6065 en la segunda epoca (checkpoint `checkpoint-288`).

El modelo base es Qwen3-1.7B, un transformer decoder-only de la familia Qwen3 con licencia Apache 2.0. No se especifican en la informacion disponible detalles sobre la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales mas alla del propio proceso de ajuste fino supervisado (SFT) con LoRA.

## Capacidades

- Generacion de texto conversacional con estilo filosofico socratico (elenco/mayeutica).
- Razonamiento en tono filosofico, orientado a la formulacion de preguntas y refutacion dialogica.
- Soporte multilingue limitado a turco e ingles.
- Capacidad de generacion de texto general heredada del modelo base Qwen3-1.7B.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento explicito ni capacidades de vision o audio.

## Casos de uso

- Prototipos de chatbots filosoficos: el adaptador puede integrarse en aplicaciones locales de chat para simular dialogos socraticos en turco o ingles, aprovechando el estilo entrenado.
- Experimentos educativos sobre el metodo socratico: util como herramienta de demostracion en aulas o talleres de filosofia para generar preguntas mayeuticas.
- Investigacion sobre QLoRA y ajuste fino eficiente: ejemplo reproducible de entrenamiento de un adaptador pequeno en GPU de consumo (RTX 4060 de 8 GB).
- Generacion de contenido ludico y creativo: produccion de dialogos filosoficos ficticios o parodias en turco.
- Evaluacion comparativa de adaptadores PEFT: base para estudiar el efecto de un SFT pequeno (636 ejemplos) sobre un modelo de 1.700 millones de parametros.
- Demostraciones de despliegue local: al ser un adaptador de 34,9 MB sobre un modelo cuantizado en 4 bits, es adecuado para pruebas de inferencia en equipos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la `eval_loss` del entrenamiento: 4,0595 inicial frente a 2,6065 en la segunda epoca (checkpoint `checkpoint-288`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre Qwen3-1.7B en 4 bits, el modelo base cuantizado ocupa del orden de 1-2 GB, mas el adaptador de 34,9 MB.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una NVIDIA GeForce RTX 4060 de 8 GB.
- Cabe en GPU de consumo: si, segun el hardware de entrenamiento declarado (RTX 4060 de 8 GB).
- Opciones de despliegue: transformers con PEFT (libreria declarada: peft); no se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo pequeno de entretenimiento y experimentacion, no apto para produccion ni para usos serios en derecho, medicina o finanzas.
- Riesgo de alucinacion: inherente a un modelo de 1.700 millones de parametros con un SFT muy pequeno (636 ejemplos).
- Limitaciones de idioma: solo se declaran turco e ingles; el rendimiento en otros idiomas no esta documentado.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: el adaptador es MIT, pero el modelo base Qwen3-1.7B tiene licencia Apache 2.0, por lo que deben respetarse ambas.
- Caveat para produccion: el adaptador depende del modelo base pre-cuantizado `unsloth/Qwen3-1.7B-unsloth-bnb-4bit`; su uso requiere cargar dicho base junto con el adaptador PEFT.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/pandakingpunc/panda-filozoflasiyor
- Repositorio GitHub: https://github.com/pandakingpunc/panda-filozoflasiyor
- Modelo base: https://huggingface.co/unsloth/Qwen3-1.7B-unsloth-bnb-4bit
- Modelo original Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
