# ridloabelian/nusafin-qwen3-8b-gguf

## Resumen

NusaFin-8B v1.0 (GGUF) es la version cuantizada en formato GGUF del modelo NusaFin-8B v1.0, un ajuste fino mediante LoRA sobre Qwen/Qwen3-8B orientado a tareas financieras en indonesio, con enfasis en text-to-SQL y en el esquema SAK-EMKM (normativa contable indonesia para micro, pequenas y medianas empresas). El autor es ridloabelian y el modelo forma parte de la suite NusaStack v2.4 y del conjunto de evaluacion NusaBench 1.0, descritos en el informe tecnico arXiv:2612.31735.

El problema que resuelve es la generacion fiable de consultas SQL sobre esquemas de contabilidad indonesios, donde los modelos base tienden a producir respuestas inutiles o mezclar idiomas. Segun la model card, el ajuste eleva la precision verificable exacta en un conjunto no visto (n = 360) del 13,89 % al 63,06 %, la precision de ejecucion en SQLite (n = 60) del 0,00 % al 66,67 % y la pureza de las etiquetas think en indonesio del 0,00 % al 100 % respecto al modelo base.

La relevancia practica radica en que se distribuye como GGUF compatible con llama.cpp y Ollama, con un archivo merged cuantizado Q4_K_M de 4,68 GB y un adaptador LoRA F16 de 166,5 MB, lo que permite ejecutarlo en hardware de consumo y con una instalacion de una sola linea en Ollama. La licencia es Apache 2.0, igual que el modelo base Qwen3-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3-8B (pesos cuantizados GGUF derivados de un ajuste LoRA) |
| Parametros totales | 8B segun la denominacion del modelo base Qwen/Qwen3-8B (recuento del ID de Hugging Face sin verificar) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (archivo standalone merged) y F16 (adaptador LoRA) |
| Idiomas soportados | Indonesio (etiqueta "indonesian" en los tags); no se detalla el resto |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido con llama.cpp release b13097) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA sobre Qwen/Qwen3-8B, una arquitectura transformer densa de 8.000 millones de parametros, cuyos pesos adaptados se han fusionado en un unico archivo GGUF cuantizado en Q4_K_M. El adaptador LoRA original se distribuye tambien aparte en F16 (166,5 MB). La conversion a GGUF se realizo con la release b13097 de llama.cpp, lo que da compatibilidad directa con llama.cpp y Ollama.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Si se documenta el dominio de especializacion: tareas financieras y contables indonesias bajo el esquema SAK-EMKM, con enfasis en generacion de SQL sobre SQLite y en el mantenimiento de respuestas en indonesio con etiquetas think puras. El informe tecnico asociado (arXiv:2612.31735) se presenta como un suite "Zero-PyTorch" con benchmarks de fuga cero (NusaBench 1.0), pero el contenido del articulo no se incluye en la informacion proporcionada.

## Capacidades

- Generacion de texto en indonesio, con un ajuste orientado a dominio financiero y contable (SAK-EMKM).
- Text-to-SQL: generacion de consultas SQL ejecutables sobre bases de datos SQLite, evaluada con una precision de ejecucion del 66,67 % (n = 60).
- Razonamiento estructurado con etiquetas think: la model card reporta una pureza del 100 % de las etiquetas think en indonesio tras el ajuste.
- Soporte de ejecucion local mediante llama.cpp y Ollama (incluye Modelfile de Ollama).
- Dispersion de una sola linea en Ollama: `ollama run hf.co/ridloabelian/nusafin-qwen3-8b-gguf:Q4_K_M`.
- No se dispone de informacion sobre tool calling, function calling, uso como agente, capacidad multimodal, vision ni audio.

## Casos de uso

- Generacion de informes contables automaticos: el modelo puede traducir preguntas en indonesio sobre libros contables (esquema SAK-EMKM) a consultas SQL ejecutables sobre una base de datos SQLite, reduciendo el trabajo manual de consulta por parte de personal no tecnico.
- Asistentes para PYMEs indonesias: integracion en paneles de gestion financiera donde un usuario formula preguntas en lenguaje natural en indonesio y recibe resultados consultados directamente sobre la base de datos.
- Automatizacion de auditorias contables: generar consultas SQL de verificacion sobre partidas registradas para detectar inconsistencias, gracias a la precision de ejecucion de SQLite reportada (66,67 %).
- Chatbot de finanzas en indonesio: al mantener las etiquetas think limpias en indonesio (100 %), el modelo evita mezclar razonamiento en otro idioma, algo util en interfaces de atencion al usuario.
- Prototipado local sin GPU de gama alta: al estar en GGUF Q4_K_M (4,68 GB) y soportar Ollama, se puede desplegar en un portatil o en un servidor de gama media para pruebas y demos internas.
- Investigacion sobre ajuste LoRA en dominios de baja disponibilidad: el adaptador LoRA F16 (166,5 MB) se puede reaplicar sobre otros pesos base Qwen3-8B para experimentar con el metodo de fusión y cuantizacion.
- Despliegue offline en entornos con restricciones de conectividad: al ser un archivo GGUF autonomo y Apache 2.0, puede copiarse y ejecutarse localmente sin servicios en la nube.

