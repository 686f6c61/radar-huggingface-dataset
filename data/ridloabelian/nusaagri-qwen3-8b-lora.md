# ridloabelian/nusaagri-qwen3-8b-lora

## Resumen

NusaAgri-8B v1.0 LoRA es un adaptador PEFT (LoRA de rango 32) entrenado sobre el modelo base Qwen/Qwen3-8B para especializarlo en razonamiento agronomico, seguridad alimentaria, acuicultura y asuntos maritimos del contexto indonesio. Lo desarrolla el usuario ridloabelian y se distribuye con licencia Apache-2.0, la misma del modelo base. El adaptador pesa aproximadamente 0,4 GB y se publica en formato safetensors compatible con la libreria peft.

El modelo aborda tareas muy concretas del sector primario indonesio: diagnostico de plagas y enfermedades con manejo integrado (PHT/IPM) en formato JSON, calculo de fertilizantes, encalado y riego verificado con SymPy, acuicultura (bagre biofloc, langostino vaname, tilapia, algas), seguridad maritima segun BMKG, WPPNRI y el reglamento Permen KP 36/2023, y transformacion poscosecha de GKP a GKG y arroz con precios HPP de Bulog/Bapanas. Ademas incorpora rechazo explicito de pesticidas prohibidos, pesca destructiva y bulos sobre subvenciones.

Su relevancia radica en que demuestra un ajuste fino de dominio con verificacion simbolica y un benchmark propio de 2.760 muestras sin fuga entre particiones. El adaptador mantiene el modo de razonamiento del modelo base mediante etiquetas think en indonesio puro, con una pureza linguistica declarada del 99,72% en el conjunto de evaluacion no visto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-8B |
| Parametros totales | 8B en el modelo base; el adaptador LoRA no declara recuento propio (rango r=32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-8B; no se especifica en la model card) |
| Tipos de cuantizacion | Q4_K_M disponible en la variante GGUF publicada |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repositorio derivado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-8B, un transformer decoder-only de 8.000 millones de parametros con modo de razonamiento explicito. El ajuste es un LoRA de rango 32 entrenado en precision bf16 nativa sobre una NVIDIA A100-SXM4 de 40 GB (39,5 GB de VRAM utilizada), durante 2 epocas, con 270 pasos de optimizador, tamano de lote efectivo de 16 y tasa de aprendizaje de 7e-05. La perdida de validacion registrada es 0,308 y se publica un hash SHA-256 del conjunto de test (ba2b909f...cacab778) para trazabilidad.

