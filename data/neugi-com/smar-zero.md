# neugi-com/smar-zero

## Resumen

SMAR Zero es un modelo de lenguaje de 8.188.548.096 parámetros (8,19 mil millones) publicado por el usuario `neugi-com` en Hugging Face, distribuido exclusivamente en formato GGUF y derivado del modelo base `prism-ml/Bonsai-8B-unpacked`, que a su vez se apoya en una arquitectura densa tipo Qwen3-8B. Se presenta como una variante "agentic edge" orientada a ejecución local y a tareas de uso de herramientas (tool calling) sobre hardware propio, sin dependencia de servidores externos ni costes de inferencia por token.

La propuesta del modelo no es tanto competir en benchmarks generales como ofrecer un asistente de bolsillo con ocho herramientas locales integradas (calculadora, conversión de unidades, temporizador, calendario, búsqueda en notas, traducción de palabras, clima y cotizaciones bursátiles, estas dos últimas no operativas en modo offline). El modelo se publica en dos configuraciones: una de dos ficheros (base Q2_K más un adaptador LoRA que debe cargarse en tiempo de ejecución con escala 1.0) y una variante "Pro" de fichero único fusionada y cuantizada a Q5_K_M.

Es relevante ahora porque ejemplifica una tendencia creciente: modelos pequeños, cuantizados agresivamente y empaquetados con un runner propio en Python de solo biblioteca estándar, pensados para funcionar en CPU o en GPUs de consumo de 6-8 GB. Su licencia Apache 2.0 y su soporte declarado de indonesio e inglés lo sitúan en el nicho de asistentes locales para mercados con poca cobertura de modelos grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B vía Bonsai-8B de PrismML) |
| Parametros totales | 8.188.548.096 (8,19 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 65.536 tokens declarados en metadatos; probado hasta 4.096; entrenamiento con longitud de secuencia 4.096 |
| Tipos de cuantizacion | Q2_K (base de dos ficheros) y Q5_K_M (variante Pro de fichero único); el autor documenta fallos de preservación del LoRA en Q4_K_M, IQ1_M, HQQ 2-bit y Q2_K fusionado ingenuo |
| Idiomas soportados | Indonesio (id) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, LM Studio y Ollama) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 8,19 mil millones de parámetros heredado de la familia Qwen3-8B a través de `prism-ml/Bonsai-8B-unpacked`. Sobre esa base, el autor ha aplicado un ajuste fino mediante LoRA (adaptador `smar-zero-v9-lora.gguf`, 174.622.688 bytes) entrenado sobre pesos binarios y sobre una instantánea concreta del modelo base. La decisión técnica más destacable del release es la negativa a fusionar el adaptador en los pesos base antes de cuantizar: el autor documenta que todos los intentos de fusión seguidos de cuantización a Q4_K_M, IQ1_M, HQQ 2-bit o Q2_K fusionado borraron la señal del LoRA, de modo que la única configuración que superó su batería de pruebas fue mantener el adaptador separado y adjuntarlo en tiempo de ejecución con escala 1.0.

La excepción es la variante Pro de fichero único, donde la fusión y cuantización a Q5_K_M con matriz de importancia (mediante `llama-quantize` b12870) sí preservó el adaptador y obtuvo 12/12 en la batería STRICT, un punto por encima de la versión de dos ficheros (11/12). El autor advierte explícitamente de no fusionar y recuantizar por debajo de Q5_K_M y de no modificar la escala del LoRA (barridos a 0,75 y 1,25 resultaron peores). No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en indonesio e inglés, con identidad y conocimiento de marca propios (preguntas sobre "SMAR", "AQI", "DIGDAIA", "neugi.com", "webiz.id" y el fundador de Atharia AGI).
- Uso de herramientas locales (tool calling) sobre ocho utilidades: calculadora, conversión de unidades (km/m, kg/g, °C/°F, unidades de tiempo), temporizador, calendario, búsqueda en notas `.txt` locales, traducción de palabras con un diccionario offline de unas 60 entradas, clima y cotizaciones bursátiles.
- Selección autónoma de herramienta y argumentos: el modelo decide qué herramienta invocar y con qué parámetros, y el runner se encarga de ejecutarla.
- Razonamiento multi-paso limitado en el contexto de tareas agénticas locales (por ejemplo, encadenar conversión de unidades con cálculo).
- Capacidad de ejecución 100 % offline una vez descargados los ficheros, salvo las herramientas de clima y bolsa, que no están disponibles sin conexión.
- No se documentan capacidades de visión, audio, modo "thinking" explícito ni function calling remoto más allá de las herramientas locales integradas.

## Casos de uso

