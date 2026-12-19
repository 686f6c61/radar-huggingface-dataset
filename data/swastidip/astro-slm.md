# Swastidip/astro-slm

## Resumen

AstroSLM es un modelo de lenguaje especializado en astronomia, desarrollado por el equipo Star Warriors (autor del repositorio: Swastidip) para la competicion COSMOTHON 2026 en la categoria de small language model para astronomia. Se distribuye en formato GGUF y esta disenado para ejecutarse completamente en local, sin conexion a internet, tanto en portatiles como en telefonos Android.

El proyecto incluye dos variantes derivadas de la familia Qwen3.5: una version de 9B (5,8 GB en cuantizacion Q4_K_M) pensada para una aplicacion de chat de escritorio con acceso a una herramienta de calculo del cielo (Skyfield con tablas planetarias de la NASA JPL), y una version de 2B (1,3 GB en Q4_K_M) orientada a uso movil mediante PocketPal, sin calculadora del cielo.

El modelo resuelve el problema de responder preguntas de astronomia de forma fiable sin alucinar posiciones o fechas: cuando la aplicacion de escritorio detecta una pregunta sobre el cielo, delega el calculo en una herramienta externa en lugar de generar los datos. La version de 9B alcanza un 91,4 % en MMLU de astronomia (152 preguntas) frente al 90,1 % del Qwen3.5-9B base, y la version de 2B mejora del 57,2 % al 71,1 % tras el ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5); no se detalla la configuracion interna |
| Parametros totales | 1.881.825.088 (metadatos del Hub para la variante de 2B). La variante de 9B no reporta cifra exacta |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y PocketPal) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5 en dos tamanos (9B y 2B) y se ajusta mediante QLoRA de 4 bits con Unsloth sobre una GPU T4 gratuita de Kaggle, en aproximadamente 2,2 horas. El conjunto de entrenamiento ronda los 6.000 ejemplos: unos 2.100 articulos de Wikipedia sobre astronomia, fichas planetarias de la NASA, 129 notas de prensa de ESA/Webb, y pares pregunta-respuesta generados a partir de ese texto por un modelo mayor (Qwen3-235B via OpenRouter). Ademas, se incluyen unos 300 ejemplos que ensenan al modelo cuando y como invocar la calculadora del cielo.

La innovacion principal no esta en la arquitectura sino en el diseno del sistema: el modelo se integra con una herramienta externa de calculo astronomico (Skyfield con tablas planetarias de la NASA JPL) y una base de 34.000 localidades de GeoNames para obtener coordenadas exactas. La aplicacion etiqueta cada respuesta segun su origen (calculadora del cielo, conocimiento del modelo o Wikipedia si el interruptor de internet esta activo). El coste total de API para generar y evaluar los datos de entrenamiento fue de 1,52 dolares.

## Capacidades

- Generacion de texto en ingles con foco en astronomia.
- Razonamiento y respuesta a preguntas de conocimiento astronomico desde memoria (la version de 9B alcanza 91,4 % en MMLU de astronomia).
- Llamada a herramientas (tool calling): el modelo aprende a invocar la calculadora del cielo para preguntas sobre posiciones y visibilidad de astros.
- Razonamiento multi-paso limitado: el flujo de la aplicacion encadena la llamada a la herramienta con la explicacion de los resultados.
- Capacidad multilingue limitada al ingles.
- Modo "thinking" desactivable en PocketPal (la model card recomienda desactivarlo).
- Integracion con Wikipedia opcional (interruptor de internet, desactivado por defecto) para preguntas factuales.
- Sin capacidades de vision, audio ni generacion de codigo destacadas.

## Casos de uso

- Consultas sobre visibilidad de astros: la aplicacion de escritorio detecta preguntas como "es visible Saturno desde Mumbai esta noche a las 8" y delega el calculo en Skyfield, que devuelve posiciones reales; el modelo explica los numeros en lenguaje natural.
- Observacion astronomica amateur: el usuario pregunta que puede ver esa noche desde su ubicacion (el navegador aporta la geolocalizacion o se usa Kolkata por defecto) y obtiene una respuesta con datos calculados, no inventados.
- Educacion y divulgacion: preguntas conceptuales como "por que el cielo es azul" se responden desde el conocimiento del modelo, etiquetadas como "del entrenamiento del modelo", lo que permite distinguir hechos calculados de conocimiento memorizado.
- Asistente offline en portatil: la version de 9B (5,8 GB) funciona en un MacBook Air de 16 GB de RAM con llama.cpp, sin conexion, con velocidades de 11-18 tokens por segundo.
- Aplicacion movil de aprendizaje: la version de 2B (1,3 GB) se carga en PocketPal en Android (unos 13 tokens por segundo en un Realme P3 Ultra de 8 GB de RAM) para estudiar astronomia en movilidad.
- Verificacion factual con Wikipedia: con el interruptor de internet activado, el modelo consulta Wikipedia para preguntas factuales y cita el articulo utilizado, reduciendo el riesgo de alucinacion.
- Integracion en pipelines de agentes: el modelo puede servir como componente de tool calling en un sistema mayor que proporcione herramientas astronomicas propias.

