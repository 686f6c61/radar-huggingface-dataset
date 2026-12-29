# OttO20/minimind-26m

## Resumen

MiniMind-26M es un modelo de lenguaje denso de 25,83 millones de parametros desarrollado por OttO20, inspirado en el proyecto MiniMind de jingyaogong. Se trata de un ejercicio de formacion completa desde cero (codigo de arquitectura Transformer en PyTorch, pre-entrenamiento, SFT, DPO y ajuste LoRA) que reproduce el linaje de diseno de modelos como LLaMA-3, Qwen y DeepSeek, incluyendo RMSNorm con pre-norm, RoPE, Grouped-Query Attention y SwiGLU.

El modelo resuelve un problema de caracter didactico y de investigacion: ofrecer un LLM funcional, entrenable y desplegable en un portatil corriente, con pesos en safetensors y GGUF F16 de aproximadamente 50-51,7 MB, compatible con transformers y Ollama. Con una longitud de contexto declarada de 32768 tokens y un tokenizador BPE chino-ingles de 6400 entradas, es relevante ahora para experimentos de bajo coste, pruebas de aligned tuning y validacion de pipelines de entrenamiento completo en Colab (A100/L4).

El repositorio incluye cuatro snapshots del mismo modelo correspondientes a distintas etapas: pre-entrenamiento (base), SFT (formato conversacional), DPO (preferencias) y LoRA de identidad fusionado. El uso principal es educativo y de prototipado, no de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso: pre-norm RMSNorm + RoPE + GQA + SwiGLU |
| Parametros totales | 25,83 M (archivo F16 de ~51,7 MB) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 32768 tokens (`max_position_embeddings`), soporte de escalado YaRN |
| Tipos de cuantizacion | GGUF F16 (~50 MB) junto a pesos safetensors; no se detallan otras cuantizaciones |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y GGUF F16; incluye `Modelfile` para Ollama |

## Arquitectura y entrenamiento

El modelo implementa un transformer decoder de 8 capas con `hidden_size` 512, 8 cabezas de atencion de consulta (`head_dim` 64) y 2 cabezas KV bajo GQA (4 cabezas Q por cada KV). La dimension intermedia de la FFN es 1408, alineada a 64 para Tensor Cores, y las embeddings estan atadas (`tie_word_embeddings=True`), lo que ahorra unos 3,28M de parametros. El vocabulario es de 6400 entradas, con `rope_theta` de 1.000.000 para extrapolacion de contexto.

El entrenamiento se completo en Google Colab (A100/L4) en cuatro fases: pre-entrenamiento sobre 8,46 millones de muestras de texto, SFT de parametros completos sobre 905.000 conversaciones multiturno, alineamiento DPO con pares elegidos/rechazados y un ajuste LoRA de identidad que entreno solo el 0,82% de los parametros y se fusiono de forma sin perdidas en los pesos base. El autor reporta mejoras de estructura y limpieza en las salidas tras DPO y una observacion de sobreajuste por pocos datos en la fase de identidad.

## Capacidades

- Generacion de texto autoregresiva con continuacion de contexto y respuesta en formato conversacional tras SFT.
- Formato de chat `user/assistant` y salida estructurada en Markdown en el snapshot SFT.
- Trazos de razonamiento indicados mediante etiquetas think en los snapshots SFT/DPO.
- Soporte de chino e ingles.
- Capacidades de codigo basicas: el autor indica mejor estructura de codigo tras DPO.
- No se documentan tool calling, function calling, uso de agentes, vision audio ni capacidades multimodales.
- Compatible con el pipeline `text-generation` de `transformers` y con `Ollama` mediante los `Modelfile` incluidos.

## Casos de uso