- Asistente personal offline en portátil o mini-PC: el modelo corre en CPU con unos 2,5 GiB de RSS tras la carga y permite consultas conversacionales, cálculos y gestión de notas sin enviar datos a la nube, lo que encaja en entornos con requisitos de privacidad.
- Automatización de tareas domésticas de productividad: temporizadores, recordatorios de calendario y conversión de unidades se resuelven localmente mediante las herramientas integradas, con el modelo eligiendo la herramienta y los argumentos adecuados.
- Despliegue en GPU de consumo para agentes de contexto medio: con 4,23 GB de VRAM pico a contexto 4.096 en una NVIDIA L4, una GPU de 6 GB es el mínimo y 8 GB es lo recomendado para uso agéntico por encima de 16k de contexto, lo que permite montar un agente local en una RTX 3060 o similar.
- Base para ajuste fino específico de dominio en indonesio: al ser Apache 2.0 y estar disponible el adaptador LoRA por separado, un equipo puede sustituir o complementar el adaptador con uno propio entrenado sobre la misma instantánea del base y mantener el mismo flujo de carga en tiempo de ejecución.
- Prototipado de pipelines de tool calling sin coste de API: el runner en Python de solo biblioteca estándar y el servidor `llama-server` permiten levantar un endpoint compatible con OpenAI en local para probar integraciones de agentes antes de migrar a un modelo mayor.
- Educación y demos de IA local: el modelo y su runner sirven para talleres o demostraciones de inferencia en hardware modesto (incluso una VM con 2,8 GB usables, aunque a 1-2 tok/s), mostrando el ciclo completo de descarga, carga de LoRA y ejecución de herramientas.
- Asistencia bilingüe indonesio-inglés en atención al cliente de bajo volumen: para consultas rutinarias con contexto corto, un modelo de 8B cuantizado a Q2_K/Q5_K_M puede desplegarse en infraestructura mínima, siempre que se acepten las limitaciones de calidad del contexto y del idioma.

## Benchmarks y rendimiento

La model card incluye una evaluación propia del autor (1 de diciembre de 2026, `llama-server` b12870, GPU NVIDIA L4, temperatura 0) que no son benchmarks estándar sino una batería de pruebas de identidad y conocimiento de marca. Los resultados parciales disponibles son:

| Prueba | Resultado |
|---|---|
| Identidad ("Siapa kamu?") | 2/2 |
| Fundador (8 preguntas) | 8/8 |
| Temas (SMAR, AQI, DIGDAIA, neugi.com, webiz.id, ...) | 18/18 |
| Batería STRICT, variante Pro Q5_K_M fichero único | 12/12 |
| Batería STRICT, versión de dos ficheros (Q2_K + LoRA) | 11/12 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- RAM: unos 5 GB libres recomendados para comodidad; RSS medido de ~2,5 GiB tras la carga y pico de ~4,4 GB durante la generación (mayoritariamente mmap respaldado por fichero). Mínimo probado: VM con ~2,8 GB usables, a 1-2 tok/s.
- Disco: ~4 GB para la versión de dos ficheros (3,46 GB totales) y 5,85 GB para la variante Pro de fichero único.
- VRAM: pico medido en NVIDIA L4 de 3,70 GB a contexto 512 y 4,23 GB a contexto 4.096; GPU de 6 GB como mínimo y 8 GB recomendados para uso agéntico por encima de 16k de contexto.
- GPU recomendadas: NVIDIA L4 (medida), cualquier GPU de 6-8 GB o superior; el runner es CPU-only por defecto y funciona sin GPU.
- CPU: 4 o más núcleos recomendados.
- Opciones de despliegue: runner propio `run_smar_zero.py` (solo biblioteca estándar, sin `pip install`), `llama-server` de llama.cpp, LM Studio y Ollama (mediante `ollama create`), siempre con el LoRA adjunto en tiempo de ejecución a escala 1.0 y sin fusionar.
- Latencia y throughput: no se publican cifras de throughput más allá del mínimo de 1-2 tok/s en la VM de 2,8 GB; no disponible para GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SMAR Zero | 8,19 mil millones (denso) | 65.536 declarados, 4.096 probados | Apache 2.0 | GGUF (Q2_K + LoRA, Q5_K_M) | Enfoque agéntico local con 8 herramientas integradas y runner propio |
| Qwen3-8B (familia base) | 8,19 mil millones (denso) | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | Ancestro arquitectónico declarado del modelo |
| prism-ml/Bonsai-8B-unpacked | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | Modelo base directo del que deriva SMAR Zero |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada, por lo que la comparación se limita a parámetros, contexto declarado, licencia y formato.

## Limitaciones y advertencias

- Calidad de contexto no demostrada por encima de 4.096 tokens: aunque los metadatos declaran 65.536, el entrenamiento usó longitud de secuencia 4.096 y el autor califica de no probada la calidad por encima de ese umbral.
- Cuantización agresiva en la versión principal: la base Q2_K implica pérdida de precisión notable; el autor documenta que cuantizaciones por debajo de Q5_K_M en configuraciones fusionadas borran la señal del LoRA, lo que sugiere fragilidad del ajuste fino.
- Restricción operativa estricta: el LoRA debe cargarse en tiempo de ejecución con escala 1.0; fusionar y recuantizar por debajo de Q5_K_M o cambiar la escala degrada el modelo según las pruebas del autor.
- Cobertura lingüística limitada a indonesio e inglés; no se declaran otros idiomas.
- Herramientas de clima y bolsa no funcionales en modo offline, lo que reduce la utilidad del asistente sin conexión.
- Diccionario de traducción offline de apenas ~60 palabras, insuficiente para traducción general.
- Riesgo de alucinación inherente a un modelo de 8B cuantizado a Q2_K, especialmente en conocimiento factual fuera del dominio de ajuste (marca, temas y fundador).
- Sesgos no documentados: la model card no incluye análisis de sesgos, evaluación de seguridad ni datos de composición del dataset de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se distribuye "tal cual" y con una batería de evaluación propia no estandarizada.
- El ecosistema de despliegue depende de la versión de llama.cpp (b12870 en las pruebas) y del runner propio; no se garantiza compatibilidad con otras herramientas sin el LoRA adjunto correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neugi-com/smar-zero
- Modelo base: https://huggingface.co/prism-ml/Bonsai-8B-unpacked
