# Thox-ai/ThoxOS-Kernel-27B

## Resumen

ThoxOS-Kernel-27B es un ajuste fino de parametros completos publicado por Thox-ai sobre el modelo comunitario JonathanColetti/Qwen3.8-27B-Uncensored. Esta orientado a tareas de kernel Linux, operaciones de sistema, runbooks de shell y servicios, y trabajos de construccion y diagnostico del propio sistema operativo ThoxOS, ademas de operaciones MeshStack sobre hosts de THOX. El modelo tambien actua como profesor para las variantes mas pequenas de la familia ThoxOS-Kernel.

La relevancia del modelo es doble. Por un lado, es un ejemplo de especializacion vertical: en lugar de competir en conocimiento general, se entrena para un dominio concreto de administracion de sistemas y automatizacion de infraestructura. Por otro, su licencia Apache 2.0 y la publicacion de pesos en safetensors y GGUF (Q8_0 y Q4_K_M) lo hacen desplegable tanto en servidores como en hardware de consumo mediante Ollama o llama.cpp.

El autor declara que el ajuste supero sus puertas de evaluacion bajo un criterio de puntuacion de respuesta final (2026-11-01), mientras que el veredicto con puntuacion de completacion cruda quedo en estado HELD. Los pesos se publicaron el 2026-11-01 bajo la ruling D11 de pesos abiertos. No se aportan resultados de benchmarks estandar ni cifras de cualificacion por dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8-27B), con modulo MTP (multi-token prediction) separado en `model-mtp.safetensors` |
| Parametros totales | 27B (nominal, segun model card); el recuento de safetensors del repositorio indica 3.054.832, dato inconsistente con el tamano de los ficheros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (BF16/FP16 sin especificar), GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards + MTP), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B-Uncensored, un build comunitario de la familia Qwen 3.8, y se ajusta con parametros completos (full-parameter fine-tune) sobre ese checkpoint. El repositorio incluye un fichero adicional `model-mtp.safetensors` (849 MB) que corresponde a un modulo de prediccion multi-token, lo que sugiere soporte de decodificacion especulativa o entrenamiento auxiliar con objetivos MTP. No se detalla en la informacion disponible si el entrenamiento uso RLHF, DPO u otra fase de alineamiento posterior al ajuste supervisado.

El conjunto de datos de entrenamiento no se describe en la model card: no se indica numero de tokens, composicion del corpus ni mezcla de datos de kernel, shell, runbooks o trazas de diagnostico. Tampoco se documenta la infraestructura de entrenamiento ni el procedimiento de gating mas alla de la mencion a dos criterios de evaluacion (respuesta final y completacion cruda). El autor afirma haber realizado el ajuste, el gating y las conversiones a GGUF, y publica hashes SHA-256 por fichero para verificar la integridad de los pesos.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento tecnico orientado a administracion de sistemas Linux: comandos de shell, gestion de servicios, diagnostico de fallos y lectura de trazas.
- Trabajo con runbooks: interpretacion y generacion de procedimientos operativos para despliegues y mantenimiento.
- Soporte declarado para tareas de kernel y sistema operativo dentro del ecosistema ThoxOS (construccion, diagnostico, operaciones de host).
- Operaciones MeshStack sobre hosts THOX, segun la descripcion del autor.
- Capacidad de actuar como modelo profesor para destilar o guiar variantes menores de la familia ThoxOS-Kernel.
- Modelo sin censura (uncensored) heredada del checkpoint base, orientado a usos tecnicos sin restricciones de contenido conversacional.
- Compatibilidad con endpoints estilo OpenAI a traves de llama.cpp (`llama serve`) y con el formato de Ollama.
- No se documentan capacidades de vision, audio, tool calling explicito ni modo de razonamiento con etiquetas think en la informacion disponible.

## Casos de uso

