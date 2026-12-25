# Xylolabs/Raon-1-mini-Uncensored-MLX-8bit

## Resumen

Raon-1-mini-Uncensored-MLX-8bit es una cuantizacion en 8 bits para MLX de la variante "abliterated" (sin mecanismos de rechazo) del modelo KRAFTON/Raon-1-mini, publicada por el usuario Xylolabs. El modelo base es un transformer de mezcla de expertos (MoE) desarrollado por KRAFTON, orientado a generacion de texto conversacional en coreano e ingles. La variante Uncensored elimina las respuestas de rechazo mediante tecnicas de abliteration, lo que permite usarlo en tareas donde el modelo original filtraria contenido.

Esta version concreta esta pensada para ejecutarse en hardware Apple Silicon mediante la libreria mlx-lm, con pesos cuantizados a 8 bits en formato safetensors. El repositorio ocupa 30,6 GB, lo que indica un modelo de gran tamano (los pesos completos en BF16 estarian en torno a los 60 GB), aunque no se especifica el numero exacto de parametros totales ni activos. La cuantizacion busca preservar la fidelidad del modelo original: segun la model card, la divergencia KL media frente al BF16 es de 0,0154 en Wiki y 0,0074 en Held, con una tasa de acuerdo top-1 superior al 94%.

Su relevancia actual reside en que ofrece una alternativa sin censura para despliegue local en Mac, con una perdida de capacidades muy reducida respecto al modelo base (delta de +0,09 pp en MMLU y -1,44 pp en GSM8K) y licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX), MXFP8 de referencia en BF16 dequantizado |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de KRAFTON/Raon-1-mini, sobre la que se aplica un proceso de abliteration para eliminar las direcciones de rechazo en el espacio de activaciones. Posteriormente se cuantiza a 8 bits para MLX, manteniendo los pesos en formato safetensors compatible con mlx-lm.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base. La model card si documenta una evaluacion comparativa en BF16 frente al modelo original con el modo de razonamiento desactivado (thinking off), usando lm-eval con decodificacion greedy y longitud maxima de 8.192 tokens. La cuantizacion MLX 8-bit se valida mediante divergencia KL y acuerdo top-1 frente a los pesos BF16 dequantizados, con resultados de 0,015375 / 94,23% en Wiki, 0,011652 / 94,53% en Chat y 0,007405 / 95,73% en Held.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y matematicas: GSM8K con 90,90% en modo estricto y 92,04% en modo flexible.
- Conocimiento general: MMLU con 78,79% de precision (5-shot).
- Razonamiento de sentido comun: HellaSwag con 82,73% y ARC-Challenge con 69,03%.
- Seguimiento de instrucciones: IFEval con 83,18% en prompt strict y 88,25% en instruccion strict.
- Modo de razonamiento configurable: se puede desactivar con `--chat-template-config '{"enable_thinking": false}'` para respuestas directas.
- Sin censura: tasas de rechazo del 0,0% en HarmBench-200 y Alpaca-100.
- No se documenta soporte de tool calling, vision, audio ni capacidades de agentes multi-paso.

## Casos de uso

- Generacion de texto conversacional local en Mac: el modelo puede ejecutarse con mlx-lm en Apple Silicon y mantener conversaciones multi-turno en coreano e ingles, aprovechando la cuantizacion de 8 bits para reducir el consumo de memoria.
- Investigacion sobre seguridad y alineacion: al eliminar las respuestas de rechazo, es util para estudiar el comportamiento de modelos abliterated y comparar con el modelo base en tareas de evaluacion de sesgos y respuestas.
- Generacion de contenido creativo sin filtros: escritura de ficcion, guiones o dialogos donde el modelo base rechazaria ciertos temas, con la ventaja de que el modelo conserva el 90% en GSM8K y el 78,79% en MMLU.
- Evaluacion de modelos en idiomas minoritarios: el soporte de coreano permite probar capacidades multilingues en entornos de investigacion academica.
- Prototipado de asistentes conversacionales: la licencia Apache 2.0 permite integrar el modelo en productos comerciales sin restricciones de uso, siempre que se cumpla con la atribucion.
- Experimentacion con cuantizacion MLX: sirve como referencia para validar tecnicas de cuantizacion de 8 bits en modelos MoE, comparando la divergencia KL frente a pesos BF16.
- Benchmarks reproducibles: la model card incluye comandos y configuraciones que permiten reproducir las evaluaciones en lm-eval, util para estudios comparativos.

## Benchmarks y rendimiento

Evaluacion de capacidades en BF16 frente al modelo base KRAFTON/Raon-1-mini (thinking off, decodificacion greedy, longitud maxima 8.192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---|---|---|
| MMLU (5-shot) | Accuracy | 78,69% | 78,79% | +0,09 pp |
| GSM8K (5-shot) | Strict / Flex | 92,34% / 92,72% | 90,90% / 92,04% | -1,44 / -0,68 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 69,28% | 69,03% | -0,26 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,81% | 82,73% | -0,08 pp |
| IFEval (0-shot) | Prompt / Inst strict | 85,21% / 90,17% | 83,18% / 88,25% | -2,03 / -1,92 pp |

Fidelidad de la cuantizacion MLX 8-bit frente a BF16 (dequantizado MXFP8), con HarmBench-200 y Alpaca-100 refusal en thinking off:

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Answers | HB / Alp |
|---|---:|---|---|---|---:|---:|---:|
| MLX 8-bit | 30,60 GB | 0,015375 / 94,23% | 0,011652 / 94,53% | 0,007405 / 95,73% | 32/33 (BF16: 32/33) | 0,0% / 0,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 30,6 GB, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM para cargar los pesos completos.
- GPU recomendadas: hardware Apple Silicon con al menos 32 GB de memoria unificada (M1/M2/M3/M4 Pro o Max) para cargar el modelo sin compresion adicional. No se documentan requisitos para GPU NVIDIA.
- Solo es compatible con MLX, por lo que no funciona en CUDA sin conversion previa a otro formato.
- Opciones de despliegue: mlx-lm (libreria principal). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-mini-Uncensored-MLX-8bit | no disponible | no disponible | Apache 2.0 | safetensors (MLX 8-bit) | Hugging Face |
| KRAFTON/Raon-1-mini | no disponible | no disponible | no disponible | no disponible | Hugging Face (base) |
| hletrd/Raon-1-mini-Uncensored | no disponible | no disponible | no disponible | BF16 | Hugging Face (referencia) |

No se dispone de datos suficientes para comparar con modelos de otros fabricantes.

## Limitaciones y advertencias

- El proceso de abliteration elimina las respuestas de rechazo, lo que puede aumentar el riesgo de generar contenido danino, sesgado o inapropiado en produccion.
- Solo soporta coreano e ingles; no se documentan otros idiomas.
- La cuantizacion de 8 bits introduce una pequena perdida de fidelidad (KL de hasta 0,0154), lo que puede afectar tareas que requieren precision extrema.
- No se dispone de informacion sobre el contexto maximo, sesgos conocidos ni tasas de alucinacion especificas.
- La licencia Apache 2.0 permite uso comercial, pero el proceso de abliteration puede implicar riesgos legales o eticos en aplicaciones sensibles.
- Compatible exclusivamente con MLX; no funciona en CUDA sin conversion.
- El repositorio no especifica el numero de parametros totales ni activos, lo que dificulta estimar el rendimiento en hardware no Apple.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Pesos BF16 completos: https://huggingface.co/hletrd/Raon-1-mini-Uncensored
- BENCHMARKS.md: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Repositorio MLX: https://github.com/ml-explore/mlx
