# openbmb/MiniCPM5-15B-A2.5B-GPTQ

## Resumen

MiniCPM5-15B-A2.5B-GPTQ es la version cuantizada a 4 bits (GPTQ) del modelo MiniCPM5-15B-A2.5B, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) dispersa desarrollado por OpenBMB (ModelBest) dentro de la familia MiniCPM5. Con 15.002.556.640 parametros totales y aproximadamente 2.500 millones de parametros activos por token, esta disenado especificamente para desplegarse como agente en dispositivos locales (telefonos y PC), manteniendo los datos privados en el propio dispositivo.

El modelo resuelve el problema del equilibrio entre capacidad y eficiencia en el borde: ofrece razonamiento de nivel de medalla de oro en olimpiadas matematicas (certificacion oficial en CMO 2026 y puntuacion de 32 en IMO 2026, por encima del corte de oro de 29) siendo el primer modelo on-device en alcanzar ese nivel, con velocidades de decodificacion de 52 tokens/s en un iPhone 18 Pro Max sin restricciones de memoria y 30 tokens/s con unos 3 GB de uso de memoria gracias al esquema de prefetch de expertos (LES 1.0 con enrutamiento-prefetch nativo).

Esta variante GPTQ reduce el peso a 8,6 GB, lo que facilita su despliegue en hardware con VRAM limitada o en entornos de inferencia cuantizada, manteniendo las capacidades de tool calling, contexto largo y agentes multi-paso del modelo original. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) dispersa, transformer (familia MiniCPM5, tipo `minicpm5_moe`) |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | ~2.5B (A2.5B) |
| Longitud de contexto | Contexto largo (etiqueta `long-context`); valor exacto no disponible |
| Tipos de cuantizacion | 4-bit GPTQ (esta variante); el modelo base admite otras (AWQ referenciado en tags) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B emplea una arquitectura Mixture-of-Experts dispersa con 15B parametros totales y aproximadamente 2.5B activos por token, lo que permite una alta densidad de capacidad con un coste computacional de inferencia reducido. Incorpora el esquema LES 1.0 (prefetch de expertos) junto con un entrenamiento nativo de enrutamiento-prefetch (prefetch-routing training) que mejora la precision de prediccion del prefetch de expertos en torno a un 11% de media, optimizando la velocidad en dispositivos con memoria limitada.

El entrenamiento utiliza un conjunto de datos propietario de OpenBMB (UltraData) que incluye Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609, lo que sugiere un pipeline que abarca preentrenamiento, SFT (incluyendo datos especificos de agentes) y RL. El numero exacto de tokens de entrenamiento y la composicion detallada del dataset no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento matematico de alto nivel: certificacion de medalla de oro en CMO 2026 (123/126) y puntuacion de 32 en IMO 2026 (corte de oro: 29).
- Generacion de codigo y capacidades de agente de programacion (coding-agent).
- Tool calling / function calling nativo.
- Capacidades de agente multi-paso y work-agent de proposito general.
- Compatibilidad con harnesses de agentes como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Soporte de contexto largo (etiqueta `long-context`).
- Optimizado para inferencia on-device (telefonos y PC) con bajo uso de memoria.
- Modo de razonamiento/thinking: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Agente de programacion local: el modelo puede integrarse en harnesses como Codex o Claude Code para asistir en tareas de codigo directamente en la maquina del desarrollador, manteniendo el codigo y los datos privados sin salir del dispositivo gracias a su diseno on-device.
- Asistente personal en el movil: con 30 tokens/s y unos 3 GB de memoria en un iPhone 18 Pro Max, puede gestionar conversaciones multi-turno y tareas de agente en local, preservando la privacidad del usuario.
- Automatizacion de tareas de oficina (work-agent): compatible con WorkBuddy y harnesses de agentes para ejecutar flujos multi-paso como resumen de documentos, gestion de correo o extraccion de datos, con tool calling para interactuar con APIs locales.
- Tutoria y resolucion de problemas matematicos: su nivel de razonamiento (oro en CMO 2026) lo hace adecuado para asistencia educativa en matematicas, explicando pasos y resolviendo problemas complejos.
- Atencion al cliente en el borde: despliegue en dispositivos o servidores ligeros para conversaciones multi-turno con contexto largo, sin depender de la nube y con coste de inferencia reducido por los 2.5B parametros activos.
- Procesamiento de documentos largos: gracias a su ventana de contexto largo, puede resumir, extraer informacion o responder preguntas sobre documentos extensos en ingles o chino.
- Inferencia en hardware con VRAM limitada: la cuantizacion GPTQ 4-bit (8,6 GB de repo) permite desplegarlo en GPUs de consumo o en entornos edge con recursos restringidos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| AA-Index | 11 | Primer puesto entre modelos de menos de 20B |
| CMO 2026 | 123/126 | Certificacion oficial de medalla de oro |
| IMO 2026 (autoevaluacion) | 32 | Por encima del corte de oro (29) |
| Comparativa global | Supera a Qwen3.6-35B-A3B | Con menos de la mitad de parametros totales |

