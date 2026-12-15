# openbmb/MiniCPM5-15B-A2.5B-Base

## Resumen

MiniCPM5-15B-A2.5B-Base es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por OpenBMB, perteneciente a la serie MiniCPM5. Con 15.000 millones de parametros totales y aproximadamente 2.500 millones activos por token, esta disenado especificamente para agentes que se ejecutan en dispositivos locales (telefonos y ordenadores personales), manteniendo los datos privados del usuario en el propio dispositivo.

El modelo destaca por su densidad de capacidad: segun la model card, supera en rendimiento global a Qwen3.6-35B-A3B con menos de la mitad de parametros totales, y ocupa el primer puesto entre modelos de menos de 20B en el indice AA-Index. Incorpora entrenamiento nativo de prefetch-routing (LES 1.0) para acelerar la inferencia en hardware limitado, alcanzando 52 tokens/s en un iPhone 18 Pro Max sin restricciones de memoria y 30 tokens/s con unos 3 GB de uso de memoria.

Se distribuye bajo licencia Apache 2.0, con soporte para ingles y chino, y esta orientado a tareas de generacion de texto, razonamiento matematico de nivel olimpiada, programacion, tool calling y contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (minicpm5_moe) |
| Parametros totales | 15B (segun nombre del modelo) |
| Parametros activos | ~2.5B (segun nombre del modelo) |
| Longitud de contexto | no disponible (etiquetado como long-context) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B-Base emplea una arquitectura de transformer con capas de mezcla de expertos dispersa (MoE), con 15B de parametros totales y aproximadamente 2.5B activos por token. La model card menciona que construye sobre LES 1.0 e introduce entrenamiento nativo de prefetch-routing, una tecnica que mejora la precision de prediccion de expertos a precargar en un 11% de media, reduciendo la latencia en inferencia local.

El entrenamiento utiliza un conjunto de datos propio de OpenBMB que incluye Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de datasets especificos de SFT y RL sugiere fases de ajuste supervisado y aprendizaje por refuerzo, aunque la model card no detalla el numero de tokens ni la composicion exacta del dataset. El modelo es la variante "Base" de la serie, por lo que no se especifica un proceso de alineacion conversacional completo en la informacion disponible.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento matematico de alto nivel: certificacion oficial de medalla de oro en la Olimpiada China de Matematicas (CMO 2026) con 123/126 puntos, y puntuacion de 32 en autoevaluacion de la Olimpiada Internacional de Matematicas (IMO 2026), por encima del corte de medalla de oro (29).
- Capacidades de programacion y agentes de codigo, con compatibilidad declarada con harnesses como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Soporte de tool calling / function calling (etiquetado explicitamente).
- Soporte de agentes y razonamiento multi-paso (etiquetado como agent y SFT-Agent).
- Contexto largo (etiquetado como long-context).
- Optimizado para inferencia en dispositivo (on-device / edge-ai) con prefetch-routing de expertos.
- Capacidades conversacionales (etiqueta conversational).

## Casos de uso

- Asistente de codigo en local: el modelo puede integrarse en editores o harnesses de agentes (Codex, Claude Code) para autocompletar, refactorizar y depurar codigo sin enviar el codigo fuente a la nube, gracias a su soporte de tool calling y su enfoque on-device.
- Agente personal en telefono o PC: con 2.5B parametros activos y unos 3 GB de memoria en inferencia, puede ejecutar tareas multi-paso (busqueda, resumen, gestion de archivos) localmente, manteniendo los datos privados en el dispositivo.
- Tutoria matematica: su rendimiento de nivel medalla de oro en CMO/IMO lo hace adecuado para resolver y explicar problemas de competicion, con potencial para asistencia educativa en matematicas avanzadas.
- Atencion al cliente multilingue (en/zh): puede gestionar conversaciones multi-turno en ingles y chino, aunque la longitud exacta de contexto no esta disponible.
- Procesamiento de documentos largos: la etiqueta long-context sugiere uso en resumen y extraccion de informacion sobre documentos extensos, aunque no se especifica la ventana exacta.
- Automatizacion de tareas de oficina con agentes: la compatibilidad con harnesses de agentes permite orquestar flujos de trabajo (correo, calendario, informes) en local.
- Prototipado rapido en edge AI: desarrolladores que necesitan un LLM competente en hardware consumer pueden desplegarlo sin GPU de datacenter.

