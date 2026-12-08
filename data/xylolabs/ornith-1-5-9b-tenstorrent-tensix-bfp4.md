# Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4

## Resumen

Ornith-1.5-9B-Tenstorrent-Tensix-BFP4 es una cuantización del modelo base ornith-ai/Ornith-1.5-9B, publicada por Xylolabs y optimizada para su ejecución sobre aceleradores NPU Tensix de Tenstorrent. El modelo base, desarrollado por Ornith Team, es un transformer de 9.653.104.368 parámetros (aproximadamente 9,65 mil millones) construido sobre la arquitectura Qwen3.5, e incluye componentes DeltaNet y de atención clásica, además de capacidades multimodales (la model card emplea `AutoModelForImageTextToText`).

El problema que resuelve esta variante es el despliegue eficiente del modelo en hardware Tensix: aplica una cuantización de precisión mixta (BFP4/BFP8) que reduce el peso empaquetado a 8,231 GB frente a los aproximadamente 19,3 GB del repositorio completo, con una divergencia media de KL de 0,0545 respecto a BF16. Está pensada para desarrolladores que trabajan con NPUs de Tenstorrent y necesitan un modelo de ~9B con licencia permisiva (MIT) y soporte de plantilla de chat.

La relevancia actual radica en la combinación de tres factores: licencia MIT heredada del modelo base, soporte de cuantización de 4 bits específica para hardware (bfloat4_b y bfloat8_b) y una arquitectura híbrida con DeltaNet que reduce el coste de atención en contextos largos. El modelo declara soporte de inglés y coreano, y ofrece un modo de razonamiento activable mediante plantilla (`enable_thinking`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido basado en Qwen3.5, con capas DeltaNet y de atención |
| Parametros totales | 9.653.104.368 (≈9,65B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en entradas DeltaNet, Q/K/V de atención y MLP; BFP8 (bfloat8_b) en salidas DeltaNet y atención; resto en BF16 |
| Idiomas soportados | en, ko |
| Licencia | MIT |
| Formato de pesos | safetensors (carpeta `bfp4/`), con scripts `pack_tensix.py` y `verify_grid.py` para empaquetado en Tensix |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B se apoya en Qwen3.5 (licencia Apache 2.0, con aviso de copyright incluido en `UPSTREAM_QWEN_LICENSE`). La model card de esta cuantización menciona explícitamente capas DeltaNet y de atención, lo que sugiere una arquitectura híbrida: DeltaNet aporta un mecanismo de estado lineal recurrente que reduce el coste cuadrático de la atención en secuencias largas, mientras que las capas de atención clásica mantienen la capacidad de recuperación exacta de contexto. El pipeline declarado es `text-generation`, aunque el código de ejemplo usa `AutoModelForImageTextToText`, lo que indica capacidades multimodales en el modelo base.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) en la información proporcionada. La model card del modelo base se titula "From Self-Scaffolding to Self-Improvement", lo que apunta a técnicas de auto-mejora y andamiaje automático durante el post-entrenamiento, pero no se detallan metodologías ni volúmenes. La innovación técnica destacable de esta publicación es la cuantización BFP (block floating point) de precisión mixta para Tensix, con métrica de fidelidad KL frente a BF16 documentada.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento activable mediante `enable_thinking` en la plantilla de chat.
- Procesamiento multimodal: el ejemplo de carga usa `AutoModelForImageTextToText`, lo que implica soporte de entrada imagen-texto en el modelo base.
- Plantilla de chat integrada (`apply_chat_template`) con roles de sistema, usuario y asistente.
- Capacidades multilingües limitadas a inglés y coreano según los metadatos declarados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita, aunque el modo thinking del modelo base está orientado a razonamiento.
- Capacidades de código y matemáticas: no disponible en la información proporcionada.
- Ejecución sobre NPUs Tensix de Tenstorrent mediante empaquetado BFP específico.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso de uso principal de esta variante es ejecutar un modelo de ~9,65B en NPUs Tensix con pesos BFP4/BFP8, reduciendo el peso empaquetado a 8,231 GB y aprovechando el empaquetado nativo mediante `pack_tensix.py` y `verify_grid.py`.
- Generación de texto en inglés y coreano: el modelo declara soporte de ambos idiomas, por lo que es adecuado para asistentes conversacionales y resúmenes en esos mercados lingüísticos.
- Razonamiento con modo thinking: para tareas que requieren cadena de razonamiento (análisis, resolución de problemas), se puede activar `enable_thinking=True` en la plantilla de chat y separar la fase de razonamiento de la respuesta final.
- Procesamiento de entradas multimodales: dado el uso de `AutoModelForImageTextToText`, puede emplearse en tareas de descripción de imágenes o preguntas sobre documentos visuales, siempre que el modelo base lo soporte plenamente.
- Prototipado e investigación en cuantización: la métrica de KL (0,0545) y la estructura de precisión mixta lo convierten en un banco de pruebas para estudiar el impacto de BFP4 en capas DeltaNet frente a capas de atención.
- Integración en pipelines de transformers: al cargarse con `transformers` estándar (`dtype=torch.bfloat16`, `device_map="auto"`), puede integrarse en flujos existentes de generación por lotes y evaluación automática.
- Evaluación comparativa de cuantizaciones: útil para comparar fidelidad BFP4 frente a BF16 en tareas de generación, usando el script de verificación incluido.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado (GB) | 8,231 |
| KL media frente a BF16 | 0,0545 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card remite a `BENCHMARKS.md` para la comparación completa, pero no se incluyen cifras en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso empaquetado BFP4 ocupa 8,231 GB; en carga con `transformers` y `dtype=torch.bfloat16` el modelo puede requerir del orden de 19-20 GB de memoria, dependiendo de la implementación de la cuantización.
- Hardware objetivo: NPUs Tensix de Tenstorrent, con empaquetado nativo mediante `pack_tensix.py` y verificación con `verify_grid.py`.
- GPU consumer: con 8,231 GB de pesos empaquetados, podría caber en GPUs de 12-16 GB si la implementación respeta el formato BFP; no confirmado en la información disponible.
- GPU de datacenter: A100, H100 y similares son adecuadas para la carga en BF16 de referencia (≈19,3 GB de repositorio).
- Opciones de despliegue: `transformers` (con `AutoModelForImageTextToText`), scripts de empaquetado Tensix; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Tenstorrent-Tensix-BFP4 | 9,65B | no disponible | MIT | Hugging Face (161 descargas) | Cuantización BFP4/BFP8 para Tensix; KL 0,0545 |
| ornith-ai/Ornith-1.5-9B (base) | 9,65B | no disponible | MIT | Hugging Face | Pesos originales en BF16; referencia de fidelidad |
| Qwen3.5 (upstream) | no disponible | no disponible | Apache 2.0 | Hugging Face | Arquitectura base del modelo Ornith |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4/BFP8 introduce una divergencia media de KL de 0,0545 frente a BF16, lo que puede degradar la calidad en tareas sensibles a la precisión numérica.
- El soporte lingüístico declarado se limita a inglés y coreano; el rendimiento en castellano no está garantizado.
- No se documentan sesgos conocidos, pero al derivar de Qwen3.5 y de un post-entrenamiento no detallado, pueden heredarse sesgos del corpus original.
- Riesgo de alucinación inherente a modelos de ~9B; no se han publicado evaluaciones de factualidad.
- La licencia MIT del modelo base se mantiene, pero el componente upstream Qwen3.5 está bajo Apache 2.0 con su propio aviso de copyright; es necesario conservar `UPSTREAM_QWEN_LICENSE` y `NOTICE` en redistribuciones.
- Los scripts `pack_tensix.py` y `verify_grid.py` están bajo Apache 2.0 (`CODE_LICENSE`), licencia distinta a la de los pesos.
- El modelo está optimizado para hardware Tensix; su uso en GPU requiere verificar que la implementación de BFP4 sea compatible con el runtime estándar de `transformers`.
- No se especifica la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas.
- El repositorio tiene pocas descargas (161) y ningún "like", lo que sugiere validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio de código tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Página de release de Ornith-1.5: https://ornith.ai/ornith_1_5.html
- Benchmarks del autor: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia del modelo: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix/blob/main/LICENSE
