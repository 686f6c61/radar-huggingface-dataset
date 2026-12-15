# openbmb/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por OpenBMB (ModelBest), perteneciente a la serie MiniCPM5 y disenado especificamente para agentes que se ejecutan en dispositivo (on-device), como telefonos y ordenadores personales. El modelo cuenta con 15.002.556.640 parametros totales en el Hub y, segun su nomenclatura, 2.500 millones de parametros activos por token, lo que permite una inferencia eficiente en hardware con memoria limitada manteniendo una densidad de capacidad alta.

Su relevancia actual radica en tres factores: es compatible con arneses de agentes como Codex, Claude Code, DeepSeek Harness y WorkBuddy; introduce entrenamiento nativo de prefetch-routing (LES 1.0) que mejora la precision de prediccion de expertos en torno a un 11% y permite alcanzar 30 tokens/s con unos 3 GB de memoria en un iPhone 18 Pro Max (52 tokens/s sin restricciones de memoria); y se posiciona como el mejor modelo por debajo de 20B en el indice AA-Index, con certificacion de medalla de oro en la Olimpiada China de Matematicas 2026 (123/126) y puntuacion 32 en autoevaluacion de la IMO 2026.

Esta ficha corresponde a la distribucion en formato GGUF del modelo, orientada a despliegue local con llama.cpp y derivados, con licencia Apache 2.0 y soporte para ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) disperso |
| Parametros totales | 15.002.556.640 |
| Parametros activos | 2.500 millones (segun nomenclatura A2.5B) |
| Longitud de contexto | no disponible (etiquetado como long-context) |
| Tipos de cuantizacion | GGUF (multiples niveles; no se detallan en la informacion disponible) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 55,1 GB) |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B emplea una arquitectura transformer con capas de mezcla de expertos dispersa, con 15.000 millones de parametros totales y 2.500 millones activos por token. La innovacion tecnica destacada es LES 1.0 combinado con entrenamiento nativo de prefetch-routing, una tecnica que predice que expertos se van a activar para precargarlos en memoria, mejorando la precision de prediccion en aproximadamente un 11% y habilitando inferencia eficiente en dispositivos con memoria restringida (unos 3 GB para 30 tokens/s en un iPhone 18 Pro Max).

El entrenamiento se ha realizado sobre un conjunto de datasets publicados por OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La nomenclatura de estos ultimos sugiere fases de ajuste supervisado (SFT) y aprendizaje por refuerzo (RL) orientadas a agentes. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni la composicion detallada de cada dataset. El modelo dispone de referencias a dos articulos de arXiv (2506.07900 y 2602.09003) que probablemente contienen los detalles tecnicos completos.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico de alto nivel: certificacion de medalla de oro en CMO 2026 (123/126) y puntuacion 32 en autoevaluacion de IMO 2026 (por encima del corte de oro de 29).
- Capacidades de codigo y agentes de programacion, compatible con arneses como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Soporte de tool calling / function calling (etiqueta explicita en el Hub).
- Razonamiento multi-paso y uso como agente generalista de trabajo.
- Contexto largo (etiquetado como long-context; longitud exacta no disponible).
- Optimizado para inferencia en dispositivo (on-device / edge AI) con bajo uso de memoria.
- Capacidad de prefetch-routing de expertos para acelerar la decodificacion en hardware limitado.

## Casos de uso

- Asistente personal en telefono o PC: el modelo puede ejecutarse localmente con unos 3 GB de memoria a 30 tokens/s, permitiendo conversaciones multi-turno sin enviar datos privados a la nube. Es adecuado por su diseno on-device y su licencia Apache 2.0.
- Agente de programacion integrado en IDE: compatible con Codex y Claude Code, puede resolver tareas de edicion de codigo y ejecucion de herramientas en local, manteniendo el codigo del usuario en su maquina.
- Automatizacion de flujos de trabajo con tool calling: el soporte explicito de function calling permite integrarlo en pipelines que invocan APIs, bases de datos o sistemas internos mediante agentes multi-paso.
- Tutoria matematica de nivel avanzado: su rendimiento de medalla de oro en CMO 2026 lo hace adecuado para asistencia en resolucion de problemas de competicion y explicacion paso a paso, con la cautela de verificar resultados.
- Procesamiento de documentos largos en chino e ingles: el etiquetado long-context permite resumir, extraer informacion y responder preguntas sobre documentos extensos en ambos idiomas.
- Despliegue en entornos con privacidad estricta (sanidad, legal, sector publico): al ejecutarse en local con Apache 2.0, evita el envio de datos sensibles a servicios externos y facilita el cumplimiento normativo.
- Prototipado rapido con GGUF: la disponibilidad de pesos GGUF permite probar el modelo en llama.cpp, Ollama o LM Studio en portatiles consumer sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

