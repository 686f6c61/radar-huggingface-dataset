# rikai-translate/Rikai-Japanese-English-Translation-3.3B-alpha

## Resumen

Rikai 3.3B alpha es un modelo de traducción bidireccional japonés-inglés desarrollado por rikai-translate, ajustado (finetune) sobre el modelo base cyberagent/CAT-Translate-3.3b. Con 3.355.609.600 parámetros, está diseñado para ejecutarse completamente offline en dispositivos locales, con variantes cuantizadas que van desde 1,9 GB (MLX 4-bit) hasta 6,7 GB (safetensors fp16). Su licencia MIT y su soporte para llama.cpp, MLX y transformers lo convierten en una opción interesante para despliegues en producción sin dependencia de APIs externas.

El modelo emplea una arquitectura prefix-lm (una variante de transformer causal con máscara de prefijo), lo que le permite procesar el texto fuente como prefijo y generar la traducción como continuación. Según la model card, en una prueba ciega de 500 líneas evaluada por un juez LLM (Claude Sonnet 5.5) obtuvo 73,4 sobre 100, empatando con CAT-Translate-7B con menos de la mitad de parámetros y superando a CAT-Translate-3.3B (71,6). Es relevante ahora porque demuestra que modelos de traducción de ~3B pueden igualar a alternativas de 7B en calidad percibida, manteniendo velocidades de decodificación de 61 tok/s en un M4 Pro con MLX 8-bit.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer prefix-lm (causal con máscara de prefijo) |
| Parámetros totales | 3.355.609.600 (3,3B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | fp16 (safetensors), MLX 8-bit affine (group size 64), MLX 4-bit affine (group size 64), GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF, MLX |
| Modelo base | cyberagent/CAT-Translate-3.3b |
| Tamaño del repo | 17,8 GB |
| Pipeline | translation |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura transformer con atención causal y una máscara de prefijo (prefix-lm), lo que permite tratar el texto fuente como un prefijo fijo y generar la traducción de forma autorregresiva. Esta configuración es habitual en modelos de traducción porque evita que el modelo "vea" la salida mientras procesa la entrada, manteniendo coherencia bidireccional. El modelo es un finetune de cyberagent/CAT-Translate-3.3b, un modelo de traducción japonés-inglés de CyberAgent.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que el modelo fue entrenado también con un juez LLM (Claude Sonnet 5.5), lo que sugiere algún tipo de optimización basada en preferencias o evaluación automática, aunque no se especifica el método exacto. Todos los datos de entrenamiento fueron cribados contra los conjuntos de evaluación mediante shingles de 12 caracteres para evitar contaminación. La decodificación utiliza una máscara de prefijo (prefix mask) específica del modelo.

## Capacidades

- Traducción bidireccional japonés a inglés e inglés a japonés.
- Generación de texto en modo conversacional (etiqueta `conversational` en los metadatos).
- Ejecución completamente offline en dispositivos locales.
- Compatibilidad con llama.cpp, MLX y transformers.
- Soporte para cuantización en 4 bits y 8 bits, con tamaños desde 1,9 GB.
- Decodificación con máscara de prefijo para mejorar la calidad de traducción.
- No se menciona soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción de documentación técnica japonés-inglés en pipelines de CI/CD: el modelo puede integrarse en un flujo automatizado que traduzca README, comentarios de código o documentación de API sin enviar datos a servicios externos, gracias a su licencia MIT y su ejecución local con llama.cpp o MLX.
- Atención al cliente bilingüe en tiempo real: con 61 tok/s en un M4 Pro (MLX 8-bit), el modelo puede gestionar conversaciones de soporte entre clientes japoneses y agentes anglófonos, traduciendo mensajes en ambos sentidos con baja latencia y sin conexión a internet.
- Traducción de contenido editorial y literario: la evaluación en dominios como WMT24++ (literario, social, noticias, discurso) y OpenMantra (páginas de manga) sugiere que el modelo maneja registros variados, adecuado para editoriales que necesiten pre-traducciones de artículos o capítulos.
- Subtitulado y localización de vídeo: el modelo puede traducir guiones y subtítulos en lotes, con la ventaja de que la cuantización 4-bit (2,1 GB) permite ejecutarlo en portátiles consumer mientras se procesan archivos de vídeo.
- Traducción médica y legal asistida: los conjuntos de evaluación incluyen EJMMT (médico) y court interpreting (interpretación judicial), por lo que el modelo es adecuado como primera pasada en entornos donde la confidencialidad impide usar APIs en la nube, siempre con revisión humana.
- Integración en aplicaciones móviles o de escritorio: las variantes MLX 4-bit (1,9 GB) y GGUF Q4_K_M (2,1 GB) caben en dispositivos con poca memoria, permitiendo traducción instantánea en apps de mensajería o navegadores sin depender de servidores.
- Evaluación comparativa de modelos de traducción: investigadores pueden usar el modelo como baseline reproducible con licencia MIT y pesos abiertos para comparar técnicas de cuantización o ajuste fino en tareas ja↔en.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan Rikai 3.3B alpha con modelos de la familia Rikai (1.4B, 0.8B) y CAT-Translate (0.8B, 1.4B, 3.3B-β, 3.3B, 7B). La evaluación principal es un "26-domain gate" de 1.550 ítems con referencias humanas en 26 conjuntos, más una prueba ciega de 500 líneas juzgada por Claude Sonnet 5.5.

| Métrica | Rikai 3.3B α | Rikai 1.4B | Rikai 0.8B | CAT-0.8B | CAT-1.4B | CAT-3.3B-β | CAT-3.3B | CAT-7B |
|---|---|---|---|---|---|---|---|---|
| 26-domain gate, CometKiwi ↑ | **0,8458** | 0,8425 | 0,8384 | 0,8304 | 0,8353 | 0,8420 | 0,8430 | 0,8430 |
| 26-domain gate, MetricX-24-QE error ↓ | **2,67** | 2,75 | 2,85 | 3,29 | 3,04 | 2,89 | 2,76 | 2,78 |
| 26-domain gate, MetricX-24 error ↓ | **3,00** | 3,16 | 3,34 | 3,83 | 3,51 | 3,31 | 3,14 | 3,14 |
| 26-domain gate, COMET-22 ↑ | **0,8671** | 0,8632 | 0,8568 | 0,8455 | 0,8513 | 0,8582 | 0,8616 | 0,8645 |
| 26-domain gate, BLEU (media) ↑ | **24,66** | 23,88 | 22,02 | 21,13 | 19,41 | 23,14 | 23,22 | 26,07 |
| 26-domain gate, chrF++ (media) ↑ | **39,48** | 38,33 | 36,88 | 35,62 | 35,31 | 38,06 | 38,31 | 40,17 |
| Blind 500, CometKiwi ↑ | **0,8063** | 0,8081 | 0,8020 | 0,7944 | 0,7992 | 0,8064 | 0,8046 | 0,8061 |
| Blind 500, MetricX-24-QE (1−err/25) ↑ | **0,8715** | 0,8684 | 0,8586 | 0,8391 | 0,8493 | 0,8562 | 0,8604 | 0,8663 |
| Blind 500 en→ja, MetricX-24-QE ↑ | **0,8482** | 0,8475 | 0,8436 | 0,8101 | 0,8279 | 0,8286 | 0,8428 | 0,8503 |
| LLM judge (Sonnet 5.5), 0–100 ↑ | **73,4** | 66,9 | 60,3 | 58,5 | 60,6 | 70,4 | 71,6 | 73,4 |
| LLM judge, traducciones con error crítico ↓ | **2,0%** | 3,8% | 6,2% | 7,4% | 7,8% | 3,2% | 2,0% | 1,4% |
| Velocidad de decodificación (M4 Pro, MLX 8-bit) ↑ | **61 tok/s** | 147 tok/s | 217 tok/s | 218 tok/s | 146 tok/s | 61 tok/s | 61 tok/s | 28 tok/s |

La model card afirma que Rikai 3.3B α supera a CAT-Translate-3.3B en todas las métricas automáticas a la misma velocidad de decodificación, y empata o supera a CAT-Translate-7B en muchas métricas con 2,2× su velocidad de decodificación. Los resultados por dominio están disponibles en el repositorio (`per_domain_results.md`).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,7 GB en fp16 (safetensors); 3,6 GB en MLX 8-bit o GGUF Q8_0; 1,9–2,1 GB en MLX 4-bit o GGUF Q4_K_M.
- GPU recomendadas: no se especifican GPU concretas en la información disponible. El modelo está optimizado para Apple Silicon mediante MLX (mediciones en M4 Pro) y para CPU/GPU vía llama.cpp.
- Cabe en GPU consumer: sí, en configuraciones cuantizadas (4-bit o 8-bit) cabe en GPUs con 4–8 GB de VRAM, como RTX 3060, RTX 4060 o superiores; en fp16 requiere al menos 8 GB.
- Opciones de despliegue: llama.cpp (GGUF), MLX (Apple Silicon), transformers (safetensors), text-generation-inference (etiqueta `text-generation-inference` en los metadatos), endpoints compatibles.
- Latencia y throughput estimados: 61 tok/s en M4 Pro con MLX 8-bit; no se proporcionan datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Calidad (LLM judge) | Velocidad (M4 Pro, 8-bit) | Disponibilidad |
|---|---|---|---|---|---|---|
| Rikai 3.3B α | 3,3B | No disponible | MIT | 73,4 | 61 tok/s | HF (safetensors, GGUF, MLX) |
| CAT-Translate-3.3B | 3,3B | No disponible | No disponible en la información | 71,6 | 61 tok/s | HF (modelo base) |
| CAT-Translate-7B | 7B | No disponible | No disponible en la información | 73,4 | 28 tok/s | HF |
| Rikai 1.4B | 1,4B | No disponible | MIT | 66,9 | 147 tok/s | HF (safetensors, GGUF, MLX) |

Rikai 3.3B α iguala a CAT-Translate-7B en la puntuación del juez LLM con menos de la mitad de parámetros, y supera a CAT-Translate-3.3B en todas las métricas automáticas. Frente a Rikai 1.4B, ofrece mejor calidad (73,4 vs 66,9) a costa de menor velocidad (61 vs 147 tok/s). La licencia MIT de Rikai es una ventaja frente a CAT, cuya licencia no se detalla en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado con datos de traducción, puede heredar sesgos de género, registro o dominio de los corpus utilizados.
- Riesgo de alucinación: como todo modelo generativo, puede producir traducciones inventadas o inexactas, especialmente en textos muy técnicos, ambiguos o fuera de los dominios evaluados (26 dominios cubiertos, pero no exhaustivos).
- Limitaciones de contexto o idioma: solo soporta japonés e inglés; la longitud de contexto no está documentada, lo que supone un riesgo para documentos largos sin truncado o segmentación previa.
- Restricciones de licencia: licencia MIT, permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base CAT-Translate-3.3b podría tener condiciones adicionales no detalladas en la información disponible.
- Caveats para producción: es una versión alpha; la model card no garantiza estabilidad de la API ni del formato de prompt. La evaluación con juez LLM (Claude Sonnet 5.5) introduce dependencia de un evaluador externo y no sustituye una evaluación humana. El 2,0% de traducciones con error crítico en la prueba ciega exige revisión humana en contextos sensibles (médico, legal). La velocidad de 61 tok/s es específica de M4 Pro con MLX 8-bit y no se extrapola a otras plataformas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rikai-translate/Rikai-Japanese-English-Translation-3.3B-alpha
- Repositorio alternativo (mismo modelo, otra ruta): https://huggingface.co/rikai-translate/rikai-jp-eng-Bench-265-3.3B-alpha
- Variante 1.4B: https://huggingface.co/rikai-translate/rikai-jp-eng-Bench-265-1.4B
- Variante 0.8B: https://huggingface.co/rikai-translate/rikai-jp-eng-Bench-265-0.8B
- Resultados por dominio: https://huggingface.co/rikai-translate/rikai-jp-eng-Bench-265-3.3B-alpha/blob/main/per_domain_results.md
- Modelo base: https://huggingface.co/cyberagent/CAT-Translate-3.3b
- Artículo arXiv referenciado en los tags: arxiv:2606.21413 (no se dispone de URL directa en la información proporcionada)
