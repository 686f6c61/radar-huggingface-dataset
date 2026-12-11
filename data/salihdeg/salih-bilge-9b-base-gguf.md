# salihdeg/Salih-Bilge-9B-Base-GGUF

## Resumen

Salih-Bilge-9B-Base-GGUF es una cuantización en formato GGUF del modelo base BILGEM-AI/Bilge-9B-base, desarrollado originalmente por BILGEM-AI (el instituto de investigación informática del TÜBİTAK turco). El modelo original es un transformer decoder-only de 9.031.693.312 parámetros (aproximadamente 9B), orientado a generación de texto en turco e inglés, y esta versión GGUF la publica el usuario salihdeg empleando cuantización con matriz de importancia (imatrix) para preservar la calidad en precisiones reducidas.

La relevancia de esta ficha radica en que se trata de una de las pocas alternativas abiertas de tamaño medio (9B) con foco explícito en turco, un idioma habitualmente infrarrepresentado en los grandes modelos multilingües. El formato GGUF permite su despliegue en llama.cpp, Ollama y otros motores compatibles, lo que facilita la inferencia en hardware consumer.

No obstante, el repositorio presenta limitaciones prácticas importantes: tiene cero descargas y cero likes en el momento de la consulta, el acceso está restringido (gated) y la licencia es la específica bilge-community-1.0, que conviene revisar antes de cualquier uso comercial. Esta ficha describe la versión GGUF a partir de los metadatos disponibles del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3, segun tag del repo) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 |
| Formato de pesos | GGUF (repo de 34.0 GB); pesos originales en safetensors en el modelo base |
| Modelo base | BILGEM-AI/Bilge-9B-base |
| Acceso | Restringido (gated) en Hugging Face |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es un transformer decoder-only de aproximadamente 9B parámetros, con el tag `qwen3` en el repositorio, lo que sugiere que la arquitectura deriva de la familia Qwen3 (atención con posibles variantes como grouped-query attention, aunque el detalle exacto no está publicado en los metadatos). El modelo base fue entrenado por BILGEM-AI con especial énfasis en turco, complementado con inglés.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o instrucción (el sufijo "base" indica que se trata de un modelo preentrenado, no ajustado para seguir instrucciones). La cuantización GGUF publicada por salihdeg emplea imatrix, una técnica que calcula matrices de importancia a partir de datos de calibración para minimizar la pérdida de calidad en cuantizaciones de baja precisión (típicamente Q4_K_M, Q5_K_M o Q6_K, aunque los niveles exactos no se detallan en la información proporcionada).

## Capacidades

- Generación de texto en turco e inglés (modelo base, sin ajuste de instrucciones).
- Capacidad de continuación de texto y modelado de lenguaje general.
- Soporte multilingüe limitado a turco e inglés según los metadatos.
- No se ha confirmado soporte de tool calling ni function calling (modelo base sin ajuste).
- No se ha confirmado soporte de agentes ni razonamiento multi-paso explícito.
- No se ha confirmado modo thinking, visión ni audio.
- Compatible con endpoints de inferencia estándar (tag `endpoints_compatible`).
- No se dispone de confirmación sobre capacidades de código o matemáticas específicas.

## Casos de uso

- Fine-tuning para tareas en turco: al ser un modelo base de 9B con foco en turco, sirve como punto de partida para ajuste supervisado en clasificación, resumen o generación de texto específica del dominio (legal, sanitario, administración pública turca).
- Investigación lingüística del turco: permite estudiar el comportamiento de un modelo entrenado específicamente en este idioma y compararlo con modelos multilingües genéricos, gracias a su tamaño manejable.
- Generación de texto asistida en turco: continuación de documentos, redacción de borradores y paráfrasis en pipelines por lotes, usando llama.cpp u Ollama con los pesos GGUF.
- Despliegue en hardware consumer: la cuantización GGUF con imatrix permite ejecutar el modelo en GPU de gama alta para consumo (24 GB de VRAM) o incluso en CPU con suficiente RAM, algo inviable con los pesos en bf16.
- Evaluación comparativa de cuantizaciones: el uso de imatrix permite medir la degradación de perplejidad frente al modelo base en safetensors, útil para investigar técnicas de compresión.
- Base para modelos de instrucción comunitarios: la comunidad puede aplicar DPO o SFT sobre esta versión para crear asistentes conversacionales en turco, aprovechando la licencia comunitaria.
- Prototipado de traducción turco-inglés: aunque no está especializado en traducción, el modelo bilingüe puede servir como base para experimentos de traducción automática con ajuste posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización Q4_K_M, en torno a 5,5-6 GB; con Q8_0, en torno a 9,5-10 GB; en bf16 (pesos originales), aproximadamente 18 GB.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones altas sin offloading; RTX 3090 o RTX 4080 (16-24 GB) para Q5/Q6; A100 o H100 para despliegue en bf16 con throughput alto.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más usando cuantizaciones Q4 o inferiores; también en CPU con 16 GB de RAM o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; para los pesos originales, vLLM o TGI.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Salih-Bilge-9B-Base-GGUF | ~9B | no disponible | tr, en | bilge-community-1.0 | GGUF |
| Qwen2.5-7B | 7,6B | 32K (128K en variantes) | multilingüe (29+) | Apache 2.0 | safetensors, GGUF |
| Llama 3.1 8B | 8B | 128K | multilingüe (8) | Llama 3.1 Community | safetensors, GGUF |
| Gemma 2 9B | 9B | 8K | multilingüe | Gemma Terms | safetensors, GGUF |

La ventaja principal de Bilge-9B frente a estas alternativas es su especialización en turco; en cambio, Qwen2.5 y Llama 3.1 ofrecen contextos mucho mayores, licencias más permisivas y ecosistemas de herramientas más maduros. No se dispone de datos de rendimiento comparativo para Bilge-9B.

## Limitaciones y advertencias

- Es un modelo base: no está ajustado para seguir instrucciones, por lo que puede producir continuaciones incoherentes o repetitivas en uso conversacional directo.
- Riesgo de alucinación inherente a los modelos de lenguaje; sin datos de evaluación específicos.
- Sesgos potenciales derivados del corpus de entrenamiento turco, no documentados en la información disponible.
- Contexto máximo desconocido: no se puede garantizar el manejo de documentos largos.
- Licencia bilge-community-1.0: es una licencia "other", no estándar; es imprescindible revisar sus términos antes de cualquier uso comercial o redistribución.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la automatización de descargas.
- Repositorio con cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad sobre la calidad de esta cuantización concreta.
- Idiomas limitados a turco e inglés; no se debe esperar buen rendimiento en castellano.
- El tamaño del repo (34 GB) incluye presumiblemente múltiples niveles de cuantización, lo que complica la descarga selectiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/salihdeg/Salih-Bilge-9B-Base-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- BILGEM-AI (organización): https://huggingface.co/BILGEM-AI
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