- Prototipado educativo de LLMs: sirve para estudiar el ciclo completo de pre-entrenamiento, SFT, DPO y LoRA en un modelo que cabe en Colab y se ejecuta en portatil.
- Validacion de pipelines de alineamiento: el repositorio compara snapshots de pre-entrenamiento, SFT y DPO, util para medir el impacto de cada fase en la calidad y estructura de las respuestas.
- Ejecucion local en equipos sin GPU dedicada: el archivo GGUF F16 de ~50 MB permite inferencia en CPU via Ollama o llama.cpp, adecuado para tests de humo y demos.
- Filtros o generadores de texto chino-ingles de bajo coste: su tokenizador BPE de 6400 entradas y su tamano minimo permiten usarlo en tareas de clasificacion leve, autocompletado o generacion acotada en entornos con recursos limitados.
- Pruebas de ingenieria de contexto largo: se declaran 32768 tokens con RoPE (`rope_theta` 1.000.000) y YaRN, lo que permite evaluar tecnicas de extrapolacion en un modelo pequeno y controlable.
- Investigacion sobre fusión de adaptadores: el snapshot LoRA fusionado sirve de ejemplo reproducible para estudiar tecnicas de adaptacion barata de identidad o estilo.
- Base para experimentos de cuantizacion: los pesos safetensors permiten re-cuantizar o exportar a formatos derivados y medir errores de compresion frente al F16 de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no proporciona valores de MMLU, HumanEval, GSM8K ni de otros conjuntos estandar, ni comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el autor indica que el F16 pesa aproximadamente 50-51,7 MB, por lo que el modelo cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: el autor indica entrenamiento e inferencia de referencia en Google Colab con A100 y L4; para inferencia basta una GPU de gama baja o CPU.
- Cabe en GPU consumer: si, en cualquier GPU actual (incluidas integradas) dado el tamano del modelo.
- Opciones de despliegue: `transformers`, `Ollama` (Modelfile provistos) y GGUF F16 (compatible con llama.cpp). El autor no documenta vLLM, TGI ni otros servidores.
- Latencia y throughput estimados: no disponible. El autor menciona ejecucion "en segundos" en un portatil con Ollama, sin cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniMind-26M (este) | 25,83 M | 32768 | Apache 2.0 | HF + Ollama (GGUF F16) | 4 snapshots: pre-train, SFT, DPO, LoRA fusionado |
| jingyaogong/MiniMind2 | no disponible | no disponible | no disponible en la informacion | HF (modelo base declarado) | Proyecto de referencia del que deriva este modelo |
| Otros LLMs de <100M | no disponible | no disponible | no disponible | no disponible | Alternativas como SmolLM, Qwen-distill u otros tamano minimo no se documentan en la informacion proporcionada |

La comparacion se limita al modelo base declarado (MiniMind2); no se dispone de datos verificados de alternativas en esta ficha.

## Limitaciones y advertencias

- Capacidad muy limitada: con 25,83M de parametros, el modelo no es adecuado para tareas de razonamiento complejo, codigo de produccion o QA factual fiable.
- Riesgo alto de alucinacion: el conocimiento aprendido en 8,46M de muestras es acotado; no debe usarse para informacion factual sin verificacion.
- Cobertura linguistica restringida a chino e ingles; su calidad en otros idiomas es previsiblemente baja.
- El contexto declarado de 32768 tokens no implica rendimiento efectivo en esa longitud; el autor no documenta evaluaciones de contexto largo.
- El snapshot de identidad LoRA presenta sobreajuste reconocido por el autor por el uso de pocos datos.
- Algunas salidas pueden incluir etiquetas think sin un modo de razonamiento maduro, debido a la etapa SFT.
- La licencia Apache 2.0 permite uso comercial, pero el estado experimental (descargas y likes minimales, repo de ejemplo) aconseja no llevarlo a produccion sin validacion propia.
- No se documenta soporte de tool calling, agentes ni funciones multimodales.
- Los datos de parametros provienen del autor y no de verificacion independiente; el recuento de parametros de HF aparece sin verificar.

## Enlaces

- [Hugging Face: OttO20/minimind-26m](https://huggingface.co/OttO20/minimind-26m)
- [README en chino](https://huggingface.co/OttO20/minimind-26m/blob/main/README_zh.md)
- [Repositorio de codigo y notas: WithoutBug8/A_n_M_Learning_Repo](https://github.com/WithoutBug8/A_n_M_Learning_Repo/tree/main/minimind)
- [Proyecto original MiniMind: jingyaogong/minimind](https://github.com/jingyaogong/minimind)
- [Modelo base: jingyaogong/MiniMind2](https://huggingface.co/jingyaogong/MiniMind2)
- [Registros de experimentos en SwanLab](https://swanlab.cn/@WithoutBug8)
