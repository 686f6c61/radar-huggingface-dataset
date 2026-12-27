# verycoololiver/Tot-360M-Family

## Resumen

Tot-360M Family es una familia de modelos de lenguaje de tipo Transformer decoder-only de 345.359.296 parametros (314.639.296 sin embeddings) entrenados desde cero, es decir, desde inicializacion aleatoria, por Oliver en OB Studio. El proyecto se financio de forma comunitaria y el entrenamiento se llevo a cabo en instancias Kaggle Cloud TPU v5e-8 de 8 nucleos y en dos GPU NVIDIA Tesla T4, con varios checkpoints intermedios publicados a lo largo de distintas ejecuciones.

El modelo resuelve el problema de ejecutar generacion de texto completamente offline en hardware muy limitado: con 241 MiB en cuantizacion Q4_K_M y 351 MiB en Q8_0, se ejecuta en moviles Android e iOS (PocketPal AI, ChatterUI), en Raspberry Pi 4 y 5 de 4 GB y 8 GB, y en portatiles sin GPU dedicada. Frente a derivados fine-tuned de Qwen o Llama, emplea su propio tokenizer BPE byte-level de 32.000 tokens y exporta a un layout GGUF compatible con Qwen3, de modo que funciona con `llama.cpp` estandar, LM Studio y PocketPal AI sin parches de C++.

Su relevancia actual reside en ser un ejemplo verificable de entrenamiento completo desde cero, con curva de perdida y registro de ejecuciones publicados, en un contexto donde casi todos los modelos pequenos populares son adaptaciones de bases existentes. La ventana de contexto es de 4.096 tokens (ampliada desde 1.024 en la ejecucion 4) y el modelo cubre ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (layout de tensores GGUF compatible con Qwen3) |
| Parametros totales | 345.359.296 (con embeddings de entrada/salida atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (ampliada desde 1.024 en la ejecucion 4) |
| Tipos de cuantizacion | Q4_K_M, Q8_0, F16 |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no indicado en la informacion disponible) |

Detalles arquitectonicos adicionales: 32 capas, `d_model` de 960, `d_ff` de 2.560 con MLP SwiGLU, 15 cabezas de consulta y 5 de clave/valor (GQA 3:1, `head_dim` de 64, QK-Norm), codificacion posicional RoPE con `theta` de 10.000,0, normalizacion RMSNorm con `eps` de 1e-6 y vocabulario de 32.000 tokens con BPE byte-level. Los parametros sin embeddings son 314.639.296.

## Arquitectura y entrenamiento

Tot-360M es un Transformer decoder-only convencional con atencion de grupo (GQA) de razon 3:1, QK-Norm, SwiGLU y RMSNorm, con embeddings de entrada y salida atados. No incorpora mecanismos de estado recursivo ni mezcla de expertos. La ventana de contexto partio de 1.024 tokens en las tres primeras ejecuciones y se amplio a 4.096 en la ejecucion 4 mediante una fase adicional de entrenamiento.

El registro de ejecuciones publicado es el siguiente:

| Checkpoint | Pasos | Tokens acumulados | Contexto | Perdida |
|---|---|---|---|---|
| Run 1 (Batch 1) | 439 a 24.785 | 405.680.880 | 1.024 | 4.74 a 2.73 |
| Run 2 (Batch 2) | 24.785 a 56.058 | 917.557.344 | 1.024 | 3.18 a 2.81 |
| Run 3 (Batch 3) | 56.058 a 87.395 | 1.430.481.360 | 1.024 | 2.61 a 2.03 |
| Run 3 parte 2 (Irish-360M) | 87.395 a 95.816 | 1.568.316.288 | 1.024 | 2.20 a 2.00 |
| Run 4 (ampliacion a 4K) | 95.816 a 101.591 | 1.662.910.788 | 4.096 | 1.39 a 1.24 |
| Run 5 (4K base) | 101.591 a 109.958 | 1.799.962.248 | 4.096 | 1.38 a 1.14 |
| SFT v2 (post-entrenado, EN + codigo) | 109.958 a 113.958 | 1.865.482.248 | 4.096 | 2.64 a 1.14 (enmascarada) |
| Run 7 (b7 base, EN + KO + codigo) | no disponible | 2.839.000.000 | 4.096 | 18,50 de perplejidad combinada |

