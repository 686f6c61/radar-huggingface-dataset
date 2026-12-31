# rishabhguptajs/llm350m-sft-GGUF

## Resumen

`llm350m-sft-GGUF` es la version cuantizada en formato GGUF de `llm350m-sft`, un modelo de chat de 349 millones de parametros entrenado desde cero (sin partir de un modelo preentrenado existente) por el autor rishabhguptajs sobre aproximadamente 2.300 millones de tokens, con un coste declarado de unos 21 dolares de computo. Es un modelo conversacional pequeno orientado a generacion de texto en ingles, y esta pensado como demostracion de un pipeline completo de entrenamiento de LLM desde cero hasta su empaquetado para `llama.cpp` y Ollama.

Su relevancia practica es limitada pero concreta: es un modelo ligero (349M de parametros, archivos de entre 373 MB y 700 MB) que cabe en cualquier maquina y sirve como referencia reproducible de entrenamiento de bajo presupuesto, ademas de ser facil de desplegar localmente con `llama.cpp` o Ollama mediante una etiqueta `hf.co` lista para usar.

La ventana de contexto es de tan solo 1.024 tokens y el modelo solo soporta ingles. La distribucion incluye unicamente cuantizaciones Q8_0 y F16, sin versiones de 4 bits, con la recomendacion explicita de usar Q8_0 por su relacion tamano-calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (no se detalla variante concreta en la informacion disponible) |
| Parametros totales | 349.105.152 (~349M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | Q8_0 (373 MB) y F16 (700 MB); no hay ficheros de 4 bits |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (tokenizer derivado de tiktoken, MIT) |
| Formato de pesos | GGUF (llama.cpp); checkpoint original en transformers |

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo de 349M de parametros entrenado integramente desde cero sobre unos 2.300 millones de tokens, segun el README. La informacion disponible no desglosa el numero de capas, cabezas de atencion ni dimension oculta, ni detalla si hubo RLHF, DPO u otras tecnicas de alineacion posteriores al SFT (el nombre `-sft` sugiere una fase de ajuste supervisado, sin mas detalle publicado).

El tokenizer es un prefijo de 32K de `cl100k_base` de tiktoken. Para la conversion a GGUF se empleo el pre-tokenizador `llama3` de llama.cpp, y el autor verifico la equivalencia de tokenizacion comparando los ids generados por llama.cpp con los del tokenizer original de tiktoken sobre 3.038 cadenas de prueba (codigo fuente, Unicode, espacios en blanco repetidos, cadenas de digitos y mezclas aleatorias), con coincidencia en todas ellas. Los ficheros GGUF se generaron desde el checkpoint de transformers con `convert_hf_to_gguf.py` a traves del script `export_gguf.py` del repositorio de codigo. El repo incluye plantilla de chat (`template`) y parametros (`params`) para que Ollama configure automaticamente el formato de chat y el token de parada `<|endoftext|>`.

## Capacidades

- Generacion de texto conversacional en ingles mediante plantilla de chat `<|user|> ... <|endoftext|><|assistant|>`.
- Modo chat multi-turno con formato de mensajes compatible con la plantilla incluida en los metadatos del GGUF.
- Ejecucion local en CPU o GPU mediante `llama.cpp` (flag `--jinja` para usar la plantilla de chat) y mediante Ollama (`ollama run hf.co/...`).
- Compatible con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- No hay informacion disponible sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision ni audio.

## Casos de uso

- Demostracion educativa de entrenamiento de LLM desde cero: el modelo y su codigo asociado permiten reproducir el ciclo completo (tokenizacion, entrenamiento de 2.3B de tokens por unos 21 dolares, SFT y exportacion a GGUF), siendo util como material de estudio de pipelines de bajo presupuesto.
- Pruebas de integracion de pipelines con `llama.cpp`: sirve como modelo de pruebas ligero para validar scripts de inferencia, plantillas de chat y flujos de conversion antes de pasar a modelos mayores, ya que Q8_0 ocupa solo 373 MB.
- Chatbot de prototipo en local sin GPU: al caber holgadamente en RAM de cualquier portatil, permite validar una interfaz conversacional extremo a extremo (con prompts de una o dos frases, dado el limite de 1.024 tokens) antes de escalar a un modelo de produccion.
- Generacion de texto corto en ingles para tareas como completar frases, resumir notas muy breves o clasificar textos cortos, aceptable como baseline rapido en experimentos donde la calidad exacta no es critica.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de Q8_0 y F16, y la ausencia de 4 bits, permite medir empiricamente la perdida de calidad al cuantizar un modelo pequeno y justificar decisiones de cuantizacion.
- Referencia de tokenizacion para desarrolladores: el repo documenta y verifica la correspondencia entre un tokenizer tipo tiktoken y el pre-tokenizador `llama3` de llama.cpp, lo que es util como ejemplo para conversiones custom de otros modelos.
- Ejecucion en entornos de recursos muy limitados (contenedores pequenos, Raspberry Pi o CPU-only) mediante Ollama, donde un modelo de 373 MB es viable cuando otros modelos de miles de millones de parametros no lo son.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README remite a la model card principal (`rishabhguptajs/llm350m-sft`) para los benchmarks y detalles de entrenamiento, pero dichos datos no forman parte de la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB con Q8_0 (373 MB de pesos mas overhead) y aproximadamente 0,8 GB con F16 (700 MB de pesos mas overhead).
- GPU recomendadas: no se requiere GPU; por el tamano del modelo, cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en GPU integradas con unos pocos GB de memoria compartida.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 1 GB o mas de VRAM libre; tambien es plenamente funcional en CPU (el repositorio incluye la ruta `llama-cli -hf ... --jinja`).
- Opciones de despliegue: Ollama (`ollama run hf.co/rishabhguptajs/llm350m-sft-GGUF:Q8_0`), `llama.cpp` (`llama-cli` y servidor), y endpoints compatibles de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato/Despliegue |
|---|---|---|---|---|---|
| llm350m-sft-GGUF | 349M | 1.024 tokens | Ingles | Apache 2.0 | GGUF (Q8_0, F16); llama.cpp, Ollama |
| Qwen2.5-0.5B-Instruct | ~500M | mayor que 1.024 tokens (dato no incluido en esta ficha) | Multilingue (dato no incluido en esta ficha) | No disponible en la informacion | No disponible en la informacion |
| Llama 3.2 1B Instruct | ~1.200M | mayor que 1.024 tokens (dato no incluido en esta ficha) | Multilingue (dato no incluido en esta ficha) | No disponible en la informacion | No disponible en la informacion |

Nota: los datos de los modelos de comparacion son referencias externas a esta busqueda y no se han verificado con la informacion proporcionada; la comparativa se limita a posicionar el modelo por tamano y formato, ya que no hay benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado con 2.3B de tokens principalmente en ingles, es previsible que herede sesgos de su dataset y que su conocimiento del mundo sea muy limitado.
- Riesgo de alucinacion: alto para un modelo de 349M de parametros y 2.3B de tokens de entrenamiento; no debe usarse para datos facticos sin verificacion.
- Limitacion de contexto: la ventana es de solo 1.024 tokens, lo que restringe las conversaciones a unos pocos turnos cortos y excluye tareas de documentacion larga o analisis de codigo extenso.
- Limitacion de idioma: solo ingles; no hay soporte declarado de castellano ni de otros idiomas.
- Licencia: Apache 2.0 permite uso comercial y modificaciones, pero el tokenizer deriva de tiktoken (MIT) y el README referencia creditos de datos en `DATA_CREDITS.md`; conviene revisar ese fichero antes de un uso comercial para confirmar las condiciones de los datos de entrenamiento.
- Sin cuantizaciones de 4 bits: el autor desaconseja explicitamente 4 bits por la perdida de calidad en modelos pequenos; no hay opciones por debajo de Q8_0.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion comunitaria.
- Produccion: no apto para tareas criticas; debe tratarse como modelo de demostracion o experimentacion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/rishabhguptajs/llm350m-sft-GGUF
- Modelo base (SFT): https://huggingface.co/rishabhguptajs/llm350m-sft
- Repositorio de codigo: https://github.com/rishabhguptajs/llm350m
- Script de exportacion a GGUF: https://github.com/rishabhguptajs/llm350m/blob/main/export_gguf.py
