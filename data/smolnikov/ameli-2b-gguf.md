# smolnikov/Ameli-2B-GGUF

## Resumen

Ameli-2B-GGUF es la distribución en formato GGUF de Ameli-2B v0.7-mobile, un modelo de lenguaje multimodal ruso-inglés de tipo image-text-to-text desarrollado por Kirill Smolnikov (CapyAgent, Kazán). Con 1.942.653.248 parámetros totales, está diseñado específicamente para ejecutarse en smartphones iOS y Android, portátiles con 6-8 GB de RAM y CPU sin GPU dedicada. Forma parte de la familia Ameli (2B / 4B / 9B / 27B), toda ella bajo licencia Apache-2.0.

El modelo combina capacidades de agente, tool calling y visión en un paquete de cuantización muy reducido: el conjunto completo multimodal (pesos IQ4_XS de 1,27 GB más el proyector de visión Q8_0 de 365 MB) ocupa solo 1,63 GB. Incorpora 15 tensores nativos de MTP (multi-token prediction) para decodificación especulativa y está calibrado con una imatrix específica para trazas de tool calling en ruso.

Su relevancia actual radica en la combinación poco frecuente de tres factores en un modelo de menos de 2B parámetros: soporte de visión, tool calling con resultados declarados en BFCL v3 (78,67% macro) y un tamaño que permite inferencia local en dispositivos móviles de gama media. La versión v0.7-mobile (05.12.2026) introduce un RL consciente de longitud que limita las cadenas de razonamiento a 320 tokens para evitar bloqueos en CPU móviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con MTP nativo; detalles de capas y atención no disponibles |
| Parametros totales | 1.942.653.248 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_0, Q4_K_M, Q8_0 (pesos); Q8_0 y BF16 (proyector de visión mmproj) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors para los parámetros originales |
| Tamano del repo | 10,4 GB |
| Pipeline | image-text-to-text |
| Etiquetas | gguf, agent, tool-use, russian, multimodal, vision, mtp, llama-cpp, mobile, on-device, imatrix |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (número de capas, tipo de atención, dimensión de embeddings). Se sabe que es un transformer multimodal con un proyector de visión separado (mmproj) que se carga junto a los pesos principales en llama.cpp, y que conserva 15 tensores nativos de MTP (multi-token prediction) en todas las cuantizaciones, lo que permite decodificación especulativa mediante `--spec-type draft-mtp --spec-draft-n-max 3`.

El entrenamiento incluyó una fase de RL compacta y consciente de longitud (`grpo_v33_mobile_edge`, con `ref_len <= 320` tokens) orientada a producir razonamientos breves que no se atasquen en CPU móviles. La calibración de cuantización emplea una imatrix v7 específica para agentes en ruso, construida con 164 bloques y 152 trazas reales de tool calling, junto con un perfil de protección de capas sensibles (`--quant-profile mobile`). No se dispone del número de tokens de entrenamiento ni de la composición del dataset.

## Capacidades

- Generación de texto conversacional en ruso e inglés.
- Razonamiento matemático (GSM8K 65,43%, MATH-500 35,80%, MGSM-ru 46,80%).
- Generación de código (HumanEval 36,6%, MBPP 38,4% pass@1).
- Tool calling y function calling con soporte de llamadas simples, múltiples y paralelas (BFCL v3 Non-Live: 88,5% simple, 90,5% multiple, 76,5% parallel).
- Comportamiento de agente multi-paso con recuperación de errores (error_recovery 80%) y ejecución en sandbox (sandbox_exec 75% según la model card).
- Capacidades de visión mediante el proyector mmproj (image-text-to-text).
- Decodificación especulativa nativa vía MTP.
- Instrucciones con formato controlado (IFEval 49,35% prompt strict, 58,87% inst strict).
- Identidad estable en pruebas de consistencia (Identity 20/20).

## Casos de uso

- Asistente de agente en aplicaciones móviles: el modelo cabe en 1,63 GB con visión incluida, por lo que puede integrarse en apps iOS/Android que necesiten tool calling local sin conexión, usando el cuantizado IQ4_XS para dispositivos con 6 GB de RAM o más.
- Automatización de tareas con funciones del sistema: con un 88,5% en BFCL simple y 90,5% en multiple, es adecuado para seleccionar y encadenar herramientas (calendario, clima, APIs internas) en un asistente de voz o chat en ruso.
- Procesamiento de documentos con imagen en el dispositivo: la combinación de visión y contexto conversacional permite extraer información de capturas o fotos y responder preguntas sobre ellas sin enviar datos a la nube, útil en escenarios de privacidad.
- Soporte al cliente en ruso: conversaciones multi-turno con instrucciones de formato estrictas (IFEval) y razonamiento acotado a 320 tokens, lo que reduce latencia y coste en CPU.
- Enseñanza de matemáticas en ruso: con 46,80% en MGSM-ru y 65,43% en GSM8K, puede resolver y explicar problemas aritméticos de nivel escolar en una app educativa offline.
- Generación de código asistida en entornos con recursos limitados: HumanEval 36,6% y MBPP 38,4% permiten autocompletado y snippets en portátiles sin GPU, integrándolo en editores vía llama.cpp.
- Prototipado de agentes en CI/CD: al soportar tool calling y ejecución en sandbox, puede usarse para validar flujos de agente en pipelines de integración antes de desplegar modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor para Ameli-2B v0.7-mobile en cuantización Q4_K_M, temperatura 0,0, sobre los conjuntos oficiales completos. No están verificados de forma independiente.

