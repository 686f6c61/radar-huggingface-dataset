# smolnikov/Ameli-4B-GGUF

## Resumen

Ameli-4B es un modelo multimodal orientado a agentes y pensado para su despliegue en el borde (edge), desarrollado por Kirill Smolnikov (Smolnikov Research / CapyAgent) sobre la base de Qwen/Qwen3.5-4B. Mantiene las capacidades nativas de vision y de prediccion multi-token (MTP) del modelo original, incorpora soporte de tool calling y da prioridad al idioma ruso junto con el ingles. Esta distribuido en formato GGUF bajo licencia Apache-2.0.

La version v1.1, publicada como opcion por defecto en los tres cuantizados del repositorio, se ha afinado mediante RLVR verificable (SAPO+GDPO) sobre LoRA en BF16. Segun el autor, esta version alcanza 80/80 (100%) en el test propio Agent80 con el cuantizado Q4_K_M y una media de 68,73% en ocho suites publicas, con mejoras notables en MATH-500, IFEval y BFCL v3 Non-Live frente a versiones anteriores.

El repositorio contiene cuantizados Q4_K_M, Q8_0 e IQ4_XS junto con proyectores de vision (mmproj) en Q8_0 y BF16, lo que permite ejecutar el modelo con llama.cpp en equipos con poca VRAM. La relevancia actual radica en la combinacion de tamano reducido (4,3B parametros), capacidades agenticas, vision y un enfoque especifico para ruso e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen/Qwen3.5-4B) con vision y prediccion multi-token (MTP) nativas |
| Parametros totales | 4.326.350.848 (aproximadamente 4,3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, IQ4_XS (GGUF); proyectores de vision en Q8_0 y BF16 |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con archivos mmproj separados para vision) |

## Arquitectura y entrenamiento

Ameli-4B parte de Qwen/Qwen3.5-4B, manteniendo su arquitectura multimodal con capacidades nativas de vision y de prediccion multi-token (MTP). El pipeline declarado en el Hub es image-text-to-text, para combinar texto e imagenes. La model card menciona que las capacidades de vision y MTP se conservan tras el ajuste.

El ajuste de la version v1.1 se ha realizado con RLVR verificable (SAPO+GDPO) mediante LoRA en BF16 durante 48 pasos sobre la version v1.0.1-soup, manteniendo las 15 cabezas de MTP nativas y la vision. El autor indica que este proceso mejoro el rendimiento en agentes, matematicas y seguimiento de instrucciones, con especial impacto en el nivel de dificultad L5 de MATH-500 (+11,19 puntos porcentuales). Los cuantizados se generaron con imatrix y estan destinados a llama.cpp.

## Capacidades

- Generacion de texto y razonamiento en ruso e ingles.
- Razonamiento matematico y resolucion de problemas (GSM8K, MATH-500, MGSM en ruso).
- Generacion de codigo (HumanEval+, MBPP+).
- Vision: procesamiento de imagenes junto con texto (pipeline image-text-to-text), mediante proyectores mmproj.
- Tool calling / function calling, evaluado con BFCL v3 Non-Live.
- Uso en agentes: seleccion de herramientas, recuperacion de errores y ejecucion en sandbox, segun los tests propios del autor (Agent80).
- Prediccion multi-token (MTP) nativa para acelerar la generacion.
- Capacidades multilingues limitadas a ruso e ingles.
- Modo conversacional.

## Casos de uso

- Asistente de agentes en el borde: el modelo gestiona seleccion de herramientas y recuperacion de errores (80/80 en Agent80, 78,85% en BFCL v3 Non-Live) con solo 4,3B parametros, adecuado para dispositivos con recursos limitados.
- Generacion de codigo en produccion: su rendimiento en HumanEval+ (68,90%) y MBPP+ (67,20%) permite integrarlo en asistentes de autocompletado o revision de codigo con llama.cpp y tool calling.
- Atencion al cliente en ruso: soporte nativo de ruso con 75,60% en MGSM-ru y 80/80 en el test de identidad del autor permiten conversaciones en ese idioma sin traduccion previa.
- Analisis de imagenes con preguntas en ruso o ingles: la modalidad image-text-to-text permite describir o extraer informacion de imagenes usando el proyector mmproj (5/5 en el test de vision del autor).
- Agentes locales con ejecucion en sandbox: el autor reporta 20/20 en ejecucion en sandbox y seguridad sin herramienta (20/20), adecuado para automatizaciones de escritorio o despliegues sin nube.
- Razonamiento matematico en ruso y ingles: MATH-500 58,00% y GSM8K 86,28% permiten usarlo en tutores o asistentes de estudio en ambas lenguas.
- Despliegue en hardware de consumo: los cuantizados de 2,69-4,61 GB caben en GPU consumer y permiten ejecucion local con llama.cpp.

