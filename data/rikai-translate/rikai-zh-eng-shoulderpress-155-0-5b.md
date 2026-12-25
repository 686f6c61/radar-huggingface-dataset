# rikai-translate/rikai-zh-eng-ShoulderPress-155-0.5B

## Resumen
Rikai 0.5B (ShoulderPress 155) es un modelo de traducción bidireccional chino-inglés desarrollado por rikai-translate, pensado para funcionar de forma completamente offline y en dispositivo. Deriva de un ajuste fino (finetune) del modelo base NiuTrans/LMT-60-0.6B-Base, tiene 507.576.320 parámetros (pesos completos según metadatos del Hub) y se distribuye en varios formatos: safetensors en fp16, GGUF (Q8_0 y Q4_K_M) y cuantizaciones MLX (8-bit y 4-bit), lo que permite desplegarlo tanto en servidor como en portátiles y equipos de sobremesa.

El modelo resuelve un caso concreto: traducción zh↔en de calidad razonable con un consumo de recursos muy bajo (la versión GGUF 4-bit ocupa 321 MB). En la evaluación del propio autor, con un juez LLM (GPT-6 Sol) sobre 300 pasajes nuevos, obtiene 70,5 sobre 100, por delante de alternativas de mayor tamaño como Index-Translate-2B (69,3) y PLaMo-3-Translate-0.8B (67,7), además de superar a su propio modelo base LMT-60-0.6B (57,9) sin ajustar.

Su relevancia ahora mismo está en el nicho "on-device": modelos pequeños que caben en llama.cpp, MLX y transformers, con licencia comunitaria propia, pensados para integrarse en traductores locales, extensiones de navegador o pipelines de traducción masiva sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Qwen3 (etiqueta `qwen3` en la model card), con plantilla de chat ChatML |
| Parametros totales | 507.576.320 (≈ 0,5B) |
| Parametros activos | No aplica (no es MoE; no disponible cualquier dato de activación) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (safetensors); GGUF Q8_0 y Q4_K_M; MLX 8-bit affine (grupo 64) y MLX 4-bit affine (grupo 64) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | `rikai-community-license` (campo Hub: other) |
| Formato de pesos | safetensors (fp16, ~1,0 GB), GGUF (542 MB Q8_0 / 321 MB Q4_K_M), MLX (539 MB 8-bit / 286 MB 4-bit) |

## Arquitectura y entrenamiento
El modelo parte de NiuTrans/LMT-60-0.6B-Base y es un finetune orientado a traducción bidireccional zh↔en. La model card lo etiqueta con `qwen3`, por lo que la arquitectura subyacente sigue la familia Qwen3 (transformer denso, sin mezcla de expertos). El prompt de inferencia sigue el esquema de Hy-MT en plantilla ChatML:

```
将以下文本翻译为{tgt_lang}，注意只需要输出翻译后的结果，不要额外解释：

{src_text}
```

donde `{tgt_lang}` es `中文` o `英语`.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO. La model card sí indica que los datos de ajuste fino del modelo base LMT-60 incluyen NTREX-128 y los conjuntos de test WMT14–23, motivo por el cual el autor evalúa BLEU y chrF++ en los cuatro conjuntos externos a ese rango: FLORES-200 devtest, WMT24++, WMT25 y BOUQuET (5.486 items). No se han publicado innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) en la documentación proporcionada.

## Capacidades
- Traducción bidireccional chino → inglés e inglés → chino de pasajes completos (no solo frases).
- Ejecución totalmente offline en llamas.cpp, MLX y transformers.
- Distribución optimizada para on-device: versiones cuantizadas de 286 MB (MLX 4-bit) a ~1 GB (fp16).
- Compatible con Text Generation Inference (`text-generation-inference` en tags) y endpoints compatibles (`endpoints_compatible`).
- Modo conversacional mediante plantilla ChatML.
- Prompt de traducción parametrizable mediante `{tgt_lang}`.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la información disponible.