## Benchmarks y rendimiento

La model card proporciona datos cualitativos y algunos cuantitativos, pero no una tabla completa de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Benchmark | Resultado | Notas |
|---|---|---|
| AA-Index | 11 (primer puesto en <20B) | Segun model card |
| CMO 2026 | 123/126 (medalla de oro oficial) | Participacion oficial en finales |
| IMO 2026 (autoevaluacion) | 32 | Corte de medalla de oro: 29 |
| Decodificacion en iPhone 18 Pro Max | 52 tokens/s (sin limite de memoria); 30 tokens/s (~3 GB) | Segun model card |
| Mejora de prediccion de prefetch de expertos | ~11% de media | Respecto a LES 1.0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El tamano del repositorio es de 30.0 GB (pesos en safetensors), lo que orienta el requisito de almacenamiento; la inferencia con cuantizacion podria reducirse, pero no se especifican tipos de cuantizacion.
- GPU recomendadas: no disponible. El modelo esta orientado a inferencia en dispositivo (telefonos y PCs), no a GPU de datacenter.
- Cabe en GPU consumer: si, segun el enfoque on-device; la model card cita ejecucion en iPhone 18 Pro Max con ~3 GB de memoria en modo optimizado.
- Opciones de despliegue: transformers (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 52 tokens/s en iPhone 18 Pro Max sin restricciones de memoria; 30 tokens/s con ~3 GB de memoria. No hay datos para GPU.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Base | 15B | ~2.5B | no disponible | Apache 2.0 | Primer puesto <20B en AA-Index (11) |
| Qwen3.6-35B-A3B | 35B | 3B | no disponible | no disponible | Superado por MiniCPM5 en capacidad global segun model card |
| Qwen3.5-35B-A3B | 35B | 3B | no disponible | no disponible | Incluido en radar comparativo de la model card |
| Gemma-4-26B-A4B-it | 26B | 4B | no disponible | no disponible | Incluido en radar comparativo |
| LFM2.5-24B-A2B | 24B | 2B | no disponible | no disponible | Incluido en radar comparativo |
| Nemotron-Lightning-30B-A3B | 30B | 3B | no disponible | no disponible | Incluido en radar comparativo |

Los datos de los modelos comparables provienen unicamente de la model card y del radar comparativo; no se dispone de especificaciones detalladas verificadas de esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos especificos en la model card.
- Riesgo de alucinacion: no se documenta explicitamente, pero al ser un modelo base (no una variante instruct/chat completamente alineada) el riesgo de generar contenido incorrecto o no verificado es relevante en produccion.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; no hay soporte declarado para espanol ni otros idiomas. La longitud exacta de contexto no esta disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (UltraData, Ultra-FineWeb) por si imponen restricciones adicionales.
- Caveats para produccion: es una variante "Base", por lo que puede requerir ajuste adicional (SFT/RLHF) para tareas conversacionales o de instrucciones; los datos de rendimiento en hardware de datacenter no estan disponibles; la cuantizacion soportada no se especifica.
- El recuento de parametros no esta verificado por la plataforma; no se deben inferir tamanos de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-Base
- Model card en chino: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-Base/blob/main/README-cn.md
- MiniCPM Tech Report (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- arXiv 2602.09003: https://arxiv.org/abs/2602.09003
- GitHub Repo: https://github.com/OpenBMB/MiniCPM
- MiniCPM Wiki (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