| Benchmark | Métrica | Resultado |
|---|---|---|
| BFCL v3 Non-Live (1.240 tareas) | Macro / Micro | 78,67% / 79,76% |
| BFCL v3 Non-Live: simple / multiple / parallel | Precisión | 88,5% / 90,5% / 76,5% |
| GSM8K (1.319 tareas) | Accuracy | 65,43% (863/1319) |
| IFEval (541) | Prompt / Inst Strict | 49,35% / 58,87% (62,11% I-Loose) |
| IFBench | Prompt / Inst Strict | 14,67% / 15,12% |
| MGSM-ru (250 tareas) | Accuracy | 46,80% (117/250) |
| MATH-500 (500 tareas) | Accuracy | 35,80% (179/500; nivel 1: 65,1%) |
| HumanEval / HumanEval+ (164) | pass@1 | 36,6% / 32,3% |
| MBPP / MBPP+ (378) | pass@1 | 38,4% / 32,8% |

Gates internos declarados por cuantización (Agent80, conjunto propio de 80 tareas): IQ4_XS 59/80 (73,8%), Q4_0 57/80 (71,2%), Q4_K_M 57/80 (71,2%), Q8_0 referencia sin pérdida. El gate de visión con MTP y Flash Attention alcanza 5/5 en el conjunto multimodal del autor.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: IQ4_XS y Q4_0 ocupan 1,27 GB; Q4_K_M 1,35 GB; Q8_0 2,08 GB. El proyector de visión Q8_0 añade 365 MB (BF16: 671 MB). Conjunto multimodal completo: aproximadamente 1,63 GB.
- GPU recomendadas: el autor reporta 149,1 tok/s con Q4_0 en una NVIDIA L4. Para el resto de GPU no hay datos publicados.
- GPU de consumo: cabe holgadamente en cualquier GPU con 4 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090) y en Apple Silicon M1-M4 mediante las rutas i8mm/dotprod.
- Dispositivos móviles: diseñado para smartphones con 6 GB de RAM o más y para portátiles de 6-8 GB de RAM en CPU.
- Opciones de despliegue: llama.cpp / llama-server (referencia del autor), Ollama y cualquier runtime compatible con GGUF. Los tags incluyen `endpoints_compatible`.
- Latencia y throughput: 149,1 tok/s en L4 con Q4_0 (dato del autor); para CPU móvil y otras GPU no se han publicado cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Parámetros | Contexto | Visión | Tool calling | Licencia | Formato |
|---|---|---|---|---|---|---|
| Ameli-2B v0.7-mobile | 1,94B | no disponible | Sí (mmproj) | Sí (BFCL 78,67%) | Apache-2.0 | GGUF |
| Alternativas de ~2B con tool calling | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas multimodales móviles | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible modelos comparables con datos verificables de parámetros, contexto y rendimiento en la misma categoría (multimodal ruso-inglés de ~2B para dispositivos móviles).

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- IFBench es bajo (14,67% / 15,12%), lo que indica poca robustez ante instrucciones novedosas fuera de los formatos vistos en entrenamiento.
- Cobertura lingüística limitada a ruso e inglés; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- La longitud de contexto no se documenta; no debe asumirse una ventana amplia para documentos largos.
- El razonamiento está deliberadamente acotado (ref_len <= 320 tokens), lo que puede perjudicar tareas que requieran cadenas de pensamiento largas.
- Rendimiento en código moderado (HumanEval+ 32,3%, MBPP+ 32,8%), insuficiente para generación de código en producción sin supervisión.
- Riesgo de alucinación inherente a modelos de 2B parámetros; no se documentan evaluaciones de factualidad.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar riesgos.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de datos de entrenamiento y de evaluación de sesgos traslada al desplegador la responsabilidad de validación.
- El conjunto multimodal requiere cargar dos archivos (pesos y mmproj) y verificar el soporte de MTP en la versión de llama.cpp utilizada.

## Enlaces

- Hugging Face: https://huggingface.co/smolnikov/Ameli-2B-GGUF
- Colección de la familia Ameli: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- Hub de la línea Ameli: https://huggingface.co/smolnikov/ameli
- Sitio web y benchmarks: https://smolnikovresearch.ru/models/ameli/
- GitHub: https://github.com/smolnikov-k/ameli
