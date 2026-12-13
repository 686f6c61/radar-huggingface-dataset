# Rumiii/Qwen4-35B-A3B-CyberDefence-GGUF

## Resumen

Qwen4-35B-A3B-CyberDefence-GGUF es la version cuantizada en formato GGUF del modelo Qwen4-35B-A3B-CyberDefence, un ajuste fino especializado en ciberseguridad defensiva (blue team) construido sobre el modelo base Qwen4-35B-A3B de Alibaba. Lo publica el usuario Rumiii en Hugging Face y esta disenado para ejecutarse localmente en hardware de consumo mediante llama.cpp, Ollama o LM Studio.

El modelo emplea una arquitectura de mezcla de expertos (MoE) con 35B parametros totales y solo 3B activos por token, lo que permite un rendimiento de inferencia propio de un modelo mucho mas pequeno manteniendo la calidad de uno grande. Esta orientado a tareas de inteligencia de amenazas, respuesta a incidentes, hunting, ingenieria de deteccion y mapeo a MITRE ATT&CK y NIST.

Su relevancia actual radica en que ofrece capacidades de asistente de seguridad ejecutables en local, sin depender de APIs externas, con una licencia Apache 2.0 permisiva y un abanico de 10 cuantizaciones que van desde 25 GB hasta 60 GB, lo que lo hace accesible a distintos perfiles de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), familia Qwen4 |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base) |
| Parametros activos | 3B por token (aproximado, segun nombre del modelo) |
| Longitud de contexto | Hasta 1.048.576 tokens (segun model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K, Q4_K_XL, Q3_K_XL, Q2_K_XL |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (10 archivos, algunos divididos en 2 shards) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE), en la que se activan aproximadamente 3B parametros por token de un total de 56.376.690.560. Esta configuracion reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. El ajuste fino se realizo sobre el dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, un conjunto de instrucciones orientado a ciberseguridad.

La model card indica que el modelo fue ajustado con el modo de razonamiento (thinking) desactivado. Dado que Qwen4 activa el razonamiento por defecto, es necesario desactivarlo explicitamente en la inferencia mediante el parametro de plantilla de chat correspondiente. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional especializada en ciberseguridad defensiva.
- Mapeo de amenazas a MITRE ATT&CK y a controles NIST.
- Guia en respuesta a incidentes (incident response) y DFIR.
- Ingenieria de deteccion (detection engineering) y threat hunting.
- Soporte para operaciones de SOC, threat intelligence (CTI) y zero trust.
- Cobertura de seguridad en cloud y DevSecOps.
- Capacidad multilingue limitada al ingles.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado; el modelo opera con thinking desactivado.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistencia en un SOC: el modelo puede gestionar conversaciones multi-turno sobre alertas y procedimientos, apoyandose en su ventana de contexto de hasta 1M tokens para mantener el hilo de un incidente largo, aunque en la practica conviene limitar el contexto al hardware disponible.
- Mapeo a MITRE ATT&CK: dado un conjunto de tecnicas observadas, el modelo puede proponer correspondencias con tacticas y tecnicas de ATT&CK, util para documentar detecciones; requiere verificacion humana por riesgo de IDs inventados.
- Respuesta a incidentes (DFIR): puede guiar la secuencia de pasos de contencion, erradicacion y recuperacion, sirviendo como apoyo a analistas menos experimentados.
- Ingenieria de deteccion: ayuda a redactar y revisar reglas de deteccion y a razonar sobre falsos positivos en un pipeline de seguridad.
- Inteligencia de amenazas (CTI): resumen y estructura de informes de amenazas, con mapeo a controles NIST para priorizar acciones.
- Seguridad cloud y DevSecOps: consultas sobre configuracion segura y controles en entornos cloud, integrable en flujos de revision.
- Despliegue local y air-gapped: al ejecutarse con llama.cpp u Ollama en local, es adecuado para entornos con requisitos de confidencialidad donde no se permite enviar datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: sumar entre 6 y 10 GB al tamano del archivo de cuantizacion para KV cache y activaciones.
- Q2_K: 25,0 GB de pesos, ~31 GB de memoria recomendada; GPU de 32 GB o GPU menor con offload de expertos MoE a CPU.
- Q3_K_M: 28,9 GB de pesos; presupuestos de memoria ajustados.
- Q4_K_M (opcion por defecto): 36,1 GB de pesos; mejor equilibrio tamano/calidad.
- Q5_K_M: 41,0 GB de pesos; calidad alta.
- Q6_K: 51,3 GB (2 shards); calidad muy alta.
- Q8_0: 60,0 GB (2 shards); casi sin perdida.
- Cuantizaciones experimentales XL: Q4_K_XL 44,7 GB, Q3_K_XL 40,3 GB, Q2_K_XL 36,5 GB.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, se requieren GPUs de 32-80 GB (A100, H100) o configuraciones con offload a CPU.
- Cabe en GPU de consumo solo con cuantizaciones bajas y offload parcial; no se detalla compatibilidad con RTX 4090 en la informacion.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama (requiere build con soporte para arquitectura Qwen4 y cuantizacion de un solo archivo), LM Studio.
- Parametros de muestreo sugeridos: temp 0.7, top-p 0.8, top-k 20, min-p 0.0, presence-penalty 1.5, contexto 8192 por defecto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-CyberDefence-GGUF | 56,4B totales / 3B activos | 1.048.576 | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | 56,4B totales / 3B activos | 1.048.576 | Apache 2.0 | Pesos BF16 en Hugging Face |
| Alternativas especializadas en ciberseguridad | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion y apoyo a la decision: puede inventar IDs de tecnicas, detalles de CVE o numeros de control; es imprescindible verificar cualquier dato antes de actuar y mantener un humano en el bucle.
- Riesgo de alucinacion en identificadores tecnicos (ATT&CK, CVE, NIST) por la naturaleza generativa del modelo.
- Idiomas: solo ingles; no se garantiza calidad en castellano.
- Contexto: aunque soporta hasta 1M tokens, el uso practico esta limitado por la memoria disponible para el KV cache.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de ajuste pueden tener sus propias condiciones que conviene revisar.
- El modelo fue ajustado con thinking desactivado; usarlo con el razonamiento activo puede degradar la calidad de las respuestas.
- Ollama requiere una build que soporte la arquitectura Qwen4 y cuantizaciones de un solo archivo.
- No se han publicado benchmarks que avalen su rendimiento frente a alternativas.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Rumiii/Qwen4-35B-A3B-CyberDefence-GGUF
- Pesos BF16 del modelo ajustado: https://huggingface.co/Rumiii/Qwen4-35B-A3B-CyberDefence
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
