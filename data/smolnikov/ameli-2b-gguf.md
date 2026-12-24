# smolnikov/Ameli-2B-GGUF

## Resumen

Ameli-2B es un modelo de lenguaje multimodal y orientado a agentes, desarrollado por Kirill Smolnikov (CapyAgent, Kazán), especializado en ruso e inglés y optimizado para ejecución en dispositivos móviles y portátiles de recursos limitados. Esta ficha corresponde a la variante GGUF (`v0.7-mobile`), distribuida en cuantizaciones de entre 1,27 GB y 2,08 GB, junto con un proyector de visión de 365 MB en Q8_0.

El modelo resuelve el problema de disponer de un agente conversacional con capacidades de tool calling y visión en hardware de consumo, concretamente smartphones iOS/Android con 6 GB de RAM o más y portátiles de 6-8 GB. Con 1.942.653.248 parámetros totales, integra decodificación especulativa nativa mediante múltiples cabezas de predicción (MTP) y un calibrado de cuantización orientado a trazas reales de tool calling en ruso.

Su relevancia actual radica en la combinación de licencia Apache-2.0, soporte multilingüe ruso/inglés, y resultados declarados por el autor en BFCL v3 Non-Live (78,67% macro) que lo sitúan como una alternativa compacta para agentes locales en entornos con restricciones de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con vision y cabezas nativas de prediccion multiple (MTP); el detalle de capas y atencion no esta disponible |
| Parametros totales | 1.942.653.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_0, Q4_K_M, Q8_0 (pesos); Q8_0 y BF16 (proyector de vision) |
| Idiomas soportados | Ruso, ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de 1.942.653.248 parámetros con un proyector de visión independiente (`mmproj`), pensado para inferencia con llama.cpp y llama-server. Conserva 15 tensores nativos de MTP (multi-token prediction), lo que habilita decodificación especulativa mediante el parametro `--spec-type draft-mtp --spec-draft-n-max 3`. Incorpora además soporte de Flash Attention y cuantización q8_0 de la caché KV en el flujo multimodal.

Los detalles sobre número de tokens de entrenamiento, composición del dataset y el uso de RLHF o DPO no están disponibles. La model card sí indica que la versión `v0.7-mobile` se entrenó con un RL compacto consciente de longitud (`grpo_v33_mobile_edge`, con longitud de referencia menor o igual a 320 tokens) para generar razonamientos breves en CPU. La cuantización se calibró con matrices de importancia `imatrix v7` sobre 164 bloques y 152 trazas reales de tool calling, con un perfil de cuantización `--quant-profile mobile` que protege capas sensibles.

## Capacidades

- Generación de texto conversacional en ruso e inglés.
- Razonamiento matemático básico e intermedio (GSM8K, MATH-500, MGSM-ru).
- Generación de código Python (HumanEval, MBPP).
- Tool calling y function calling, incluyendo múltiples llamadas en paralelo.
- Soporte de agentes con recuperación de errores y ejecución en sandbox (resultados declarados por el autor: error_recovery 80%, sandbox_exec 75% en IQ4_XS).
- Capacidades multimodales de visión mediante el proyector `mmproj` (5/5 declarado en pruebas de visión con MTP y Flash Attention).
- Seguimiento de instrucciones (IFEval, IFBench).
- Decodificación especulativa con MTP para reducir la latencia en CPU.
- Ejecución en dispositivos móviles y portátiles con poca memoria.
- No se declara modo de razonamiento extendido con etiquetas think ni soporte de audio.

## Casos de uso

- Asistente de voz o chat en smartphones: con cuantización IQ4_XS de 1,27 GB y el proyector de visión de 365 MB, el conjunto completo ocupa 1,63 GB, encajando en terminales con 6 GB de RAM o más para conversaciones multilingües ruso/inglés sin red.
- Agente local de automatización en Android: el modelo puede seleccionar herramientas (tool_select 84% declarado en Q4_0) para lanzar acciones del sistema a través de un orquestador que ejecute las llamadas.
- Atención al cliente en ruso en dispositivos sin GPU: la calibración imatrix orientada a trazas de tool calling y el RL de longitudes cortas permiten respuestas breves y controladas en CPU.
- Descripción de imágenes en local: el proyector de visión Q8_0 permite tareas image-text-to-text en portátiles de 8 GB con llama.cpp.
- Evaluación y protección de datos sensibles: al ejecutarse en local con Apache-2.0, se puede usar en flujos internos sin enviar datos a terceros.
- Prototipado de agentes antes de pasar a modelos mayores de la línea Ameli (4B, 9B, 27B, 35B-A3B MoE), manteniendo la misma API de llama-server.

