# nvidia/Nemotron-Labs-Sigma-distill-spec-8B

## Resumen

Nemotron-Labs-Sigma-distill-spec-8B es un modelo de lenguaje de difusion continua de aproximadamente 8.000 millones de parametros desarrollado por NVIDIA, disenado especificamente para decodificacion autoespeculativa (self-speculative decoding). A diferencia de los modelos autoregresivos convencionales, emplea un cabezal de difusion que redacta bloques de 32 tokens y un cabezal autoregresivo propio que los verifica, de modo que el texto devuelto es exactamente la salida greedy autoregresiva: la aceptacion solo modifica cuantos tokens se confirman por ronda, nunca cuales.

El checkpoint se obtuvo mediante Phased Distribution Matching Distillation (Phased DMD) a partir de un banco de profesores de 8B de la misma familia arquitectonica (MS-SUSReg-8B, con regularizacion SUSReg multiescala), y despues se entreno con un objetivo de aceptacion (X3) que optimiza directamente cuantos tokens redactados acepta el verificador. Esto lo distingue de sus hermanos `-distill-*`, que se despliegan como muestreadores de difusion por bloques de pocos pasos.

La relevancia actual reside en que propone una via alternativa para acelerar la inferencia sin sacrificar la fidelidad de la salida: cada ronda de redaccion cuesta una unica llamada de difusion (NFE nativo de 2), y los tokens aceptados se emiten sin un forward adicional. La ventana de contexto es de 4096 tokens, solo soporta ingles y su licencia es la NVIDIA Nemotron Open Model License. El modelo esta listo para uso comercial y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje de difusion continua con backbone decoder-only (Nemotron-Labs-Sigma) |
| Parametros totales | 9.028.915.234 (~9B segun safetensors; la model card indica ~8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (entrada y salida) |
| Tipos de cuantizacion | No disponible (la model card solo menciona bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | NVIDIA Nemotron Open Model License (license: other) |
| Formato de pesos | safetensors (repo de 36,1 GB), requiere `trust_remote_code` |
| Capas | 34 |
| Dimension oculta | 4096 |
| FFN | 14336 |
| Cabezales de atencion | 32 query / 8 key-value, head dim 128 |
| Normalizacion y activacion | RMSNorm, SwiGLU, YaRN RoPE |
| Espacio de embedding | Continuo de 16 dimensiones |
| Schedule de ruido | Mapa Bernstein (Bezier) monotono de grado 32 con extremos gamma aprendidos [-5,0565, 4,907] |
| Cabezales | Cabezal de difusion (redaccion) + cabezal autoregresivo (verificacion) |
| NFE nativo | 2 |
| Paso del estudiante | 600 (media ponderada uniforme de S8A y S8B en la actualizacion 600) |
| Runtime | PyTorch >= 2.4 con Transformers >= 4.55, bfloat16 |
| Hardware soportado | GPUs NVIDIA; inferencia en CPU no soportada |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura Nemotron-Labs-Sigma: un backbone transformer decoder-only de 34 capas con hidden size 4096, FFN de 14336, 32 cabezales de query y 8 de key-value (head dim 128), RMSNorm, SwiGLU y YaRN RoPE. Sobre ese backbone operan dos cabezales: uno de difusion que redacta bloques de tokens en un espacio de embedding continuo de 16 dimensiones, y uno autoregresivo que verifica esos borradores. El schedule de ruido es un mapa Bernstein (Bezier) monotono de grado 32 con extremos gamma aprendidos, lo que permite modelar la transicion de ruido a dato de forma flexible.

El entrenamiento parte de un banco de profesores de 8B de la misma familia con regularizacion SUSReg multiescala (MS-SUSReg-8B), destilado mediante Phased Distribution Matching Distillation (Phased DMD). Posteriormente se aplica un objetivo de aceptacion (X3) que optimiza directamente la longitud media aceptada por ronda del verificador. El checkpoint seleccionado corresponde al paso 600 (media ponderada uniforme de S8A y S8B en esa actualizacion) con self-conditioning desactivado (SC-off); la model card advierte explicitamente de no activar self-conditioning en inferencia. La decodificacion autoespeculativa usa `draft_width` y `diffusion_calls_per_round` por defecto segun `generation_config.json`, sin self-conditioning ni guidance en los borradores.

## Capacidades

- Generacion de texto autoregresiva fiel: la salida es exactamente la salida greedy del cabezal AR, con independencia del numero de tokens aceptados por ronda.
- Decodificacion autoespeculativa: el cabezal de difusion redacta bloques de 32 tokens y el cabezal AR los verifica; cada ronda cuesta una llamada de difusion y los tokens aceptados se emiten sin forward adicional.
- Razonamiento y matematicas: evaluado con GSM8K en modo chain-of-thought (1319 prompts) y con HumanEval y MBPP para codigo.
- Generacion de codigo: soporta tareas de sintesis de codigo evaluadas en HumanEval y MBPP.
- Estadisticas de generacion: la API `generate_speculative` devuelve `rounds`, `accepted` y `mean_accepted_length` para monitorizar el rendimiento.
- Capacidades multilingues: limitadas al ingles; no se declaran otros idiomas.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio o thinking mode: no disponibles.

## Casos de uso

- Aceleracion de inferencia en produccion: el modelo puede desplegarse como generador con decodificacion autoespeculativa para reducir el numero de forwards por token emitido, ya que cada ronda de redaccion cuesta una unica llamada de difusion y los tokens aceptados se confirman sin coste adicional. Es adecuado cuando se prioriza throughput manteniendo la fidelidad greedy.
- Generacion de codigo en pipelines de CI/CD: con longitudes medias aceptadas de 13,37 tokens por ronda en MBPP y 7,91 en HumanEval, puede integrarse en herramientas de autocompletado o revision de codigo donde la latencia por token es critica.
- Razonamiento matematico por pasos: su rendimiento en GSM8K con chain-of-thought (11,86 tokens aceptados por ronda) lo hace util para asistentes educativos o de resolucion de problemas que requieren cadenas de razonamiento largas.
- Servicio de chat en ingles con contexto medio: con 4096 tokens de ventana, puede gestionar conversaciones multi-turno de extension moderada en atencion al cliente o asistentes virtuales en ingles.
- Investigacion en modelos de difusion para lenguaje: sirve como referencia reproducible para estudiar decodificacion autoespeculativa, schedules de ruido Bernstein y destilacion DMD en modelos de 8B.
- Benchmarking de tecnicas de aceleracion: al exponer estadisticas de aceptacion por ronda, permite comparar estrategias de redaccion y verificacion frente a decodificacion especulativa clasica con modelo borrador separado.
- Prototipado de generacion fiel en entornos controlados: al garantizar que la salida coincide con la greedy AR, es apto para aplicaciones donde la reproducibilidad de la salida es un requisito.

## Benchmarks y rendimiento

Los datos publicados miden la longitud media aceptada por ronda de verificacion (incluido el token bonus), una medida de throughput y no de precision. Se excluye la ronda de arranque AR.

| Benchmark | Prompts | Longitud media aceptada |
|---|---|---|
| HumanEval | 164 | 7,91 |
| GSM8K (CoT) | 1319 | 11,86 |
| MBPP | 500 | 13,37 |

No se han publicado resultados de benchmarks de precision (MMLU, HumanEval pass@1, GSM8K exact match) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 36,1 GB en safetensors; en bfloat16 se requiere aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV, por lo que se recomienda al menos 24-32 GB de VRAM.
- GPUs recomendadas: NVIDIA A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB, ajustado). La model card solo indica "sistemas acelerados por GPU NVIDIA" en bfloat16.
- GPU de consumo: posible en RTX 4090 o RTX 3090 con 24 GB si se reduce el lote y la longitud de secuencia; no se documentan cuantizaciones oficiales.
- Inferencia en CPU: no soportada segun la model card.
- Opciones de despliegue: PyTorch >= 2.4 con Transformers >= 4.55 y `trust_remote_code`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; la integracion con esos motores no esta disponible.
- Latencia y throughput: no se publican valores absolutos; la metrica de longitud media aceptada (7,91-13,37 tokens por ronda) es el unico indicador de eficiencia disponible.

## Comparativa con modelos similares

No se dispone de datos de comparacion con modelos de la misma categoria en la informacion proporcionada. Los modelos de difusion continua para lenguaje con decodificacion autoespeculativa de 8B son poco comunes, y la model card no incluye comparaciones con alternativas. Se indica "no disponible".

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Ventana de contexto limitada a 4096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Requiere `trust_remote_code` y el codigo de inferencia del repositorio, lo que anade superficie de riesgo y dependencia de la implementacion del autor.
- No soporta inferencia en CPU; el despliegue exige GPUs NVIDIA en bfloat16.
- Self-conditioning debe permanecer desactivado en inferencia; activarlo se desvia del contrato de entrenamiento.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de veracidad.
- La licencia NVIDIA Nemotron Open Model License permite uso comercial, pero impone terminos especificos que deben revisarse antes de produccion.
- No se dispone de informacion sobre sesgos, seguridad o privacidad mas alla de las subcartas referenciadas (bias.md, explainability.md, safety.md, privacy.md), cuyo contenido no se incluye en la informacion proporcionada.
- La metrica de aceptacion no mide calidad; no hay benchmarks de precision publicados que permitan validar el rendimiento en tareas downstream.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Sigma-distill-spec-8B
- Paper: https://arxiv.org/abs/2610.02665 (Large Language Continuous Diffusion Models, arXiv:2610.02665, 2026)
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Subcarta de sesgos: ./model_cards/bias.md
- Subcarta de explicabilidad: ./model_cards/explainability.md
- Subcarta de seguridad: ./model_cards/safety.md
- Subcarta de privacidad: ./model_cards/privacy.md
- Reporte de vulnerabilidades y problemas de IA de NVIDIA: https://www.nvidia.com/en-us/support/submit-security-vulnerability/
