# openamer-max/openamer-max-vl-9b

## Resumen

OpenAmer-Max-VL-9B es un modelo instructivo multimodal (texto e imagen) de la familia Qwen3-VL-8B-Instruct, afinado por Amer Sacirovic (OpenAmer, Suiza) sobre el modelo base Qwen3-VL-8B-Instruct. Cuenta con 8.767.123.696 parametros totales (8,77 B, clase "9B"), repartidos en una torre de lenguaje de 8,19 B y un proyector de vision CLIP de 576 M, con una ventana de contexto nativa de 262.144 tokens (256 K, mrope intercalado).

El problema que aborda es el de disponer de un asistente local con vision y contexto muy largo, ajustado a las sesiones y memoria episodica de un agente personal denominado OpenAmer. El ajuste se realizo con QLoRA (NF4, r=16, alpha=32) solo sobre la torre de lenguaje, con 43.646.976 parametros entrenables (0,917 % del total) durante 3 epocas y tasa de aprendizaje 1e-4 con decodificacion coseno, a partir de 928 pares de datos.

Su relevancia actual radica en que se distribuye en formatos listos para ejecucion local (GGUF Q4_K_M y proyector multimodal GGUF) con definiciones de Ollama para 16 K y 256 K de contexto, lo que permite probarlo en GPU de consumo como una RTX 5060 Laptop de 8 GB con `num_ctx 16384`. La licencia heredada del modelo base es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Qwen3-VL (torre de lenguaje de 8,19 B + proyector de vision CLIP de 576 M), atencion con mrope intercalado |
| Parametros totales | 8.767.123.696 (8,77 B) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion proporcionada) |
| Longitud de contexto | 262.144 tokens (256 K) |
| Tipos de cuantizacion | Q4_K_M (pesos GGUF de 5,03 GB); Q8_0 para el proyector multimodal (752 MB); adaptador LoRA en `adapter/` (175 MB) |
| Idiomas soportados | No disponible (la model card solo aporta una prueba en aleman) |
| Licencia | Apache-2.0 (heredada de Qwen3-VL-8B-Instruct) |
| Formato de pesos | Safetensors (adaptador LoRA), GGUF (`OpenAmer-Max-VL-9B-Q4_K_M.gguf` y `mmproj-Qwen3VL-8B-Instruct-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct y conserva su arquitectura multimodal: una torre de lenguaje de 8,19 B parametros con 36 capas, 8 cabezas de atencion y dimension de cabeza de 128, mas un proyector de vision CLIP de 576 M que aporta la modalidad imagen. La ventana de contexto es de 262.144 posiciones (`max_position_embeddings = 262144`) con mrope intercalado. El afinado se hizo con QLoRA en precision NF4, rango 16 y alpha 32, unicamente sobre la torre de lenguaje, de modo que las columnas de vision del modelo base no se modifican y el proyector `mmproj` distribuido sigue siendo valido. El entrenamiento duro 3 epocas con tasa de aprendizaje 1e-4 y decodificacion coseno; la perdida final de entrenamiento esta en `train_meta.json`, no incluida en la informacion disponible.

Los datos de entrenamiento son 928 pares procedentes de tres fuentes: 443 muestras de sesiones `state.db` (turnos reales usuario/asistente de sesiones OpenAmer en produccion), 145 muestras de `a2a/openamer-brain.jsonl` (sesiones de cerebro recopiladas) y 365 muestras de `memory/world_model.jsonl` (memoria episodica con tipos log, fact, correction y prediction). La higiene de datos aplico `agent.redact.redact_sensitive_text` y un saneado adicional de credenciales (prefijos `thk_*`, `ghp_*`, `sk-*`, `hf_*`, `AIza*`, `xox*`, JWT, tokens de bot, PIN de 4 a 6 digitos y tokens opacos de 48 o mas caracteres); las muestras que mencionan credenciales se descartan por completo y, dado que las 1018 episodios contienen solo 318 respuestas distintas, cada respuesta se limita a 5 muestras para evitar sesgo de plantilla. No se menciona uso de RLHF ni DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional e instructiva en modo multimodal texto e imagen.
- Comprension de imagenes mediante el proyector de vision CLIP: la model card verifica una prueba con una captura de pantalla de escritorio real (pagina, encabezado y nombre correctos, contrastados con una lectura de vision independiente).
- Soporte de herramientas: `ollama show` declara las capacidades `tools`, `completion` y `vision`, lo que implica soporte de tool calling y function calling.
- Contexto de hasta 262.144 tokens para conversaciones largas y documentos extensos.
- Capacidades multilingues: no disponible; la unica prueba documentada es una respuesta de identidad en aleman (OpenAmer, Suiza, texto e imagenes, local).
- Capacidades de agente: el ajuste se realizo sobre sesiones reales de un agente y memoria episodica con correcciones y predicciones, aunque la model card no describe un modo de razonamiento explicito.

## Casos de uso

- Asistente personal local con memoria: el modelo se afinó con sesiones reales de OpenAmer y memoria episodica (365 muestras de `world_model.jsonl`), por lo que puede responder retomando hechos y correcciones previos dentro de una ventana de hasta 262.144 tokens.
- Analisis de capturas y documentos escaneados: con el proyector de vision CLIP puede extraer texto, encabezados y nombres de imagenes; la model card valida esta tarea sobre una captura de escritorio y se puede integrar en flujos de archivado documental.
- Agente con uso de herramientas en local: al declarar la capacidad `tools`, puede integrarse en pipelines donde el modelo decide llamadas a funciones (busqueda, ficheros, ejecucion de comandos) sin enviar datos a servicios externos.
- Procesamiento de corpus extensos con contexto de 256 K: en maquinas con RAM suficiente (uso de `Modelfile.256k`) sirve para resumir o consultar documentos de cientos de miles de tokens en una sola pasada, evitando fragmentacion y perdida de contexto entre trozos.
- Despliegue con Ollama en portatiles: con `Modelfile` y `num_ctx 16384` cabe en una GPU de 8 GB como la RTX 5060 Laptop, lo que lo hace adecuado para prototipos de asistente de escritorio sin infraestructura en la nube.
- Clasificacion y prediccion en memoria de agente: las muestras de tipo fact, correction y prediction permiten emplearlo para etiquetar entradas de un registro de memoria episodica (por ejemplo, distinguir correcciones de hechos nuevos).
- Base para ajustes posteriores: al distribuir el adaptador LoRA (r=16, 175 MB) sobre el modelo base, equipos con pocos recursos pueden continuar el ajuste sobre datos propios con QLoRA sin tocar la torre de vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye verificaciones cualitativas: `ollama show` (arquitectura `qwen3vl`, 8,2 B parametros, contexto 262144, capacidades `tools / completion / vision`, cuantizacion Q4_K_M), una prueba de vision sobre captura de escritorio y una prueba de texto de identidad en aleman.

## Requisitos de hardware

- VRAM para inferencia: los pesos Q4_K_M ocupan 5,03 GB y el proyector multimodal Q8_0 ocupa 752 MB; la cache KV es el factor limitante y depende del contexto.
- Cache KV documentada: 147.456 bytes por token (2 x 8 cabezas x 128 dimension x 2 bytes x 36 capas). A 16.384 tokens son 2,4 GB; a 32.768 tokens, 4,8 GB; a 262.144 tokens, 38,7 GB en f16 o aproximadamente 19 GB con cache q8_0.
- Configuracion practica verificada: `num_ctx 16384` en una RTX 5060 Laptop de 8 GB junto con los pesos Q4_K_M. Los 256 K estan pensados para maquinas con mucha RAM (`Modelfile.256k`).
- GPU recomendadas: no disponible en la informacion proporcionada; solo se documenta el caso de la RTX 5060 Laptop de 8 GB.
- Cabe en GPU de consumo: si, con cuantizacion Q4_K_M y contextos de 16 K en GPU de 8 GB. Contextos mayores exigen mas VRAM o volcar la cache a RAM.
- Opciones de despliegue: Ollama (definiciones `Modelfile` y `Modelfile.256k`) y llama.cpp (formato GGUF junto con `mmproj`). No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad | Benchmark |
|---|---|---|---|---|---|---|
| OpenAmer-Max-VL-9B | 8,77 B (8,19 B lenguaje + 0,58 B vision) | 262.144 tokens | Texto e imagen | Apache-2.0 | GGUF, LoRA, Ollama; 0 descargas, 0 likes | No disponible |
| Qwen3-VL-8B-Instruct (base) | 8 B clase | No disponible en la informacion proporcionada | Texto e imagen | Apache-2.0 | Modelo base original | No disponible |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base declarado en la model card; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de plantilla y de origen de datos: el ajuste se hizo unicamente con 928 muestras, de las que 318 respuestas distintas se repiten hasta 5 veces; el comportamiento esta muy ligado a las sesiones y memoria de un unico agente y a un contexto personal de OpenAmer (Suiza).
- Cobertura idiomatica no especificada: la model card no declara idiomas soportados y solo verifica una respuesta en aleman; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: no se publican evaluaciones de fidelidad ni de tasas de alucinacion; el modelo recibe imagenes mediante un proyector heredado del modelo base sin verificacion cuantitativa.
- Cualquier afinado solo en la torre de lenguaje deja intacta la torre de vision: no se mejora la calidad de lectura de imagenes respecto al modelo base, solo la parte textual.
- Contexto real frente a contexto nominal: aunque se anuncian 262.144 tokens, la cache KV (38,7 GB en f16) impide usarlo en GPU de consumo; en produccion conviene fijar `num_ctx` explicitamente (16384 por defecto en `Modelfile`).
- Licencia: Apache-2.0 heredada del modelo base, que permite uso comercial con las obligaciones habituales de atribucion y aviso; no se explicitan condiciones adicionales en la model card.
- Madurez del artefacto: el registro muestra 0 descargas y 0 likes, creado y actualizado el 2026-12-24; el pipeline no esta definido y la licencia no figura en los metadatos de Hugging Face (solo en la model card). El campo de recuento de parametros no esta verificado y sus cifras no deben usarse para inferir VRAM.
- Contiene rutas locales del autor en la model card (`C:\Users\amer7\omx-8b\base`) y la perdida final de entrenamiento no se incluye; la trazabilidad de la calidad es baja.

## Enlaces

- Hugging Face: https://huggingface.co/openamer-max/openamer-max-vl-9b
- Modelo base citado en la model card: Qwen3-VL-8B-Instruct (no se proporciona enlace en la informacion disponible)
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