## Benchmarks y rendimiento

Los siguientes resultados han sido declarados por el autor del modelo (Ameli-2B-Q4_K_M, `temperature=0.0`, splits oficiales) y no están verificados de forma independiente.

| Benchmark | Metrica | Resultado |
|---|---|---|
| BFCL v3 Non-Live (1 240 tareas) | Macro / Micro | 78,67% / 79,76% (simple 88,5%; multiple 90,5%; parallel 76,5%) |
| GSM8K (1 319) | Accuracy | 65,43% (863/1319) |
| MATH-500 (500) | Accuracy | 35,8% |
| MGSM-ru (250) | Accuracy | 46,8% (117/250) |
| IFEval (541) | Prompt / Inst Strict | 49,35% / 58,87% (I-Loose 62,11%) |
| IFBench | Prompt / Inst Strict | 14,67% / 15,12% |
| HumanEval / HumanEval+ | pass@1 | 36,6% / 32,3% |
| MBPP / MBPP+ | pass@1 | 38,4% / 32,8% |
| IQ4_XS, Agent80 (live) | Aciertos | 59/80 (73,8%) |
| Q4_0, tool_select | Precision | 84% |
| Q8_0 (referencia de vision) | Vision + MTP | 5/5 |

No se han publicado resultados con modelos comparables externos en la información disponible.

## Requisitos de hardware

- VRAM/RAM para pesos: IQ4_XS y Q4_0 ocupan 1,27 GB; Q4_K_M 1,35 GB; Q8_0 2,08 GB.
- Proyector de visión: mmproj Q8_0 de 365 MB (o BF16 de 671 MB); el conjunto multimodal completo en móvil ocupa 1,63 GB.
- Cabe en smartphones con 6 GB de RAM o más (iOS y Android Snapdragon) y en portátiles de 6-8 GB.
- GPU: resultados declarados de 149,1 tok/s en L4 con Q4_0; el resto de datos de latencia y throughput no está disponible.
- Despliegue con llama.cpp y llama-server (llama-cpp), incluyendo decodificación especulativa MTP (`--spec-type draft-mtp --spec-draft-n-max 3`), Flash Attention y caché KV en q8_0.
- No se indica soporte específico de vLLM, TGI ni Ollama en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ameli-2B v0.7-mobile | 1,94B | no disponible | BFCL v3 Non-Live 78,67% macro; GSM8K 65,43% | Apache-2.0 | GGUF en HF |
| Modelos 2B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados de modelos externos de la misma categoría para una comparativa numérica fiable.

## Limitaciones y advertencias

- Los benchmarks están declarados por el autor y marcados como no verificados; conviene reproducirlos antes de tomar decisiones de producción.
- Idioma: el soporte declarado se limita a ruso e inglés; no hay datos sobre español u otros idiomas.
- La longitud de contexto nominal no está publicada, por lo que no se puede garantizar el manejo de conversaciones largas.
- El entrenamiento con RL compacto (longitud de referencia menor o igual a 320 tokens) prioriza respuestas breves y puede limitar tareas que requieran razonamiento extenso.
- En un modelo de 1,94B parámetros sobresalen los riesgos de alucinación en matemáticas (MATH-500 35,8%) y código (HumanEval 36,6%), por lo que debería verificarse la salida en entornos de producción.
- La integración de visión requiere cargar el `mmproj` correspondiente; sin él, las capacidades image-text-to-text no están activas.
- Los datos de sesgos no están publicados en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero no exime de revisar la política de atribución y de responsabilidad del autor.

## Enlaces

- Hugging Face: https://huggingface.co/smolnikov/Ameli-2B-GGUF
- Colección de la línea Ameli: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- Hub de la línea Ameli: https://huggingface.co/smolnikov/ameli
- Web y benchmarks del autor: https://smolnikovresearch.ru/models/ameli/
- Repositorio GitHub: https://github.com/smolnikov-k/ameli