| Benchmark | MiniCPM5-15B-A2.5B | Notas |
|---|---|---|
| AA-Index | 11 (primer puesto <20B) | Segun model card |
| CMO 2026 (final oficial) | 123/126 (oro) | Certificacion oficial |
| IMO 2026 (autoevaluacion) | 32 (corte de oro: 29) | Autoevaluacion del autor |
| Comparativa global | Supera a Qwen3.6-35B-A3B en capacidad global | Segun model card |
| Velocidad iPhone 18 Pro Max | 52 tokens/s sin limite de memoria; 30 tokens/s con ~3 GB | Segun model card |
| Mejora prefetch-routing | ~11% de precision media | LES 1.0 |

No se han publicado en la informacion disponible resultados detallados de benchmarks estandar como MMLU, HumanEval o GSM8K. Los datos anteriores proceden de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el modelo reporta ~3 GB de memoria en iPhone 18 Pro Max para 30 tokens/s, lo que sugiere que las cuantizaciones GGUF de menor precision pueden caber en 4-8 GB de RAM/VRAM.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano (15B totales, 2,5B activos) es plausible su ejecucion en GPUs consumer, pero no hay datos oficiales.
- Cabe en GPU consumer: probablemente si en cuantizaciones GGUF bajas, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) por el formato GGUF; tambien transformers segun la libreria declarada. No se mencionan vLLM ni TGI.
- Latencia y throughput: 52 tokens/s en iPhone 18 Pro Max sin restriccion de memoria; 30 tokens/s con ~3 GB. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | 15B totales / 2,5B activos | no disponible (long-context) | AA-Index 11; oro CMO 2026 | Apache 2.0 | GGUF en HF |
| Qwen3.6-35B-A3B | 35B totales / 3B activos | no disponible | Inferior en capacidad global segun el autor | no disponible | no disponible |
| Qwen3.5-35B-A3B | 35B totales / 3B activos | no disponible | Comparado en radar de capacidades | no disponible | no disponible |
| Gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | Comparado en radar de capacidades | no disponible | no disponible |
| LFM2.5-24B-A2B | 24B totales / 2B activos | no disponible | Comparado en radar de capacidades | no disponible | no disponible |
| Nemotron-Lightning-30B-A3B | 30B totales / 3B activos | no disponible | Comparado en radar de capacidades | no disponible | no disponible |

Los modelos comparados aparecen en el radar de capacidades de la model card, pero no se proporcionan sus cifras detalladas en la informacion disponible. La comparativa se basa en afirmaciones del autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse principalmente en ingles y chino, es esperable un sesgo hacia esos idiomas.
- Riesgo de alucinacion: no se cuantifica; como todo LLM, puede generar contenido incorrecto, especialmente en tareas de codigo o matematicas sin verificacion.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; no hay soporte oficial de espanol. La longitud exacta de contexto no se detalla.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin copyleft, pero conviene revisar los terminos de los datasets de entrenamiento si se redistribuye el modelo.
- Caveats para produccion: los benchmarks (AA-Index, CMO, IMO) son afirmaciones del autor y no verificadas de forma independiente; el rendimiento real puede variar segun cuantizacion y hardware. El modelo esta orientado a on-device, por lo que su uso en servidores de alta concurrencia no esta documentado.
- El repo GGUF ocupa 55,1 GB, lo que implica multiples cuantizaciones; es necesario seleccionar el archivo adecuado al hardware.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- MiniCPM Tech Report (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- Articulo arXiv 2602.09003: https://arxiv.org/abs/2602.09003
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
