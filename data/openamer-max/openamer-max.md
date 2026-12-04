# openamer-max/openamer-max

## Resumen

OpenAmer-Max v1.3 es un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct de Alibaba, desarrollado por Amer Sacirovic (Suiza) bajo el identificador openamer-max. El objetivo declarado es construir un asistente personal que funcione de forma local y completamente offline, sin dependencia de la nube ni de claves de API, empaquetado junto a una aplicacion de escritorio para Windows que integra 126 herramientas.

El modelo se distribuye unicamente en formato GGUF con cuantizacion Q4_K_M (4,4 GB), pensado para ejecutarse con Ollama en tarjetas graficas de 8 GB de VRAM. El ajuste se realizo mediante LoRA con rango 16 sobre 2.681 ejemplos propios, entrenando solo el 0,53 % de los parametros (40,4 millones de 7.656 millones) durante 4 epocas en una unica GPU T4.

Es relevante por su enfoque pragmatico: un desarrollador individual publica un modelo especializado en aleman y lenguas del espacio bosnio-croata-serbio (BCS), con un conjunto de evaluacion propio de 61 casos congelados y una declaracion explicita de debilidades. La licencia Apache 2.0 del modelo base facilita su reutilizacion comercial, aunque el autor reclama la titularidad del adaptador, los datos y el nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino con LoRA r=16 |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Parametros entrenables | 40.370.176 (0,53 %) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | Q4_K_M (unica fassung publicada; se retiraron fp16 safetensors y f16 GGUF) |
| Idiomas soportados | Aleman (de), bosnio (bs), croata (hr), serbio (sr), ingles (en) |
| Licencia | Apache 2.0 (base); adaptador, datos y nombre reclamados por el autor |
| Formato de pesos | GGUF (`openamer-max.q4.gguf`, 4,4 GB) |
| Tamano del repositorio | 56,6 GB |
| Descargas | 831 |
| Fecha de creacion | 2026-11-09 |
| Ultima actualizacion | 2026-11-28 |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7,6 mil millones de parametros con atencion por rotacion posicional (RoPE) y las innovaciones estandar de la familia Qwen2 (RMSNorm, SwiGLU, atencion con KV cache). Sobre el se aplico un ajuste fino supervisado con LoRA de rango 16, entrenando unicamente 40,4 millones de parametros (0,53 % del total) mediante 312 pasos y 4 epocas sobre 2.681 ejemplos propios.

El entrenamiento se ejecuto en una GPU NVIDIA T4 (entorno gratuito de Kaggle) durante 2 horas y 49 minutos, con un pico de VRAM de 10,24 GB. La perdida final fue de 0,516 en entrenamiento y 0,325 en evaluacion. No se documenta el uso de RLHF, DPO ni decodificacion especulativa; el autor indica que el ajuste es "gemischt und quantisiert" (mezclado y cuantizado) y que los pesos publicados son unicamente la version Q4_K_M. No se especifica la composicion exacta del dataset ni la longitud de contexto efectiva tras el ajuste.

## Capacidades

- Generacion de texto conversacional en aleman, bosnio, croata, serbio e ingles.
- Respuesta a preguntas factuales (el autor reporta 23/23 en su prueba de hechos P1).
- Generacion de texto largo (3/3 en la categoria `langtext` de su evaluacion).
- Capacidad de reconocer limites y no inventar (4/4 en la categoria `erfinden`, 3/3 en `ehrlich`).
- Formato de salida controlado (4/4 en `format`).
- Razonamiento multi-turno basico (2/2 en `mehrzug`).
- No soporta tool calling ni ejecucion de codigo de forma nativa; el autor delega estas funciones a la aplicacion agente, no al modelo.
- No dispone de vision, audio ni modo de razonamiento explicito (thinking mode) documentado.
- Capacidad multilingue limitada a los cinco idiomas declarados; el rendimiento en bosnio es solido en hechos pero debil en formulacion libre.

## Casos de uso

- Asistente personal offline en escritorio: el modelo se integra con la aplicacion OpenAmer (126 herramientas, control de navegador, entrada de voz) y funciona sin conexion ni API key, lo que lo hace adecuado para entornos con requisitos de privacidad o redes aisladas.
- Atencion al cliente en aleman o BCS: puede gestionar conversaciones multi-turno en estos idiomas sobre una GPU de 8 GB, con la salvedad de que las respuestas libres en bosnio requieren supervision.
- Generacion de documentacion y textos administrativos en aleman: el modelo obtiene 3/3 en la prueba de texto largo y 4/4 en formato, lo que lo hace util para redactar borradores estructurados.
- Clasificacion y extraccion de informacion factual: su buen resultado en la prueba de hechos (23/23) y su tendencia a no inventar (4/4) lo hacen apto para tareas de respuesta extractiva sobre documentos.
- Prototipado de asistentes conversacionales en hardware de consumo: al ocupar 4,4 GB en Q4_K_M, cabe en tarjetas de 8 GB y permite iterar rapidamente sin infraestructura cloud.
- Educacion y tutoria en idiomas BCS: puede responder preguntas factuales y mantener conversaciones multi-turno, aunque la calidad en formulacion libre en bosnio esta reconocida como debil por el autor.
- Despliegue en estaciones de trabajo con Ollama: el flujo documentado (`ollama create openamer-max -f Modelfile`) permite levantar el modelo en minutos sin Python ni registro.

