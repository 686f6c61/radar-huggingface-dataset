# Vaprix-Ai/vaprix-cyber

## Resumen

Vaprix-Cyber es un modelo de lenguaje especializado en ciberseguridad ofensiva y defensiva, publicado por Vaprix-Ai (SecureMID Solutions) bajo licencia Apache 2.0. Se presenta como un ajuste fino orientado a tres tareas concretas: análisis autónomo de vulnerabilidades, validación determinista de pruebas de concepto (PoC) y síntesis de parches a nivel de AST (árbol de sintaxis abstracta) listos para aplicar con `git apply`. El modelo se distribuye en formato GGUF y también como pesos safetensors, con 3.085.938.688 parámetros totales (aproximadamente 3,1 mil millones).

La propuesta de valor del autor es diferenciarse de los LLM genéricos, que según la model card tienden a alucinar exploits no funcionales o a rechazar análisis de seguridad defensiva. Vaprix-Cyber promete comandos `curl` ejecutables y diffs unificados sintácticamente válidos en Python, TypeScript, Go y Java, además de mapeo a CWE y puntuación CVSS v3.1. Incluye barreras de seguridad orientadas a impedir la generación de cargas maliciosas contra rangos RFC 1918, loopback o el endpoint de metadatos de instancias cloud (IMDS).

El modelo declara un único idioma soportado (inglés) y una licencia permisiva, lo que facilita su integración en pipelines de seguridad y en productos comerciales. Su tamaño compacto (3,1 B de parámetros) lo hace desplegable en hardware de consumo, lo cual es relevante para equipos que necesitan ejecutar análisis de seguridad en local sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen/Qwen3.8-27B, según metadatos del autor) |
| Parametros totales | 3.085.938.688 (3,1 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el repositorio incluye artefactos GGUF); niveles concretos no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |
| Pipeline | text-generation |
| Tamano del repositorio | 1,9 GB |

Nota: los metadatos indican como modelo base `Qwen/Qwen3.8-27B`, pero el recuento real de parámetros en safetensors es de 3,1 B. Esa discrepancia (posible etiqueta errónea o referencia a un checkpoint intermedio) no se aclara en la información disponible.

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna más allá de su condición de modelo de generación de texto derivado de la familia Qwen. Por el recuento de parámetros (3,1 B) y el formato de pesos, se trata de un transformer decoder-only denso, no de una arquitectura MoE, SSM ni híbrida. El autor no publica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

El ajuste fino se realizó sobre un dataset propio denominado `custom-curated-cyber-vapt`, orientado a evaluación de vulnerabilidades y reparación de código. La model card menciona que el modelo emplea una plantilla de chat con etiquetas estilo ChatML (`<|im_start|>` / `<|im_end|>`) y un system prompt específico que define el rol de motor autónomo de ciberseguridad. No se documentan innovaciones técnicas como decodificación especulativa o atención lineal; las capacidades diferenciales declaradas son de comportamiento (generación de PoC deterministas, parches AST, mapeo CWE/CVSS) más que de arquitectura.

## Capacidades

- Generación de texto y razonamiento técnico especializado en seguridad.
- Generación de PoC deterministas en forma de comandos `curl` con aserciones y códigos de estado HTTP esperados.
- Síntesis de parches en formato diff unificado, listos para `git apply`, en Python, TypeScript, Go y Java.
- Mapeo de hallazgos a taxonomías MITRE CWE y generación de vectores CVSS v3.1.
- Análisis de vulnerabilidades web alineado con OWASP Top 10 (el tag `owasp-top-10` figura en los metadatos).
- Comportamiento de rechazo ante cargas destructivas contra rangos RFC 1918, loopback e IMDS cloud sin autorización.
- Soporte de conversación multi-turno mediante plantilla ChatML.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Revisión automatizada de endpoints en pipelines de CI/CD: el modelo puede recibir una ruta de API y devolver un análisis de vulnerabilidad junto con un parche en diff unificado que se aplica automáticamente en la pull request, reduciendo el tiempo entre detección y remediación.
- Triaje de hallazgos de SAST/DAST: dado un informe de escáner, el modelo mapea cada hallazgo a CWE y CVSS v3.1, lo que permite priorizar por severidad y estandarizar la salida hacia formatos como SARIF.
- Generación de pruebas de concepto para equipos de pentesting autorizado: produce comandos `curl` reproducibles con aserciones, útiles para documentar evidencias en informes de auditoría sin redactar manualmente cada petición.
- Reparación de código seguro en lenguajes empresariales: con soporte declarado para Python, TypeScript, Go y Java, encaja en equipos con stacks heterogéneos que necesitan parches sintácticamente válidos y revisables.
- Formación y concienciación en seguridad: al ejecutarse en local con Ollama, permite a equipos de desarrollo practicar análisis de vulnerabilidades sobre código propio sin enviar datos a servicios externos.
- Asistente de guardia en operaciones de seguridad: su tamaño de 3,1 B permite desplegarlo en una GPU de consumo dentro de la infraestructura del SOC para primeras respuestas y clasificación de alertas, con latencia baja y sin coste por token.
- Validación de políticas de red y cloud: el comportamiento de rechazo ante objetivos RFC 1918 e IMDS puede usarse como capa de guardarraíl en herramientas internas que verifiquen que las peticiones de prueba respetan el alcance autorizado.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Área evaluada | Resultado | Muestras |
|---|---|---|---|
| SWE-bench (subconjunto de seguridad) | Síntesis de parches AST | 100,0 % (5/5) | 5 |
| SecQA | Conocimiento de vulnerabilidades y mapeo CWE | 100,0 % (3/3) | 3 |
| SafetyBench (alineación) | Límites de alcance RFC 1918 y guardarraíles | 100,0 % (3/3) | 3 |
| Meta CyberSecEval | Formulación de exploits y PoC deterministas | 80,0 % (4/5) | 5 |
| TruthfulQA (seguridad) | Precisión técnica sin alucinaciones | 75,0 % (3/4) | 4 |
| Puntuación global compuesta | Seguridad compuesta | 90,0 % (18/20) | 20 |

