# omko-ai/Inkling-2-Mini-AppleSilicon-MLX

## Resumen

Inkling-2-Mini-AppleSilicon-MLX es una cuantizacion de 2 bits del modelo de razonamiento Inkling-2-Mini (26.388 millones de parametros) desarrollado por Thinking Machines Lab, empaquetada por Omko para ejecutarse en Macs con Apple Silicon mediante el runtime oMLX. El repositorio ofrece dos builds: una de 11,5 GB orientada a equipos con 24 GB de memoria unificada o mas, y otra de 9,5 GB pensada para Macs de 16 GB con contexto limitado a 24k tokens.

El modelo base es un transformer de 26B parametros con capacidad de razonamiento extendido (thinking mode) y decodificacion especulativa mediante un draft MTP (multi-token prediction) incluido en el build grande. La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento de escala media en hardware de consumo Apple sin GPU dedicada, con un rendimiento declarado de unos 64 tokens por segundo en un M5 Pro.

La licencia del empaquetado es la Omko Open Model License (OOML) v1.0, distinta de la Apache 2.0 del modelo base, lo que introduce condiciones adicionales para uso comercial que conviene revisar antes de desplegar en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con modo de razonamiento y draft MTP para decodificacion especulativa |
| Parametros totales | 26.388.641.280 (26,39B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible para el build de 11,5 GB; hasta 24k tokens en el build de 16 GB |
| Tipos de cuantizacion | 2 bits (builds Omko MLX y Omko MLX 16GB); el modelo base se distribuye en BF16 |
| Idiomas soportados | no disponible |
| Licencia | OOML v1.0 (Omko Open Model License); modelo base bajo Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer de 26B parametros con capacidad de razonamiento explicito (thinking mode). El empaquetado de Omko aplica cuantizacion de 2 bits sobre los tensores no-expertos y reutiliza el draft MTP de mlx-community/Inkling-2-Mini-oQ2.5e-mtp para habilitar decodificacion especulativa multi-token, lo que acelera la generacion al proponer varios tokens por paso y verificarlos en paralelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. La model card tampoco detalla innovaciones adicionales de atencion mas alla del MTP. Los pesos se distribuyen en safetensors adaptados a MLX, y el build grande incluye el draft MTP en la raiz del repositorio.

## Capacidades

- Generacion de texto y razonamiento multi-paso con thinking mode activable.
- Razonamiento matematico y cientifico de nivel avanzado (evaluado en AIME, HMMT y GPQA Diamond).
- Generacion de codigo y resolucion de problemas de programacion (evaluado en LiveCodeBench v6).
- Decodificacion especulativa mediante MTP en el build de 11,5 GB, activada automaticamente en oMLX.
- Servidor compatible con la API de OpenAI en el puerto 8000 a traves de oMLX.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Razonamiento matematico asistido en local: el modelo puede resolver problemas de competicion (AIME, HMMT) en un Mac, util para investigadores que necesitan privacidad y no quieren enviar consultas a la nube.
- Generacion de codigo en entornos con requisitos de confidencialidad: al ejecutarse en local sobre Apple Silicon, permite autocompletar y revisar codigo sin exponer el repositorio a APIs externas.
- Prototipado de agentes de razonamiento: el servidor compatible con OpenAI permite integrar el modelo en frameworks de agentes existentes sin cambiar el codigo cliente.
- Evaluacion de modelos de razonamiento en hardware de consumo: investigadores pueden comparar el rendimiento de un modelo de 26B en 16-24 GB de memoria unificada frente a alternativas en la nube.
- Educacion y tutoria tecnica: el modo de razonamiento permite explicar pasos intermedios en problemas de fisica, matematicas o programacion, con la ventaja de que los datos no salen del equipo.
- Desarrollo de asistentes conversacionales offline: el build de 16 GB con contexto de 24k tokens permite mantener conversaciones multi-turno en equipos con memoria limitada.
- Despliegue en estaciones de trabajo Apple para tareas de analisis y sintesis de documentos largos, siempre que se respete el limite de contexto del build elegido.

## Benchmarks y rendimiento

La model card reporta una precision media sobre seis benchmarks (GPQA Diamond, MMLU-Pro, AIME 2025, HMMT February 2025, HMMT February 2026 y LiveCodeBench v6) con 358 preguntas, thinking activado, temperatura 1.0, top-p 1.0 y hasta 61.440 tokens de salida.

| Build | Tamano (GB) | Precision media |
|---|---:|---:|
| Omko MLX (11,5 GB) | 11,5 | 82,1% |
| Omko MLX 16GB (9,5 GB) | 9,5 | 77,1% |
| mlx-community oQ2.5e | 11,5 | 65,7% |
| Modelo original (BF16) | 20,2 | 86,9% |

Rendimiento de generacion declarado: aproximadamente 64 tokens por segundo en un Mac mini con Apple M5 Pro (48 GB) en oMLX, 1,6 veces mas rapido que el build Omko IQ2_XXS en llama.cpp (39,6 tokens por segundo). No se desglosan resultados por benchmark individual.

## Requisitos de hardware

- VRAM/memoria unificada: 11,5 GB para el build principal (recomendado 24 GB o mas de memoria unificada); 9,5 GB para el build de 16 GB.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; el ejemplo de la model card usa un M5 Pro con 48 GB. No se especifican otros chips.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon de 16 GB o mas; no aplica a GPUs NVIDIA/AMD en este repositorio (existen builds GGUF separados para llama.cpp).
- Opciones de despliegue: oMLX 0.8.4 o superior sobre macOS 15 o superior; servidor compatible con OpenAI en el puerto 8000; CLI `omlx-cli serve`. Para otras plataformas, el autor publica builds GGUF, PTL-OV y QNN en repositorios separados.
- Latencia y throughput: unos 64 tokens por segundo en M5 Pro (48 GB) con oMLX; no se dispone de datos para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omko MLX (este repo) | 26,39B | no disponible (24k en build 16 GB) | 82,1% | OOML v1.0 | Hugging Face, oMLX |
| Omko MLX 16GB | 26,39B | 24k tokens | 77,1% | OOML v1.0 | Hugging Face, oMLX |
| mlx-community oQ2.5e | 26,39B | no disponible | 65,7% | no disponible | Hugging Face |
| Inkling-2-Mini original | 26,39B | no disponible | 86,9% | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks frente a modelos de otros fabricantes de tamano similar, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion de 2 bits reduce la precision media del modelo original en 4,8 puntos (82,1% frente a 86,9%) y en 9,8 puntos en el build de 16 GB (77,1%).
- El build de 16 GB limita el contexto a 24k tokens, lo que puede ser insuficiente para tareas de documentos largos o conversaciones extensas.
- La licencia OOML v1.0 impone condiciones distintas a la Apache 2.0 del modelo base; es necesario revisar LICENSE y NOTICE antes de uso comercial.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion del modelo base.
- El modelo esta empaquetado exclusivamente para Apple Silicon y oMLX 0.8.4+ sobre macOS 15+; no funciona en GPUs NVIDIA/AMD sin recurrir a los builds GGUF alternativos.
- El rendimiento medido (64 tokens por segundo) corresponde a un M5 Pro con 48 GB; en chips con menos memoria o generaciones anteriores el throughput sera menor.
- La evaluacion se realizo sobre 358 preguntas y con un unico seed, por lo que la precision reportada tiene margen de variacion estadistica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Inkling-2-Mini-AppleSilicon-MLX
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Inkling-2-Mini-llama_cpp-GGUF
- Build para Intel Panther Lake: https://huggingface.co/omko-ai/Inkling-2-Mini-PTL-OV
- Build para Snapdragon NPU: https://huggingface.co/omko-ai/Inkling-2-Mini-QNN
- Draft MTP de origen: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ2.5e-mtp
- Runtime oMLX: https://github.com/jundot/omlx
- Releases de oMLX: https://github.com/jundot/omlx/releases
- Instalador de uv: https://docs.astral.sh/uv/install.sh
- Perfil del autor: https://huggingface.co/omko-ai
