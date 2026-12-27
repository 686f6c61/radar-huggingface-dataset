# zenlm/zen7-35b-a3b-mlx-3bit

## Resumen

Zen 7 35B-A3B MLX 3-bit es una cuantizacion de 3 bits en formato MLX, optimizada para Apple Silicon, del modelo Zen 7 35B-A3B desarrollado por zenlm (Hanzo AI / Zoo Labs). Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, disenado para generacion de texto conversacional y programacion agentica.

El modelo emplea 40 capas con 256 expertos enrutados (top-8) mas un experto compartido, atencion hibrida full/linear con Hyper-Connections, una tabla PLE n-gram en FP8 en la capa 1, codificador de vision, cabeza de prediccion multi-token y pesos de bucle de recurrencia incrustados de 1 a 9 veces. La arquitectura soporta un contexto de hasta 1.000.000 de tokens, y esta variante concreta conserva las capas densas L24..L39 alineadas en 8 bits para mitigar la perdida de calidad propia de la cuantizacion de 3,529 bpw (24,53 GB).

Es relevante porque demuestra que un MoE de 35B puede reducirse a ~24,5 GB manteniendo un rendimiento cercano al modelo en BF16 en una bateria de paridad de 1.214 preguntas, y porque el ecosistema de ejecucion (hanzo-engine) incorpora decodificacion especulativa DFlash-2 y cache KV polar de 3 y 4 bits que reducen el consumo de memoria en contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hybrid full/linear attention, Hyper-Connections, MTP head) |
| Parametros totales | 35B |
| Parametros activos | ~3B (256 expertos enrutados, top-8 + experto compartido) |
| Longitud de contexto | 1.048.576 tokens (arquitectura 1M) |
| Tipos de cuantizacion | 3-bit MLX (3,529 bpw en este repo); L24..L39 en 8-bit; existen variantes 4-bit y NVFP4 |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); etiquetas tambien de GGUF |

## Arquitectura y entrenamiento

Arquitectura Mixture-of-Experts de 40 capas con 256 expertos enrutados mediante top-8 y un experto compartido, atencion hibrida que combina atencion completa y lineal, Hyper-Connections, una tabla PLE n-gram en FP8 en la capa 1, codificador de vision, cabeza de prediccion multi-token y pesos de bucle de recurrencia (1 a 9 pasadas). Los parametros activos rondan los 3B por token, lo que reduce el coste computacional respecto a un modelo denso del mismo tamano.

El repo contiene una cuantizacion MLX de 3 bits (3,529 bpw, 24,53 GB) que conserva deliberadamente las capas densas L24..L39 alineadas a 8 bits. La model card menciona variantes especializadas (Zen7-Coder y Zen7-Cyber) con un overlay PLE de 7.098 buckets 3-gram sin colision extraidos de 863 repositorios OSS. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; los datos de la model card apuntan a procesos de alineacion evaluados mediante gates especificos (Propaganda_Eval, false refusals), pero sin describir el metodo.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Programacion y resolucion de tareas de codigo (HumanEval, LiveCodeBench, SWE-bench).
- Matematicas y razonamiento cuantitativo (GSM8K, AIME).
- Soporte de tool calling y function calling.
- Uso en entornos agenticos, con MCP (Model Context Protocol) indicado en las etiquetas.
- Capacidades multilingues (ingles, chino, multilingue).
- Vision, mediante codificador de vision segun la descripcion de arquitectura.
- Modo de razonamiento explicito ("thinking ON/OFF") y esfuerzo de razonamiento configurable.
- Decodificacion especulativa DFlash-2 y gestion de contexto largo con cache KV polar y offload de paginas frias.

## Casos de uso

- **Atencion al cliente automatizada**: conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite incorporar historial extenso o documentacion de producto sin truncar.
- **Generacion de codigo en produccion**: integrable en pipelines de CI/CD como asistente de revision o generacion de parches, apoya tool calling y se ha evaluado en SWE-bench Verified y LiveCodeBench.
- **Agentes autonomos con MCP**: el modelo puede conectarse a herramientas mediante el protocolo MCP y ejecutar flujos multi-paso con llamadas a funciones.
- **Asistente local en Mac con Apple Silicon**: la cuantizacion 3-bit MLX (24,53 GB) permite ejecutar un MoE de 35B en equipos con memoria unificada grande sin depender de la nube.
- **Analisis de repositorios extensos**: con 1M de contexto, resulta adecuado para ingerir bases de codigo completas y responder preguntas sobre ellas.
- **Procesamiento de documentos con imagenes**: el codificador de vision habilita tareas de comprension de documentos o capturas junto a texto.
- **Investigacion de seguridad ofensiva (variante Zen7-Cyber)**: segun la model card, la variante Cyber tiene 0/8 falsos rechazos en tareas autorizadas de pentest y CTF.

