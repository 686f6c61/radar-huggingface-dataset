# purnendu-rai/Trishul-4B

## Resumen

Trishul-4B es un modelo de lenguaje especializado en Capture The Flag (CTF) y seguridad ofensiva autorizada, desarrollado por el usuario purnendu-rai. Se trata de un ajuste fino mediante LoRA sobre el modelo base Qwen/Qwen3.5-4B, entrenado con 5.000 ejemplos sinteticos de instrucciones de CTF y ciberseguridad. El modelo esta disenado para ejecutarse localmente con Ollama, llama.cpp o Hermes, y para asistir en competiciones CTF autorizadas, ejercicios de red-team e investigacion de seguridad en entornos de laboratorio.

Con aproximadamente 4.000 millones de parametros en el modelo base y un adaptador LoRA de 42,47 millones de parametros entrenables, Trishul-4B prioriza respuestas concretas con payloads, comandos y codigo ejecutable antes que explicaciones teoricas. Su relevancia radica en ofrecer una alternativa local y de codigo abierto (licencia Apache-2.0) para tareas de seguridad que normalmente requieren modelos propietarios o servicios en la nube, con la ventaja de poder desplegarse en hardware de consumo.

La ficha se basa en la informacion disponible en la model card del autor; los datos no presentes se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base Qwen3.5-4B; adaptador LoRA de 42,47M parametros entrenables) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (segun configuracion del Modelfile) |
| Tipos de cuantizacion | Q4_K_M (GGUF fusionado), F16 (adaptador GGUF LoRA), safetensors (adaptador PEFT) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (modelo fusionado Q4_K_M y adaptador F16) |

## Arquitectura y entrenamiento

Trishul-4B se construye sobre Qwen/Qwen3.5-4B, un transformer de aproximadamente 4.000 millones de parametros. El ajuste se realizo mediante instruccion-tuning con LoRA (r = 32, alpha = 64, dropout = 0,05) durante 4 epocas sobre un conjunto de 5.000 ejemplos sinteticos de instrucciones. La perdida final de evaluacion fue de 0,703 y el numero de parametros entrenables ascendio a 42,47 millones.

La composicion del dataset de entrenamiento es la siguiente: explotacion web 24%, explotacion binaria 12%, ingenieria inversa 12%, criptografia 12%, forense 12%, OSINT 8%, scripting miscelaneo 10% y auditoria de codigo 10%. Cada ejemplo sigue una estructura consistente: descripcion de la tarea, metodologia, comandos exactos de herramientas, codigo de exploit o solver, interpretacion de la salida y verificacion de la flag. No se menciona el uso de RLHF ni DPO en la informacion disponible. El modelo fusionado en GGUF tiene el razonamiento (etiquetas think) desactivado por defecto en la plantilla de chat.

## Capacidades

- Explotacion web: inyeccion SQL, XSS, SSRF, IDOR, bypass de autenticacion y bypass de WAF.
- Explotacion binaria: vulnerabilidades de format-string, fugas de stack canary, cadenas ROP, ret2libc y desarrollo de exploits con pwntools.
- Ingenieria inversa: flujos de analisis estatico y dinamico para binarios de CTF.
- Criptografia: criptoanalisis clasico y moderno, incluyendo debilidades en LFSR, RSA y Diffie-Hellman.
- Forense: analisis de artefactos de fichero, memoria y red.
- OSINT: metodologia de recopilacion de inteligencia de fuentes abiertas.
- Scripting y automatizacion: scripts de resolucion y automatizacion de retos.
- Auditoria de codigo: escaneo de vulnerabilidades en repositorios locales y desarrollo de pruebas de concepto.
- Generacion de texto conversacional en ingles.
- No se menciona soporte de tool calling, function calling, agentes multi-paso ni capacidades de vision o audio en la informacion disponible.

## Casos de uso