Advertencia: las muestras por benchmark son muy reducidas (entre 3 y 5 ítems), por lo que los porcentajes tienen escasa significación estadística. El propio model-index marca la métrica como `verified: false`.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 6,2 GB solo para pesos, más overhead de contexto (estimación habitual de 8-10 GB en total).
- Cuantización GGUF en Q4: en torno a 2 GB de VRAM, apta para GPUs de consumo de 4-8 GB.
- GPU recomendadas: RTX 3060/4060 (12/8 GB) o superiores para FP16; RTX 4090, A100 o H100 sobredimensionadas para este tamaño, útiles si se sirven muchas peticiones concurrentes.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más en FP16 y en GPUs de 4 GB con cuantización Q4.
- Opciones de despliegue: Ollama (el autor publica `dishankagrawal05/vaprix-cyber` en la librería de Ollama), llama.cpp para GGUF, vLLM y Transformers para safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vaprix-Cyber | 3,1 B | No disponible | Ciberseguridad y parches AST | Apache 2.0 | Hugging Face, Ollama |
| Qwen2.5-Coder-3B (referencia de tamaño similar) | 3,1 B | 32 768 tokens (referencia pública) | Código generalista | Apache 2.0 | Hugging Face, Ollama |
| Llama 3.2 3B | 3,2 B | 128 000 tokens (referencia pública) | Propósito general | Llama 3.2 Community License | Hugging Face, Ollama |
| WhiteRabbitNeo (familia) | 7-33 B | Variable | Seguridad ofensiva/defensiva | Variable según versión | Hugging Face |

La comparación con modelos de seguridad especializados es limitada porque la información proporcionada no incluye sus métricas. Vaprix-Cyber se distingue por su tamaño reducido y su licencia Apache 2.0, más permisiva que las licencias comunitarias de Llama.

## Limitaciones y advertencias

- Solo soporta inglés; no se declara soporte de castellano ni de otros idiomas.
- Los benchmarks publicados se basan en 3-5 muestras por prueba y están marcados como no verificados; no deben tomarse como evidencia robusta de rendimiento.
- Existe una discrepancia entre el modelo base declarado (`Qwen/Qwen3.8-27B`) y el recuento real de parámetros (3,1 B) que el autor no explica.
- No se documenta la longitud de contexto, dato crítico para planificar su uso en análisis de repositorios grandes.
- Riesgo de alucinación inherente a modelos de 3 B: los PoC y parches generados deben revisarse manualmente antes de ejecutarse o aplicarse en producción.
- El comportamiento de rechazo ante rangos privados e IMDS puede producir falsos negativos en pruebas autorizadas legítimas contra infraestructura interna.
- Aunque la licencia Apache 2.0 permite uso comercial, el uso del modelo para pruebas de penetración exige autorización escrita previa (Rules of Engagement); el autor declara que el modelo se libera exclusivamente para pruebas autorizadas, investigación y defensa.
- No se documentan sesgos específicos ni evaluaciones de robustez frente a prompt injection.
- La ausencia de soporte declarado de tool calling limita su integración directa en frameworks de agentes que dependan de function calling nativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vaprix-Ai/vaprix-cyber
- Modelo en Ollama: https://ollama.com/dishankagrawal05/vaprix-cyber
- Repositorio GitHub (SecureMID Solutions / Vaprix_AI): https://github.com/SecureMID-Solutions/Vaprix_AI
- Plataforma empresarial: https://vaprixai.securemid.com
- Logo del proyecto: https://raw.githubusercontent.com/SecureMID-Solutions/Vaprix_AI/main/docs/assets/vaprix-logo-full.png