- Asistente de operaciones Linux: el modelo puede interpretar salidas de `systemctl`, `journalctl`, `dmesg` y `top`, y proponer comandos correctivos concretos, gracias a su ajuste especifico sobre runbooks y diagnostico de servicios.
- Generacion y revision de scripts de shell en produccion: util para redactar scripts idempotentes de despliegue, comprobar permisos y proponer alternativas seguras antes de ejecutar en hosts reales.
- Automatizacion de runbooks de incidentes: integrado en un pipeline de alertas, el modelo puede transformar una alerta en una secuencia de pasos verificables, con comprobaciones intermedias y criterios de exito.
- Soporte interno de infraestructura: atencion a tecnicos que consultan procedimientos de ThoxOS, con conversaciones multi-turno sobre configuracion de hosts y resolucion de incidencias.
- Construccion y diagnostico de imagenes de sistema: asistencia en la generacion de configuraciones de build, lectura de errores de compilacion y propuestas de parches para el kernel o para el sistema base.
- Operaciones MeshStack: interpretacion de estados de malla, generacion de comandos de despliegue y verificacion de salud de nodos en flotas gestionadas por THOX.
- Modelo profesor para destilacion: generacion de datos sinteticos de alta calidad en dominio sysadmin para entrenar las variantes pequenas de la familia ThoxOS-Kernel.
- Despliegue local en estaciones de trabajo: con la cuantizacion Q4_K_M (16,5 GB) puede ejecutarse en GPUs de consumo con 24 GB de VRAM, lo que permite usarlo en entornos aislados sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un estado GATE-PASSED bajo el criterio de respuesta final y un veredicto HELD bajo el criterio de completacion cruda, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones especificas de sysadmin o kernel.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 54-56 GB en BF16/FP16 para los pesos completos de 27B; unos 30 GB para la cuantizacion Q8_0 (28,6 GB de fichero); unos 18-20 GB para Q4_K_M (16,5 GB de fichero).
- GPU recomendadas: A100 80 GB o H100 para pesos completos en BF16; A100 40 GB o L40S para Q8_0; RTX 4090, RTX 3090 o RTX A6000 para Q4_K_M.
- Cabe en GPU de consumo: si, la cuantizacion Q4_K_M entra en GPUs de 24 GB de VRAM (RTX 4090, RTX 3090, RTX 4080 Super con margen ajustado). Q8_0 requiere 32 GB o mas.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxos-kernel-27b`), llama.cpp (`llama serve -hf Thox-ai/ThoxOS-Kernel-27B:Q4_K_M`), y cualquier runtime compatible con GGUF. Para safetensors, vLLM o TGI son opciones viables aunque no se documentan en la model card.
- Latencia y throughput: no disponibles. No se aportan mediciones de tokens por segundo ni de latencia por peticion en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ThoxOS-Kernel-27B | 27B | no disponible | Apache 2.0 | Sysadmin Linux, kernel, ThoxOS | HF + Ollama |
| Qwen3.8-27B-Uncensored (base) | 27B | no disponible | no disponible | Generalista sin censura | HF |
| Qwen2.5-Coder-32B | 32B | 128K (segun familia Qwen2.5) | Apache 2.0 | Codigo y generacion tecnica | HF + Ollama |
| Codestral-22B | 22B | 32K | Licencia no comercial (MNPL) | Codigo multilenguaje | HF |

La comparativa con Qwen2.5-Coder-32B y Codestral-22B es orientativa por tamano y orientacion tecnica; no se dispone de evaluaciones cruzadas entre ThoxOS-Kernel-27B y esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- El autor reconoce un veredicto HELD en el criterio de completacion cruda, lo que indica que la calidad de generacion sin post-procesado no alcanzo las puertas de evaluacion en ese modo.
- No se documentan datos de entrenamiento, numero de tokens ni composicion del corpus, lo que dificulta evaluar sesgos y cobertura del dominio.
- Riesgo de alucinacion en comandos de shell y procedimientos de sistema: cualquier salida debe validarse antes de ejecutarse en produccion, especialmente en operaciones destructivas.
- El caracter uncensored del modelo base puede producir respuestas sin filtros en contextos sensibles; no es adecuado para aplicaciones de cara al publico sin una capa de moderacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base comunitario puede arrastrar condiciones adicionales no documentadas en esta ficha.
- El recuento de parametros reportado por safetensors (3.054.832) es inconsistente con el tamano de los ficheros (100,7 GB) y con la denominacion 27B; conviene verificar la configuracion real antes de planificar el despliegue.
- No se aportan resultados de cualificacion por dispositivo ni mediciones de latencia, por lo que el dimensionamiento de hardware es estimado a partir del tamano de los ficheros.
- El modulo MTP requiere gestion especifica en el runtime; no todos los servidores de inferencia lo aprovecharan de forma automatica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxOS-Kernel-27B
- Modelo base: https://huggingface.co/JonathanColetti/Qwen3.8-27B-Uncensored
- Despliegue en Ollama: `ollama run Thox-ai/thoxos-kernel-27b`
- Descarga GGUF via CLI: `hf download Thox-ai/ThoxOS-Kernel-27B ThoxOS-Kernel-27B.Q4_K_M.gguf --local-dir ./ThoxOS-Kernel-27B`
- Servidor llama.cpp: `llama serve -hf Thox-ai/ThoxOS-Kernel-27B:Q4_K_M --port 9931`
