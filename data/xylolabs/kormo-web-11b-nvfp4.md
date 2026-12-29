# Xylolabs/KORMo-Web-11B-NVFP4

## Resumen

KORMo-Web-11B-NVFP4 es una cuantizacion en formato NVFP4 (W4A16) de KORMo-Web-11B, un modelo multimodal desarrollado por el laboratorio MLP del KAIST (Corea del Sur) y cuantizado por Xylolabs. El modelo base combina tres capacidades en una sola red: modelo de lenguaje, modelo vision-lenguaje y agente web/GUI capaz de operar un navegador a partir de capturas de pantalla. Esta version cuantizada esta pensada para servirse con vLLM y reduce el peso de los pesos a 8,39 GB.

La cuantizacion afecta a las 280 matrices de atencion y MLP de las capas de texto, que pasan a 4 bits, mientras que el codificador visual, los embeddings y la capa de salida se mantienen en BF16. Es relevante ahora porque permite desplegar un agente web multimodal de 11.000 millones de parametros con un contexto de 65.536 tokens en hardware de gama alta de consumo (24 GB de VRAM) o en dispositivos como NVIDIA DGX Spark, manteniendo una fidelidad del 92,35% de acuerdo top-1 respecto al modelo en BF16.

El modelo esta orientado a tareas de navegacion web automatizada en coreano e ingles, con entrenamiento especifico sobre datos de interfaz de usuario (mas de 10 millones de muestras web coreano-inglesas y 100.000+ episodios de accion web segun la model card del modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (llava_onevision); el modelo base deriva de KORMo-10B (transformer) segun la model card |
| Parametros totales | 11B (denominacion del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (recomendado; 32.768 reduce a la mitad la KV cache) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos 4 bits, activaciones 16 bits) via NVIDIA ModelOpt; tambien disponibles GGUF, MLX 4-bit y MLX 8-bit |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4); GGUF y MLX en repositorios alternativos |

## Arquitectura y entrenamiento

KORMo-Web-11B se construye sobre KORMo-10B, una base entrenada desde cero por el laboratorio MLP del KAIST, que se extiende a la variante vision-lenguaje KORMo-VL y se post-entrena como agente web conservando las capacidades linguisticas y visuales previas. La arquitectura sigue el patron llava_onevision: un codificador visual conectado a un modelo de lenguaje transformer de 10.000 millones de parametros. La cuantizacion NVFP4 realizada por Xylolabs convierte a 4 bits las 280 matrices de atencion y MLP de las capas de texto; el resto de componentes (codificador visual, embeddings y cabeza de salida) permanecen en BF16, configuracion W4A16 gestionada con NVIDIA ModelOpt y ejecutable en vLLM.

El entrenamiento del modelo base incluye mas de 10 millones de muestras web coreano-inglesas para aprender localizacion, semantica, estructura y funcion de elementos de interfaz, ademas de mas de 100.000 episodios de acciones reales en navegador. La model card del modelo base indica que el modelo realiza su razonamiento interno con etiquetas think exclusivamente en coreano. No se detallan en la informacion disponible el numero exacto de tokens de preentrenamiento, la composicion completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general en coreano e ingles como LLM.
- Comprension de imagenes y texto en imagen como VLM (pipeline image-text-to-text).
- Control de navegador como agente web/GUI a partir de capturas de pantalla: localizacion de elementos, accion sobre ellos y planificacion multi-paso.
- Razonamiento interno con etiquetas think en coreano.
- Conversacion multi-turno con contexto de hasta 65.536 tokens.
- Acepta una imagen por prompt en la configuracion recomendada para vLLM (`--limit-mm-per-prompt '{"image":1,"video":0}'`).
- Muestreo recomendado por los autores: temperature 0.6, top_p 0.95, top_k 20.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Automatizacion de compras en portales coreanos: el ejemplo oficial muestra al agente buscando en Danawa tres tabletas de 10 pulgadas o mas por debajo de 500.000 wones; el modelo lee la pagina renderizada, localiza los elementos y ejecuta clics y busquedas.
- RPA web de bajo coste en empresas: agentes Playwright con salida JSON (p.ej. localizador de elemento y accion como click) que sustituyen scripts fragiles de scraping por un modelo capaz de adaptarse a cambios de maqueta.
- Asistencia multimodal en coreano e ingles desde una MVP: el modelo responde a preguntas generales en coreano o ingles y, cuando la peticion incluye una captura, conmuta a modo VLM sin cambiar de checkpoint.
- Validacion de formularios y flujos de registro: el agente detecta campos, etiquetas y mensajes de error en capturas y propone la siguiente accion en tareas multi-paso de cumplimentacion.
- Atencion al cliente con evidencia visual: un usuario envia una captura de pantalla de un error y el modelo interpreta la interfaz y sugiere la solucion en el idioma del cliente (ko/en).
- Despliegue en DGX Spark: con `--gpu-memory-utilization 0.25` el modelo cabe en el dispositivo, lo que permite prototipar agentes web locales con contexto de 65.536 tokens.
- Evaluacion comparativa de cuantizaciones: el repo incluye BENCHMARKS.md y accuracy-by-size.csv para medir perdida de fidelidad frente a BF16 en pipelines internos.

