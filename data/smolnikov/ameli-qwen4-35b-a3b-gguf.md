# smolnikov/Ameli-Qwen4-35B-A3B-GGUF

## Resumen

Ameli-Qwen4-35B-A3B es un fine-tune de tipo agente y multimodal, en ruso e inglés, del modelo base Qwen/Qwen4-35B-A3B, desarrollado por Smolnikov Research. El modelo conserva la arquitectura MoE del base: 35B de parámetros totales con 3B activos, 256 expertos enrutados y una tabla de embeddings por capa (PLE) de 20B de tipo n-gram, además de un codificador de visión nativo. Se distribuye en formato GGUF con cuantizaciones específicas para el tronco MoE y para la tabla PLE.

El modelo resuelve dos problemas prácticos: por un lado, ofrece un asistente agéntico con soporte sólido de tool calling y matemáticas en ruso e inglés; por otro, reduce el huella de memoria mediante una combinación de cuantización IQ4_XS del tronco (19,67 GB) más la tabla PLE en Q4_0 (11,52 GB), lo que suma 31,19 GB totales y permite ejecutarlo en GPU de consumo con 12 GB de VRAM y 32 GB de RAM usando caché de expertos y caché KV en RAM. Se publican dos checkpoints complementarios: `v1.1` (por defecto) y `v1.4-soup`, este último con mejor rendimiento en instrucciones y código.

La relevancia actual radica en que demuestra que un MoE de 35B puede desplegarse en hardware modesto sin renunciar a capacidades de agente, visión y razonamiento matemático, con una licencia Apache-2.0 y un linaje de datos exclusivamente abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 256 expertos enrutados, tabla PLE (Per-Layer Embedding) de 20B tipo n-gram y codificador de visión nativo |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el autor menciona pruebas a 128K de contexto) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M (tronco); PLE-Q4_0 (tabla PLE); mmproj Q8_0 y BF16 (proyector de visión) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B de parámetros totales y 3B activos, 256 expertos enrutados y una tabla de embeddings por capa (PLE) de 20B de parámetros de tipo n-gram, junto con un codificador de visión nativo. El fine-tune se realizó con LoRA SFT sobre MoE fusionado en 3D, seguido de RL con SAPO + GDPO (`normalize_then_sum`), `top_entropy_quantile=0.2` y RL con conciencia de longitud por dominio, usando Unsloth y TRL 1.20.0. La exportación se hizo con Betelgeuse v0.10.0.

Se publican dos checkpoints con la misma tabla PLE-Q4_0 y los mismos ficheros mmproj congelados: `v1.1` (directorio raíz, por defecto) y `v1.4-soup` (directorio `v1.4-soup/`), que es un Model Soup en espacio de deltas FP32 de una sola pasada con pesos `0.40*v1.1 + 0.20*v1.2-IF + 0.40*v1.3-IFBench`. El entrenamiento utilizó exclusivamente datasets de licencia abierta (Apache-2.0, MIT, CC-BY-4.0, ODC-By, OpenMDW-1.1) con filtrado estricto de n-gramas contra los conjuntos de evaluación para evitar fugas. El autor menciona el uso de decodificación especulativa DFlash2 (Sagittarius-A) para acelerar la inferencia.

## Capacidades

- Generación de texto conversacional en ruso e inglés.
- Razonamiento matemático: GSM8K, MATH-500 y MGSM en ruso con resultados declarados por el autor.
- Generación de código: HumanEval, HumanEval+ y MBPP+.
- Tool calling y function calling, evaluado con BFCL v3 Non-Live y BFCL parallel.
- Comportamiento agéntico multi-paso: evaluación Agent80 con 79/80 en `v1.1` (Q4_K_M).
- Seguimiento de instrucciones: IFEval e IFBench.
- Capacidades multimodales de visión (pipeline image-text-to-text) mediante el proyector mmproj.
- Capacidad de razonamiento con etiquetas think (mencionadas en la model card del autor).
- Soporte multilingüe limitado a ruso e inglés.

## Casos de uso

