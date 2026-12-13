# purnendu-rai/Trishul-4B

## Resumen

Trishul-4B es un adaptador LoRA de ajuste fino sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por Purnendu Rai (HackerP). Está especializado en tareas de CTF (Capture The Flag) y red-team: explotación web, explotación binaria, ingeniería inversa, criptografía, forense y OSINT. El modelo se distribuye como adaptador PEFT (safetensors) y como adaptador GGUF compatible con llama.cpp y Ollama, lo que permite ejecutarlo localmente sobre una cuantización del modelo base.

El adaptador añade 42,47 millones de parámetros entrenables sobre el modelo base de 4B, con un tamaño de repositorio de 0,3 GB. Se entrenó mediante instrucción supervisada sobre un dataset sintético de 5.000 filas generado y puntuado en Adaption Labs, con una pérdida de evaluación final de 0,703. La licencia es Apache 2.0 y el único idioma declarado es el inglés.

Su relevancia radica en que ofrece un asistente de seguridad ofensiva ejecutable en hardware de consumo, con respuestas orientadas a payloads, comandos y código ejecutable antes que a explicaciones teóricas. No obstante, al partir de un modelo de 4B, su fiabilidad en tareas complejas es limitada y requiere verificación humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B |
| Parametros totales | 42.467.328 (parametros entrenables del adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en el Modelfile de Ollama); contexto nativo del base no disponible |
| Tipos de cuantizacion | GGUF (adaptador f16); cuantizaciones del base Q4_K_M y otras compatibles con llama.cpp |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), GGUF (trishul-4b-lora-f16.gguf) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA con rango r=32, alpha=64 y dropout 0,05, aplicado sobre Qwen/Qwen3.5-4B mediante ajuste fino por instrucciones durante 4 épocas. El dataset de entrenamiento consta de 5.000 filas sintéticas con la siguiente composición: web 24%, pwn 12%, rev 12%, crypto 12%, forensics 12%, OSINT 8%, misc/scripting 10% y code audit 10%. Las filas se generaron y puntuaron en Adaption Labs, con una calidad global declarada de 0,9. La pérdida de evaluación final fue de 0,703.

No se especifica en la información disponible si se aplicaron técnicas de RLHF, DPO u otras fases de alineación posteriores al ajuste supervisado, ni el número de tokens de entrenamiento totales. Tampoco se detalla ninguna innovación arquitectónica propia, ya que el adaptador hereda la arquitectura del modelo base.

## Capacidades

- Generación de texto técnico orientado a seguridad ofensiva, con payloads y comandos en primer lugar.
- Explotación web: SQLi, XSS, SSRF, IDOR, bypass de autenticación y de WAF.
- Explotación binaria y pwn: format string, canary leaks, ROP, ret2libc y uso de pwntools.
- Ingeniería inversa, criptografía, forense y OSINT.
- Scripting y automatización para resolución de retos.
- Escritura de exploits y flujos de escaneo de vulnerabilidades.
- Búsqueda de vulnerabilidades en repositorios locales de GitHub y redacción de pruebas de concepto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: no se declaran modos de razonamiento, visión ni audio.

## Casos de uso

- Resolución de retos CTF web: el modelo genera payloads concretos para SQLi, XSS y SSRF, lo que acelera la fase de explotación en competiciones y laboratorios autorizados.
- Explotación binaria en entornos de práctica: produce scripts de pwntools para ret2libc, ROP y fugas de canario, adecuado para retos de pwn con binarios de dificultad media.
- Auditoría de repositorios locales: revisa código en busca de patrones vulnerables y redacta pruebas de concepto, útil en revisiones internas de seguridad sobre código propio.
- Formación en red-team: sirve como asistente de laboratorio para practicar técnicas de bypass de autenticación y de WAF en entornos controlados.
- Automatización de tareas de forense y OSINT: ayuda a redactar scripts de extracción y correlación de artefactos en investigaciones autorizadas.
- Asistente local de bajo coste: al ejecutarse con Ollama sobre una cuantización Q4_K_M, permite disponer de un helper de seguridad sin enviar datos a servicios externos, relevante en entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de evaluación es la pérdida de evaluación final de 0,703 durante el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con una cuantización Q4_K_M del base de 4B se sitúa típicamente en el rango de 3 a 4 GB, aunque el dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: previsiblemente sí mediante llama.cpp/Ollama con cuantización Q4_K_M, aunque no se confirma en la documentación.
- Opciones de despliegue: Ollama (con Modelfile y adaptador GGUF), llama.cpp, y servidor compatible con OpenAI a través de Ollama en `http://127.0.0.1:11434/v1` (integrado con Hermes como proveedor personalizado).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trishul-4B | 42,47M (adaptador sobre 4B) | 8192 (config. Ollama) | CTF y red-team | Apache 2.0 | Hugging Face (adaptador PEFT y GGUF) |
| Qwen/Qwen3.5-4B | 4B (base) | no disponible | Uso general | no disponible | Hugging Face |
| Alternativas especializadas en seguridad | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (especialistas en CTF/red-team) en la documentación proporcionada.

## Limitaciones y advertencias

- Un modelo de 4B es un helper especialista, no un modelo de frontera: los payloads, flags de herramientas y resultados deben verificarse antes de usarlos.
- Las completaciones entrenadas son largas; se recomienda configurar `num_predict` entre 800 y 1500 para que la respuesta llegue al payload o script concreto.
- Uso exclusivo para CTF, red-team y laboratorio autorizados; el uso ofensivo no autorizado queda fuera del propósito declarado.
- Riesgo de alucinación en comandos, payloads y referencias a vulnerabilidades, especialmente en retos complejos.
- Idioma limitado al inglés, lo que reduce su utilidad en contextos en castellano.
- Dataset sintético de 5.000 filas: la cobertura de casos reales puede ser limitada y sesgada hacia los tipos de reto representados.
- No se documentan sesgos específicos ni evaluaciones de seguridad independientes.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-4B, no indicada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/purnendu-rai/Trishul-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- GGUF del modelo base: https://huggingface.co/ggml-org/Qwen3.5-4B-GGUF
- Papers, blogs, repos y demos adicionales: no disponible en la información proporcionada.