## Benchmarks y rendimiento

La informacion proporcionada unicamente incluye los siguientes resultados del autor sobre conjuntos no vistos (unseen):

| Metrica | Modelo base | NusaFin-8B v1.0 | Conjunto |
|---|---|---|---|
| Overall Exact Verifiable Acc | 13,89 % | 63,06 % | n = 360 |
| SQLite Execution Acc | 0,00 % | 66,67 % | n = 60 |
| Pureza de etiquetas think en indonesio | 0,00 % | 100,00 % | no especificado |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) ni comparativas con modelos de referencia.

## Requisitos de hardware

- El archivo Q4_K_M pesa 4,68 GB, por lo que la VRAM estimada para inferencia depende de la longitud de contexto; orientativamente, entre 5 y 7 GB para ventanas de contexto moderadas (estimacion no aportada por la informacion).
- Compatible con GPU de consumo con >= 8 GB de VRAM (RTX 3060/4060/4090 y equivalentes) si se mantiene la longitud de contexto contenida; no se proporcionan cifras concretas de latencia ni throughput.
- Opciones de despliegue: llama.cpp (conversion realizada con su release b13097), Ollama (incluye Modelfile y comando de una linea) y, por extension del formato GGUF, cualquier runtime que lo soporte (por ejemplo, RPC o servidores de inferencia compatibles; no confirmado en la informacion).
- El adaptador LoRA F16 (166,5 MB) puede cargarse sobre los pesos base si se desea mantener el ajuste desacoplado, aunque la model card recomienda el archivo Q4_K_M merged.
- No se informa de requisitos de CPU, memoria RAM minima ni de resultados de rendimiento (tokens/s) en hardware concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaFin-8B v1.0 (GGUF) | 8B (segun modelo base) | no disponible | Finanzas indonesias / text-to-SQL SAK-EMKM | Apache 2.0 | GGUF en Hugging Face; Ollama |
| Qwen/Qwen3-8B | 8B | no disponible en la informacion | Generalista | Apache 2.0 | Hugging Face, ampliamente disponible |
| ridloabelian/nusafin-qwen3-8b-lora | 8B (LoRA) | no disponible | Finanzas indonesias | Apache 2.0 | Hugging Face (adaptador F16) |

No se identifican en la informacion modelos alternativos comparables especificos de text-to-SQL en indonesio; se incluyen Qwen3-8B como base de referencia y el adaptador LoRA del propio autor como variante relacionada.

## Limitaciones y advertencias

- El modelo esta especializado en un dominio concreto (contabilidad indonesia, SAK-EMKM) y su rendimiento en tareas generales fuera de ese dominio no se ha documentado.
- La precision de ejecucion SQL sobre SQLite es del 66,67 %, por lo que aproximadamente un tercio de las consultas puede fallar o ser incorrecta; requiere validacion en produccion.
- No se detallan sesgos conocidos ni comportamientos problematicos en la informacion disponible.
- La pureza de etiquetas think en indonesio (100 %) se reporta en un conjunto no especificado en tamano y composicion, por lo que la cifra puede no generalizar.
- La longitud de contexto no se especifica; no conviene asumir la del modelo base Qwen3-8B sin verificacion adicional.
- El recuento de parametros del ID de Hugging Face es sin verificar; no debe usarse como fuente para estimar VRAM o requisitos, mas alla del tamano del archivo GGUF Q4_K_M (4,68 GB).
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la del modelo base Qwen3-8B (tambien Apache 2.0) y no se ha documentado ningun termino adicional por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusafin-qwen3-8b-gguf
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador LoRA de origen: https://huggingface.co/ridloabelian/nusafin-qwen3-8b-lora
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.31735
- Perfil Google Scholar del autor: https://scholar.google.com/citations?user=wuQPeqoAAAAJ
- Perfil ORCID del autor: https://orcid.org/0009-0004-6302-5608
- Comando Ollama: `ollama run hf.co/ridloabelian/nusafin-qwen3-8b-gguf:Q4_K_M`