## Benchmarks y rendimiento

| Test | Qwen3.5-9B sin entrenar | AstroSLM 9B |
|---|---|---|
| MMLU astronomia (152 preguntas) | 90,1 % | 91,4 % |
| Preguntas del cielo: calculadora rellenada correctamente (20) | 19/20 | 20/20 |
| Preguntas del cielo en la app: correctas / parciales / incorrectas (20) | — | 15 / 5 / 0 |

| Test | Qwen3.5-2B sin entrenar | AstroSLM 2B |
|---|---|---|
| MMLU astronomia | 57,2 % | 71,1 % |

No se han publicado resultados de otros benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para la version de 9B (Q4_K_M, 5,8 GB): se ejecuta en un MacBook Air de 16 GB de RAM; se recomienda al menos 8-10 GB de memoria unificada o VRAM.
- VRAM/RAM para la version de 2B (Q4_K_M, 1,3 GB): cabe en telefonos Android con 8 GB de RAM (probado en Realme P3 Ultra) y en cualquier GPU consumer moderna.
- GPU recomendadas: no se especifican; el entrenamiento se hizo en una T4 de Kaggle. Para inferencia, cualquier GPU consumer con suficiente memoria para el modelo cuantizado es valida.
- Cabe en GPU consumer: si, ambas variantes; la de 2B cabe incluso en telefonos.
- Opciones de despliegue: llama.cpp (llama-server) en escritorio, PocketPal en Android; la aplicacion incluye un servidor Python (app/serve.py) que conecta el modelo con la calculadora del cielo.
- Latencia y throughput: 11-18 tokens por segundo en MacBook Air M4; las respuestas sobre el cielo tardan unos 15 segundos porque primero se ejecuta la calculadora; 13 tokens por segundo en Realme P3 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento astronomia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AstroSLM 9B | ~9B (no confirmado) | No disponible | 91,4 % MMLU astronomia | Apache 2.0 | GGUF en Hugging Face |
| AstroSLM 2B | 1.881.825.088 | No disponible | 71,1 % MMLU astronomia | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-9B (base) | ~9B | No disponible | 90,1 % MMLU astronomia | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base) | ~2B | No disponible | 57,2 % MMLU astronomia | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos especializados en astronomia comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse con Wikipedia, fichas de la NASA y notas de ESA/Webb, el conocimiento esta sesgado hacia fuentes en ingles y hacia la astronomia divulgativa.
- Riesgo de alucinacion: la model card reconoce errores en fechas y conteos memorizados (por ejemplo, detalles de Chandrayaan-3 y Aditya-L1, el numero de lunas de Jupiter) y la repeticion de mitos (la Gran Muralla visible desde el espacio). La version de 2B no tiene calculadora del cielo y puede inventar posiciones o horas.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5 tiene su propia licencia que debe respetarse.
- Caveats para produccion: la version de 2B no incluye calculadora del cielo; la aplicacion de escritorio solo se ha probado en macOS (Apple Silicon, 16 GB de RAM) y Linux, no en Windows; el repositorio de codigo en GitHub aun no esta publicado ("link coming soon"); las respuestas sobre el cielo dependen de la herramienta externa y tardan unos 15 segundos; el modelo no debe usarse como fuente de datos astronomicos sin la calculadora.

## Enlaces

- Hugging Face: https://huggingface.co/Swastidip/astro-slm
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PocketPal: https://github.com/a-ghorbani/pocketpal-ai
- uv: https://docs.astral.sh/uv/
- Paper LoRA (arxiv:2106.09685): https://arxiv.org/abs/2106.09685
- Paper QLoRA (arxiv:2305.14314): https://arxiv.org/abs/2305.14314