## Casos de uso
- Traducción local en escritorio o portátil: con la versión GGUF Q4_K_M de 321 MB, el modelo puede ejecutarse en llama.cpp sin GPU dedicada, útil para usuarios que traducen documentos sin conexión.
- Traducción en dispositivos Apple Silicon: la versión MLX 8-bit (539 MB) o 4-bit (286 MB) se integra con `mlx_lm` para traducir texto desde aplicaciones nativas en Mac.
- Extensiones de navegador para leer contenido en chino: el modelo puede traducir pasajes zh→en de forma local, evitando enviar datos a servicios externos.
- Traducción masiva de corpus en pipelines de datos: para investigadores que traducen conjuntos zh↔en, el modelo en fp16 (~1 GB) cabe en una GPU consumer y ofrece un coste por traducción muy bajo.
- Traducción dentro de aplicaciones móviles o embebidas: el 4-bit de 286-321 MB encaja en dispositivos de 8 GB de RAM.
- Sistemas de atención al cliente bilingüe chino-inglés: integrado como microservicio mediante TGI o endpoints compatibles, para traducir mensajes en tiempo real.
- Evaluaciones comparativas de traducción: como baseline pequeño para validar los propios métodos de máxima.

## Benchmarks y rendimiento
Los datos de abajo proceden de la model card del autor. La evaluación con juez LLM usa GPT-6 Sol, sobre 300 pasajes nuevos (150 zh→en, 150 en→zh), puntuados dos veces en lotes reordenados y promediados (escala 0-100; 100 perfecto, 75 errores menores, 50 error mayor, 25 significado incorrecto, 0 inservible). El resto de conjuntos son 7 test sets con referencias humanas (12.538 items), decodificación greedy en 8-bit (MLX) con el prompt recomendado de cada modelo.

| Metrica | rikai 0.5B | Haidass-Translate-2.0-143M | T5-en-ru-zh-base | SMaLL-100 | LMT-60-0.6B | PLaMo-3-0.8B | LMT-60-1.7B | Hy-MT2-1.8B | Index-Translate-2B |
|---|---|---|---|---|---|---|---|---|---|
| Juez LLM (0-100) ↑ | **70,5** | 37,4 | 32,0 | 37,3 | 57,9 | 67,7 | 64,9 | 68,6 | 69,3 |
| 4 test sets, BLEU ↑ | **37,59** | 24,13 | 23,29 | 21,80 | 34,26 | 35,29 | 37,59 | 34,88 | 36,10 |
| 4 test sets, chrF++ ↑ | 38,31 | 30,90 | 27,42 | 26,77 | 36,32 | 37,23 | 39,04 | 36,75 | 37,57 |
| FLORES-200 devtest, BLEU ↑ | 37,36 | 27,47 | 25,15 | 23,55 | 35,47 | 35,81 | 38,73 | 33,69 | 35,62 |
| FLORES-200 devtest, chrF++ ↑ | 43,26 | 37,31 | 34,46 | 33,21 | 43,38 | 42,32 | 45,76 | 40,99 | 42,47 |
| 7 test sets, CometKiwi ↑ | 82,08 | 79,53 | 73,76 | 72,27 | 81,34 | 81,48 | 82,35 | 82,63 | 82,38 |
| FLORES-200 devtest, CometKiwi ↑ | 84,79 | 83,02 | 78,63 | 77,55 | 84,23 | 84,52 | 84,83 | 84,94 | 84,95 |
| FLORES-200 devtest, MetricX-24 ↓ | 1,61 | 2,24 | 4,06 | 4,82 | 1,97 | 1,70 | 1,55 | 1,42 | 1,49 |

Notas sobre los test sets: en→zh con 8.191 items (FLORES-200 devtest, WMT22, WMT23, WMT24++, WMT25, NTREX-128, BOUQuET) y zh→en con 4.347 items (FLORES-200 devtest, WMT22, WMT23, BOUQuET). Los modelos sin build MLX (Haidass-Translate-2.0, T5-en-ru-zh, SMaLL-100) se ejecutaron en PyTorch a precisión completa, y los dos últimos son modelos de nivel frase, por lo que los pasajes largos se dividieron en frases.

