# Walkowicz/kairos-sotos-3.0-1.7b

## Resumen
Kairos Sotos 3.0 1.7B es un ajuste fino (fine-tune) de LiquidAI/LFM3-1.7B orientado a auditoría defensiva de ciberseguridad y privacidad, publicado por el usuario Walkowicz. El modelo se distribuye exclusivamente en formato GGUF para su uso con Ollama y otros runners compatibles, con un tamaño de 1,26 GB en cuantización Q5_K_M y una ventana de contexto y arquitectura heredadas de LFM3-1.7B. Su propuesta es ofrecer capacidades de auditoría de seguridad (referencias a OWASP, CWE, cumplimiento GDPR y LGPD) en un modelo de 1,7 mil millones de parámetros ejecutable en GPU de consumo.

El ajuste se realizó con Unsloth sobre el modelo base, con un corpus bilingüe equilibrado 50/50 entre inglés y portugués de Brasil. Según la model card, supera a la versión anterior Kairos Sotos 2.0 de 4B en su suite propia de 25 pruebas de seguridad y en una evaluación ciega de 200 casos (187/200 frente a 169/200), con 160,22 tok/s en una RTX 3060. Es relevante ahora porque demuestra que un modelo pequeño y cuantizado puede cubrir tareas de cumplimiento normativo y revisión de seguridad en entornos con recursos limitados, sin depender de API externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de LiquidAI/LFM3-1.7B; la model card no detalla la arquitectura interna) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (Q5_K_M documentado; otros niveles no especificados en la informacion disponible) |
| Idiomas soportados | Ingles y portugues (PT-BR), reparto 50/50 en el corpus de ajuste |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (tambien existe edicion MLX en repo separado) |

## Arquitectura y entrenamiento
El modelo es un fine-tune de LiquidAI/LFM3-1.7B, un modelo de 1.728.801.600 parámetros. La model card no detalla la arquitectura interna del modelo base (transformer, SSM o híbrida), por lo que este dato queda como no disponible en la información proporcionada. El ajuste se realizó con Unsloth, según las etiquetas del repositorio.

El entrenamiento se orientó a tareas de ciberseguridad defensiva, AppSec, privacidad y cumplimiento (GDPR, LGPD), con referencias explícitas a OWASP y CWE en las etiquetas. El corpus de ajuste es bilingüe con reparto 50/50 entre inglés y portugués de Brasil. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona una evaluación propia (25-Test Security Suite), una evaluación ciega de 200 casos y una suite KDS v1 con Promptfoo, pero no describe innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto conversacional en inglés y portugués (PT-BR).
- Auditoría de seguridad defensiva y AppSec, con referencias a OWASP y CWE.
- Razonamiento sobre privacidad y cumplimiento normativo (GDPR, LGPD).
- Evaluación de riesgos y recomendaciones de mitigación en contextos de seguridad.
- Soporte de conversaciones multi-turno (etiqueta "conversational").
- Compatibilidad con endpoints y despliegue vía Ollama/GGUF.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo de razonamiento extendido (thinking mode).

## Casos de uso
- Revisión de código en busca de vulnerabilidades: el modelo puede analizar fragmentos de código y señalar patrones asociados a CWE concretos, integrándose en revisiones de pull requests o pipelines de CI/CD gracias a su formato GGUF y su bajo requisito de VRAM.
- Auditoría de cumplimiento GDPR/LGPD: puede revisar descripciones de flujos de datos y políticas para identificar posibles incumplimientos, en inglés o portugués de Brasil, lo que lo hace adecuado para equipos en Latinoamérica y Europa.
- Asistente de seguridad para desarrolladores: responde consultas sobre OWASP Top 10 y buenas prácticas de AppSec en conversaciones multi-turno, con latencia baja (160,22 tok/s en RTX 3060 según la model card).
- Triaje de alertas de seguridad: clasifica y prioriza hallazgos de escáneres en un entorno local sin enviar datos sensibles a APIs externas, gracias a su ejecución on-premise en 1,26 GB.
- Formación y concienciación: genera explicaciones didácticas sobre riesgos de privacidad y cumplimiento normativo en portugués de Brasil para equipos no técnicos.
- Despliegue en entornos con recursos limitados: su tamaño reducido permite ejecutarlo en portátiles o estaciones con GPU de consumo, siendo adecuado para auditorías locales en pymes sin infraestructura dedicada.

## Benchmarks y rendimiento

| Benchmark | Kairos Sotos 3.0 1.7B | Kairos Sotos 2.0 4B |
|---|---|---|
| 25-Test Security Suite | 249,0 / 250 (9,96/10) | No disponible |
| Evaluación ciega (200 casos) | 187 / 200 (93,5%) | 169 / 200 |
| KDS v1 (Promptfoo, Q5_K_M) | 26/28 · 5/5 (92,9% KDS) | No disponible |
| Velocidad en RTX 3060 | 160,22 tok/s | 35,91 tok/s (4,46x menor) |

Los datos provienen de la model card del autor y corresponden a evaluaciones propias, no a benchmarks estándar como MMLU, HumanEval o GSM8K, que no se han publicado en la información disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 1,3-1,5 GB para inferencia en Q5_K_M (archivo de 1,26 GB), más el overhead del contexto.
- GPU recomendadas: RTX 3060 (velocidad medida de 160,22 tok/s según la model card); cualquier GPU con al menos 2-3 GB de VRAM libre es suficiente.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4090, etc.) y en Apple Silicon mediante la edición MLX.
- Opciones de despliegue: Ollama, llama.cpp y cualquier runtime compatible con GGUF; existe una edición MLX para Apple Silicon en un repositorio separado.
- Latencia y throughput: 160,22 tok/s en RTX 3060 con Q5_K_M (dato del autor); no se dispone de más mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Kairos Sotos 3.0 1.7B | 1,7B | No disponible | 93,5% en evaluación ciega propia; 160,22 tok/s en RTX 3060 | lfm1.0 | GGUF, MLX |
| Kairos Sotos 2.0 4B | 4B | No disponible | 169/200 (84,5%) en la misma evaluación ciega | No disponible | No disponible |
| LiquidAI/LFM3-1.7B | 1,7B | No disponible | No disponible | lfm1.0 | No disponible |

La comparativa se limita al modelo base y a la versión anterior de la misma familia, ya que no se dispone de datos de benchmarks de otros modelos de ciberseguridad comparables en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un fine-tune bilingüe EN/PT-BR, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinación: como modelo de 1,7B, puede generar referencias inexactas a CWE, OWASP o cláusulas normativas; conviene validar sus salidas en contextos de cumplimiento.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el soporte se limita a inglés y portugués de Brasil.
- Restricciones de licencia: la licencia lfm1.0 ("other") puede imponer condiciones para uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de desplegarlo en producción.
- Caveats para producción: los benchmarks son evaluaciones propias del autor (25-Test Security Suite, evaluación ciega de 200 casos, KDS v1), no benchmarks independientes; el modelo se distribuye solo en GGUF, sin pesos en safetensors en este repositorio.
- El modelo está orientado a seguridad defensiva; no debe emplearse para generación de exploits ni actividades ofensivas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Walkowicz/kairos-sotos-3.0-1.7b
- Edición MLX para Apple Silicon: https://huggingface.co/Walkowicz/kairos-sotos-3.0-1.7b-mlx
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Archivo GGUF Q5_K_M: https://huggingface.co/Walkowicz/kairos-sotos-3.0-1.7b/resolve/main/kairos-sotos-3.0-1.7B.Q5_K_M.gguf
