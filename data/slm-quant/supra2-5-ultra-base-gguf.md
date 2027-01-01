# SLM-Quant/Supra2.5-Ultra-Base-GGUF

## Resumen

Supra2.5-Ultra-Base-GGUF es el repositorio de cuantizaciones en formato GGUF del modelo base SupraLabs/Supra2.5-Ultra-Base, publicado por SLM-Quant. El objetivo es ofrecer versiones comprimidas y listas para usar con llama.cpp y derivados (llama-cpp-python, Ollama, servidores compatibles), reduciendo el peso del modelo hasta 97,3 MB en Q4_K_M frente a los 152,0 MB de Q8_0.

El modelo cuenta con 148.864.256 parámetros según los metadatos del Hub, lo que lo sitúa en la categoría de modelos pequenos (aproximadamente 149 millones de parámetros). El repositorio incluye tres cuantizaciones (Q4_K_M, Q5_K_M y Q8_0) con mediciones de velocidad en CPU publicadas por el autor, lo que facilita estimar el rendimiento en entornos sin GPU.

Su relevancia practica radica en que permite ejecutar un modelo de ~149M de parámetros en hardware muy modesto, incluso en CPU con dos hilos, algo util para prototipado, despliegue en el borde y pruebas de integracion de pipelines de generacion de texto con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base SupraLabs/Supra2.5-Ultra-Base; no se detalla en la informacion proporcionada) |
| Parametros totales | 148.864.256 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base SupraLabs/Supra2.5-Ultra-Base en la documentacion proporcionada (no se especifica si es un transformer denso, MoE u otra variante). El repositorio de cuantizacion indica que los pesos se han convertido a GGUF mediante llama.cpp, usando el pre-tokenizador `smollm`, y que los IDs de tokens coincidieron con los de Hugging Face en las entradas de prueba, aunque la propia model card advierte que esto no garantiza equivalencia para todas las entradas posibles.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de alineacion como RLHF o DPO. La model card del repositorio de cuantizacion no describe innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal u otras).

## Capacidades

- Generacion de texto autoregresiva basica mediante llama.cpp o llama-cpp-python.
- Compatible con el endpoint de Hugging Face (tag `endpoints_compatible` en los metadatos).
- Uso conversacional segun la etiqueta `conversational` del Hub, aunque la model card no detalla plantillas de chat ni formatos de prompt.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion proporcionada.
- No se especifican capacidades multilingues concretas; el campo de idiomas aparece como no disponible.

## Casos de uso

- Prototipado rapido en local: un desarrollador puede cargar Q4_K_M (97,3 MB) con `llama_cpp.Llama` y validar flujos de generacion de texto en un portatil sin GPU en cuestiones de segundos.
- Pruebas de integracion en CI/CD: al ser un modelo pequeno (149M de parametros) y con licencia Apache-2.0, puede incluirse en tests automatizados para verificar que el pipeline de inferencia (tokenizacion, cuantizacion, servidor) funciona correctamente sin consumir recursos elevados.
- Despliegue en el borde o en contenedores ligeros: el peso de 97,3 MB en Q4_K_M cabe en imagenes Docker pequenas y permite ejecutar inferencia en CPU con dos hilos (67,1 tokens/s de generacion segun el autor), adecuado para entornos con recursos limitados.
- Generacion de texto de relleno o completado de prompts en aplicaciones educativas: util como ejemplo practico para ensenar cuantizacion GGUF y su impacto en tamano y velocidad (Q4_K_M frente a Q8_0).
- Evaluacion comparativa de cuantizaciones: el repositorio incluye tres archivos con metricas de `llama-bench` en CPU, lo que permite estudiar el compromiso entre tamano, velocidad de prompt y velocidad de generacion.
- Servidor compatible con la API de OpenAI mediante llama.cpp server: el tag `endpoints_compatible` sugiere integracion con herramientas que consumen endpoints estandar, util para demos internas o entornos de pruebas sin coste de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo publica mediciones de velocidad con `llama-bench` en CPU (Intel Xeon a 2,20 GHz, 2 hilos), que no miden la calidad de salida:

| Archivo | Cuantizacion | Tamano | Generacion (tokens/s) | Prompt (tokens/s) |
|---|---|---|---|---|
| Supra2.5-Ultra-Base-Q4_K_M.gguf | Q4_K_M | 97,3 MB | 67,1 | 176,8 |
| Supra2.5-Ultra-Base-Q5_K_M.gguf | Q5_K_M | 109,0 MB | 50,5 | 93,7 |
| Supra2.5-Ultra-Base-Q8_0.gguf | Q8_0 | 152,0 MB | 52,5 | 122,1 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los archivos (97,3 MB en Q4_K_M, 109,0 MB en Q5_K_M y 152,0 MB en Q8_0), cabe holgadamente en cualquier GPU con al menos 1 GB de VRAM libre.
- GPU recomendadas: no se especifican; al tratarse de un modelo de 149M de parametros, cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente. El autor publica mediciones en CPU, no en GPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: llama.cpp (`llama-completion`), llama-cpp-python, y por extension cualquier runtime compatible con GGUF (Ollama, servidores basados en llama.cpp). No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: en CPU Intel Xeon a 2,20 GHz con 2 hilos, 67,1 tokens/s de generacion y 176,8 tokens/s de prompt con Q4_K_M; 50,5 y 93,7 con Q5_K_M; 52,5 y 122,1 con Q8_0. El autor advierte que los numeros variaran en otro hardware.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni del propio modelo base en terminos de benchmarks), por lo que la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Supra2.5-Ultra-Base-GGUF (SLM-Quant) | 148.864.256 | No disponible | Apache-2.0 | GGUF en Hugging Face |
| SupraLabs/Supra2.5-Ultra-Base (original) | No disponible | No disponible | Apache-2.0 | Pesos originales en Hugging Face |
| Alternativas de ~150M de parametros | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No se han publicado evaluaciones de calidad (benchmarks) del modelo ni de las cuantizaciones; el rendimiento en tareas reales es desconocido a partir de la informacion disponible.
- La model card advierte de que algunos tensores pueden usar un tipo distinto al indicado en el nombre del archivo; debe consultarse `quant_manifest.json` para conocer la composicion exacta.
- La equivalencia del tokenizador con Hugging Face solo se verifico en las entradas de prueba; puede haber discrepancias en otras entradas, lo que afecta a la fidelidad de la generacion respecto al modelo original.
- Al ser un modelo base (etiqueta `base_model`), no se garantiza un comportamiento conversacional alineado ni instrucciones seguidas de forma fiable, pese al tag `conversational` del Hub.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos; al tratarse de un modelo pequeno, cabe esperar limitaciones de coherencia y conocimiento factual, aunque no se documentan.
- Longitud de contexto no disponible; no debe asumirse una ventana amplia.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, pero conviene revisar las condiciones del modelo base original (SupraLabs/Supra2.5-Ultra-Base) por si anaden restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre su funcionamiento.

## Enlaces

- Hugging Face (cuantizaciones GGUF): https://huggingface.co/SLM-Quant/Supra2.5-Ultra-Base-GGUF
- Modelo base: https://huggingface.co/SupraLabs/Supra2.5-Ultra-Base
- Imagen de tamano y velocidad: https://huggingface.co/SLM-Quant/Supra2.5-Ultra-Base-GGUF/resolve/main/size_vs_speed.png
- Manifiesto de cuantizacion (referenciado en la model card): `quant_manifest.json` en el repositorio
- llama.cpp: https://github.com/ggerganov/llama.cpp
