# teddyoas/Cogitron-LLM

## Resumen

Cogitron-LLM es un checkpoint de investigación de un modelo de lenguaje estilo GPT entrenado desde cero con el framework Cogitron, desarrollado por el usuario teddyoas. Se trata de un modelo muy pequeño (13.270.016 parámetros) con una arquitectura de 2 capas, dimensión 128, 4 cabezas de atención y una longitud de contexto de solo 64 tokens.

El modelo está pensado como una prueba de concepto del pipeline de entrenamiento Cogitron (ingesta, preentrenamiento, RSI y crecimiento autónomo de arquitectura), no como un asistente de propósito general. El propio autor lo describe como un checkpoint de investigación que debe evaluarse sobre los datos con los que fue entrenado.

Su relevancia es limitada fuera del ámbito educativo o de experimentación con arquitecturas desde cero: el repositorio pesa 0,2 GB, tiene 178 descargas y 0 likes, y fue entrenado sobre un fichero `sample.txt` de 10 líneas durante 500 pasos. No hay información sobre licencia ni idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (2 capas, 128 de dimensión, 4 cabezas de atención) |
| Parámetros totales | 13.270.016 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens |
| Tipos de cuantización | no disponible (pesos en safetensors y checkpoint PyTorch nativo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch nativo (`latest.pt`) |

## Arquitectura y entrenamiento

Cogitron-LLM sigue una arquitectura transformer decoder-only de tipo GPT con solo 2 capas, dimensión de modelo de 128 y 4 cabezas de atención. La ventana de contexto es de 64 tokens, lo que limita drásticamente cualquier tarea que requiera memoria a medio plazo. El modelo se entrenó desde cero con el framework Cogitron, que según el autor cubre las fases de ingesta, preentrenamiento, RSI (recursive self-improvement) y crecimiento autónomo de arquitectura.

Los datos de entrenamiento consisten en un único fichero `data/raw/sample.txt` de 10 líneas, y el checkpoint publicado corresponde al paso 500. Las métricas reportadas son una pérdida de validación de 0,001587 y una pérdida de entrenamiento de 0,004781, valores compatibles con un sobreajuste severo a un corpus mínimo. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva básica mediante `AutoModelForCausalLM` de Transformers.
- Extracción de características (el tag `feature-extraction` aparece en los metadatos del Hub).
- Compatibilidad con el pipeline `text-generation` de Transformers.
- Uso mediante código remoto (`trust_remote_code=True`) con `configuration_cogitron.py` y `modeling_cogitron.py`.
- Carga nativa con el paquete `cogitron` (`GPTModel` desde `cogitron.model.gpt`) usando `latest.pt`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles; el entrenamiento se realizó sobre un fichero de 10 líneas sin especificación de idioma.

## Casos de uso

- Docencia y aprendizaje sobre transformers: el modelo es lo bastante pequeño (13,27 M de parámetros) para inspeccionar pesos, configuración y código de modelado sin necesidad de GPU, lo que permite estudiar cómo se implementa un GPT desde cero.
- Validación de pipelines de entrenamiento propios: sirve como referencia mínima para comprobar que un flujo de ingesta, tokenización y entrenamiento con Cogitron produce checkpoints cargables en Transformers.
- Pruebas unitarias de integración con Transformers: al incluir `config.json`, `configuration_cogitron.py`, `modeling_cogitron.py` y `generation_config.json`, es útil para verificar que un entorno con `trust_remote_code=True` carga correctamente modelos con código remoto.
- Experimentos de crecimiento de arquitectura: el pipeline Cogitron menciona crecimiento autónomo de arquitectura y RSI; este checkpoint puede servir como punto de partida para reproducir esas fases en un entorno controlado.
- Demostraciones educativas de sobreajuste: las pérdidas de entrenamiento (0,004781) y validación (0,001587) sobre un fichero de 10 líneas ilustran de forma clara el fenómeno de memorización.
- Benchmark de infraestructura ligera: con 0,2 GB de repositorio y 13,27 M de parámetros, se puede usar para medir latencia de carga y generación en CPU en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (13,27 M de parámetros en fp32 ocupan aproximadamente 53 MB de pesos, más overhead de activaciones y contexto de 64 tokens).
- GPU recomendadas: cualquier GPU consumer sirve; no se requiere A100, H100 ni RTX 4090. Funciona en CPU sin problema.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, carga nativa con el paquete `cogitron` y `latest.pt`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera una latencia muy baja en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cogitron-LLM | 13.270.016 | 64 tokens | no disponible | Hugging Face (`teddyoas/Cogitron-LLM`) | Checkpoint de investigación entrenado sobre 10 líneas |
| GPT-2 small | 124 M | 1.024 tokens | MIT (según publicación original) | Hugging Face | Modelo de referencia de tamaño pequeño, ampliamente evaluado |
| DistilGPT-2 | 82 M | 1.024 tokens | MIT (según publicación original) | Hugging Face | Versión destilada de GPT-2, orientada a inferencia ligera |
| TinyStories-1M | ~1 M | 512 tokens | no disponible | Hugging Face | Modelo educativo entrenado sobre corpus sintético de cuentos |

La comparativa es orientativa: Cogitron-LLM es entre uno y dos órdenes de magnitud menor que GPT-2 small y DistilGPT-2, y su contexto de 64 tokens es muy inferior al de cualquiera de las alternativas. No hay benchmarks publicados que permitan comparar rendimiento de forma objetiva.

## Limitaciones y advertencias

- Entrenado sobre un fichero `sample.txt` de 10 líneas: el modelo memoriza ese corpus y no generaliza a texto arbitrario.
- Contexto de solo 64 tokens: inutilizable para conversaciones multi-turno, documentos largos o cualquier tarea que requiera memoria extendida.
- Pérdidas de entrenamiento y validación muy bajas (0,004781 y 0,001587) indican sobreajuste severo; no deben interpretarse como calidad del modelo.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Idiomas soportados no disponibles: no hay garantía de comportamiento en castellano ni en ningún otro idioma.
- Requiere `trust_remote_code=True` para cargarse en Transformers, lo que implica ejecutar código del repositorio; conviene revisar `configuration_cogitron.py` y `modeling_cogitron.py` antes de usarlo en producción.
- El propio autor lo declara explícitamente como checkpoint de investigación, no como asistente de propósito general.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales.
- Riesgo de alucinación: no evaluado; con un corpus de entrenamiento tan reducido, cualquier salida fuera del dominio memorizado es impredecible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/teddyoas/Cogitron-LLM
- Repositorio del framework Cogitron: https://github.com/Njap-png/Cogitron-LLM