El dataset de preentrenamiento no se detalla en la informacion disponible (composicion, proporciones por idioma y fuente no indicadas). Hay una fase de post-entrenamiento supervisado (SFT v2) orientada a ingles y codigo, pero no consta el uso de RLHF ni DPO. La innovacion tecnica principal no es arquitectonica, sino de proceso y portabilidad: entrenamiento integral desde cero con registro publico de cada ejecucion y exportacion directa a un layout GGUF compatible con Qwen3, lo que evita dependencias de kernels o parches propietarios.

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano.
- Generacion de codigo, con un checkpoint especifico post-entrenado en ingles y codigo (SFT v2).
- Razonamiento y conversacion multi-turno dentro de una ventana de 4.096 tokens.
- Ejecucion completamente offline en dispositivos de borde.
- Compatibilidad directa con `llama.cpp`, LM Studio, PocketPal AI (Android e iOS) y ChatterUI.
- Soporte de tool calling, function calling, modo thinking o razonamiento multi-paso: no disponible en la informacion publicada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente conversacional offline en movil: el modelo cabe en menos de 420 MB de RAM en PocketPal AI o ChatterUI, por lo que puede gestionar conversaciones multi-turno en ingles o coreano sin conexion y con la ventana de 4.096 tokens como limite de historial.
- Automatizacion en Raspberry Pi 4 o 5: con 241 MiB en Q4_K_M, se puede integrar como demonio local que resume notas, clasifica texto o responde consultas sobre ficheros sin dependencia de la nube; el autor publica una demo en navegador ejecutada sobre un Pi 4 de 4 GB.
- Generacion y autocompletado de codigo en portatil sin GPU: el checkpoint SFT v2 esta entrenado en ingles y codigo, de modo que puede servir como asistente de autocompletado o generador de funciones cortas en editores locales.
- Prototipado e investigacion de modelos pequenos: al estar entrenado desde cero con curva de perdida y ejecuciones documentadas, sirve como referencia reproducible para estudiar tokenizadores propios (BPE byte-level de 32.000 tokens) y ampliacion de contexto de 1.024 a 4.096.
- Filtrado y clasificacion de texto en el borde: clasificacion de tickets, etiquetado de resenas o deteccion de idioma en flujos de ingesta donde el coste de una llamada a API es inaceptable y el volumen es alto.
- Base para fine-tuning ligero: la licencia Apache-2.0 y el tamano de 345M permiten ajustar el modelo en una unica GPU consumer para tareas de dominio cerrado (soporte tecnico, generacion de plantillas) sin las restricciones de licencia de bases derivadas de terceros.
- Juguete educativo de LLM: permite mostrar en una sola maquina todo el ciclo de pretraining, SFT y despliegue GGUF con modelos de 345M publicados paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos cuantitativos de evaluacion son las perdidas por ejecucion indicadas en la tabla de entrenamiento y una perplejidad combinada de 18,50 para el checkpoint Run 7 (`b7`), documentada en un informe de evaluacion enlazado desde el repositorio.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 241 MiB de pesos en Q4_K_M, 351 MiB en Q8_0 y entorno a 660 MiB en F16 (sin contar el overhead de contexto). El autor indica ejecucion por debajo de 420 MB de RAM total en moviles con PocketPal AI o ChatterUI.
- GPU recomendadas: no se requiere GPU. El entrenamiento se realizo en Kaggle Cloud TPU v5e-8 y en dos NVIDIA Tesla T4, pero no se publican requisitos de GPU para inferencia.
- GPU consumer: cabe en cualquier GPU consumer actual por tamano de pesos; no hay datos de despliegue GPU especificos.
- Dispositivos de borde compatibles declarados: Android e iOS, Raspberry Pi 4 y 5 (4 GB y 8 GB), portatiles Windows, macOS y Linux sin GPU dedicada.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, con descarga directa via `-hf` o `-hff`), LM Studio, PocketPal AI, ChatterUI y servidores compatibles con la API de endpoints GGUF. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponible; el autor no publica mediciones de tokens por segundo en la informacion proporcionada.

Ejemplo de arranque indicado en la model card: `llama-cli -hf verycoololiver/Tot-360M-Family:Q4_K_M -c 4096 -n 64 -st -p "Write a Python function that adds two numbers."`, donde la etiqueta `:Q4_K_M` apunta al fichero `Tot-360M-SFT-v2-Q4_K_M.gguf` y los alias con guion bajo son ficheros identicos byte a byte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tot-360M (SFT v2 / Run 7) | 345M (314M sin embeddings) | 4.096 | en, ko | Apache-2.0 | GGUF en Hugging Face, `llama.cpp`, LM Studio, PocketPal |
| Llama 3.2 1B | 1B | no disponible en esta ficha | multilingue | Llama 3.2 Community License | amplia |
| Qwen2.5 0.5B | 0,5B | no disponible en esta ficha | multilingue | Apache-2.0 | amplia |
| SmolLM2 360M | 360M | no disponible en esta ficha | en (principalmente) | Apache-2.0 | amplia |

