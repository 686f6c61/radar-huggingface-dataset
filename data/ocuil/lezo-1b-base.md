# ocuil/Lezo-1B-Base

## Resumen

Lezo-1B-Base es un modelo de lenguaje fundacional en espanol de aproximadamente 1.000 millones de parametros, desarrollado por el usuario ocuil y entrenado desde cero sobre una unica GPU de consumo (RTX 4090 de 24 GB). Se presenta como el primer modelo fundacional de espanol de ~1 B de parametros entrenado integramente en hardware domestico, con un corpus de 805,9 millones de documentos y 20 B tokens de pre-entrenamiento. Su proposito es servir como base abierta para que la comunidad construya modelos afinados y aplicaciones locales.

Arquitectura tipo Llama con 20 capas, dimension oculta de 2.048, 16 cabezas de atencion con GQA de 4 cabezas KV, activacion SwiGLU de 5.632 y embeddings atados. El vocabulario es un BPE byte-level propio de 48.000 tokens, entrenado especificamente para el proyecto (3,92 caracteres por token, 1,47 tokens por palabra). El contexto nominal es de 4.096 tokens, aunque el pre-entrenamiento se realizo con ventanas de 1.024 y el SFT planificado sube a 2.048.

Su relevancia radica en la transparencia total del proceso: documenta el hardware, el coste energetico (~170 kWh), la inversion (~11.800 EUR en hardware) y la metodologia de limpieza y deduplicacion del corpus. Es un caso de estudio sobre entrenamiento de modelos de lenguaje en espanol con recursos limitados y sin pesos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama-style: 20 capas, hidden 2.048, 16 cabezas, GQA 4 KV, SwiGLU 5.632, RMSNorm (eps 1e-5), RoPE (theta 10.000) |
| Parametros totales | 1.098.467.328 (~1.000 M, embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens nominales (pre-entrenado con ventanas de 1.024; SFT previsto a 2.048) |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF Q4_K_M y Q5_K_M disponibles |
| Idiomas soportados | Espanol (principal); no se detallan otros |
| Licencia | Apache 2.0 (segun la model card; el campo de licencia del Hub no esta informado) |
| Formato de pesos | safetensors (repo de 4,4 GB); GGUF para inferencia local |

## Arquitectura y entrenamiento

Transformer decoder-only de estilo Llama con 20 capas, dimension oculta de 2.048, 16 cabezas de atencion con Grouped Query Attention de 4 cabezas KV, SwiGLU con dimension intermedia de 5.632, RMSNorm con epsilon 1e-5 y RoPE con theta 10.000. Los embeddings de entrada y salida estan atados, lo que reduce el recuento total a 1.098.467.328 parametros. El vocabulario es un BPE byte-level de 48.000 tokens entrenado en el propio proyecto, con round-trip sin perdidas.

El pre-entrenamiento se realizo sobre 20 B tokens (aproximadamente 20 epocas del corpus v1), con AdamW (beta 0,9/0,95, weight decay 0,1), learning rate 3e-4 con decaimiento coseno hasta 3e-5, warmup de 2.000 pasos, grad clip 1,0 y batch efectivo de 32.768 tokens por paso (8x1024x4). La mezcla del corpus v1 fue: C4 ES 50 %, libros de dominio publico 20 %, Wikipedia ES 15 %, BOE 10 % y Large Spanish Corpus 5 %, con 99,04 M documentos y 380,69 GB limpios. Adicionalmente se proceso un corpus v2 de 805,9 M documentos (945 GB) con un 28,31 % de duplicados eliminados y 226,15 B tokens tokenizados, destinado a fases posteriores de sobrentrenamiento.

Un detalle tecnico destacable es que la generacion de datos SFT (15.038 pares de instrucciones, tool-calling, dialogos multi-turno y rondas MCP) se realizo con Qwen 3.5 35B-A3B en BF16 ejecutado localmente via Ollama, sin coste de API. El entrenamiento corrio en una RTX 4090 a ~11.000 tokens/s durante ~490 horas, con checkpoints atomicos cada ~49 minutos y reanudacion automatica.

## Capacidades

- Generacion de texto en espanol como modelo base (pre-entrenamiento, sin afinado instructivo).
- Razonamiento y continuacion de texto; no se han publicado evaluaciones especificas.
- Codigo y matematicas: capacidad no verificada en la informacion disponible.
- Tool calling / function calling: no disponible en la version Base; planificado para Lezo-1B-Agente.
- Soporte de agentes y razonamiento multi-paso: no disponible en la version Base; el SFT previsto incluye dialogos multi-turno y rondas MCP.
- Capacidades multilingues: orientado a espanol; no se detallan otros idiomas.
- Capacidades especiales: ninguna confirmada (sin vision, audio ni modo de razonamiento explicito).
- Inferencia local: probado en MacBook M1 Max con GGUF Q4_K_M a 235,9 tokens/s.

## Casos de uso

- Fine-tuning instructivo comunitario: al ser un modelo base con licencia Apache 2.0 y pesos abiertos, sirve como punto de partida para SFT y DPO en espanol, reduciendo el coste frente a partir de modelos multilingues de mayor tamano.
- Generacion de texto en local en portatiles y mini-PC: con cuantizacion Q4_K_M (aprox. 0,6-0,7 GB de pesos) cabe en equipos con 8 GB de RAM y ofrece 235,9 tokens/s en Apple Silicon, adecuado para prototipos sin conexion.
- Investigacion academica sobre entrenamiento eficiente: el proyecto documenta hardware, coste energetico, mezcla de datos y receta de optimizacion, lo que permite reproducir o comparar metodologias de pre-entrenamiento a escala 1B.
- Base para modelos de dominio: la familia planifica un afinado especifico (Lezo-1B-StarCitizen) para copiloto de telemetria en videojuegos, demostrando el uso como cimiento de aplicaciones verticales.
- Evaluacion de tecnicas de tokenizacion en espanol: el vocabulario BPE propio de 48.000 tokens (3,92 caracteres/token) permite estudiar el impacto de la tokenizacion en eficiencia y calidad para espanol.
- Generacion de datos sinteticos y aumentacion: como modelo base puede emplearse para continuar textos, generar variantes o alimentar pipelines de destilacion en espanol, siempre con revision humana por el riesgo de alucinacion.
- Despliegue en movil de gama alta: el tamano de ~1B y las cuantizaciones GGUF permiten ejecucion en dispositivos con 4-6 GB de RAM mediante llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento e inferencia: ~11.000 tokens/s durante el pre-entrenamiento en RTX 4090 y 235,9 tokens/s con GGUF Q4_K_M en MacBook M1 Max. No hay datos de MMLU, HumanEval, GSM8K ni evaluaciones comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,2 GB en BF16 (1.098 M parametros x 2 bytes) mas overhead de KV cache; ~0,6-0,7 GB en GGUF Q4_K_M y ~0,8 GB en Q5_K_M.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 o superiores para BF16 sin problemas. Tambien CPU con 8 GB de RAM.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas; en Apple Silicon (M1 Max probado a 235,9 tokens/s con Q4_K_M).
- Opciones de despliegue: llama.cpp, Ollama (usado en el proyecto para modelos locales), y presumiblemente vLLM o TGI para BF16 en GPU; no se confirma soporte explicito de vLLM/TGI en la informacion.
- Latencia y throughput estimados: 235,9 tokens/s en MacBook M1 Max con GGUF Q4_K_M; ~11.000 tokens/s de entrenamiento en RTX 4090 (no es inferencia). No se reportan latencias de inferencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Lezo-1B-Base | ~1.000 M | 4.096 tokens | Apache 2.0 | Hugging Face (ocuil/Lezo-1B-Base) | Entrenado desde cero en espanol, hardware domestico |
| Llama 3.2 1B | ~1.240 M | 128.000 tokens | Llama 3.2 Community License | Meta / Hugging Face | Multilingue, contexto muy superior, requiere aceptar licencia |
| Qwen2.5 1.5B | ~1.540 M | 32.768 tokens | Apache 2.0 | Alibaba / Hugging Face | Multilingue, contexto amplio, ecosistema maduro |
| Gemma 2 2B | ~2.600 M | 8.192 tokens | Gemma Terms of Use | Google / Hugging Face | Mayor tamano, restricciones de uso comercial |

No se dispone de benchmarks comparativos publicados para Lezo-1B-Base, por lo que la comparacion se limita a parametros, contexto y licencia. Frente a Llama 3.2 1B y Qwen2.5 1.5B, Lezo ofrece menor contexto nominal (4.096 frente a 32.000-128.000) pero licencia Apache 2.0 sin restricciones adicionales y entrenamiento especifico en espanol.

## Limitaciones y advertencias

- Es un modelo base sin afinado instructivo: no responde a instrucciones de forma fiable ni mantiene formato conversacional; requiere SFT o few-shot para tareas dirigidas.
- Contexto efectivo limitado: aunque el nominal es 4.096 tokens, el pre-entrenamiento uso ventanas de 1.024, por lo que el rendimiento mas alla de 1.024 tokens puede degradarse hasta el sobrentrenamiento previsto.
- Riesgo de alucinacion alto en un modelo de 1B entrenado con 20 B tokens; no debe usarse en produccion sin validacion humana o tecnicas de grounding.
- Sesgos potenciales derivados del corpus (C4 ES, BOE, Wikipedia, libros de dominio publico) que pueden sobrerrepresentar ciertos registros y sesgos de genero o ideologicos.
- Cobertura linguistica limitada al espanol; no se garantiza calidad en catalan, gallego, euskera ni en otros idiomas.
- No hay evaluaciones de seguridad, sesgo ni toxicidad publicadas.
- La licencia Apache 2.0 aparece en la model card pero el campo de licencia del Hub no esta informado; conviene verificar el archivo LICENSE del repositorio antes de uso comercial.
- El modelo se publico en diciembre de 2026 y no tiene descargas ni likes registrados; el ecosistema de herramientas y soporte comunitario es practicamente inexistente.
- La generacion de datos SFT planificada depende de Qwen 3.5 35B-A3B local; la calidad de la rama Agente dependera de ese proceso.

## Enlaces

- Hugging Face: https://huggingface.co/ocuil/Lezo-1B-Base
- Repositorio del autor: https://huggingface.co/ocuil (no se han encontrado otros enlaces en la informacion disponible)