## Requisitos de hardware
- VRAM estimada para inferencia: ~0,3-0,6 GB con GGUF Q4_K_M/Q8_0; ~1,2-1,5 GB en fp16 (el repo completo pesa 2,7 GB por incluir todas las variantes).
- GPU recomendadas: cualquier GPU consumer moderna sirve sobradamente; RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090 son más que suficientes. En servidor, A100/H100 son innecesarias para el tamaño del modelo.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU con ≥2 GB de VRAM, y también en CPU con llama.cpp.
- Opciones de despliegue: transformers (fp16), llama.cpp (GGUF Q8_0/Q4_K_M), MLX en Apple Silicon (`mlx_lm`), Text Generation Inference y endpoints compatibles (tags del Hub).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato principal | Juez LLM (0-100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| rikai zh↔en ShoulderPress 155 0.5B | 507,6M | zh↔en | safetensors, GGUF, MLX | 70,5 | rikai-community-license | HF Hub, 451 descargas (dato 25-12-2026) |
| Index-Translate-2B | ~2B (según nombre) | no disponible | no disponible | 69,3 | no disponible | HF Hub |
| Hy-MT2-1.8B | ~1,8B | no disponible | no disponible | 68,6 | no disponible | HF Hub |
| PLaMo-3-Translate-0.8B | ~0,8B | no disponible | no disponible | 67,7 | no disponible | HF Hub |
| LMT-60-0.6B (modelo base) | ~0,6B | zh↔en | no disponible | 57,9 | no disponible | HF Hub (NiuTrans) |

La ventaja diferencial de rikai 0.5B es que ofrece puestos de calidad comparables o superiores a modelos de 1,8-2B con una fracción de los parámetros y formatos optimizados para on-device (GGUF y MLX), algo que sus competidores de la tabla no listan.

## Limitaciones y advertencias
- Sesgos: no se documentan análisis de sesgo en la información proporcionada; al ser un modelo de traducción entrenado sobre corpus paralelos, puede reproducir sesgos de sus fuentes.
- Alucinación: un juez LLM le asigna 70,5 sobre 100, lo que indica errores menores frecuentes (la propia escala señala 75 como "errores menores"); no es un modelo perfecto y conviene revisar manualmente en contenido técnico o legal.
- Limitaciones de idioma: solo soporta chino e inglés; no traduce a otros idiomas.
- Limitaciones de contexto: la longitud de contexto no está publicada en la información disponible; los ejemplos sugieren pasajes completos (no necesariamente documentos muy largos en una sola pasada).
- Licencia: `rikai-community-license` (campo Hub: other). La model card remite a la sección de licencia para conocer quién puede usarlo gratis; hay que revisar el archivo LICENSE antes de uso comercial. No se ofrece texto en la información disponible.
- Madurez: creado el 21-12-2026 y actualizado el 25-12-2026, con 451 descargas y 2 likes; es un modelo muy reciente y poco testeado por la comunidad.
- Producción: al distribuirse en múltiples formatos (fp16, GGUF, MLX), los resultados pueden variar según la cuantización elegida; los benchmarks se ejecutaron en MLX 8-bit de forma greedy, así que no necesariamente reproducen el comportamiento en Q4_K_M.
- Los benchmarks son sobre todo del propio autor; conviene validar con datos propios.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/rikai-translate/rikai-zh-eng-ShoulderPress-155-0.5B
- Versión MLX 8-bit: https://huggingface.co/rikai-translate/rikai-zh-eng-ShoulderPress-155-0.5B/tree/main/mlx-8bit
- Versión MLX 4-bit: https://huggingface.co/rikai-translate/rikai-zh-eng-ShoulderPress-155-0.5B/tree/main/mlx-4bit
- Versión GGUF: https://huggingface.co/rikai-translate/rikai-zh-eng-ShoulderPress-155-0.5B/tree/main/gguf
- Modelo base: https://huggingface.co/NiuTrans/LMT-60-0.6B-Base
- Referencia arXiv mencionada en tags: https://arxiv.org/abs/2511.07003
