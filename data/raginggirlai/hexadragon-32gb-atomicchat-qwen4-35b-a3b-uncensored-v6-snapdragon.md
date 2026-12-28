# RagingGirlAI/HexaDragon-32GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon

## Resumen

HexaDragon-32GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon es una cuantizacion GGUF de un modelo Qwen4-35B-A3B sin censura, publicada por RagingGirlAI a partir del modelo base AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF. El objetivo declarado es ejecutar un modelo grande de tipo MoE (35.037.607.040 parametros totales, con unos 3.000 millones activos segun la nomenclatura A3B) en equipos con 32 GB de memoria, en particular portatiles con Snapdragon X y Linux arm64, aunque los ficheros son GGUF estandar para llama.cpp.

El paquete se distribuye en cuatro ficheros: el modelo principal en Q4_K (20,5 GB), una tabla de n-gramas en IQ4_NL (11,5 GB) que el autor recomienda mantener en SSD y no en RAM, un proyector de vision en Q8_0 (0,6 GB) y un modelo borrador MTP en Q4_K (1,1 GB) para decodificacion especulativa. La cuantizacion sigue una receta obtenida mediante un proceso de mejora recursiva (RSI) aplicado previamente a otro modelo del mismo autor.

La relevancia de esta ficha es acotada: el modelo tiene 0 descargas y 0 likes en el Hub, la model card no incluye resultados de benchmarks y la validacion descrita por el autor es breve. La licencia es Apache 2.0, el contexto recomendado en el ejemplo de arranque es de 32768 tokens y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tags: qwen4_moe, moe) con proyector de vision y soporte MTP |
| Parametros totales | 35.037.607.040 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar en la model card) |
| Longitud de contexto | 32768 tokens (valor usado en el comando de ejemplo con `-c 32768`) |
| Tipos de cuantizacion | Q4_K (modelo principal), IQ4_NL (tabla de n-gramas), Q8_0 (mmproj), Q4_K (draft MTP); imatrix |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp b13489 o superior) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) de la familia Qwen4, derivado de AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El sufijo "Uncensored" y el tag "abliteration" indican que el modelo base fue sometido a un proceso de abliteration para eliminar los mecanismos de rechazo; esta ficha no puede verificar el alcance ni la calidad de ese proceso.

La innovacion tecnica de esta version concreta es la cuantizacion. El autor aplica una receta generada mediante mejora recursiva (RSI) por un agente de IA que construye, mide y refina sucesivas versiones. Segun la model card, la receta proviene de la build RSI-80 del modelo HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon y se reutiliza aqui sin un proceso RSI propio, con una validacion breve. El paquete incorpora ademas decodificacion especulativa mediante un modelo borrador MTP (`--spec-type draft-mtp`) y una tabla de n-gramas gestionada con `--ple` y `--lazy-mode on`, que el autor indica que debe residir en SSD.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Entrada de imagen y texto (pipeline `image-text-to-text`) mediante el proyector `mmproj-Qwen4-35B-A3B-Q8_0.gguf`.
- Razonamiento y generacion de codigo: no hay datos especificos en la model card; se asume por la familia Qwen4, sin confirmacion.
- Decodificacion especulativa con modelo borrador MTP para acelerar la generacion.
- Modo sin censura: el modelo no incorpora salvaguardas.
- Tool calling y function calling: no disponible (no se menciona en la informacion proporcionada).
- Capacidades de agente y razonamiento multi-paso: no disponible (no se menciona).
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Inferencia local en portatiles Snapdragon X con Linux arm64: el paquete esta disenado para equipos con 32 GB de memoria, con el modelo principal en Q4_K y la tabla de n-gramas en SSD mediante `--lazy-mode on`, lo que permite ejecutar un MoE de 35B en hardware de consumo.
- Asistente conversacional con entrada de imagen: el proyector mmproj Q8_0 habilita preguntas sobre imagenes en ingles y chino, util para prototipos de analisis de capturas o documentos.
- Generacion de texto acelerada en local: el modelo borrador MTP de 1,1 GB con `--spec-type draft-mtp` reduce la latencia por token en llama.cpp, adecuado para chat interactivo en equipos sin GPU dedicada.
- Experimentacion con modelos sin censura: investigadores que necesitan evaluar el comportamiento de modelos abliterated pueden usar esta cuantizacion como punto de partida, con la advertencia de que no hay benchmarks publicados.
- Despliegue con llama.cpp en entornos ARM64: el formato GGUF y el requisito de b13489 o superior permiten integrarlo en servidores `llama-server` con contexto de 32768 tokens.
- Pruebas de cuantizacion y recetas RSI: el paquete sirve como referencia reproducible de una receta de cuantizacion generada por agente, util para quienes investigan pipelines de compresion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 20,5 GB para el modelo principal Q4_K, 0,6 GB para el proyector de vision y 1,1 GB para el borrador MTP; la tabla de n-gramas (11,5 GB) puede permanecer en SSD con `--lazy-mode on`. Total en memoria aproximado: unos 22,2 GB, mas overhead de contexto.
- Equipo objetivo declarado: ordenadores con 32 GB de memoria, en particular portatiles Snapdragon X con Linux arm64.
- GPU recomendadas: no disponible. La model card no menciona GPU concretas (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no disponible; el diseno apunta a ejecucion en CPU/SoC con 32 GB de RAM.
- Opciones de despliegue: llama.cpp b13489 o superior (`llama-server`), con los flags `--ple`, `--mmproj`, `-md`, `--spec-type draft-mtp`, `-c 32768`, `--load-mode none` y `--lazy-mode on`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| HexaDragon-32GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon | 35,0B totales (MoE) | 32768 | Apache 2.0 | Cuantizacion GGUF para 32 GB, sin benchmarks publicados |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (modelo base) | 35,0B totales (MoE) | no disponible | no disponible en esta ficha | Modelo base del que deriva esta cuantizacion |
| HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon | 35,0B totales (MoE) | no disponible | no disponible en esta ficha | Modelo del mismo autor con RSI propio y mediciones completas |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo sin censura y sin salvaguardas: el autor advierte explicitamente de que las respuestas pueden ser erroneas, ofensivas o daninas.
- Riesgo de alucinacion: no hay evaluaciones publicadas que cuantifiquen la fiabilidad.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- La validacion de esta build concreta fue breve segun la model card; las mediciones completas se hicieron con el modelo Chiseled.
- La tabla de n-gramas ocupa 11,5 GB de los 33,7 GB del repo y debe mantenerse en SSD con `--lazy-mode on`; cargarla en RAM puede exceder los 32 GB objetivo.
- Requiere llama.cpp b13489 o superior; versiones anteriores pueden no soportar los flags `--ple`, `--lazy-mode` o `--spec-type draft-mtp`.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de salvaguardas traslada al desplegador la responsabilidad sobre el contenido generado.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo Chiseled del mismo autor: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Atomic Chat: https://atomic.chat
- Licencia: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon/blob/main/LICENSE
- NOTICE: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-AtomicChat-Qwen4-35B-A3B-Uncensored-v6-Snapdragon/blob/main/NOTICE
