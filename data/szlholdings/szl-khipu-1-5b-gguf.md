# SZLHOLDINGS/SZL-Khipu-1.5B-GGUF

## Resumen

SZL-Khipu-1.5B-GGUF es la versión cuantizada en formato GGUF de SZL-Khipu-1.5B, un ajuste fino del modelo base Qwen2.5-1.5B-Instruct desarrollado por SZLHOLDINGS. El modelo está diseñado para una tarea muy específica: proponer planes de recuperación (retrieval) en formato JSON sobre un conjunto de identificadores (handles) candidatos que le proporciona un controlador externo. No ejecuta dichos planes ni autoriza accesos; su función es exclusivamente de propuesta, lo que el autor denomina "proposal-only".

La relevancia de esta ficha radica en su carácter de artefacto de investigación con limitaciones explícitamente documentadas por el autor. El modelo está marcado como "research" y con la promoción a producción bloqueada, e incluye un resultado de abstención registrado de 2/6 que el propio autor mantiene visible como bloqueante. Con 1.543.714.304 parámetros y una ventana de contexto heredada de la familia Qwen2.5, se distribuye en cuatro cuantizaciones GGUF (F16, Q8_0, Q5_K_M y Q4_K_M) para su uso con llama.cpp y Ollama.

La licencia Apache 2.0 y el tamaño compacto lo hacen accesible en hardware de consumo, pero su alcance funcional es estrecho y su estado de validación es limitado: no se han establecido comparativas de calidad o memoria tras la cuantización. Es, por tanto, un modelo para experimentación controlada en pipelines de recuperación con supervisión externa, no para despliegues autónomos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 1.500 millones de parámetros, derivado mediante ajuste fino de Qwen2.5-1.5B-Instruct. La arquitectura subyacente corresponde a la familia Qwen2.5, aunque la model card no detalla la composición del dataset de ajuste fino, el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO. El autor describe el resultado como un modelo que genera un plan de recuperación en JSON a partir de una consulta y un conjunto de handles candidatos, emitiendo como salida un plan de tipo NAVIGATE o ABSTAIN.

La innovación técnica declarada no reside en la arquitectura sino en el contrato de uso: el modelo opera en modo "proposal-only", donde el controlador externo retiene la autorización, la ejecución y la firma de recibos de confianza. El repositorio incluye recibos de entrenamiento y evaluación firmados con Ed25519 sobre JSON canónico (no envoltorios DSSE) y una clave pública declarada por el repositorio. La revisión documentada no repitió la verificación de firmas ni la identidad externa del firmante. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de planes de recuperación en formato JSON sobre handles candidatos suministrados por el controlador.
- Emisión de decisiones estructuradas de tipo NAVIGATE (navegar) o ABSTAIN (abstenerse).
- Generación de texto conversacional básica, heredada del ajuste sobre Qwen2.5-1.5B-Instruct.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el alcance declarado es la propuesta de un único plan.
- Capacidades multilingües: limitadas al inglés según los metadatos del modelo.
- Capacidades especiales: modo de propuesta con abstención explícita, sin ejecución ni autorización.

## Casos de uso

- Planificación de recuperación en pipelines RAG controlados: el modelo recibe una consulta y un conjunto acotado de handles, y devuelve un plan JSON de navegación o una abstención, que el orquestador valida y ejecuta. Adecuado por su contrato de propuesta sin efectos secundarios.
- Enrutamiento de consultas en sistemas de búsqueda internos: dado un catálogo de identificadores, el modelo propone cuál navegar, dejando la autorización al controlador.
- Experimentación académica sobre abstención selectiva: el resultado registrado de abstención 2/6 lo convierte en un caso de estudio sobre calibración y rechazo en modelos pequeños.
- Prototipado local en hardware de consumo: la cuantización Q4_K_M (986 MB) permite ejecutar el modelo en portátiles con llama.cpp u Ollama para pruebas de concepto.
- Evaluación de contratos de seguridad en agentes: sirve para estudiar arquitecturas donde el modelo solo propone y un controlador externo firma y ejecuta, verificando la separación de responsabilidades.
- Docencia y demostraciones de cuantización GGUF: los cuatro ficheros con bytes y SHA-256 registrados permiten ilustrar flujos de verificación de integridad y despliegue reproducible con revisiones fijadas.

## Benchmarks y rendimiento

Los únicos resultados registrados corresponden al modelo pre-cuantizado, no a los ficheros GGUF:

| Métrica | Resultado registrado |
|---|---|
| Validez del plan | 11/11 |
| Grounding | 4/5 |
| Abstención | 2/6 |

Además, un registro de publicación sin firma describe una sonda de servicio en CPU con dos ejecuciones y una latencia mediana de 1467,5 ms. El autor indica explícitamente que no se ha establecido ningún resultado comparativo de calidad o memoria de ejecución tras la cuantización. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para Q4_K_M (986 MB de pesos), 1,1 GB para Q5_K_M, 1,6 GB para Q8_0 y 3,1 GB para F16, sin contar el espacio de contexto y el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para las cuantizaciones bajas; no se requieren A100 ni H100.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama mediante Modelfile apuntando al fichero verificado por digest, y cualquier runtime compatible con GGUF.
- Latencia y throughput: la única referencia es una sonda histórica en CPU con latencia mediana de 1467,5 ms en dos ejecuciones; no hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZL-Khipu-1.5B-GGUF | 1,54 B | no disponible | Apache 2.0 | GGUF en HF | Propuesta de planes de recuperación; abstención 2/6 |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens (según familia Qwen2.5) | Apache 2.0 | safetensors y GGUF en HF | Modelo base generalista; contexto según documentación de Qwen |
| Llama 3.2 1B Instruct | 1,24 B | 128.000 tokens (según documentación de Meta) | Llama 3.2 Community License | safetensors y GGUF en HF | Modelo generalista; licencia con restricciones de uso |

La comparación con Qwen2.5-1.5B-Instruct y Llama 3.2 1B es orientativa por tamaño y categoría; no se dispone de evaluaciones comparativas directas entre ellos y Khipu en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de propuesta: el modelo no autoriza accesos, no ejecuta planes y no emite recibos de confianza; el controlador conserva toda la autoridad.
- El resultado de abstención registrado es 2/6, lo que indica una tasa de fallo elevada en la decisión de abstenerse; el autor lo mantiene como bloqueante de publicación y la cuantización no lo resuelve.
- La promoción a producción está bloqueada explícitamente por el autor; el artefacto es de investigación.
- No se ha establecido calidad ni memoria de ejecución comparativa tras la cuantización; los resultados registrados pertenecen al modelo pre-cuantizado.
- La verificación de firmas Ed25519 no fue repetida en la revisión documentada y la identidad externa del firmante no está establecida.
- Riesgo de alucinación en la generación de planes y handles; se recomienda validar la pertenencia de los handles de forma independiente.
- Idiomas: solo inglés según los metadatos; no se documenta soporte multilingüe.
- Longitud de contexto no disponible en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el estado de investigación y los fallos de abstención desaconsejan su uso en producción sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-GGUF
- Revisión revisada del repositorio: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-GGUF/tree/7c39154b22ccb5e2151b4dd53e0d36965dfbc920
- Modelo base: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B
- Space Command Lab: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Repositorio de construcción: https://github.com/szl-holdings/szl-forge/tree/main/khipu-gguf
- Evidencia de la model card: https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/khipu-gguf/card/README.md
- Receta de servicio CPU: https://github.com/szl-holdings/szl-serve