No se han publicado resultados detallados de MMLU, HumanEval o GSM8K en la informacion disponible. La model card incluye un radar de capacidades por dimension (conocimiento general, matematicas, codigo, seguimiento de instrucciones) frente a Qwen3.6-35B-A3B, Qwen3.5-35B-A3B, Gemma-4-26B-A4B-it, LFM2.5-24B-A2B y Nemotron-Lightning-30B-A3B, pero los valores numericos concretos de ese radar no estan disponibles en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante GPTQ 4-bit ocupa 8,6 GB en el repositorio, por lo que se estima un uso de VRAM en torno a 9-12 GB segun contexto y overhead (estimacion, no dato oficial).
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, cabe en GPUs de consumo como RTX 4090 (24 GB) y probablemente en RTX 3090/4080; para despliegue en servidor, A100/H100 ofrecerian mayor throughput.
- Cabe en GPU de consumo: si, en GPUs con 12-16 GB o mas de VRAM en cuantizacion 4-bit (estimacion).
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles (`endpoints_compatible`); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: 52 tokens/s en iPhone 18 Pro Max sin restricciones de memoria; 30 tokens/s con unos 3 GB de uso de memoria en el mismo dispositivo. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-GPTQ | 15B | ~2.5B | Largo (valor no disponible) | Apache 2.0 | Primer puesto en AA-Index entre modelos <20B |
| Qwen3.6-35B-A3B | 35B | ~3B | No disponible | No disponible | Superado por MiniCPM5 en capacidad global segun el autor |
| Qwen3.5-35B-A3B | 35B | ~3B | No disponible | No disponible | Referencia en el radar de capacidades |
| Gemma-4-26B-A4B-it | 26B | ~4B | No disponible | No disponible | Referencia en el radar de capacidades |
| LFM2.5-24B-A2B | 24B | ~2B | No disponible | No disponible | Referencia en el radar de capacidades |
| Nemotron-Lightning-30B-A3B | 30B | ~3B | No disponible | No disponible | Referencia en el radar de capacidades |

Los datos de rendimiento comparativo detallado (mas alla de la afirmacion de superar a Qwen3.6-35B-A3B y el primer puesto en AA-Index bajo 20B) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan tasas especificas.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; los datos de entrenamiento (UltraData) podrian introducir sesgos no evaluados.
- Cuantizacion GPTQ: la version 4-bit puede degradar ligeramente la calidad respecto al modelo base en tareas sensibles, especialmente en razonamiento matematico o generacion de codigo.
- Longitud de contexto: aunque se etiqueta como `long-context`, el valor exacto no esta disponible, lo que dificulta planificar despliegues con documentos muy extensos.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los datasets de entrenamiento si se redistribuye.
- Despliegue: no se confirman integraciones con vLLM, llama.cpp u Ollama; la compatibilidad declarada es con transformers y endpoints compatibles.
- Rendimiento on-device medido en hardware especifico (iPhone 18 Pro Max); los resultados en otros dispositivos pueden variar.

## Enlaces

- Hugging Face: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GPTQ
- Model card en chino: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GPTQ/blob/main/README-cn.md
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- Paper adicional referenciado: https://arxiv.org/abs/2602.09003
- MiniCPM Wiki (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- GitHub Repo: https://github.com/OpenBMB/MiniCPM
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
