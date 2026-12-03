# openbmb/MiniCPM5-15B-A2.5B

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) dispersa desarrollado por OpenBMB (ModelBest), perteneciente a la quinta generacion de la familia MiniCPM. Con 15.002.556.640 parametros totales y aproximadamente 2.500 millones de parametros activos por token, esta disenado especificamente para agentes que se ejecutan en dispositivo (on-device), es decir, en telefonos moviles y ordenadores personales sin depender de infraestructura en la nube.

El modelo aborda el problema de desplegar capacidades de agente y razonamiento de nivel frontier en hardware con recursos limitados. Segun la model card, alcanza 52 tokens/s en un iPhone 18 Pro Max sin restricciones de memoria y 30 tokens/s con unos 3 GB de consumo de memoria, gracias a una tecnica de prefetch-routing nativa que mejora la precision de prediccion de expertos en aproximadamente un 11% respecto a LES 1.0. Emplea pesos en formato safetensors y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en la relacion capacidad/tamano: el autor afirma que supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales, y que obtiene la primera posicion entre modelos de menos de 20B en el indice AA-Index con una puntuacion de 11. Ademas, declara un nivel de razonamiento matematico de medalla de oro en olimpiadas (certificacion oficial en CMO 2026 con 123/126 y 32 puntos en auto-evaluacion de IMO 2026, por encima del corte de oro de 29).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Experts (MoE) dispersa; tipo `minicpm5_moe` |
| Parametros totales | 15.002.556.640 (aprox. 15B) |
| Parametros activos | Aprox. 2.500 millones (2.5B) por token |
| Longitud de contexto | no disponible (etiquetado como `long-context`, sin cifra publicada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B es un transformer con capas de mezcla de expertos dispersa: de los aproximadamente 15B parametros totales, solo unos 2.5B se activan por token, lo que reduce el coste computacional de inferencia manteniendo una elevada capacidad de representacion. El modelo incorpora entrenamiento nativo de prefetch-routing, una innovacion orientada a la inferencia en dispositivo que predice que expertos se activaran en el siguiente paso para precargarlos en memoria, mejorando la precision de prediccion en torno a un 11% de media respecto a la version anterior (LES 1.0). Esta tecnica es la que permite alcanzar velocidades de decodificacion de 30-52 tokens/s en un telefono movil.

El entrenamiento se apoya en un conjunto de datasets propios de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3 (datos web), UltraData-Math y UltraData-Code (matematicas y codigo), y las fases de post-entrenamiento UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609, que indican instruccion supervisada orientada a agentes y aprendizaje por refuerzo. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion porcentual del dataset.

## Capacidades

- Generacion de texto conversacional y razonamiento general.
- Razonamiento matematico de nivel olimpiada (certificacion de oro en CMO 2026 y superacion del corte de oro en IMO 2026 segun auto-evaluacion).
- Generacion de codigo y capacidades de agente de programacion (coding-agent).
- Soporte de tool calling / function calling (etiqueta `tool-calling`).
- Capacidades de agente multi-paso y de trabajo general (work-agent).
- Compatibilidad con harnesses de agente como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Contexto largo (etiqueta `long-context`, sin cifra publicada).
- Capacidades multilingues limitadas a ingles y chino.
- Orientado a inferencia en dispositivo (edge-ai, on-device) con privacidad de datos local.

## Casos de uso

- **Agente de programacion en local**: el modelo puede integrarse en harnesses como Codex o Claude Code ejecutandose en el propio portatil, generando y modificando codigo sin enviar el repositorio a la nube, lo que preserva la confidencialidad del codigo fuente.
- **Asistente personal en telefono movil**: con 30 tokens/s y unos 3 GB de memoria en un iPhone, puede gestionar conversaciones multi-turno y llamadas a herramientas del sistema (calendario, mensajeria) manteniendo los datos privados en el dispositivo.
- **Atencion al cliente en el borde**: al desplegarse on-device o en servidores ligeros, gestiona dialogos multi-turno con contexto largo y tool calling para consultar sistemas internos sin exponer conversaciones a terceros.
- **Resolucion de problemas matematicos y tutoring**: su nivel de razonamiento matematico (oro en CMO 2026) lo hace adecuado para asistentes educativos que resuelven y explican problemas paso a paso.
- **Automatizacion de flujos de trabajo con agentes**: mediante su soporte de agentes multi-paso y function calling, puede orquestar tareas como reservas, consultas a APIs o procesamiento de documentos encadenando llamadas a herramientas.
- **Procesamiento de documentos largos en dispositivo**: con su ventana de contexto largo, puede resumir o extraer informacion de contratos, informes o historiales extensos sin salir del equipo del usuario.
- **Copiloto de desarrollo en entornos con restricciones de red**: en escenarios air-gapped o con conectividad limitada, ofrece asistencia de codigo y razonamiento sin dependencia de servicios externos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia / comparacion |
|---|---|---|
| AA-Index | 11 | Primero entre modelos de menos de 20B |
| CMO 2026 (final oficial) | 123 / 126 | Certificacion oficial de medalla de oro |
| IMO 2026 (auto-evaluacion) | 32 | Corte de oro: 29 |
| Capacidad global vs Qwen3.6-35B-A3B | Superior segun el autor | Con menos de la mitad de parametros totales |
| Velocidad de decodificacion (iPhone 18 Pro Max, sin limite de memoria) | 52 tokens/s | Inferencia on-device |
| Velocidad de decodificacion (iPhone 18 Pro Max, ~3 GB) | 30 tokens/s | Inferencia on-device |

No se han publicado en la informacion disponible resultados detallados de MMLU, HumanEval, GSM8K u otros benchmarks estandar con cifras numericas.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma oficial; con 15B parametros totales, en precision completa (BF16) requeriria del orden de 30 GB, mientras que una cuantizacion a 4 bits reduciria el peso a aproximadamente 8-9 GB (estimacion, no confirmada por el autor).
- **GPU recomendadas**: para inferencia en servidor, GPU con al menos 24-40 GB de VRAM (A100, H100, L40S); el modelo esta optimizado para ejecucion on-device.
- **Consumer GPU**: previsiblemente ejecutable en GPUs de consumo con 12-24 GB de VRAM (RTX 4090, RTX 4080) mediante cuantizacion, aunque no se confirma en la informacion disponible.
- **Dispositivos moviles**: validado en iPhone 18 Pro Max con unos 3 GB de memoria y 30 tokens/s.
- **Opciones de despliegue**: transformers (libreria oficial); vLLM, llama.cpp, Ollama o TGI no se mencionan explicitamente en la informacion disponible.
- **Latencia y throughput**: 52 tokens/s sin restriccion de memoria y 30 tokens/s con ~3 GB en iPhone 18 Pro Max; sin datos para GPU.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | ~15B | ~2.5B | no disponible | Apache 2.0 | Primero en AA-Index <20B; oro CMO 2026 |
| Qwen3.6-35B-A3B | ~35B | ~3B | no disponible | no disponible | Superado por MiniCPM5 segun el autor |
| Qwen3.5-35B-A3B | ~35B | ~3B | no disponible | no disponible | Incluido en el radar comparativo del autor |
| Gemma-4-26B-A4B-it | ~26B | ~4B | no disponible | no disponible | Incluido en el radar comparativo del autor |
| LFM2.5-24B-A2B | ~24B | ~2B | no disponible | no disponible | Incluido en el radar comparativo del autor |
| Nemotron-Lightning-30B-A3B | ~30B | ~3B | no disponible | no disponible | Incluido en el radar comparativo del autor |

Los datos de rendimiento comparativo proceden del radar de capacidades publicado por el autor; no se dispone de cifras numericas detalladas por benchmark para los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- **Idiomas**: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- **Riesgo de alucinacion**: como todo modelo generativo, puede producir informacion falsa o inventada, especialmente en dominios no cubiertos por sus datos de entrenamiento.
- **Sesgos**: no se documentan evaluaciones de sesgo en la informacion disponible; los datasets web (Ultra-FineWeb) pueden introducir sesgos.
- **Contexto**: aunque se etiqueta como `long-context`, no se publica la longitud exacta de la ventana, lo que dificulta planificar despliegues que dependan de ella.
- **Cuantizacion**: no se especifican los formatos de cuantizacion soportados ni su impacto en calidad.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento si se redistribuye el modelo.
- **Datos de benchmarks**: muchas cifras (AA-Index, IMO) proceden de auto-evaluacion o de la propia model card, por lo que deben tratarse con cautela hasta su verificacion independiente.
- **Madurez**: el modelo es reciente (creado en noviembre de 2026) y cuenta con pocas descargas (15) y likes (14), lo que limita la evidencia de la comunidad sobre su comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Model card en chino: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/blob/main/README-cn.md
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- MiniCPM Tech Report (arXiv): https://arxiv.org/pdf/2506.07900
- arXiv adicional: https://arxiv.org/abs/2602.09003
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