- Atención al cliente automatizada en ruso: el modelo gestiona conversaciones multi-turno con tool calling para consultar sistemas internos, gracias a su entrenamiento específico en BFCL v3 y su soporte de agentes.
- Generación de código en producción: con HumanEval 87,8% y HumanEval+ 84,8%, puede integrarse en pipelines de CI/CD para autocompletado, revisión y generación de pruebas, usando el checkpoint `v1.4-soup` que mejora en código e instrucciones.
- Asistentes agénticos con acceso a herramientas: el rendimiento de 87,58% / 88,39% en BFCL v3 Non-Live lo hace adecuado para agentes que invocan APIs y funciones en flujos multi-paso.
- Razonamiento matemático en ruso: MGSM-ru 91,6% y MATH-500 95,8% permiten usarlo en tutoría o resolución de problemas matemáticos en ruso.
- Procesamiento de documentos con imágenes: al ser multimodal con proyector de visión, puede extraer información de capturas, formularios o diagramas combinados con texto.
- Despliegue en portátil con GPU de 12 GB: la combinación IQ4_XS + PLE-Q4_0 (31,19 GB totales) permite ejecutar el modelo en un portátil con 12 GB de VRAM y 32 GB de RAM mediante caché de expertos y caché KV en RAM.
- Evaluación de instrucciones complejas: IFEval 73,94% / 80,34% en `v1.1` y 77,08% / 82,73% en `v1.4-soup` lo hacen útil para tareas de seguimiento estricto de instrucciones.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | v1.1 | v1.4-soup | Metrica |
|---|---|---|---|
| GSM8K | 96,66% | 96,74% | Accuracy |
| MGSM (ru) | 91,60% | no disponible | Accuracy |
| MATH-500 | 95,80% | no disponible | Accuracy |
| BFCL v3 Non-Live (macro AST) | 87,58% | no disponible | Non-Live Macro AST |
| BFCL v3 Non-Live (micro AST) | 88,39% | no disponible | Non-Live Micro AST |
| BFCL parallel | no disponible | 89,5% | no disponible |
| HumanEval | 87,80% | 89,60% | pass@1 |
| HumanEval+ | 84,80% | no disponible | pass@1 |
| MBPP | 88,60% | no disponible | pass@1 |
| MBPP+ | 74,30% | 75,70% | pass@1 |
| IFEval (prompt strict) | 73,94% | 77,08% | Prompt Strict |
| IFEval (inst strict) | 80,34% | 82,73% | Inst Strict |
| IFBench (prompt strict) | 31,33% | no disponible | Prompt Strict |
| IFBench (inst strict) | 33,14% | no disponible | Inst Strict |
| Agent80 (Q4_K_M) | 79/80 (98,75%) | 78/80 | Aciertos |

## Requisitos de hardware

- VRAM estimada: 31,19 GB totales para IQ4_XS + PLE-Q4_0 (19,67 GB tronco + 11,52 GB PLE); Q4_K_M requiere 22,19 GB para el tronco más 11,52 GB de PLE.
- GPU recomendadas: RTX PRO 6000 Blackwell (medido ~287-296 tok/s con DFlash2), RTX 5070 Ti Laptop 12 GB (~45 tok/s a 128K de contexto según el autor).
- Cabe en GPU de consumo: sí, en portátiles con 12 GB de VRAM y 32 GB de RAM mediante caché de expertos y caché KV en RAM.
- Opciones de despliegue: Betelgeuse (con caché de expertos), llama.cpp (formato GGUF), y decodificación especulativa Sagittarius-A DFlash2 del mismo ecosistema. No se mencionan vLLM, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: ~287-296 tok/s en RTX PRO 6000 Blackwell G4; ~45 tok/s en RTX 5070 Ti Laptop 12 GB a 128K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ameli-Qwen4-35B-A3B (este) | 35B totales / 3B activos | no disponible (pruebas a 128K) | Apache-2.0 | GGUF en HF | Fine-tune ruso/inglés, multimodal, agéntico |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible en la información | HF | Modelo base sin fine-tune específico ruso |
| Otros MoE de ~35B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se han proporcionado datos de benchmarks de los modelos comparables en la información disponible, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación; los benchmarks declarados no la cubren.
- Limitaciones de contexto o idioma: solo ruso e inglés; la longitud máxima de contexto no está especificada en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B debe verificarse por separado.
- Caveats para producción: los benchmarks son declarados por el autor y no están verificados; el despliegue en hardware de 12 GB requiere configuración específica (caché de expertos, caché KV en RAM) y el rendimiento medido depende de la decodificación especulativa DFlash2.
- El modelo depende de ficheros auxiliares (PLE-Q4_0 y mmproj) que deben descargarse junto con el tronco; no es un GGUF autocontenido.

## Enlaces

- Hugging Face: https://huggingface.co/smolnikov/Ameli-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página de modelos Ameli: https://smolnikovresearch.ru/models/ameli/
- Demo Ameli: https://ameliai.ru
- GitHub: https://github.com/smolnikov-k/ameli
- Colección Ameli en Hugging Face: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- Betelgeuse: https://github.com/Betelgeuse-AI/Betelgeuse
- Sagittarius-A DFlash2: https://huggingface.co/Betelgeuse-AI/sagittarius-a