## Benchmarks y rendimiento

Divergencia KL y acuerdo top-1 frente a BF16 (PyTorch, ventanas de 512 tokens de texto; perplejidad medida en vLLM sobre 16 ventanas):

| Metric | Valor KORMo-Web-11B-NVFP4 |
|---|---:|
| Tamano de pesos | 8,39 GB |
| WikiText-2 KL | 0,02882 |
| Chat KL | 0,04346 |
| Ventanas held-out KL | 0,03697 |
| Media KL | 0,03642 |
| Top-1 agreement | 92,35% |

| Perplejidad | WikiText-2 | Held-out |
|---|---:|---:|
| NVFP4 (W4A16) | 19,63 | 26,01 |
| BF16 | 19,45 | 25,85 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni benchmarks de agentes web como WebArena) en la informacion disponible.

## Requisitos de hardware

- Pesos en disco/RAM: 8,4 GB (repo de 8,4 GB); 8,39 GB segun la tabla de precision.
- KV cache: 10,7 GB para una ventana completa de 65.536 tokens; `--max-model-len 32768` la reduce a la mitad.
- VRAM total estimada: aproximadamente 22 GB para la configuracion recomendada (65.536 tokens).
- GPU recomendadas: NVIDIA DGX Spark (validado, con `--gpu-memory-utilization 0.25`), GPU Hopper/Blackwell con soporte NVFP4 y 24 GB o mas de VRAM.
- Gama consumo: cabe en una RTX 4090 (24 GB) con la configuracion completa y en GPUs consumer de 24 GB, siempre que el backend soporte NVFP4; con 32.768 tokens el margen es mayor.
- Backend principal: vLLM 0.34.0 (requiere el `sitecustomize.py` de Xylolabs via PYTHONPATH para cargar correctamente la norma final del codificador visual).
- Alternativas de despliegue: GGUF (llama.cpp/Ollama), MLX 4-bit y MLX 8-bit (Apple Silicon).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requiere Python, Playwright y Chromium (con `playwright install chromium`) para usar el agente de navegador de ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion NVFP4/4-bit | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KORMo-Web-11B-NVFP4 (Xylolabs) | 11B | 65.536 | Si (NVFP4 W4A16, GGUF, MLX) | Apache 2.0 | Hugging Face |
| KORMo-VL/KORMo-Web-11B (base) | 11B | 65.536 (segun esta ficha) | No (BF16) | Apache 2.0 | Hugging Face |
| KORMo-Web-11B-GGUF (Xylolabs) | 11B | 65.536 | GGUF | Apache 2.0 | Hugging Face |
| KORMo-Web-11B-MLX-4bit / 8-bit | 11B | 65.536 | MLX 4/8 bits | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de modelos comparables de terceros con benchmarks de agente web o VLM coreano para una comparacion cuantitativa.

## Limitaciones y advertencias

- Es una cuantizacion: la media de KL de 0,03642 y el 92,35% de acuerdo top-1 implican una perdida medible frente a BF16, mayor en chat que en texto WikiText-2 (0,04346 frente a 0,02882).
- Requiere cargar `vllm/sitecustomize.py` con `PYTHONPATH`; sin el, vLLM omite la norma final del codificador visual y las respuestas sobre imagenes son incorrectas.
- La configuracion recomendada acepta solo una imagen por prompt y no soporta video (`--limit-mm-per-prompt '{"image":1,"video":0}'`).
- Cobertura linguistica limitada a coreano e ingles; el razonamiento interno con etiquetas think se realiza solo en coreano.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero existen NOTICE y modificaciones respecto al modelo base que deben conservarse; cualquier reutilizacion de codigo vLLM debe respetar la licencia de vLLM (Apache 2.0).
- El modelo depende de soporte NVFP4 en la GPU y en vLLM; en hardware sin ese soporte debe usarse GGUF o MLX.
- La model card del modelo base incluye un aviso sobre el reproceso y la compilacion ("verbatim"); conviene revisar el repositorio completo antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/KORMo-Web-11B-NVFP4
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- GGUF: https://huggingface.co/Xylolabs/KORMo-Web-11B-GGUF
- MLX 4-bit: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-4bit
- MLX 8-bit: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/kormo-web-11b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Demo en video (modelo base): https://huggingface.co/KORMo-VL/KORMo-Web-11B/resolve/main/assets/gui_final_demo_maksed.mp4
- Graficas de precision: `accuracy-mean-kl-dark.png`, `accuracy-top1-dark.png` en el repo del modelo
- Documentacion de benchmarks: `BENCHMARKS.md`, `accuracy-by-size.csv` en el repo del modelo