## Benchmarks y rendimiento

Resultados publicados en la model card para el modelo base y variantes cercanas (bateria de 1.214 preguntas, thinking OFF, temp=0,0):

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) |
|---|---:|---:|---:|---:|---:|
| Zen7-35B-A3B MLX 8-bit | 82,2% | 94,7% | 96,4% | 91,5% | 89,5% |
| Zen7-Coder-35B-A3B MLX 4-bit | 79,0% | 94,3% | 94,8% | 90,9% | 87,6% |
| Zen7-35B-A3B MLX 4-bit | 77,8% | 95,3% | 95,2% | 90,2% | 87,4% |
| Zen7-Cyber-35B-A3B MLX 4-bit | 77,0% | 94,0% | 94,4% | 89,6% | 86,5% |
| Unaligned Base BF16 | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% |

Nota: la model card no publica resultados especificos de la cuantizacion 3-bit; los datos anteriores corresponden a otras cuantizaciones de la misma familia.

Benchmarks externos (thinking ON, reasoning_effort=high, temp=0,0):

| Benchmark | Resultado | Desglose |
|---|---:|---|
| GPQA Diamond (198/198) | 76,3% (151/198) | Estricto 75,8% |
| AIME 2025 (30/30) | 66,7% (20/30) | AIME2025-I 11/15, II 9/15 |
| LiveCodeBench v6 (30) | 46,7% (14/30) | Easy 7/9, Medium 4/7, Hard 3/14 |
| SWE-bench Verified (20) | 45,0% (9/20) | Django 5/10, Flask 1/1, SymPy 3/9 |

## Requisitos de hardware

- La cuantizacion 3-bit ocupa 24,53 GB en disco (repo de 57,6 GB). Requiere un equipo con memoria unificada suficiente para cargarla, tipicamente Apple Silicon de alta gama (M-series con 32 GB o mas).
- La cache KV polar reduce el consumo en contexto de 1M tokens a 3,59 GiB (3-bit) o 5,31 GiB (4-bit), segun la model card.
- Opciones de despliegue: MLX (libreria principal de este repo), hanzo-engine v1.7.114, y segun la model card, compatibilidad con GGUF y vLLM para variantes relacionadas.
- Plataformas mencionadas: macOS Apple Silicon, Linux CUDA (sm_121a, sm_120a), Linux ROCm (gfx1151), Linux Vulkan/Intel Xe2 y Xe3.
- No se dispone de latencias ni throughput especificos para esta cuantizacion 3-bit en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| Zen7-35B-A3B MLX 3-bit (este) | 35B totales / 3B activos | 1M | Apache 2.0 | Hugging Face (704 descargas) |
| Zen7-35B-A3B MLX 4-bit | 35B totales / 3B activos | 1M | Apache 2.0 | Hugging Face (variante oficial) |
| Zen7-35B-A3B MLX 8-bit | 35B totales / 3B activos | 1M | Apache 2.0 | Hugging Face (variante oficial) |
| Zen7-Coder-35B-A3B MLX 4-bit | 35B totales / 3B activos | 1M | Apache 2.0 | Hugging Face (variante oficial) |

No se dispone en la informacion proporcionada de datos de modelos externos de referencia (como Qwen, Llama o Mistral MoE equivalentes) para comparar.

## Limitaciones y advertencias

- La cuantizacion 3-bit puede degradar el rendimiento respecto al BF16; la model card no publica resultados especificos para esta cuantizacion, aunque declara conservar L24..L39 en 8-bit para mitigar la perdida.
- El modelo puede alucinar; no se publican tasas de alucinacion en la informacion disponible.
- La evaluacion publicada cubre principalmente ingles y chino; el soporte multilingue no esta detallado por idioma.
- Aunque la licencia es Apache 2.0 (permite uso comercial), debe verificarse si las variantes especializadas (Coder, Cyber) tienen terminos adicionales.
- La model card se apoya en procesos propios (Propaganda_Eval, gates de alineacion) cuyos resultados no son verificables de forma independiente a partir de la informacion proporcionada.
- Requiere Apple Silicon o infraestructura compatible con MLX/hanzo-engine para el formato publicado.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Pagina oficial: https://hanzo.ai/zen7
- API: https://api.hanzo.ai
- Instalacion hanzo-engine: https://hanzo.sh
