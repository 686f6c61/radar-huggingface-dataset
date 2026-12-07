# Supernova11c/Supernova-TinyArc-General

## Resumen

Supernova-TinyArc-General es un modelo de lenguaje de tipo base, decoder-only, desarrollado por Supernova11c (Supernova AI and Software Foundations) y publicado bajo licencia Apache 2.0. Se trata de un modelo experimental muy pequeno, con 9.506.048 parametros, concebido como ejercicio de investigacion y como punto de partida para experimentacion con arquitecturas tipo LLaMA a escala reducida. No es un asistente conversacional ni un modelo listo para produccion.

El modelo emplea una arquitectura Transformer estilo LLaMA con 6 capas, tamano oculto de 256, 8 cabezas de atencion, vocabulario de 16.000 tokens y una longitud de contexto de 512 tokens. Usa codificacion posicional rotatoria (RoPE). Deriva por fine-tuning del modelo Supernovallc/Supernova-tinyArc y se ha entrenado sobre el dataset ecreeth/cosmo_v2_filtered, con evaluacion adicional en TinyStories.

Su relevancia es fundamentalmente didactica: permite estudiar el comportamiento de un modelo de menos de 10 millones de parametros, reproducir el pipeline completo de entrenamiento e inferencia en hardware muy modesto y servir como banco de pruebas para tecnicas de tokenizacion, fine-tuning y evaluacion. El propio autor advierte de alucinaciones sustanciales en generacion cientifica y academica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo LLaMA |
| Parametros totales | 9.506.048 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch nativo) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt: best.pt, final.pt) |
| Tamano oculto | 256 |
| Capas Transformer | 6 |
| Cabezas de atencion | 8 |
| Vocabulario | 16.000 tokens |
| Codificacion posicional | RoPE |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer decoder-only de estilo LLaMA, con 6 capas, dimension oculta de 256 y 8 cabezas de atencion, lo que arroja 9.506.048 parametros. Emplea RoPE (Rotary Positional Embeddings) para la codificacion posicional y un vocabulario de 16.000 tokens. La ventana de contexto es de 512 tokens, muy limitada en comparacion con los estandares actuales.

El entrenamiento parte del modelo base Supernovallc/Supernova-tinyArc y se realiza un fine-tuning sobre el dataset ecreeth/cosmo_v2_filtered. La evaluacion reportada por el autor se realizo sobre Cosmopedia y TinyStories, con resultados mas prometedores en este ultimo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva basica en ingles.
- Generacion de historias cortas y simples (el propio autor destaca TinyStories como el caso con mejores resultados).
- Modelo base sin ajuste instruccional: no sigue instrucciones de forma fiable ni mantiene conversaciones coherentes.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles; no se declaran otros idiomas.
- No dispone de modo de razonamiento explicito (thinking mode), vision ni audio.

## Casos de uso

- Experimentacion academica con modelos de escala minima: permite reproducir el ciclo completo de entrenamiento e inferencia en una sola GPU de consumo, lo que lo hace util para cursos y talleres sobre fundamentos de LLM.
- Generacion de cuentos e historias cortas: segun el autor, es el escenario donde el modelo rinde mejor, por lo que puede emplearse para prototipar generadores de microficciones en ingles.
- Banco de pruebas de tokenizadores: con un vocabulario de 16.000 tokens y contexto de 512, sirve para comparar estrategias de tokenizacion y su efecto en la perplejidad.
- Fine-tuning de bajo coste: su tamano (0,2 GB de pesos) permite iterar rapidamente sobre datasets pequenos y validar pipelines de ajuste antes de escalar a modelos mayores.
- Estudio de alucinacion a pequena escala: el autor documenta alucinaciones en generacion cientifica, lo que lo convierte en un caso controlado para analizar este fenomeno.
- Educacion en arquitecturas LLaMA: su configuracion (6 capas, 256 de hidden size, RoPE) permite inspeccionar el codigo y los pesos para entender el funcionamiento interno de un transformer decoder-only.
- Pruebas de integracion en entornos PyTorch: al distribuirse como .pt, es adecuado para validar scripts de carga, inferencia y exportacion en pipelines propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo indica una evaluacion cualitativa sobre Cosmopedia y TinyStories, sin cifras de MMLU, HumanEval, GSM8K ni metricas comparables. La generacion cientifica y academica mostro, segun la model card, alucinaciones sustanciales e inconsistencias semanticas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (los pesos ocupan aproximadamente 0,04 GB en fp32); en la practica, cualquier GPU con 1-2 GB es suficiente.
- GPU recomendadas: cualquier GPU moderna, incluida una GTX 1650, RTX 3050 o superior; tambien funciona en CPU sin problemas.
- Cabe holgadamente en GPU de consumo: si, en practicamente cualquier tarjeta grafica de los ultimos diez anos, e incluso en Raspberry Pi.
- Opciones de despliegue: al distribuirse en formato PyTorch (.pt con config.json y tokenizer.json), requiere carga manual mediante transformers o codigo PyTorch propio; no se proporcionan pesos GGUF, por lo que llama.cpp u Ollama no estan soportados de forma directa sin conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por su tamano, la latencia sera muy baja en cualquier hardware moderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Supernova-TinyArc-General | 9,5 M | 512 | Apache 2.0 | Hugging Face (PyTorch) |
| TinyStories-1M (Ronen Eldan) | ~1 M | 512 | MIT | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2.048 | Apache 2.0 | Hugging Face, GGUF |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | Hugging Face, GGUF |

No se dispone de datos de rendimiento comparativo del modelo frente a estas alternativas; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Modelo experimental sin ajuste instruccional: no debe usarse como asistente conversacional.
- Alucinaciones sustanciales e inconsistencias semanticas en generacion cientifica y academica, segun el propio autor.
- Contexto muy limitado (512 tokens), insuficiente para documentos largos o conversaciones multi-turno.
- Solo soporta ingles; no se declaran capacidades en otros idiomas.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre un dataset filtrado de Cosmopedia, puede heredar sesgos de esa fuente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no es apto para produccion por su calidad y sus limitaciones.
- No se ofrecen pesos en formatos GGUF ni integraciones con vLLM, TGI o llama.cpp; el despliegue requiere codigo PyTorch propio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema practicamente inexistente, sin soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Supernova11c/Supernova-TinyArc-General
- Modelo base: https://huggingface.co/Supernovallc/Supernova-tinyArc
- Dataset de entrenamiento: https://huggingface.co/datasets/ecreeth/cosmo_v2_filtered