Los tres modelos alternativos se incluyen como referencia de categoria por tamano aproximado; los datos de contexto y rendimiento de esas alternativas no se han verificado en la informacion proporcionada y por tanto no se presentan como comparativa cuantitativa de calidad. La diferencia diferencial de Tot-360M frente a ellos es el entrenamiento desde inicializacion aleatoria con tokenizador propio y un registro publico de ejecuciones, asi como una orientacion declarada al despliegue offline en dispositivos de borde con muy baja huella de memoria.

## Limitaciones y advertencias

- Capacidad linguistica limitada: solo ingles y coreano, con calidad no evaluada en benchmarks; no hay datos de espanol ni de otros idiomas.
- Riesgo de alucinacion alto: con 345M de parametros y unos 2.839 millones de tokens vistos en el checkpoint mas avanzado, la cobertura factual es muy reducida frente a modelos de 7B o superiores.
- Ventana de contexto efectiva limitada: aunque el modelo esta configurado a 4.096 tokens, no se publican mediciones de rendimiento en el extremo de la ventana.
- Ausencia de benchmarks estandar: no hay resultados de MMLU, HumanEval ni GSM8K, por lo que no se puede verificar su calidad frente a alternativas.
- Dataset de entrenamiento no documentado: la composicion, fuentes y proporciones idiomaticas del corpus no aparecen en la informacion disponible, lo que impide evaluar sesgos y riesgos de contaminacion.
- Sin fases de alineacion RLHF/DPO documentadas: el post-entrenamiento se limita a SFT, por lo que caben salidas no alineadas.
- Licencia Apache-2.0: permite uso comercial y derivados, con las obligaciones habituales de atribucion y aviso; no constan clausulas adicionales en la informacion disponible.
- Compatibilidad: la model card exige usar el layout GGUF compatible con Qwen3 y las versiones recientes de `llama.cpp`; la compatibilidad con otros motores no se ha verificado.
- Modelo comunitario de un solo autor: no hay garantia de mantenimiento ni de soporte a largo plazo, y la model card publica solo parcialmente (el contenido disponible aparece truncado en el README).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/verycoololiver/Tot-360M-Family
- Sitio del proyecto (OB Studio): https://obstudio.org/
- Catalogo de modelos del autor: https://obstudio.org/models/
- Demo en navegador sobre Raspberry Pi 4: https://obstudio.org/tot-360m/demo/
- Especificacion tecnica completa y curva de perdida: https://obstudio.org/tot-360m/
- Tot Desktop AI Companion (Windows): https://obstudio.org/tools/tot/
- Drift, navegador con enfoque de privacidad: https://obstudio.org/tools/drift/
- Checkpoints Run 3 parte 2 (Irish-360M): https://huggingface.co/verycoololiver/Tot-360M-Family/tree/main/run3_part2_1568m
- Checkpoints Run 4 (instruct 4K): https://huggingface.co/verycoololiver/Tot-360M-Family/tree/main/run4_instruct_4k
- Informe de evaluacion de Run 7: https://huggingface.co/verycoololiver/Tot-360M-Family/blob/main/run7_2839m/eval_report.md
- Peso Q4_K_M de SFT v2: https://huggingface.co/verycoololiver/Tot-360M-Family/resolve/main/Tot-360M-SFT-v2-Q4_K_M.gguf
- Peso Q8_0 de SFT v2: https://huggingface.co/verycoololiver/Tot-360M-Family/resolve/main/Tot-360M-SFT-v2-Q8_0.gguf
- Peso F16 de SFT v2: https://huggingface.co/verycoololiver/Tot-360M-Family/resolve/main/Tot-360M-SFT-v2-F16.gguf
- Peso Q4_K_M de Run 7: https://huggingface.co/verycoololiver/Tot-360M-Family/resolve/main/run7_2839m/tot_360m_b7_q4_k_m.gguf
- Peso Q8_0 de Run 7: https://huggingface.co/verycoololiver/Tot-360M-Family/resolve/main/run7_2839m/tot_360m_b7_q8_0.gguf
- Peso F16 de Run 7: https://huggingface.co/verycoololiver/Tot-360M-Family/resolve/main/run7_2839m/tot_360m_b7_f16.gguf
- Discusion sobre nomenclatura de ficheros: https://huggingface.co/verycoololiver/Tot-360M-Family/discussions/1