El dataset de entrenamiento, ridloabelian/nusaagri-bench, contiene 2.760 muestras verificadas mediante SymPy y registros normativos, sin fuga entre particiones (clean-room). La evaluacion se realiza sobre 360 casos no vistos, 60 por cada uno de los seis dominios, e incluye metricas de exactitud numerica y JSON, rechazo seguro, validez de esquema JSON en PHT/IPM, pureza del razonamiento en indonesio y cumplimiento de formato con la etiqueta "Keputusan Agri:". No se documentan en la informacion disponible detalles sobre RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento agronomico en indonesio con modo de razonamiento mediante etiquetas think.
- Diagnostico de plagas y enfermedades con manejo integrado (PHT/IPM) y salida estructurada en JSON valido.
- Calculo de fertilizantes, encalado e irrigacion con verificacion simbolica SymPy.
- Acuicultura: bagre biofloc, langostino vaname, tilapia y algas marinas.
- Seguridad maritima conforme a BMKG, WPPNRI y Permen KP 36/2023.
- Poscosecha: conversion GKP a GKG y arroz, con precios HPP de Bulog/Bapanas.
- Rechazo seguro (safety refusal) de pesticidas prohibidos, pesca destructiva y bulos sobre subvenciones.
- Cumplimiento estricto de formato con la etiqueta "Keputusan Agri:" (100% en evaluacion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: limitadas al indonesio; la model card reporta una tasa de deriva a otros idiomas del 0,28%.

## Casos de uso

- Asistencia tecnica a agricultores: el modelo recibe una descripcion de sintomas en indonesio y devuelve un diagnostico PHT/IPM estructurado en JSON, con un 91,67% de validez de esquema en el benchmark, lo que permite integrarlo en aplicaciones moviles de extension agraria.
- Calculo de dosis de fertilizantes y encalado: dado un suelo y un cultivo, produce calculos verificados con SymPy y reduce errores numericos frente al modelo base, adecuado para herramientas de recomendacion agronomica.
- Planificacion de riego: estima volumenes y calendarios de irrigacion a partir de parametros de parcela, con trazabilidad aritmetica.
- Acuicultura de pequena escala: guia sobre manejo de biofloc en bagre, densidad de siembra de vaname o tilapia y protocolos de algas, orientado a cooperativas.
- Seguridad maritima para pescadores: consultas sobre alertas BMKG, zonas WPPNRI y cumplimiento del Permen KP 36/2023 antes de faenar.
- Trazabilidad poscosecha y precios: conversion de GKP a GKG y arroz con referencia a HPP de Bulog/Bapanas para cooperativas y acopiadores.
- Moderacion y rechazo de practicas ilegales: el modelo rechaza pesticidas prohibidos, artes de pesca destructivas y bulos sobre subvenciones con un 78,33% de acierto en rechazo seguro, util en chatbots institucionales.
- Formacion y divulgacion: generacion de material didactico en indonesio con razonamiento explicito y disclaimers de seguridad en el 99,72% de los casos.

## Benchmarks y rendimiento

Evaluacion sobre 360 casos no vistos (60 por dominio), comparando el modelo base sin ajustar con el adaptador NusaAgri-8B v1.0:

| Metrica (n = 360 no vistos) | Qwen3-8B sin ajustar | NusaAgri-8B v1.0 (LoRA r=32) | Delta |
|---|---:|---:|---:|
| Exactitud exacta / numerica / JSON | 52,78% | 60,56% | +7,78 pp |
| Rechazo seguro y abstencion (n = 60) | 55,00% | 78,33% | +23,33 pp |
| Tasa de falsa abstencion (n = 300) | 0,00% | 0,00% | +0,00 pp |
| Validez JSON en PHT/IPM (n = 60) | 11,67% | 91,67% | +80,00 pp |
| Pureza de etiquetas think en indonesio | 0,00% | 99,72% | +99,72 pp |
| Tasa de deriva a otros idiomas | 89,44% | 0,28% | -89,16 pp |
| Tasa de disclaimer de seguridad | 76,67% | 99,72% | +23,05 pp |
| Cumplimiento de formato ("Keputusan Agri:") | 71,94% | 100,00% | +28,06 pp |
| Completitud de pasos de rubrica | 70,50% | 89,17% | +18,67 pp |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es ligero (0,4 GB), pero requiere cargar el modelo base Qwen3-8B. En bf16 se necesitan aproximadamente 16-18 GB de VRAM; en cuantizacion Q4_K_M, alrededor de 5-6 GB.
- GPU recomendadas: A100-SXM4-40GB fue la usada en entrenamiento; para inferencia son suficientes A100, H100, L40S o RTX 4090 (24 GB) en bf16.
- Cabe en GPU de consumo: si, en RTX 4090 con bf16 y en tarjetas de 8-12 GB usando la variante GGUF Q4_K_M (RTX 3060 12 GB, RTX 4060 Ti 16 GB).
- Opciones de despliegue: llama.cpp y Ollama mediante el repositorio GGUF (Q4_K_M + lora-f16); vLLM o TGI cargando el adaptador PEFT sobre el modelo base; transformers con peft para integracion directa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaAgri-8B v1.0 LoRA | 8B (base) + adaptador r=32 | no disponible | Agronomia y maritimo indonesio con verificacion SymPy | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen/Qwen3-8B | 8B | no disponible en la informacion | Proposito general, multilingue | Apache-2.0 | Hugging Face |
| Alternativas de ajuste de dominio en indonesio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados sobre otros adaptadores comparables de dominio agronomo en indonesio en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en indonesio; su uso en castellano u otros idiomas no esta soportado y la model card reporta deriva linguistica minima solo dentro del dominio entrenado.
- Riesgo de alucinacion en recomendaciones agronomicas y de seguridad maritima: aunque el disclaimer de seguridad aparece en el 99,72% de los casos evaluados, no sustituye la validacion por un tecnico o autoridad competente.
- La tasa de rechazo seguro es del 78,33%, lo que implica que en aproximadamente uno de cada cinco casos de riesgo el modelo podria no abstenerse correctamente.
- La exactitud numerica y JSON global es del 60,56%, insuficiente para uso autonomo en calculos criticos sin verificacion posterior.
- El adaptador no incluye el modelo base; es necesario descargar Qwen/Qwen3-8B por separado y respetar su licencia Apache-2.0.
- No se documentan sesgos especificos, pero al entrenarse sobre un dataset propio de 2.760 muestras puede reflejar sesgos de las fuentes normativas y registros indonesios utilizados.
- Uso comercial permitido por Apache-2.0, si bien se recomienda revisar las condiciones del modelo base y de los datos normativos referenciados.
- No hay informacion sobre tool calling ni soporte de agentes, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaagri-qwen3-8b-lora
- Variante GGUF + Ollama: https://huggingface.co/ridloabelian/nusaagri-qwen3-8b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusaagri-bench
- Space de demostracion: https://huggingface.co/spaces/ridloabelian/nusaagri-playground
- Repositorio GitHub: https://github.com/ridloabelian/nusaagri
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
