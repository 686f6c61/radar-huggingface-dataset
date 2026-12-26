# nextsideai/JjamTong-10B-v2-1226

## Resumen
JjamTong-10B-v2-1226 es un modelo de lenguaje de tipo MoE disperso (mezcla de expertos) publicado por nextsideai el 26 de diciembre de 2026. Se presenta como un "quimera" de injerto entre familias (cross-family grafting): parte de una columna vertebral de 42 capas sin recortar procedente de google/gemma-4-E4B-it y le añade 672 expertos SWE de Qwen/Qwen4-35B-A3B y 336 expertos de razonamiento e ingenieria de thinkingmachines/Inkling-2-Mini-Base, todo cuantizado en 4 bits con transformada de Walsh-Hadamard (H_128 MXINT4).

El modelo se hizo popular (dentro de su nicho) por una razon muy concreta: logra ejecutarse en una GPU de consumo de 8 GB (AMD Radeon RX 7600) con un pico de VRAM reservada de 5,07 GB, mientras que su entrenamiento posterior se realizo en una NVIDIA A100 de 80 GB. El autor declara un promedio macro de 61,98 % en cuatro benchmarks oficiales y un 86,00 % en GSM8K.

Es relevante ahora porque demuestra una tecnica poco habitual: fusionar pesos de modelos de familias distintas (Gemma, Qwen, Inkling) en una misma arquitectura dispersa mediante poda de vocabulario (de 262.144 a 65.536 tokens) y muestreo parcial de expertos (32/256 en capas Qwen4 y 16/128 en capas Inkling-2). Su licencia es Apache 2.0 y solo cubre ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso ("chimera" por injerto entre familias) sobre columna vertebral de 42 capas de google/gemma-4-E4B-it; cuantizado en 4 bits Walsh-Hadamard H_128 MXINT4 |
| Parametros totales | 10,1B (denominacion Tri-Strata-10.1B-A4.4B) |
| Parametros activos | 4,4B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXINT4 (4 bits, Walsh-Hadamard H_128); no se indican otras |
| Idiomas soportados | en (ingles), ko (coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | pytorch (.pt, adaptadores .pt; tamano del repo 8,7 GB) |

## Arquitectura y entrenamiento
La arquitectura combina una columna vertebral no recortada de 42 capas de google/gemma-4-E4B-it con dos conjuntos de expertos ajenos: 672 expertos SWE (software engineering) provenientes de Qwen/Qwen4-35B-A3B y 336 expertos de razonamiento e ingenieria de thinkingmachines/Inkling-2-Mini-Base. Todos los pesos se unifican en 4 bits mediante una transformada de Walsh-Hadamard H_128 con aritmetica MXINT4. La variante v3 (Tri-Strata) introduce tres novedades: una compuerta de contexto dinamica por token (Token-Dynamic Context Gating), que sustituye la gamma escalar estatica de la v1 por una funcion g_tok(h) = gamma + s_g * tanh(W_gate h / sqrt(d_host)), con inicializacion a cero para evitar perturbaciones en el paso 0; un LoRA de lectura Top-8 de capas (L34..L41, r=16, alpha=16) sobre las 8 capas superiores de atencion del host (sin coste adicional de cache KV); y un ajuste fino con tasas de aprendizaje desacopladas (30x para la compuerta, 5x para el LoRA).

El entrenamiento posterior incluye tecnicas de RLVR, GRPO y SDPO, con fusion de pesos estilo model-soup y DiLoCo (mezcla 0,45 v1-1225 + 0,35 PhaseA_best + 0,20 PhaseB_s12, seleccionada sobre validacion SWE/SFT). El conjunto de datos citado es aimar00/OpenFrontier-10K. La rama "1226" se postentreno adicionalmente con repositorios SWE multilinea (96 repos de 3 ficheros en 24 dominios), filas de autorreparacion con trazas reales, 100 tareas algoricas adversariales (1.891/1.891 pruebas unitarias superadas) y 120 filas de matematicas de competicion verificadas con SymPy. Se incluyen kernels PTX escritos a mano para NVIDIA Ampere sm_80 (hasta 11,24x de aceleracion en prefill MoE) y compatibilidad declarada con ROCm y CUDA.

## Capacidades
- Generacion de texto autoregresiva con especial enfasis en codigo y tareas SWE (reparacion de repositorios de varios ficheros).
- Razonamiento matematico: la ficha del autor reporta 86,00 % en GSM8K con parada limpia del 100 %.
- Razonamiento multiturno y autorreparacion guiada por trazas de error (self-repair).
- Soporte de tool calling y function calling: el autor suministra un servidor compatible con la API OpenAI con streaming SSE, lo que implica compatibilidad con el esquema de herramientas de dicha API.
- Capacidades multilingues limitadas a ingles y coreano.
- Modo de ejecucion acelerado con kernels PTX sm_80 (opcion --use-ptx-sm80 en el servidor de evaluacion).
- Fusion de contexto por token (compuerta dinamica) que permite modular el peso de los expertos segun el dominio (codigo, matematicas, dialogo).

## Casos de uso
- Asistente de reparacion de codigo en repositorios pequenos: los expertos SWE de Qwen4 y el entrenamiento especifico en repos de tres ficheros permiten localizar y corregir errores en proyectos acotados sin salir del entorno local.
- Despliegue en portatiles o estaciones con GPU de gama media (8 GB): con 5,07 GB de pico de VRAM, el modelo cabe en una RX 7600, lo que facilita entornos de desarrollo sin acceso a la nube.
- Generacion de parches en pipelines de integracion continua: el servidor OpenAI-compatible con streaming SSE permite conectarlo a herramientas familiares (clientes OpenAI, LangChain) y automatizar tareas de revision o correccion.
- Prototipado de agentes conversacionales en ingles y coreano: la licencia Apache 2.0 y la ausencia de dependencias del servidor reducen la friccion de integracion.
- Razonamiento matematico de nivel escolar y universitario: el 86 % en GSM8K y las filas de matematicas de competicion verificadas con SymPy lo hacen util como tutor o corrector de ejercicios.
- Evaluacion academica de tecnicas de cuantizacion y fusion de modelos: al publicar las compuertas, cuantizacion H_128 MXINT4 y ratios de contribucion de donantes (9,02 % SWE y 9,41 % en matematicas), sirve como banco de pruebas reproducible.
- Experimentacion con kernels PTX en A100: los kernels sm_80 publicados permiten medir aceleraciones reales de prefill MoE (hasta 11,24x) en investigacion de inferencia.

## Benchmarks y rendimiento
El autor declara un promedio macro de 61,98 % en cuatro benchmarks oficiales (un +5,19 % sobre el host base y +1,23 % sobre la version v1-1225) y un 86,00 % en GSM8K con parada limpia del 100 %. No se publica el desglose por benchmark ni la tabla comparativa completa en la informacion disponible, por lo que no se pueden presentar cifras individuales mas alla de GSM8K.

| Metrica | JjamTong-10B-v2-1226 | Notas |
|---|---|---|
| Promedio macro (4 benchmarks oficiales) | 61,98 % | +5,19 % frente al host base; +1,23 % frente a v1-1225 |
| GSM8K | 86,00 % | Parada limpia del 100 % |
| MMLU | no disponible | no se reporta en la informacion proporcionada |
| HumanEval | no disponible | no se reporta en la informacion proporcionada |
| Aceleracion PTX sm_80 (prefill MoE Qwen4) | 11,24x (15,37 ms -> 1,37 ms) | Medido en NVIDIA A100-SXM4-80GB con CUDA 13.0 |
| Aceleracion PTX sm_80 (decode MoE) | 7,05x | Igual que la anterior |
| Aceleracion PTX sm_80 (RMSNorm fusionado) | 6,86x (721 GB/s) | cos = 1,000 |

## Requisitos de hardware
- VRAM estimada en inferencia: 5,07 GB de pico reservado en cuantizacion MXINT4 de 4 bits (dato del autor).
- GPU recomendadas: NVIDIA A100-SXM4-80GB para entrenamiento posterior y kernels PTX sm_80; AMD Radeon RX 7600 (8 GB) para inferencia local.
- Cabe en GPU de consumo: si, con un minimo de 8 GB de VRAM (RX 7600 comprobada).
- Opciones de despliegue: servidor propio compatible con OpenAI con streaming SSE (astra_factory/eval_and_serve/serve_jjamtong_openai.py); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible. Soporte de CUDA y ROCm declarado en las etiquetas.
- Latencia y throughput: medidos solo a nivel de kernels PTX (prefill MoE 1,37 ms por operacion en A100; RMSNorm 721 GB/s; GeGLU 1.280 GB/s). No se dan cifras de extremo a extremo por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JjamTong-10B-v2-1226 | 10,1B totales / 4,4B activos (MoE) | no disponible | 61,98 % macro (autor); GSM8K 86,00 % | Apache 2.0 | Hugging Face (nextsideai/JjamTong-10B-v2-1226) |
| Qwen/Qwen4-35B-A3B (donante base) | 35B (MoE; activos no disponibles) | no disponible | no disponible | no disponible | Hugging Face |
| google/gemma-4-E4B-it (host base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| thinkingmachines/Inkling-2-Mini-Base (donante base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Nota: los datos de los tres modelos donantes no se detallan en la informacion proporcionada; la comparacion se limita a su papel como fuentes de las capas y expertos del quimera.

## Limitaciones y advertencias
- La propia model card advierte de perdidas residuales de precision, conocimiento de cola y alineacion frente a los modelos fuente de precision completa (Gemma 4 E4B IT, Qwen4-35B-A3B e Inkling-2-Mini-Base), debido a la cuantizacion a 4 bits, la poda de vocabulario (262.144 -> 65.536) y el muestreo parcial de expertos (32/256 y 16/128).
- La cuantizacion MXINT4 y la fusion entre familias implican riesgo de alucinacion y de errores en dominios raros no cubiertos por los expertos seleccionados.
- Cobertura linguistica muy limitada: solo ingles y coreano. Aunque el modelo no lo prohibe, no hay evidencia de calidad en espanol.
- La tabla de resultados del autor compara contra la misma columna vertebral cuantizada y podada (gamma = 0), no contra los modelos fuente originales en precision completa; las comparativas externas pueden ser enganosas.
- El modelo se sirve con adaptadores .pt propietarios del codigo del autor; no se ofrece GGUF ni safetensors estandar, lo que limita herramientas de despliegue habituales.
- La documentacion esta mayoritariamente en ingles y coreano; no hay traduccion al castellano.
- Dependencia de kernels PTX sm_80 para las aceleraciones anunciadas; fuera de tarjetas Ampere la ganancia puede no materializarse.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/nextsideai/JjamTong-10B-v2-1226
- Modelo base (donante): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base (host): https://huggingface.co/google/gemma-4-E4B-it
- Modelo base (donante): https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Conjunto de datos: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- README en coreano: README_ko.md (dentro del repositorio del modelo)
