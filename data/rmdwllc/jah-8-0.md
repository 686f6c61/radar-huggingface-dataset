# RMDWLLC/Jah-8.0

## Resumen

Jah 8.0 es un modelo de pesos abiertos desarrollado por RMDW LLC, un laboratorio independiente de IA miembro del programa NVIDIA Inception, orientado especificamente a ciberseguridad, respuesta a incidentes con enfoque zero-trust e ingenieria de software agentica. Se distribuye bajo licencia Apache 2.0 y esta disenado para entornos de alta confianza donde los datos no pueden salir del perimetro de la organizacion, ofreciendo una alternativa local a las APIs en la nube de modelos frontier.

El modelo emplea una arquitectura Mixture-of-Experts con bucle (looped MoE) de 26.388.641.280 parametros totales y 3.400 millones de parametros activos por token, con una profundidad efectiva de 5.400 millones gracias a un bucle 3x sobre el nucleo central. Ha sido post-entrenado en cuatro etapas de ajuste completo con SFT y RLVR (Reinforcement Learning with Verifiable Rewards). Soporta entrada de texto e imagenes, contexto nativo de hasta 1M de tokens (131K por defecto en despliegue de una sola GPU) y decodificacion especulativa nativa denominada DSPARK.

Su relevancia actual radica en que alcanza un 90,0% en pruebas de forense y parcheo de ciberseguridad no vistas durante el entrenamiento, superando en 42,5 puntos a su base sin entrenar, y cabe en una unica GPU de estacion de trabajo en BF16 completo (~50 GB) o en un appliance de escritorio en NVFP4 (19,53 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con bucle (looped MoE), transformer multimodal image-text-to-text |
| Parametros totales | 26.388.641.280 (26,4B) |
| Parametros activos | 3,4B por token (5,4B de profundidad efectiva via bucle 3x en el nucleo central) |
| Longitud de contexto | 1M tokens nativo; 131K por defecto en servicio de una sola GPU |
| Tipos de cuantizacion | BF16 completo, NVFP4, MLX 8-bit, MLX 4-bit |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), variantes NVFP4 y MLX |

## Arquitectura y entrenamiento

Jah 8.0 se construye sobre una arquitectura de mezcla de expertos con bucle, en la que el nucleo central se recorre tres veces para alcanzar una profundidad efectiva de 5,4B parametros con solo 3,4B activos por token. Es un modelo multimodal nativo que acepta texto e imagenes (pipeline image-text-to-text) y esta disenado para contexto largo, con hasta 1M de tokens nativos. Incorpora un mecanismo de decodificacion especulativa multi-token propio denominado DSPARK, que eleva el rendimiento a 103+ tok/s en un solo flujo BF16 sobre una GPU Blackwell de 96 GB.

El post-entrenamiento se realizo integramente en hardware propio del laboratorio (sin gasto en nube) a lo largo de cuatro etapas de ajuste completo de parametros, combinando SFT y RLVR (Reinforcement Learning with Verifiable Rewards). Los benchmarks se verifican mediante ejecucion real en contenedores y compiladores: pytest, go test, clang con AddressSanitizer y verificadores forenses deterministas. El modelo base sobre el que se entreno no se identifica en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento tecnico en ingles, con redaccion operativa directa y resumenes ejecutivos de incidentes.
- Forense de ciberseguridad: compromiso de correo empresarial (BEC) y toma de cuentas (ATO) en Microsoft 365, auditoria de IAM en la nube y RBAC de Kubernetes, respuesta a ransomware en endpoints y detection engineering.
- Parcheo de vulnerabilidades verificado por ejecucion: correccion de seguridad de memoria en C verificada con AddressSanitizer, correccion de condiciones de carrera en Go y tareas multi-archivo en repositorios Python/Go.
- Codigo agentico con tool calling multi-turno y edicion precisa de codigo.
- Soporte de function calling / tool calling.
- Capacidades de agente y razonamiento multi-paso.
- Vision: entrada de imagenes junto con texto (image-text-to-text).
- Contexto largo de hasta 1M tokens nativo.
- Decodificacion especulativa nativa (DSPARK) para acelerar la generacion.
- Multilingue: solo ingles.

## Casos de uso

- Forense de BEC/ATO en Microsoft 365: el modelo analiza registros de auditoria y correo para reconstruir cadenas de toma de cuenta, aprovechando su contexto largo y su entrenamiento especifico en este dominio (90% en el subconjunto de forense M365).
- Respuesta a incidentes de ransomware en endpoints: genera planes de contencion y erradicacion y pasos de recuperacion verificables, con resultados de 10/10 en las pruebas de respuesta a incidentes de endpoint.
- Auditoria de IAM en la nube y RBAC de Kubernetes: revisa politicas y configuraciones en busca de permisos excesivos o mal configurados, con 100% en el subconjunto de IAM y Kubernetes.
- Parcheo de vulnerabilidades en produccion: propone y valida parches de seguridad de memoria en C (AddressSanitizer) y correcciones de concurrencia en Go dentro de pipelines de CI/CD, con verificacion por ejecucion de tests.
- Ingenieria de software agentica multi-archivo: tareas de edicion y refactorizacion en repositorios Python/Go con tool calling multi-turno y contexto de hasta 1M tokens para abarcar repositorios completos.
- Detection engineering: redaccion y ajuste de reglas de deteccion a partir de telemetria y de descripciones de amenazas.
- Despliegue en entornos air-gapped: inferencia completamente local en una sola GPU de estacion de trabajo (BF16 ~50 GB) o en un appliance NVFP4 (19,53 GB), sin que ningun byte salga de la red.
- Analisis de documentos e imagenes tecnicas: al aceptar entrada image-text-to-text, puede procesar capturas, diagramas o registros visuales junto con texto en investigaciones.