## Benchmarks y rendimiento

El autor publica un conjunto de evaluacion propio de 61 casos congelados (nunca usados en entrenamiento), comparando v1.2 (3B) con v1.3 (7B):

| Prueba | v1.2 (3B) | v1.3 (7B) |
|---|---|---|
| P1 Hechos (23) | 21 | 23 |
| P2 Sondas (15) | 14 | 11 |
| P3 Vida cotidiana (23) | 19 | 22 |
| Total (61) | 54 (88,5 %) | 56 (91,8 %) |

Desglose por categoria en v1.3: `bosnisch` 3/3, `langtext` 3/3, `uebermass` 4/4, `fakt` 7/7, `erfinden` 4/4, `format` 4/4, `mehrzug` 2/2, `ehrlich` 3/3. Debilidades declaradas: `sprache` 0/2 (preguntas en bosnio respondidas parcialmente en aleman), `rechnen` 1/2 (error en un problema de texto: 90 km/h x 2,5 h respondido como "135") y `lang` 0/1 (se pidieron al menos cuatro frases y genero tres).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,7 GB en Q4_K_M; el autor indica que 8 GB de VRAM son suficientes.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 3070, RTX 4070, RTX 4090, A100, H100). El entrenamiento se realizo en una T4 con 10,24 GB de pico.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas. No cabe en un telefono segun el autor.
- Opciones de despliegue: Ollama (flujo documentado con Modelfile), llama.cpp (formato GGUF), y cualquier runtime compatible con GGUF. vLLM y TGI no estan documentados para esta fassung cuantizada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenAmer-Max v1.3 | 7,6 B (LoRA 0,53 %) | No disponible | Apache 2.0 (base) | GGUF Q4_K_M | Especializado en de/bs/hr/sr/en; evaluacion propia 56/61 |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 tokens (segun model card original de Qwen) | Apache 2.0 | Safetensors, GGUF | Modelo base; capacidades generales y tool calling nativo |
| Mistral-7B-Instruct | 7,2 B | 32.000 tokens | Apache 2.0 | Safetensors, GGUF | Alternativa generalista en la misma franja de tamano |
| Llama-3.1-8B-Instruct | 8,0 B | 128.000 tokens | Llama 3.1 Community License | Safetensors, GGUF | Mayor contexto; licencia con restricciones de uso comercial |

La comparativa con Qwen2.5-7B-Instruct es la mas directa: OpenAmer-Max es un ajuste del mismo con capacidades reducidas (sin tool calling nativo declarado) pero especializado en aleman y BCS. Frente a Mistral-7B y Llama-3.1-8B, ofrece menor contexto documentado y una evaluacion menos estandarizada, a cambio de un enfoque offline y un empaquetado con aplicacion de escritorio.

## Limitaciones y advertencias

- El autor reconoce que las preguntas en bosnio se responden parcialmente en aleman (0/2 en la prueba `sprache`), lo que limita su uso en produccion para ese idioma sin supervision.
- Error aritmetico documentado en problemas de texto (90 km/h x 2,5 h respondido como "135" en lugar de 225).
- Incumplimiento de instrucciones de longitud ("al menos cuatro frases" genero tres).
- No soporta tool calling ni ejecucion de codigo de forma nativa; estas funciones las asume la aplicacion agente, no el modelo.
- Solo se publica la cuantizacion Q4_K_M; no hay versiones fp16 ni safetensors, lo que impide reajustes o evaluaciones en precision completa.
- La longitud de contexto efectiva no esta documentada en la informacion proporcionada.
- Licencia: el modelo base es Apache 2.0, pero el autor reclama titularidad sobre el adaptador, los datos de entrenamiento y el nombre OpenAmer-Max; conviene verificar los terminos antes de un uso comercial del nombre o del adaptador.
- El conjunto de evaluacion es propio (61 casos) y no equivale a benchmarks estandarizados; los resultados no son comparables con MMLU, HumanEval o GSM8K.
- El repositorio ocupa 56,6 GB pese a publicar solo un archivo de 4,4 GB, lo que sugiere artefactos adicionales no documentados en la model card.
- Proyecto de un unico desarrollador, sin proceso de revision por pares ni gobernanza; la mantenibilidad a largo plazo es incierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openamer-max/openamer-max
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Descarga de la aplicacion OpenAmer para Windows: https://github.com/openamer/openamer/releases/download/v261127/OpenAmer-Setup-261127-win-x64.exe
- Repositorio del proyecto: https://github.com/openamer/openamer
- Grupo de soporte en Facebook: https://www.facebook.com/groups/1862788325147358/
- Donaciones via PayPal: https://www.paypal.com/qrcodes/p2pqrc/BVZD4HRJ9G6YG
- Contacto para patrocinio: openamer-max@proton.me