## Benchmarks y rendimiento

Datos declarados por el autor (v1.1, cuantizado Q4_K_M salvo indicacion, no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt Strict / Inst Strict (%) | 74,31 / 80,46 |
| IFBench | Prompt Strict / Inst Strict (%) | 23,00 / 23,26 |
| MATH-500 | Accuracy (%) | 58,00 |
| GSM8K | Accuracy (%) | 86,28 |
| MGSM (ru) | Russian Math Accuracy (%) | 75,60 |
| HumanEval / HumanEval+ | pass@1 base / plus (%) | 75,00 / 68,90 |
| MBPP / MBPP+ | pass@1 base / plus (%) | 78,80 / 67,20 |
| BFCL v3 Non-Live | Macro / Micro (%) | 78,85 / 80,65 |

Tests propios del autor con cuantizados distintos de Q4_K_M:

| Cuantizado | Agent80 | Identity | Vision |
|---|---|---|---|
| Q4_K_M (v1.1) | 100,0% (80/80) | 20/20 | 5/5 |
| Q8_0 (v1.1) | 97,5% (78/80) | 20/20 | 5/5 |
| IQ4_XS (v1.1) | 96,25% (77/80) | 20/20 | 5/5 |

## Requisitos de hardware

- VRAM estimada: el cuantizado IQ4_XS ocupa 2,69 GB, Q4_K_M 2,88 GB y Q8_0 4,61 GB en disco; a ello se suma el proyector de vision mmproj (367 MB en Q8_0, 676 MB en BF16). Es necesario espacio adicional para el contexto KV.
- GPU recomendadas: el autor no especifica GPU concretas; por tamano, el modelo cabe en GPU consumer de gamas media (8-16 GB) y tambien en GPU de centro de datos como A100 o H100.
- Opciones de despliegue: llama.cpp (etiqueta llama-cpp del autor), con soporte de GGUF; es compatible con endpoints del Hub. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Vision | Agentica / tool calling | Disponibilidad |
|---|---|---|---|---|---|---|
| Ameli-4B (base Qwen/Qwen3.5-4B) | 4,3B | No disponible | Apache-2.0 | Si (mmproj) | Si (BFCL v3 Non-Live 78,85 Macro) | Hugging Face GGUF |
| Qwen/Qwen3.5-4B | 4B | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Ameli-2B | 2B | No disponible | Apache-2.0 | No disponible | No disponible | Coleccion Ameli en Hugging Face |
| Ameli-9B | 9B | No disponible | Apache-2.0 | No disponible | No disponible | Coleccion Ameli en Hugging Face |

El autor refere la linea completa Ameli (2B / 4B / E4B Omni / 9B / 27B / 35B-A3B MoE / Decision-0.6B) bajo Apache-2.0; los datos de los modelos comparables no se detallan en la informacion disponible. No se dispone de resultados de benchmarks de terceros para comparar directamente.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; las evaluaciones reportadas incluyen pruebas de identidad (20/20) y de herramientas (Agent80), pero no una medicion de factualidad general.
- Idiomas: limitado a ruso e ingles; no se declara soporte de otros idiomas.
- Longitud de contexto: no disponible en la informacion proporcionada.
- Licencia: Apache-2.0, permite uso comercial; la base es Qwen/Qwen3.5-4B, cuyos terminos no se detallan, por lo que conviene revisarlos antes de distribuir.
- Benchmarks: los valores de model-index figuran como no verificados (verified: false) y proceden del autor. Las comparativas con versiones anteriores son afirmaciones del autor.
- Cuantizados: solo Q4_K_M se evalua en las ocho suites publicas; Q8_0 e IQ4_XS solo reportan los tests propios del autor.
- Vision: evaluada con 5/5 en el test propio del autor, muestra muy reducida; no hay resultados de benchmarks de vision de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/smolnikov/Ameli-4B-GGUF
- Coleccion Ameli: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- Modelo base de la linea: https://huggingface.co/smolnikov/ameli
- GitHub: https://github.com/smolnikov-k/ameli
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