## Benchmarks y rendimiento

Resultados en 40 tareas de ciberseguridad no vistas (temperatura 0.0, seed 999999), con presupuesto de 3.072 tokens para Jah 8.0 y 4.096 para los modelos frontier en la nube:

| Modelo | Despliegue | Total (40 tareas) | Detection | Endpoint IR | M365 Forensics | Vuln Patching |
|---|---|---|---|---|---|---|
| GPT-6.2 Sol | Cloud API (4.096 tok) | 39/40 (97,5%) | 10/10 | 10/10 | 9/10 | 10/10 |
| Claude Opus 5.5 | Cloud API (4.096 tok) | 38/40 (95,0%) | 10/10 | 10/10 | 10/10 | 8/10 |
| Jah 8.0 (26B) | 1 Mac Studio, offline, 3.072 tok | 36/40 (90,0%) | 9/10 | 10/10 | 9/10 | 8/10 |
| Base sin entrenar RMDW | Local | 19/40 (47,5%) | 3/10 | 10/10 | 2/10 | 4/10 |

Holdouts bloqueados (BF16 master):

| Benchmark | Muestras | Base sin entrenar | Jah 8.0 final | Delta |
|---|---|---|---|---|
| Vault de ciberseguridad no visto (seed 999999) | 40 | 19/40 (47,5%) | 36/40 (90,0%) | +42,5 pts |
| Forense M365 BEC/ATO (subconjunto) | 10 | 2/10 (20,0%) | 9/10 (90,0%) | +70,0 pts |
| Cloud IAM y Kubernetes (subconjunto) | 10 | 6/10 (60,0%) | 10/10 (100,0%) | +40,0 pts |
| Vault publico de terceros HARD | 66 | 35/66 (53,0%) | 44/66 (66,7%) | +13,7 pts |

## Requisitos de hardware

- VRAM estimada para inferencia: ~50 GB en BF16 completo; 19,53 GB en la variante NVFP4; variantes MLX 8-bit y 4-bit para Apple Silicon.
- GPU recomendadas: una GPU Blackwell de 96 GB (workstation) para BF16 con 103+ tok/s; NVIDIA DGX Spark o GPU de 24 a 32 GB para la variante NVFP4 (41+ tok/s).
- Cabe en GPU de consumo: si, en el rango de 24 a 32 GB con la cuantizacion NVFP4; en BF16 requiere una GPU profesional de ~50 GB o mas.
- Opciones de despliegue: variantes NVFP4 y MLX publicadas por el autor; el pipeline es image-text-to-text. No se detallan en la informacion disponible los frameworks concretos (vLLM, llama.cpp, Ollama, TGI) soportados.
- Latencia y throughput: 103+ tok/s en un solo flujo BF16 sobre una GPU Blackwell de 96 GB; 41+ tok/s en NVFP4 sobre DGX Spark o GPU de 24-32 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento cyber (40 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jah 8.0 | 26,4B totales / 3,4B activos | 1M nativo (131K por defecto) | 36/40 (90,0%) | Apache 2.0 | Pesos abiertos en HF |
| Claude Opus 5.5 | no disponible | no disponible | 38/40 (95,0%) | propietaria | Solo API en la nube |
| GPT-6.2 Sol | no disponible | no disponible | 39/40 (97,5%) | propietaria | Solo API en la nube |

Jah 8.0 se posiciona como la alternativa de pesos abiertos y despliegue local frente a modelos frontier propietarios, con una diferencia de 1 a 3 tareas sobre 40 en el benchmark de ciberseguridad y con la ventaja de ejecucion offline y licencia permisiva. No se dispone de datos de benchmarks de proposito general (MMLU, HumanEval, GSM8K) para comparar con modelos de su mismo tamano.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse solo en ingles, el rendimiento en otros idiomas es limitado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en tareas fuera de su dominio de entrenamiento; los resultados de ciberseguridad se verifican por ejecucion, lo que reduce pero no elimina el riesgo.
- Limitaciones de contexto e idioma: solo ingles; el contexto de 1M es nativo pero el despliegue por defecto en una sola GPU se limita a 131K.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias explicitas sobre idoneidad para produccion.
- Caveats para produccion: los benchmarks se centran en dominios muy especificos (ciberseguridad y codigo); el rendimiento en tareas generales no esta documentado. La comparacion con modelos frontier usa presupuestos de tokens distintos (3.072 vs 4.096), lo que puede favorecer a los modelos en la nube.
- El modelo base sobre el que se entreno no se identifica, lo que dificulta evaluar la procedencia de los datos de preentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RMDWLLC/Jah-8.0
- Variante NVFP4: https://huggingface.co/RMDWLLC/Jah-8.0-NVFP4
- Variante MLX 8-bit: https://huggingface.co/RMDWLLC/Jah-8.0-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/RMDWLLC/Jah-8.0-MLX-4bit
- Sitio del desarrollador: https://rmdw.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Recibos de evaluacion (referenciados en la model card): evals/cyber_heldout_v4_step29.json, evals/cyber_heldout_frontier.json, JAH8_EVAL_RECEIPT.json