- Competiciones CTF autorizadas: el modelo genera payloads, comandos y scripts de resolucion para retos de explotacion web, binaria, criptografia y forense, priorizando codigo ejecutable sobre explicaciones teoricas.
- Ejercicios de red-team en laboratorio: asistencia en la planificacion y ejecucion de tecnicas de explotacion dentro de entornos controlados con autorizacion explicita.
- Auditoria de codigo local: analisis de repositorios para identificar vulnerabilidades y desarrollo de pruebas de concepto, gracias a su entrenamiento especifico en auditoria (10% del dataset).
- Formacion en ciberseguridad: apoyo a estudiantes y profesionales en la comprension de metodologias de analisis estatico y dinamico de binarios.
- Desarrollo de scripts de automatizacion: generacion de scripts de resolucion y automatizacion de retos con herramientas como pwntools.
- Analisis forense de artefactos: interpretacion de evidencias de fichero, memoria y red en contextos de investigacion defensiva.
- Investigacion de criptografia aplicada: analisis de debilidades en esquemas clasicos y modernos (LFSR, RSA, Diffie-Hellman) para fines educativos y de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion local cualitativa sobre tareas representativas de CTF (bypass de WAF en inyeccion SQL, fuga de canary con format-string y escaneo de vulnerabilidades con desarrollo de PoC de IDOR), en la que el modelo produjo guias tecnicas directas sin comportamiento de rechazo, pero no se proporcionan metricas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa para un modelo de ~4B en Q4_K_M, se situaria en torno a 3-4 GB de VRAM, aunque este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explicitamente; el modelo esta pensado para ejecucion local con Ollama y llama.cpp, lo que sugiere compatibilidad con hardware de consumo, pero no se detallan modelos concretos.
- Opciones de despliegue: Ollama (mediante el Modelfile incluido y el GGUF fusionado Q4_K_M), llama.cpp (GGUF fusionado o adaptador LoRA F16), Hermes (proveedor personalizado en http://127.0.0.1:11434/v1), y PEFT/Transformers (cargando Qwen/Qwen3.5-4B y aplicando el adaptador).
- Latencia y throughput estimados: no disponible.
- Presupuesto de generacion recomendado: 800-1.500 tokens (num_predict 1200 en el Modelfile) para que las respuestas alcancen payloads y scripts concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trishul-4B | ~4B (base) + 42,47M (LoRA) | 8192 tokens | CTF y ciberseguridad | Apache-2.0 | Hugging Face (PEFT y GGUF) |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | Proposito general | Apache-2.0 | Hugging Face |
| Alternativas especializadas en ciberseguridad | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa directa disponible es con su modelo base Qwen/Qwen3.5-4B, del que hereda arquitectura, licencia y capacidades generales, anadiendo especializacion en CTF y red-team mediante el adaptador LoRA. No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo local de 4B parametros, es un asistente especializado y no un modelo de razonamiento de frontera; los payloads, flags de herramientas y flags extraidas deben verificarse antes de su uso.
- El razonamiento extenso presente en los datos de entrenamiento puede retrasar la salida concreta; se recomienda un presupuesto de generacion de 800-1.500 tokens para mitigar truncamientos.
- El rendimiento en retos novedosos o de alta complejidad variara segun la categoria.
- El modelo esta destinado exclusivamente a pruebas de seguridad autorizadas, competiciones CTF, educacion e investigacion defensiva; los usuarios son responsables de cumplir la legislacion aplicable y no debe usarse contra sistemas sin permiso explicito.
- Solo soporta ingles, lo que limita su uso en entornos en castellano u otros idiomas.
- Riesgo de alucinacion en payloads, comandos y resultados: no se han publicado evaluaciones cuantitativas que midan la tasa de error.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso del modelo para actividades ofensivas no autorizadas queda fuera del proposito declarado y puede infringir la legislacion.
- En versiones actuales de Ollama ya no se admiten adaptadores LoRA separados en Modelfiles, por lo que se recomienda el GGUF fusionado; el adaptador LoRA GGUF permanece disponible para usuarios de llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/purnendu-rai/Trishul-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
